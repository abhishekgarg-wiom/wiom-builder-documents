"""Tests for the review-canvas kit (skills/review-canvas/kit): build, changed-only rebuild, change notes, lint,
decision and reply logic. Run: python3 -m unittest test_review_canvas"""
import json
import re, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

SK = Path(__file__).resolve().parent.parent / 'skills' / 'review-canvas'
KIT, EX = SK / 'kit', SK / 'example'
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')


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
        # the change is said once, in the note under the screen inside the board
        self.assertEqual(em.count('>What changed<'), 3)
        self.assertIn("No change: today's screen", em)
        # the screen's name sits above its frame, big
        self.assertIn('font-size:22px;line-height:28px;font-weight:700;color:#161021;', em)
        # codes read as words where people read them; links keep the code
        import importlib.util as iu
        sp = iu.spec_from_file_location('board_k', KIT / 'board.py'); bk = iu.module_from_spec(sp); sp.loader.exec_module(bk)
        self.assertEqual(bk.plain_html('<a href="#case-HF-1">HF-1 part 1</a>, CC-2'), '<a href="#case-HF-1">Happy flow 1 part 1</a>, Corner case 2')
        self.assertNotRegex(re.sub(r'<[^>]*>', '', em), r'\b(HF|CC)-\d')
        self.assertIn('#case-HF-1', em)
        self.assertIn('NEW SCREEN 1', (self.tmp / 'flat/project/em-main.dc.html').read_text())
        self.assertIn('how long the change takes', em)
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

    def spec(self, fn):
        p = self.ex / 'spec.json'
        d = json.loads(p.read_text())
        fn(d)
        p.write_text(json.dumps(d, ensure_ascii=False))

    def test_play_links_open_case_and_step_on_every_board(self):
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        spec = json.loads((self.ex / 'spec.json').read_text())
        proto = spec['prototype_url']
        for bs in spec['boards']:
            if not bs.get('case'):
                continue
            h = (self.tmp / 'flat/project' / bs['path'].replace('/', '-')).read_text()
            c = bs['case']
            self.assertIn(f'href="{proto}?case={c}&amp;step=1#case-{c}-step-1"', h, bs['path'])
            for i, sc in enumerate(bs.get('screens', []), 1):
                n = sc.get('step', i)
                self.assertIn(f'#case-{c}-step-{n}"', h, (bs['path'], sc['key']))
            # no bare prototype link without its case
            self.assertNotIn(f'href="{proto}"', h, bs['path'])

    def test_built_app_link_beside_play_at_the_hand_over(self):
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        self.assertNotIn('Built app, every screen', (self.tmp / 'flat/project/Main.dc.html').read_text())
        self.spec(lambda d: d.update(built_app_url='https://claude.ai/artifact/EXAMPLE-built'))
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        spec = json.loads((self.ex / 'spec.json').read_text())
        link = '<a href="https://claude.ai/artifact/EXAMPLE-built" style="color:#B0007A;text-decoration:none;font-weight:600">Built app, every screen &#8599;</a>'
        for path in ['Main.dc.html'] + [b['path'] for b in spec['boards']]:
            h = (self.tmp / 'flat/project' / path.replace('/', '-')).read_text()
            self.assertIn(link, h, path)
            if path != 'Main.dc.html':
                self.assertLess(h.index('Play this journey'), h.index('Built app, every screen'), path)
        self.spec(lambda d: d.update(built_app_url='built.html'))
        code, out = run(KIT / 'build.py', self.ex / 'spec.json', self.tmp / 'src', '--check')
        self.assertEqual(code, 1)
        self.assertIn('"built_app_url" must be', out)

    def test_web_addresses_in_notes_are_links(self):
        def add(d):
            d['boards'][0]['dev'] = ['Spec at https://example.com/spec?a=1&b=2.'] + d['boards'][0].get('dev', [])
            d['boards'][0]['when'] += ' See https://example.com/when'
        self.spec(add)
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        spec = json.loads((self.ex / 'spec.json').read_text())
        h = (self.tmp / 'flat/project' / spec['boards'][0]['path'].replace('/', '-')).read_text()
        self.assertIn('Spec at <a href="https://example.com/spec?a=1&amp;b=2" target="_blank" rel="noopener" style="color:#B0007A">'
                      'https://example.com/spec?a=1&amp;b=2</a>.', h)
        self.assertIn('<a href="https://example.com/when" target="_blank" rel="noopener"', h)
        import importlib.util as iu
        sp = iu.spec_from_file_location('board_k2', KIT / 'board.py'); bk = iu.module_from_spec(sp); sp.loader.exec_module(bk)
        self.assertEqual(bk.esc_links('<b>x</b> "https://a.io/x"'),
                         '&lt;b&gt;x&lt;/b&gt; "<a href="https://a.io/x" target="_blank" rel="noopener" style="color:#B0007A">https://a.io/x</a>"')
        self.assertEqual(bk.links('<a href="https://b.io">https://b.io</a>'), '<a href="https://b.io">https://b.io</a>')

    @unittest.skipUnless(os.path.exists(CHROME), 'no Chrome')
    def test_picking_an_option_swaps_the_screen_in_a_browser(self):
        """The decision card in real Chrome, with dc_harness.js standing in for the canvas runtime (support.js): tapping
        an option pill swaps the phone to that option's screen."""
        self.assertEqual(self.build()[0], 0)
        run(KIT / 'flatten.py', self.tmp / 'src', self.tmp / 'flat')
        proj = self.tmp / 'flat/project'
        shutil.copy(KIT / 'dc_harness.js', proj / 'support.js')
        r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=5000', '--dump-dom',
                            f'file://{proj}/em-choice-1.dc.html#dc-harness-test'], capture_output=True, text=True, timeout=120)
        m = re.search(r'<pre id="dc-harness-out">(.*?)</pre>', r.stdout, re.S)
        self.assertTrue(m, r.stdout[-500:])
        import html as H
        d = json.loads(H.unescape(m.group(1)))
        spec = json.loads((self.ex / 'spec.json').read_text())
        dec = spec['decisions'][0]
        sug = dec['sug']
        self.assertEqual([x['if'] for x in d['before']['shown']], [f'show.{sug}'])
        self.assertIn('Not picked yet', d['before']['status'])
        seen = {}
        for o, tap in zip(dec['opts'], d['taps']):
            self.assertEqual([x['if'] for x in tap['shown']], [f'show.{o["k"]}'], tap)
            self.assertTrue(tap['status'].startswith(f'Your pick: {o["k"].upper()}, '), tap['status'])
            seen[o['k']] = tap['shown'][0]['html']
        self.assertEqual(len(set(seen.values())), len(dec['opts']), 'each option shows a different screen')


if __name__ == '__main__':
    unittest.main()
