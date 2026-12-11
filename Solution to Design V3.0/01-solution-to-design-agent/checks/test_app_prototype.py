"""Tests for skills/flow-prototype/app_prototype.py on a tiny made-up capture (no Chrome needed).

Run: cd 01-solution-to-design-agent/checks && python3 -m unittest
"""
import base64
import contextlib
import importlib.util
import io
import json
import re
import struct
import sys
import tempfile
import unittest
import zlib
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills' / 'flow-prototype'))
import app_prototype as ap  # noqa: E402

IMG = 'webp' if importlib.util.find_spec('PIL') else 'png'


def png(w=4, h=8):
    raw = b''.join(b'\x00' + b'\xff\xff\xff' * w for _ in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b'')


FLOW = {
    'package': 'com.example.app', 'density': 2.0, 'device_px': [1000, 2000],
    'screens': {sid: {'title': t, 'png': f'{sid}.png', 'file': 'A.kt'} for sid, t in
                [('home', 'Home'), ('hf1-list', 'List'), ('hf1-detail', 'Detail'), ('cc2-error', 'Error <b>shown</b>')]},
    'links': [
        {'from': 'home', 'to': 'hf1-list', 'code': 'open list', 'bounds_px': [100, 200, 600, 400]},
        {'from': 'hf1-list', 'to': 'hf1-detail', 'code': 'open detail', 'bounds_px': [0, 1000, 1000, 1200]},
        {'from': 'hf1-list', 'to': 'cc2-error', 'code': 'same spot, other walk', 'bounds_px': [0, 1000, 1000, 1200]},
        {'from': 'hf1-detail', 'to': 'hf1-list', 'code': 'back', 'key': 'BACK'},
    ],
    'blocked': [{'id': 'cc2-retry', 'title': 'Retry', 'reason': 'no scenario'},
                {'id': 'cc9-gone', 'title': 'Gone', 'reason': 'not reachable'}],
}
HANDOFF = {'capture': 'capture', 'page': {'title': 'Tiny <em>app</em>', 'brand': 'Test'},
           'prototype': {'start': 'home', 'order': ['home', 'hf1-list', 'hf1-detail', 'cc2-error']},
           'sections': [{'kind': 'table', 'columns': ['HF', 'Name'], 'rows': [['HF-1', 'See the list']]},
                        {'kind': 'table', 'columns': ['CC', 'Class', 'Scenario'], 'rows': [['<b>CC-2</b>', 'K5', 'SERVER_ERROR']]}]}


