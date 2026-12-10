"""The designer's brief at Review 1 (working-prototype/kit/brief.py), shared by the prototype and the canvas."""
import json, os, subprocess, sys, unittest, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(HERE, '..', 'skills', 'working-prototype', 'kit')
EX = os.path.join(HERE, '..', 'skills', 'working-prototype', 'example')
sys.path.insert(0, KIT)
from brief import check_brief

def canvas_build():
    import importlib.util
    kit = os.path.join(HERE, '..', 'skills', 'review-canvas', 'kit')
    sys.path.insert(0, kit)
    spec = importlib.util.spec_from_file_location('canvas_build', os.path.join(kit, 'build.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


GOOD = json.load(open(os.path.join(EX, 'brief.json'), encoding='utf-8'))


class Brief(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(check_brief(GOOD), [])

    def test_missing_brief_fails(self):
        self.assertTrue(check_brief({})[0].startswith('brief.json: missing'))

    def test_all_three_jobs(self):
        b = json.loads(json.dumps(GOOD)); del b['jobs']['social']
        self.assertTrue(any('social job' in e for e in check_brief(b)))

    def test_today_flow_needs_pain(self):
        b = json.loads(json.dumps(GOOD))
        for s in b['today_flow']['steps']:
            s.pop('pain', None)
        self.assertTrue(any('pain' in e for e in check_brief(b)))

    def test_no_codes_no_em_dash(self):
        b = json.loads(json.dumps(GOOD)); b['problem'] += ' See DD-3 — later.'
        e = ' '.join(check_brief(b))
        self.assertIn('internal code', e); self.assertIn('em dash', e)

    def test_review1_build_needs_brief(self):
        d = tempfile.mkdtemp()
        try:
            shutil.copytree(EX, os.path.join(d, 'data'))
            os.remove(os.path.join(d, 'data', 'brief.json'))
            r = subprocess.run([sys.executable, os.path.join(KIT, 'build.py'), 'check', os.path.join(d, 'data'), '--mode', 'review1',
                                '--images', os.path.join(EX, 'captures')], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1); self.assertIn('brief.json: missing', r.stdout)
            r = subprocess.run([sys.executable, os.path.join(KIT, 'build.py'), 'check', os.path.join(d, 'data'), '--mode', 'first'],
                               capture_output=True, text=True)
            self.assertNotIn('brief.json', r.stdout)
        finally:
            shutil.rmtree(d)

    def test_canvas_review_needs_brief(self):
        CB = canvas_build()
        self.assertTrue(any('no "brief"' in e for e in CB.check({'stage': 'Review 1', 'boards': []})))
        self.assertFalse(any('brief' in e for e in CB.check({'stage': 'Review 1', 'brief': 'b.json', 'overview': {'heading': 'x'}, 'boards': []})))

    def test_canvas_boards_need_dev_note(self):
        CB = canvas_build()
        base = {'stage': 'Review 1', 'brief': 'b.json', 'overview': {'heading': 'x'}, 'prototype_url': 'https://x',
                'boards': [{'path': 'a.dc.html', 'heading': 'h', 'when': 'w', 'gets': 'g', 'page': 'p', 'title': 't'}]}
        self.assertTrue(any('"dev"' in e for e in CB.check(base)))
        base['boards'][0]['dev'] = ['Backend: send the event']
        self.assertFalse(any('"dev"' in e for e in CB.check(base)))

    def test_canvas_sticky_notes_below_boards(self):
        import subprocess, tempfile
        ex = os.path.join(HERE, '..', 'skills', 'review-canvas', 'example', 'spec.json')
        d = tempfile.mkdtemp()
        r = subprocess.run([sys.executable, os.path.join(HERE, '..', 'skills', 'review-canvas', 'kit', 'build.py'), ex, d], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        c = json.load(open(os.path.join(d, 'project', 'canvas.json')))
        b = c['boards']['em/main.dc.html']
        per = [n for k, n in c['notes'].items() if k.endswith('-em-main') and k.startswith('s')]
        self.assertEqual(len(per), 4)                       # one sticky under each of the four screens
        self.assertTrue(any('Changed: NEW' in n['text'] and 'Build:' in n['text'] for n in per))
        self.assertTrue(c['notes']['dev-em-main']['text'].startswith('Across this case'))
        self.assertTrue(all(n['y'] >= b['y'] + b['h'] for n in per))
        nxt = c['boards']['em/cc1-refused.dc.html']
        self.assertTrue(all(nxt['y'] > n['y'] + 150 for n in per))
        # the Design choices page: the options side by side, their four rows in notes
        self.assertIn('choices/d1.dc.html', c['boards'])
        self.assertTrue(any(n['text'].startswith('A ') and 'Customer effort:' in n['text'] for k, n in c['notes'].items() if k.endswith('choices-d1')))
        # every screen plays the prototype at its step
        self.assertIn('#case=HF-1&amp;step=3', open(os.path.join(d, 'project', 'em', 'main.dc.html')).read())

    def test_canvas_review_needs_prototype_link(self):
        CB = canvas_build()
        base = {'stage': 'Review 2', 'brief': 'b.json', 'overview': {'heading': 'x'}, 'boards': []}
        self.assertTrue(any('prototype_url' in e for e in CB.check(base)))
        self.assertFalse(any('prototype_url' in e for e in CB.check(dict(base, prototype_url='https://claude.ai/artifact/x'))))


if __name__ == '__main__':
    unittest.main()
