"""Tests for the review-canvas kit (skills/review-canvas/kit): build, changed-only rebuild, change notes, lint,
decision and reply logic. Run: python3 -m unittest test_review_canvas"""
import json
import re, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SK = Path(__file__).resolve().parent.parent / 'skills' / 'review-canvas'
KIT, EX = SK / 'kit', SK / 'example'


def run(*a):
    p = subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


class TestReviewCanvas(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.ex = self.tmp / 'example'
        shutil.copytree(EX, self.ex)
        (self.ex / 'screens.py').write_text((self.ex / 'screens.py').read_text().replace(
            'os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit")', repr(str(KIT))))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def build(self):
        return run(KIT / 'build.py', self.ex / 'spec.json', self.tmp / 'src')

    def test_example_builds_flattens_and_rebuilds_nothing(self):
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('7 boards', out)
        code, out = run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        self.assertEqual(code, 0, out)
        flat = json.loads((self.tmp / 'flat/project/canvas.json').read_text())
        self.assertTrue(all('/' not in k for k in flat['boards']))
        self.assertTrue(flat['boards']['Reply.dc.html']['is_interactive'])
        em = (self.tmp / 'flat/project/em-main.dc.html').read_text()
        # the change is said once, in the sticky under the screen, not again in the board's caption
        self.assertNotIn('What changed', em)
        self.assertNotIn('Today\'s screen, no change', em)
        self.assertTrue(any(n['text'].startswith('Change email') and 'Changed:' in n['text'] for n in flat['notes'].values()))
        # the screen's name sits above its frame, big
        self.assertIn('font-size:22px;line-height:28px;font-weight:700;color:#161021;', em)
        # codes read as words where people read them; links keep the code
        import importlib.util as iu
        sp = iu.spec_from_file_location('board_k', KIT / 'board.py'); bk = iu.module_from_spec(sp); sp.loader.exec_module(bk)
        self.assertEqual(bk.plain_html('<a href="#case-HF-1">HF-1 part 1</a>, CC-2'), '<a href="#case-HF-1">Happy flow 1 part 1</a>, Corner case 2')
        self.assertNotRegex(re.sub(r'<[^>]*>', '', em), r'\b(HF|CC)-\d')
        self.assertIn('#case-HF-1', em)
        self.assertIn('NEW SCREEN 1', (self.tmp / 'flat/project/em-main.dc.html').read_text())
        self.assertTrue(any('how long the change takes' in n['text'] for n in flat['notes'].values()))
        self.assertIn('/em-cc1-refused.dc.html', (self.tmp / 'flat/project/em-main.dc.html').read_text())
        code, out = self.build()
        self.assertIn('changed: none', out)
        code, out = run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        self.assertEqual((self.tmp / 'flat/changed.txt').read_text(), '')

    def test_long_new_heading_fails_the_build(self):
        s = (self.ex / 'screens.py').read_text().replace('"ईमेल बदला जा रहा है"', '"ईमेल बदला जा रहा है और यह कुछ समय लेगा"')
        (self.ex / 'screens.py').write_text(s)
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn('heading has 10 words (limit 6)', out)

    def test_change_without_description_fails(self):
        s = (self.ex / 'screens.py').read_text().replace(', slot="edit-email.time-line"', '')
        (self.ex / 'screens.py').write_text(s)
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn('has no description', out)

    def test_decision_needs_four_rows(self):
        d = json.loads((self.ex / 'spec.json').read_text())
        del d['decisions'][0]['opts'][1]['risk']
        (self.ex / 'spec.json').write_text(json.dumps(d, ensure_ascii=False))
        code, out = run(KIT / 'build.py', self.ex / 'spec.json', self.tmp / 'src', '--check')
        self.assertEqual(code, 1)
        self.assertIn('missing risk', out)

    @unittest.skipUnless(shutil.which('node'), 'no node')
    def test_pick_swaps_the_screen_and_reaches_the_reply(self):
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        p = subprocess.run(['node', str(KIT / 'dc_logic_test.js'), str(self.tmp / 'flat/project/em-choice-1.dc.html'),
                            str(self.tmp / 'flat/project/Reply.dc.html')], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('after pick b: Your pick: B', p.stdout)
        self.assertIn('{"a":false,"b":true}', p.stdout)
        self.assertIn('Review 2 reply: ', p.stdout)
        self.assertIn('   Pick: B, Under the email field', p.stdout)
        self.assertIn('Answer: Change:', p.stdout)
        self.assertIn('(the suggestion)', p.stdout)


if __name__ == '__main__':
    unittest.main()