class TestAppPrototype(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        root = Path(self.td.name)
        cap = root / 'capture'
        cap.mkdir()
        (cap / 'flow.json').write_text(json.dumps(FLOW))
        for sid in FLOW['screens']:
            (cap / f'{sid}.png').write_bytes(png())
        (root / 'handoff.json').write_text(json.dumps(HANDOFF))
        self.root, self.out = root, root / 'out' / 'prototype.html'

    def tearDown(self):
        self.td.cleanup()

    def build(self, embed='auto', **kw):
        with contextlib.redirect_stdout(io.StringIO()):
            data = ap.build(self.root / 'handoff.json', self.out, embed, **kw)
        return data, self.out.read_text(encoding='utf-8')

    def blob(self, page):
        return json.loads(re.search(r'const D = (\{.*?\});\n', page, re.S).group(1).replace('<\\/', '</'))

    def test_hotspot_scale(self):
        self.assertEqual(ap.hotspot_pct([100, 200, 600, 400], [1000, 2000]), [10.0, 10.0, 50.0, 10.0])
        self.assertEqual(ap.hotspot_pct([514, 129, 1059, 255], [1080, 2400]), [47.593, 5.375, 50.463, 5.25])
        d = self.blob(self.build()[1])
        self.assertEqual(d['links'][0]['b'], [10.0, 10.0, 50.0, 10.0])
        self.assertEqual(d['links'][1]['b'], [0.0, 50.0, 100.0, 10.0])

    def test_every_screen_and_link_present(self):
        _, page = self.build()
        d = self.blob(page)
        self.assertEqual(d['order'], HANDOFF['prototype']['order'])
        self.assertEqual(d['start'], 'home')
        for sid in FLOW['screens']:
            self.assertTrue(d['screens'][sid]['img'].startswith(f'data:image/{IMG};base64,'), sid)
        self.assertEqual([(l['f'], l['t']) for l in d['links']], [(l['from'], l['to']) for l in FLOW['links']])
        self.assertTrue(d['links'][2].get('alt'))            # same spot twice: listed, not a second tap area
        self.assertEqual(d['back'], {'hf1-detail': 'hf1-list'})
        self.assertEqual(d['screens']['cc2-error']['t'], 'Error shown')

    def test_groups_and_blocked(self):
        d = self.blob(self.build()[1])
        g = {x['id']: x for x in d['groups']}
        self.assertEqual([x['id'] for x in d['groups']], ['start', 'HF-1', 'CC-2', 'CC-9'])
        self.assertEqual((g['HF-1']['kind'], g['HF-1']['name']), ('happy', 'See the list'))
        self.assertEqual((g['CC-2']['kind'], g['CC-2']['name']), ('unusual', 'SERVER_ERROR'))
        self.assertEqual([b['t'] for b in g['CC-2']['blocked']], ['Retry'])
        self.assertEqual((g['CC-9']['screens'], len(g['CC-9']['blocked'])), ([], 1))

    def test_no_external_urls(self):
        _, page = self.build()
        self.assertIsNone(re.search(r'(https?:)?//[a-z0-9.-]+\.[a-z]{2,}', page, re.I))
        self.assertIn('name="viewport"', page)
        self.assertIn('Tiny app', page)

    def test_images_beside_when_asked(self):
        _, page = self.build('no')
        d = self.blob(page)
        self.assertEqual(d['screens']['home']['img'], f'prototype_screens/home.{IMG}')
        self.assertTrue((self.out.parent / 'prototype_screens' / f'home.{IMG}').is_file())
        d = self.blob(self.build('no', png=True)[1])
        self.assertEqual(d['screens']['home']['img'], 'prototype_screens/home.png')

    @unittest.skipUnless(IMG == 'webp', 'Pillow not installed')
    def test_webp_at_half_the_device_pixels(self):
        from PIL import Image
        (self.root / 'capture' / 'home.png').write_bytes(png(1080, 2400))
        d = self.blob(self.build()[1])
        raw = base64.b64decode(d['screens']['home']['img'].split(',', 1)[1])
        self.assertEqual(Image.open(io.BytesIO(raw)).size, (540, 1200))
        self.assertEqual(Image.open(io.BytesIO(raw)).format, 'WEBP')
        self.assertLess(len(raw), 20000)
        with mock.patch.object(ap, 'webp', return_value=None):              # no Pillow: the PNGs, as before
            d = self.blob(self.build()[1])
        self.assertTrue(d['screens']['home']['img'].startswith('data:image/png;base64,'))

    def test_cases_named_in_the_note(self):
        f = json.loads((self.root / 'capture' / 'flow.json').read_text())
        f['screens']['cc2-error']['cases'] = ['CC-2', 'CC-40']
        (self.root / 'capture' / 'flow.json').write_text(json.dumps(f))
        d = self.blob(self.build()[1])
        self.assertIn('Shows the end state of CC-2, CC-40', d['screens']['cc2-error']['note'])

    def test_capture_dir_input(self):
        with contextlib.redirect_stdout(io.StringIO()):
            d = ap.build(self.root / 'capture', self.out)
        self.assertEqual(d['start'], 'home')
        self.assertEqual(len(d['order']), 4)

    def test_named_groups_themes_and_links(self):
        h = json.loads(json.dumps(HANDOFF))
        f = json.loads((self.root / 'capture' / 'flow.json').read_text())
        f['screens']['cc5-late'] = {'title': 'Late', 'png': 'cc5-late.png'}
        (self.root / 'capture' / 'flow.json').write_text(json.dumps(f))
        (self.root / 'capture' / 'cc5-late.png').write_bytes(png())
        h['prototype']['order'].append('cc5-late')
        h['prototype']['groups'] = {'HF-1': {'title': 'Open the list'}, 'CC-5': {'title': 'Applied late', 'theme': 'late'},
                                    'CC-2': {'title': 'Server says no', 'theme': 'err'}}
        h['prototype']['themes'] = {'late': 'Called off, or applied late', 'err': 'When the server fails'}
        h['page']['links'] = {'everyone': 'https://example.com/e', 'canvas': 'https://example.com/c'}
        (self.root / 'handoff.json').write_text(json.dumps(h))
        d = self.blob(self.build()[1])
        g = {x['id']: x for x in d['groups']}
        self.assertEqual(g['HF-1']['name'], 'Open the list')                 # prototype.groups wins over the table
        self.assertEqual([x['id'] for x in d['groups']], ['start', 'HF-1', 'CC-5', 'CC-2', 'CC-9'])   # by theme, no theme last
        self.assertEqual((g['CC-5']['theme'], g['CC-2']['theme']), ('Called off, or applied late', 'When the server fails'))
        self.assertEqual([l['label'] for l in d['also']], ['Prototype for everyone', 'Design canvas'])
        h['page']['links'] = {'canvas': 'javascript:alert(1)'}
        (self.root / 'handoff.json').write_text(json.dumps(h))
        with self.assertRaises(SystemExit):
            self.build()

    def test_plain_names_and_url_notes(self):
        page = self.build()[1]
        self.assertIn('Main journeys (HF = Happy Flow)', page)
        self.assertIn('Unusual situations (CC = Corner Case)', page)
        self.assertIn('${linkify(s.note)}', page)                         # an address in a note is a link
        self.assertIn('target="_blank" rel="noopener"', page)
        self.assertNotIn('\u2014', page)
        self.assertEqual(self.blob(page)['also'], [])

    def test_responsive_copy(self):
        src = self.root / 'h.html'
        src.write_text('<title>x</title>\n<style>a{}</style><p id="protoIntro"></p><div id="sections"></div>')
        with contextlib.redirect_stdout(io.StringIO()):
            ap.responsive(src, self.root / 'r.html', 'prototype.html')
        r = (self.root / 'r.html').read_text()
        self.assertTrue(r.startswith('<!DOCTYPE html>'))
        self.assertIn('name="viewport"', r)
        self.assertIn('s2d-responsive', r)
        self.assertIn('<p id="protoIntro"></p><a class="s2d-proto-link" href="prototype.html">', r)
        self.assertEqual(src.read_text().count('viewport'), 0)   # the kit's file is never changed


PLAIN = {'title': 'Tiny app, for everyone', 'app': 'Test app', 'intro': 'Two journeys',
         'groups': [{'id': 'err', 'title': 'If something goes wrong'}],
         'flows': [{'id': 'HF-1', 'kind': 'journey', 'title': 'See the list', 'who': 'A customer', 'when': 'Any time',
                    'ends': 'Sees the detail', 'steps': ['hf1-list', ['hf1-detail', 'hf1-push']]},
                   {'id': 'CC-2', 'kind': 'situation', 'group': 'err', 'title': 'The server fails', 'who': 'A customer',
                    'when': 'A failed load', 'ends': 'Sees an error'}],
         'screens': {'hf1-list': {'title': 'The list', 'caption': 'Every item', 'expect': 'Three rows'},
                     'hf1-detail': {'title': 'The detail', 'caption': 'One item', 'expect': 'Its name'},
                     'hf1-push': {'title': 'The notification', 'caption': 'At the same time', 'expect': 'One line'},
                     'cc2-error': {'title': 'An error', 'caption': 'It failed', 'expect': 'A retry button'}}}


class TestPlainPrototype(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        root = Path(self.td.name)
        cap = root / 'capture'
        cap.mkdir()
        f = json.loads(json.dumps(FLOW))
        f['screens']['hf1-push'] = {'title': 'HF-1 push', 'png': 'hf1-push.png', 'apk': 'aaaabbbbcccc'}
        f['screens']['hf1-list']['apk'] = 'aaaabbbbcccc'
        f['screens']['hf1-detail']['apk'] = 'ddddeeeeffff'
        f['screens']['hf1-list']['xml'] = 'hf1-list.xml'
        f['links'].append({'from': 'hf1-push', 'to': 'hf1-detail', 'bounds_px': [0, 0, 1000, 300]})
        (cap / 'flow.json').write_text(json.dumps(f))
        for sid in f['screens']:
            (cap / f'{sid}.png').write_bytes(png(10, 20))
        (cap / 'hf1-list.xml').write_text('<hierarchy><node text="TEST · CC-2 · SERVER_ERROR" bounds="[0,0][10,4]" />'
                                          '<node text="TEST ▶ NEXT_STEP" bounds="[0,10][10,14]" /><node text="Hello" bounds="[0,4][10,8]" /></hierarchy>')
        (root / 'handoff.json').write_text(json.dumps(HANDOFF))
        self.root, self.out, self.cap = root, root / 'out' / 'everyone.html', cap
        self.map = root / 'PLAIN_MAP.json'
        self.write()

    def tearDown(self):
        self.td.cleanup()

    def write(self, m=None):
        self.map.write_text(json.dumps(m or PLAIN, ensure_ascii=False))

    def build(self, **kw):
        with contextlib.redirect_stdout(io.StringIO()):
            ap.build(self.root / 'handoff.json', self.out, plain=self.map, partial=True, **kw)
        page = self.out.read_text(encoding='utf-8')
        return json.loads(re.search(r'const D = (\{.*?\});\n', page, re.S).group(1).replace('<\\/', '</')), page

    def test_plain_names_channels_and_steps(self):
        d, page = self.build()
        self.assertEqual([f['title'] for f in d['flows']], ['See the list', 'The server fails'])
        self.assertEqual((d['flows'][0]['kind'], d['flows'][1]['kind'], d['flows'][1]['group']), ('journey', 'situation', 'g1'))
        self.assertEqual(len(d['flows'][0]['steps']), 2)
        detail, push = d['flows'][0]['steps'][1]
        self.assertEqual((d['screens'][detail]['ch'], d['screens'][push]['ch']), ('App', 'Push'))
        self.assertEqual(d['screens'][detail]['e'], 'Its name')
        self.assertEqual(len(d['screens']), 4)                      # home is not in the map: not shown
        self.assertEqual(d['flows'][1]['steps'], [[k for k, v in d['screens'].items() if v['t'] == 'An error']])
        self.assertEqual({(l['f'], l['t']) for l in d['links']} & {(push, detail)}, {(push, detail)})
        self.assertTrue(all(l['f'] in d['screens'] and l['t'] in d['screens'] for l in d['links']))
        self.assertEqual(d['apk'], 'aaaabbbbcccc')
        self.assertEqual(d['apkOthers'], ['ddddeeeeffff'])
        self.assertEqual(ap.page_codes(page), [])
        self.assertNotIn('\u2014', page)
        for w in ('Copy test report', 'Pass', 'Fail', 'localStorage', 'navigator.clipboard', 'Expected result', 'Screens from APK'):
            self.assertIn(w, page)
        self.assertIsNone(re.search(r'(https?:)?//[a-z0-9.-]+\.[a-z]{2,}', page, re.I))

    def test_apk_override(self):
        d, _ = self.build(apk='ddddeeeeffff0123')
        self.assertEqual((d['apk'], d['apkOthers']), ('ddddeeeeffff0123', ['aaaabbbbcccc']))

    def test_missing_plain_title_fails(self):
        m = json.loads(json.dumps(PLAIN))
        del m['screens']['hf1-push']['title']
        m['screens']['cc2-error']['expect'] = ''
        self.write(m)
        with self.assertRaises(SystemExit) as e:
            self.build()
        self.assertIn('screen hf1-push: no plain title', str(e.exception))
        self.assertIn('screen cc2-error: no expected result', str(e.exception))

    def test_codes_and_em_dash_fail(self):
        m = json.loads(json.dumps(PLAIN))
        m['screens']['hf1-list']['caption'] = 'Opens S-4 on CC-2'
        m['flows'][0]['ends'] = 'Reaches UPI_VERIFIED \u2014 done'
        self.write(m)
        errs, _ = ap.plain_check(ap.load(self.root / 'handoff.json')[2], m, partial=True)
        self.assertTrue(any('S-4' in e and 'CC-2' in e for e in errs), errs)
        self.assertTrue(any('UPI_VERIFIED' in e and 'em dash' in e for e in errs), errs)
        for t in ('HF-1', 'DD-12', 'PRD-7', 'ML-33', 'reply-norequest.m1', 'S2D chip'):
            self.assertTrue(ap.codes_in(t), t)
        for t in ('WhatsApp', 'OTP दे दिया', '₹200 in 3 to 5 days', 'UPI ID', 'Wi-Fi'):
            self.assertEqual(ap.codes_in(t), [], t)

    def test_coverage(self):
        flow = ap.load(self.root / 'handoff.json')[2]
        errs, _ = ap.plain_check(flow, PLAIN)
        self.assertTrue(any('CC-9' in e for e in errs))                 # a situation left out fails a full build
        self.assertEqual(ap.plain_check(flow, PLAIN, partial=True)[0], [])
        m = json.loads(json.dumps(PLAIN))
        m['flows'] = m['flows'][1:]
        errs, _ = ap.plain_check(flow, m, partial=True)
        self.assertTrue(any('journeys of the capture not in the map: HF-1' in e for e in errs), errs)
        m = json.loads(json.dumps(PLAIN))
        m['flows'][0]['steps'].append('hf1-nowhere')
        self.assertTrue(any('hf1-nowhere was not captured' in e for e in ap.plain_check(flow, m, partial=True)[0]))

    def test_test_lines_found_and_painted(self):
        marks = ap.test_marks(self.cap / 'hf1-list.xml')
        self.assertEqual(marks, [((0, 0, 10, 4), ''), ((0, 10, 10, 14), 'Next step (test)')])
        if IMG == 'webp':
            from PIL import Image
            im = Image.new('RGB', (10, 20), (255, 255, 0))
            im.putpixel((2, 2), (0, 0, 0))
            ap.mask_marks(im, marks[:1])
            self.assertEqual(im.getpixel((2, 2)), (255, 255, 0))

    def test_self_test_reads_the_page(self):
        self.assertEqual(ap.page_codes('<p>Plain</p><img src="data:image/webp;base64,HF-1AAAA">'), [])
        self.assertEqual(ap.page_codes('<p>See CC-9</p>'), ['CC-9'])
        self.assertEqual(ap.page_codes(ap.PLAIN_TEMPLATE), [])


KITS = Path(__file__).resolve().parents[2]
KIT_PATHS = [KITS / 'customer-design-builder/02-implementation-design-agent/skills/customer-apk-handoff/kit',
             KITS / 'csp-design-builder/02-implementation-design-agent/skills/apk-handoff/kit']


def load_kit(path):
    spec = importlib.util.spec_from_file_location(f'build_handoff_{path.parts[-5]}', path / 'build_handoff.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


LINKS = {'everyone': 'https://claude.ai/artifact/everyone', 'canvas': 'https://claude.ai/artifact/canvas'}


class TestBuiltAppPage(unittest.TestCase):
    """The hand-over page "the built app, every screen": the apk-handoff kits' build_handoff.py and template."""

    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        root = Path(self.td.name)
        cap = root / 'capture'
        cap.mkdir()
        f = json.loads(json.dumps(FLOW))
        f['screens']['hf1-list']['note'] = 'Copy as on https://example.com/canvas.'
        for l in f['links']:
            l['bounds_dp'] = [0, 0, 10, 10] if l.get('bounds_px') else None
        (cap / 'flow.json').write_text(json.dumps(f))
        for sid in f['screens']:
            (cap / f'{sid}.png').write_bytes(png())
        h = json.loads(json.dumps(HANDOFF))
        h['page'].update({'kind': 'built-app', 'ticket': 'STA-1', 'brand': 'Tiny app', 'eyebrow': 'Main journeys · pass E',
                          'links': dict(LINKS)})
        h['sections'].append({'id': 'g', 'kind': 'table', 'eyebrow': 'x', 'title': 'Empty cells', 'columns': ['A', 'B'], 'rows': [['x', '']]})
        h['prototype']['groups'] = {'CC-2': {'title': 'The server fails', 'theme': 'err'}}
        h['prototype']['themes'] = {'err': 'When something fails'}
        self.root, self.h = root, h
        self.kit = load_kit(KIT_PATHS[0])

    def tearDown(self):
        self.td.cleanup()

    def build(self, h=None, kit=None):
        (self.root / 'handoff.json').write_text(json.dumps(h or self.h))
        out = self.root / 'out' / 'handoff.html'
        out.parent.mkdir(exist_ok=True)
        buf = io.StringIO()
        with mock.patch.object(sys, 'argv', ['build_handoff.py', str(self.root / 'handoff.json'), str(out)]), contextlib.redirect_stdout(buf):
            (kit or self.kit).main()
        page = out.read_text(encoding='utf-8')
        data = json.loads(re.search(r'const D = (\{.*?\});\n', page, re.S).group(1).replace('<\\/', '</'))
        return data, page, out.with_suffix('.md').read_text(encoding='utf-8'), buf.getvalue()

    def test_kits_are_the_same(self):
        for name in ('build_handoff.py', 'template.html'):
            self.assertEqual((KIT_PATHS[0] / name).read_text(), (KIT_PATHS[1] / name).read_text(), name)

    def test_grouping(self):
        d, page, _, out = self.build()
        g = d['proto']['groups']
        self.assertEqual([x['id'] for x in g], ['start', 'HF-1', 'CC-2', 'CC-9'])
        self.assertEqual((g[1]['kind'], g[1]['title'], g[1]['screens']), ('happy', 'See the list', ['hf1-list', 'hf1-detail']))
        self.assertEqual((g[2]['title'], g[2]['themeTitle']), ('The server fails', 'When something fails'))   # given, over the table
        self.assertEqual(([b['title'] for b in g[2]['blocked']], g[3]['screens']), (['Retry'], []))
        self.assertEqual(d['proto']['kindTitle']['happy'], 'Main journeys (HF = Happy Flow)')
        self.assertIn('3 journeys and situations in the screen list', out)
        names = self.kit.names_from_tables([{'kind': 'table', 'columns': ['Journey', 'Name'], 'rows': [['HF-3 (Happy Flow 3)', '<b>Log in</b>']]}])
        self.assertEqual(names, {'HF-3': 'Log in'})
        self.assertEqual(self.kit.flow_of('cc12-x'), ('unusual', 'CC-12'))
        self.assertEqual(self.kit.flow_of('s2d-menu'), ('start', 'start'))

    def test_now_showing_card_and_keys(self):
        _, page, _, _ = self.build()
        for w in ('id="now"', 'All screens, by journey and situation', 'From here', 'data-nav="prev"', 'Android back',
                  'data-nav="next"', 'data-nav="restart"', 'screen ${i} of ${g.screens.length}', 'ArrowRight', 'ArrowLeft',
                  'Backspace', 'class="nxl"', 'Other situations', '${linkify(s.note)}', 'scrollTop'):
            self.assertIn(w, page)
        self.assertNotIn('Screens in the APK', page)

    def test_title_eyebrow_and_links_strip(self):
        d, page, review, out = self.build()
        self.assertEqual(d['page']['title'], 'STA-1 Tiny app: the built app, every screen')
        self.assertIn('<title>STA-1 Tiny app: the built app, every screen</title>', page)
        self.assertEqual(d['page']['eyebrow'], 'The built app · every screen, beside the approved design')
        self.assertEqual(d['page']['links'], [{'label': 'Prototype for everyone', 'url': LINKS['everyone']},
                                              {'label': 'Design canvas', 'url': LINKS['canvas']}])
        for w in ('id="also"', 'This page: the built app, every screen, beside the approved design. Also see:',
                  '${esc(l.label)} ↗', 'target="_blank" rel="noopener"'):
            self.assertIn(w, page)
        self.assertIn('[Prototype for everyone](https://claude.ai/artifact/everyone)', review)
        self.assertNotIn('pass E', d['page']['eyebrow'])

    def test_built_app_needs_both_links(self):
        h = json.loads(json.dumps(self.h))
        del h['page']['links']['canvas']
        with self.assertRaises(SystemExit) as e:
            self.build(h)
        self.assertIn('page.links.canvas', str(e.exception))
        h['page']['kind'] = 'handoff'                     # any other page: built, with a warning
        d, _, _, out = self.build(h)
        self.assertIn('WARNING: page.links has no canvas', out)
        self.assertEqual(len(d['page']['links']), 1)
        del h['page']['kind'], h['page']['links']         # no links at all: as before, no strip, no warning
        d, _, _, out = self.build(h)
        self.assertEqual(d['page']['links'], [])
        self.assertNotIn('WARNING', out)
        h['page']['links'] = {'everyone': 'javascript:alert(1)'}
        with self.assertRaises(SystemExit):
            self.build(h)

    def test_pass_wording_warned(self):
        h = json.loads(json.dumps(self.h))
        h['page']['lede'] = 'Every screen of the app, pass E'
        self.assertIn("still says 'pass E/F' in page.lede", self.build(h)[3])

    def test_no_placeholder_dash(self):
        for kit in KIT_PATHS:
            for name in ('build_handoff.py', 'template.html'):
                self.assertNotIn('\u2014', (kit / name).read_text(encoding='utf-8'), f'{kit}/{name}')
                self.assertNotIn('&mdash;', (kit / name).read_text(encoding='utf-8'))
        _, page, review, _ = self.build()
        self.assertNotIn('\u2014', review)
        self.assertIn('| x |  |', review)                 # an empty cell stays empty
        self.assertNotIn('\u2014', re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', page))
        h = json.loads(json.dumps(self.h))
        h['sections'][-1]['rows'] = [['x', 'Its words \u2014 kept']]
        self.assertIn('Its words \u2014 kept', self.build(h)[2])   # the author's own dash is content, left alone


if __name__ == '__main__':
    unittest.main()
