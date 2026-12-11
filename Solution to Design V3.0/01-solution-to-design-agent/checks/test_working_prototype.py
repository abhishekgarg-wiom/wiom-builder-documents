"""Tests for the working-prototype kit (skills/working-prototype): the example builds in every mode, the data check
refuses what the procedure forbids, and the page's own selftest passes in headless Chrome (skipped without Chrome).

    python3 -m unittest -q test_working_prototype.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
KITDIR = HERE.parent / 'skills' / 'working-prototype' / 'kit'
SKILL = HERE.parent / 'skills' / 'working-prototype'
BUILD = SKILL / 'kit' / 'build.py'
EXAMPLE = SKILL / 'example'
MODES = ('first', 'review1', 'review2', 'review3', 'final')
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')


def kit(*args):
    r = subprocess.run([sys.executable, str(BUILD), *map(str, args)], capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='wp-'))
        self.data = self.tmp / 'data'
        shutil.copytree(EXAMPLE, self.data)
        self.caps = self.data / 'captures'

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, name, fn):
        p = self.data / name
        obj = json.loads(p.read_text(encoding='utf-8'))
        fn(obj)
        p.write_text(json.dumps(obj, ensure_ascii=False), encoding='utf-8')

    def build(self, mode, *extra):
        out = self.tmp / f'{mode}.html'
        return (*kit('build', self.data, out, '--mode', mode, '--captures', self.caps, *extra), out)


class TestBuild(Base):
    def test_every_mode_builds_one_self_contained_file(self):
        for m in MODES:
            code, out, page = self.build(m)
            self.assertEqual(code, 0, f'{m}: {out}')
            html = page.read_text(encoding='utf-8')
            self.assertIn(f'const MODE="{m}"', html)
            self.assertNotIn('src="http', html)
            self.assertNotIn('/*JS*/', html)
            self.assertIn('id="btnChart"', html)

    def test_real_modes_embed_captures_and_apk(self):
        code, out, page = self.build('final')
        self.assertEqual(code, 0, out)
        self.assertIn('real screens 5', out)
        self.assertIn('APK e0a1b2c3d4e5', out)

    def test_draft_modes_embed_no_capture(self):
        code, out, _ = self.build('review1')
        self.assertIn('real screens 0', out)


class TestDataCheck(Base):
    def test_example_passes_check(self):
        for m in MODES:
            code, out = kit('check', self.data, '--mode', m, '--captures', self.caps)
            self.assertEqual(code, 0, f'{m}: {out}')

    def test_decision_missing_a_row_fails(self):
        self.edit('decisions.json', lambda d: d['decisions'][0]['opts'][1].pop('risk'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('row "risk" is empty', out)

    def test_decision_without_reason_fails(self):
        self.edit('decisions.json', lambda d: d['decisions'][1].update(why=''))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('no "why"', out)

    def test_final_needs_every_pick(self):
        self.edit('decisions.json', lambda d: d['decisions'][0].pop('pick'))
        self.assertEqual(self.build('review1')[0], 0)
        code, out, _ = self.build('final')
        self.assertEqual(code, 1)
        self.assertIn('needs the ruled option', out)

    def test_draft_line_fails_only_in_final(self):
        def draft(c):
            c['cases'][0]['steps'][0]['push']['title'] = 'Bill due soon'
        self.edit('cases.json', draft)
        self.assertEqual(self.build('review1')[0], 0)
        code, out, _ = self.build('final')
        self.assertEqual(code, 1)
        self.assertIn('draft line in final mode', out)

    def test_missing_words_key_fails(self):
        self.edit('cases.json', lambda c: c['cases'][0]['steps'][0]['push'].update(title='@no.such.key'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn("'no.such.key' is not in the words file", out)

    def test_situation_must_branch_off_a_journey(self):
        self.edit('cases.json', lambda c: c['cases'][2].pop('from'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('"from" must name a journey', out)

    def test_code_where_a_person_reads_fails(self):
        self.edit('cases.json', lambda c: c['cases'][0].update(title='Pay the bill (HF-1)'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('internal code where a person reads it', out)

    def test_chart_must_show_every_journey(self):
        def drop(f):
            f['overview']['nodes'] = [n for n in f['overview']['nodes'] if not (n.get('go') or [''])[0] == 'HF-2']
            f['overview']['edges'] = [e for e in f['overview']['edges'] if e[0] in {n['id'] for n in f['overview']['nodes']} and e[1] in {n['id'] for n in f['overview']['nodes']}]
        self.edit('flowchart.json', drop)
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('has no box in the overview', out)

    def test_unknown_if_fails(self):
        self.edit('cases.json', lambda c: c['cases'][0]['steps'][2]['wa'][0].update({'if': 'DD-9=a'}))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('names no decision option', out)

    def test_draft_screen_on_a_shipped_capture_is_embedded(self):
        code, out, page = self.build('review1')
        self.assertEqual(code, 0, out)
        html = page.read_text(encoding='utf-8')
        start = html.index('id="imgData">') + len('id="imgData">')
        imgs = json.loads(html[start:html.index('</script>', start)])
        self.assertTrue(imgs.get('hf2-settings', '').startswith('data:image/'))
        self.assertIn('"capture": "hf2-settings"', html)

    def test_shipped_capture_missing_fails(self):
        self.edit('cases.json', lambda c: c['cases'][1]['steps'][0]['app']['screen'].update(capture='no-such-screen'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn("shipped-app capture 'no-such-screen' not found", out)

    def test_overlay_words_are_checked(self):
        self.edit('cases.json', lambda c: c['cases'][1]['steps'][0]['app']['screen']['over'][0]['blocks'][0].update(title='@no.such.row'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn("'no.such.row' is not in the words file", out)

    def test_real_mode_needs_the_capture(self):
        (self.caps / 'hf1-bill.png').unlink()
        self.assertEqual(self.build('review1')[0], 0)
        code, out, _ = self.build('review2')
        self.assertEqual(code, 1)
        self.assertIn("real capture 'hf1-bill' not found", out)


@unittest.skipUnless(os.path.exists(CHROME), 'no Chrome: the page selftest is skipped')
class TestSelftestInChrome(Base):
    def test_selftest_passes_in_every_mode(self):
        for m in MODES:
            code, out, page = self.build(m)
            self.assertEqual(code, 0, out)
            for w in (1440, 500):
                code, out = kit('selftest', page, '--width', w)
                self.assertEqual(code, 0, f'{m} at {w}: {out}')
                self.assertIn('SELFTEST PASS (', out)

    def test_selftest_fails_a_switch_that_redraws_nothing(self):
        def deaden(c):
            for case in c['cases']:
                for s in case['steps']:
                    wa = s.get('wa') or []
                    for i, m in enumerate(wa):
                        m.pop('if', None)
                        if i < len(wa) - 1:
                            m.pop('buttons', None)   # keep buttons on the last message only (chat_buttons)
        self.edit('cases.json', deaden)
        code, out, page = self.build('review1')
        self.assertEqual(code, 0, out)
        code, out = kit('selftest', page)
        self.assertEqual(code, 1)
        self.assertIn('SELFTEST FAIL Every switch redraws the phones', out)


class TestHandOverLinks(Base):
    """The hand-over is three pages, each linking the other two (2026-12-11, STA-128)."""
    def test_final_needs_canvas_and_built_app_links(self):
        self.edit('page.json', lambda p: p.pop('built_app_url'))
        for m in ('review1', 'review2', 'review3'):
            self.assertEqual(self.build(m)[0], 0, m)
        code, out, _ = self.build('final')
        self.assertEqual(code, 1)
        self.assertIn('no built_app_url', out)
        self.edit('page.json', lambda p: p.pop('canvas_url'))
        code, out, _ = self.build('final')
        self.assertIn('no canvas_url', out)

    def test_built_app_link_must_be_a_web_link(self):
        self.edit('page.json', lambda p: p.update(built_app_url='built.html'))
        code, out, _ = self.build('review1')
        self.assertEqual(code, 1)
        self.assertIn('built_app_url must be', out)


def dump(page, suffix=''):
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=8000', '--window-size=1440,900',
                        '--dump-dom', 'file://' + str(page) + suffix], capture_output=True, text=True, timeout=120)
    return r.stdout


@unittest.skipUnless(os.path.exists(CHROME), 'no Chrome: the page tests are skipped')
class TestPageInChrome(Base):
    def test_final_top_bar_links_the_other_two_pages(self):
        code, out, page = self.build('final')
        self.assertEqual(code, 0, out)
        dom = dump(page)
        self.assertRegex(dom, r'<a class="tbtn canvasbtn" id="btnCanvas" target="_blank" rel="noopener" href="https://claude.ai/artifact/EXAMPLE-canvas">Design canvas ↗</a>')
        self.assertRegex(dom, r'<a class="tbtn canvasbtn" id="btnBuilt" target="_blank" rel="noopener" href="https://claude.ai/artifact/EXAMPLE-built-app">Built app screens ↗</a>')
        self.assertLess(dom.index('id="btnBuilt"'), dom.index('id="btnChart"'))

    def test_canvas_links_open_case_and_step_in_final_mode(self):
        code, out, page = self.build('final')
        self.assertEqual(code, 0, out)
        for suffix, step in (('#case-HF-2-step-3', 3), ('?case=HF-2&step=2#case-HF-2-step-2', 2), ('#case-CC-1', 1)):
            dom = dump(page, suffix)
            title = 'The payment fails' if 'CC-1' in suffix else 'Turn on autopay'
            self.assertIn(f'<div class="cb-title">{title}</div>', dom, suffix)
            self.assertRegex(dom, rf'<span class="cb-step">Step {step} of \d+</span>', suffix)

    def test_reply_names_its_review(self):
        for m, n in (('review1', 1), ('review2', 2), ('review3', 3)):
            code, out, page = self.build(m)
            self.assertEqual(code, 0, out)
            dom = dump(page, '#reply')
            self.assertRegex(dom, rf'<pre class="rpre" id="replyPre">Review {n} reply: ', m)

    def test_web_addresses_in_notes_are_links(self):
        self.edit('page.json', lambda p: p.update(about=p['about'] + ' Canvas: https://claude.ai/artifact/X?a=1&b=2. <b>not bold</b>'))
        code, out, page = self.build('final')
        self.assertEqual(code, 0, out)
        dom = dump(page, '?notes=1')
        self.assertIn('Canvas: <a href="https://claude.ai/artifact/X?a=1&amp;b=2" target="_blank" rel="noopener">'
                      'https://claude.ai/artifact/X?a=1&amp;b=2</a>. &lt;b&gt;not bold&lt;/b&gt;', dom)
        self.assertNotIn('\u2014', dom)


if __name__ == '__main__':
    unittest.main()


class TestChatButtons(unittest.TestCase):
    def test_buttons_only_on_the_last_message(self):
        import importlib.util as iu
        sp = iu.spec_from_file_location('wp_build', KITDIR / 'build.py')
        b = iu.module_from_spec(sp); sys.path.insert(0, str(KITDIR)); sp.loader.exec_module(b)
        self.assertTrue(b.chat_buttons({'app': {'chat': [{'text': 'a', 'buttons': ['x']}, {'text': 'b'}]}}))
        self.assertEqual(b.chat_buttons({'wa': [{'text': 'a'}, {'text': 'b', 'buttons': ['x']}]}), [])
        # each A/B option on its own; the customer's own message does not count
        self.assertEqual(b.chat_buttons({'wa': [{'text': 'a', 'buttons': ['x'], 'if': 'DD-1=a'}, {'text': 'b', 'buttons': ['x'], 'if': 'DD-1=b'}]}), [])
        self.assertEqual(b.chat_buttons({'app': {'chat': [{'text': 'a', 'buttons': ['x']}, {'text': 'hi', 'user': True}]}}), [])
