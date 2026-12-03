import os, subprocess, tempfile, unittest, io, contextlib
import words_sync as ws

HEAD = '| Key | Register | English meaning | Hindi string | Context | Notes |\n|---|---|---|---|---|---|\n'


def output(rows):
    return '# OUTPUT\n\n' + HEAD + ''.join(f'| `{k}` | C | m | {v} | c | n |\n' for k, v in rows) + '\n'


class WordsSync(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.repo = os.path.join(self.d, 'app')
        os.makedirs(self.repo)
        g = lambda *a: subprocess.run(['git', '-C', self.repo, *a], check=True, capture_output=True)
        g('init', '-q'); g('config', 'user.email', 't@t'); g('config', 'user.name', 't')
        open(os.path.join(self.repo, 'README'), 'w').write('x')
        g('add', '-A'); g('commit', '-qm', 'base')
        self.base = subprocess.run(['git', '-C', self.repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        open(os.path.join(self.repo, 'Strings.kt'), 'w').write(
            'val hi = S(\n    title = "पुराना शीर्षक",\n    support = "आपके {days_left} दिन",\n    quote = "वह \\"ठीक\\" है",\n)\n'
            'const val MOCK = "16 दिसंबर को चालू"\n')
        self.old = self.write('old.md', output([('a.title', 'पुराना शीर्षक'), ('a.support', 'आपके {days_left} दिन'),
                                               ('a.quote', 'वह "ठीक" है'), ('p.body', '{restart_date} को चालू')]))

    def write(self, name, text):
        p = os.path.join(self.d, name); open(p, 'w').write(text); return p

    def run_cmd(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ws.main(argv)
        return rc, buf.getvalue()

    def test_reads_list_variant_keys(self):
        p = self.write('o.md', HEAD + '| `x.support` · `.two` | C | m | {a} या {b} | c | n |\n')
        self.assertEqual(ws.read_output(p), {'x.support.two': '{a} या {b}'})

    def test_check_passes_and_accepts_filled_placeholder(self):
        rc, out = self.run_cmd(['check', '--output', self.old, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 0, out)
        self.assertIn('4/4', out)

    def test_check_fails_on_missing(self):
        p = self.write('n.md', output([('a.title', 'नया शीर्षक')]))
        rc, out = self.run_cmd(['check', '--output', p, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 1)
        self.assertIn('MISSING a.title', out)

    def test_apply_replaces_changed_and_reports_new(self):
        new = self.write('new.md', output([('a.title', 'नया शीर्षक'), ('a.support', 'आपके {days_left} दिन'),
                                            ('a.quote', 'वह "बढ़िया" है'), ('p.body', '{restart_date} को चालू'),
                                            ('a.extra', 'नई पंक्ति')]))
        rc, out = self.run_cmd(['apply', '--old', self.old, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 1)  # a.extra is new: left for ui-builder
        text = open(os.path.join(self.repo, 'Strings.kt')).read()
        self.assertIn('title = "नया शीर्षक"', text)
        self.assertIn('quote = "वह \\"बढ़िया\\" है"', text)
        self.assertIn('FOR UI-BUILDER a.extra', out)
        rc, out = self.run_cmd(['check', '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertIn('MISSING a.extra', out)

    def test_apply_dry_run_writes_nothing(self):
        new = self.write('new.md', output([('a.title', 'नया शीर्षक')]))
        before = open(os.path.join(self.repo, 'Strings.kt')).read()
        rc, out = self.run_cmd(['apply', '--dry-run', '--old', self.old, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 0, out)
        self.assertEqual(before, open(os.path.join(self.repo, 'Strings.kt')).read())

    def test_apply_refuses_ambiguous(self):
        with open(os.path.join(self.repo, 'Strings.kt'), 'a') as f:
            f.write('val other = "पुराना शीर्षक"\n')
        new = self.write('new.md', output([('a.title', 'नया शीर्षक')]))
        rc, out = self.run_cmd(['apply', '--old', self.old, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 1)
        self.assertIn('found 2 times', out)


class Uses(WordsSync):
    def test_uses_finds_term_at_base(self):
        g = lambda *a: subprocess.run(['git', '-C', self.repo, *a], check=True, capture_output=True)
        open(os.path.join(self.repo, 'Old.kt'), 'w').write('val s = "नेट रुका हुआ है"\n')
        g('add', '-A'); g('commit', '-qm', 'old')
        base = subprocess.run(['git', '-C', self.repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        rc, out = self.run_cmd(['uses', '--repo', self.repo, '--base', base, 'रुका', 'ब्रेक'])
        self.assertEqual(rc, 1)
        self.assertIn('Old.kt:1', out)
        self.assertIn('ब्रेक: 0 use(s)', out)


class Group(WordsSync):
    def test_same_meaning_group_moves_together(self):
        with open(os.path.join(self.repo, 'Strings.kt'), 'a') as f:
            f.write('val a = "प्लान रोकें"\nval b = "प्लान रोकें"\n')
        old = self.write('og.md', output([('g.one', 'प्लान रोकें'), ('g.two', 'प्लान रोकें')]))
        new = self.write('ng.md', output([('g.one', 'ब्रेक पर रखें'), ('g.two', 'ब्रेक पर रखें')]))
        rc, out = self.run_cmd(['apply', '--old', old, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 0, out)
        self.assertEqual(open(os.path.join(self.repo, 'Strings.kt')).read().count('"ब्रेक पर रखें"'), 2)

    def test_group_split_two_ways_is_left(self):
        with open(os.path.join(self.repo, 'Strings.kt'), 'a') as f:
            f.write('val a = "प्लान रोकें"\nval b = "प्लान रोकें"\n')
        old = self.write('og.md', output([('g.one', 'प्लान रोकें'), ('g.two', 'प्लान रोकें')]))
        new = self.write('ng.md', output([('g.one', 'ब्रेक पर रखें'), ('g.two', 'ब्रेक लें')]))
        rc, out = self.run_cmd(['apply', '--old', old, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 1)
        self.assertIn('found 2 times', out)


if __name__ == '__main__':
    unittest.main()
