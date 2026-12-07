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


if __name__ == '__main__':
    unittest.main()
