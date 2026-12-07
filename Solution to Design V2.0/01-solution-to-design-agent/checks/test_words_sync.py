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


def rows_md(rows):
    """rows: (key, meaning, hindi, notes)."""
    return '# OUTPUT\n\n' + HEAD + ''.join(f'| `{k}` | C | {m} | {h} | c | {n} |\n' for k, m, h, n in rows) + '\n'


class Quote(WordsSync):
    def test_quote_prints_exact_words_and_families(self):
        rc, out = self.run_cmd(['quote', '--output', self.old, 'a.quote', 'a.t*'])
        self.assertEqual(rc, 0, out)
        self.assertIn('a.quote: "वह "ठीक" है"', out)
        self.assertIn('a.title: "पुराना शीर्षक"', out)

    def test_quote_unknown_key_fails(self):
        rc, out = self.run_cmd(['quote', '--output', self.old, 'a.nope'])
        self.assertEqual(rc, 1)
        self.assertIn('UNKNOWN a.nope', out)

    def test_quote_with_repo_marks_words_not_in_app(self):
        p = self.write('n.md', output([('a.title', 'पुराना शीर्षक'), ('a.new', 'कहीं नहीं')]))
        rc, out = self.run_cmd(['quote', '--output', p, '--repo', self.repo, '--base', self.base, 'a.title', 'a.new'])
        self.assertEqual(rc, 1)
        self.assertIn('a.new: "कहीं नहीं"  NOT IN THE APP', out)
        self.assertNotIn('a.title: "पुराना शीर्षक"  NOT', out)

    def test_quote_english_column(self):
        p = self.write('e.md', '| key | English string | Context |\n|---|---|---|\n| `a.title` | Pause | bar |\n')
        rc, out = self.run_cmd(['quote', '--output', p, '--column', 'English string', 'a.title'])
        self.assertEqual(rc, 0, out)
        self.assertIn('a.title: "Pause"', out)

    def test_line_break_matches_kotlin_escape(self):
        # T6-22: OUTPUT.md writes the line break as \n; Kotlin source holds the same two-character escape.
        open(os.path.join(self.repo, 'Share.kt'), 'w').write('val msg = "नेट का नाम: {net_name}\\nपासवर्ड: {password}"\n')
        p = self.write('nl.md', output([('s.msg', 'नेट का नाम: {net_name}\\nपासवर्ड: {password}')]))
        rc, out = self.run_cmd(['check', '--output', p, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 0, out)
        rc, out = self.run_cmd(['quote', '--output', p, '--repo', self.repo, '--base', self.base, 's.msg'])
        self.assertEqual(rc, 0, out)
        new = self.write('nl2.md', output([('s.msg', 'नाम: {net_name}\\nपासवर्ड: {password}')]))
        rc, out = self.run_cmd(['apply', '--old', p, '--output', new, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 0, out)
        self.assertIn('"नाम: {net_name}\\nपासवर्ड: {password}"', open(os.path.join(self.repo, 'Share.kt')).read())

    def test_quote_shipped_by_text_without_output(self):
        # T6-9: before copy has run, quote today's words by text, with file:line at the base commit.
        subprocess.run(['git', '-C', self.repo, 'add', '-A'], check=True)
        subprocess.run(['git', '-C', self.repo, 'commit', '-qm', 'strings'], check=True)
        head = subprocess.run(['git', '-C', self.repo, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        rc, out = self.run_cmd(['quote', '--repo', self.repo, '--base', head, 'पुराना शीर्षक'])
        self.assertEqual(rc, 0, out)
        self.assertIn('Strings.kt:2', out)
        rc, out = self.run_cmd(['quote', '--repo', self.repo, '--base', head, 'कहीं नहीं'])
        self.assertEqual(rc, 1)
        self.assertIn('NOT IN THE APP', out)

    def test_quote_without_output_or_repo_names_both_ways(self):
        with contextlib.redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
            ws.main(['quote', 'a.title'])
        self.assertIn('--repo and --base', err.getvalue())


class Same(WordsSync):
    def test_same_english_meaning_different_hindi_fails(self):
        p = self.write('s.md', rows_md([('a.one', 'Pause the plan', 'प्लान ब्रेक पर रखें', 'n'),
                                        ('b.one', 'Pause the plan.', 'प्लान रोकें', 'n'),
                                        ('c.one', 'Something else', 'कुछ और', 'n')]))
        rc, out = self.run_cmd(['same', '--output', p])
        self.assertEqual(rc, 1)
        self.assertIn('DIFFERENT WORDS (same English meaning): a.one "प्लान ब्रेक पर रखें"; b.one "प्लान रोकें"', out)

    def test_same_matching_words_pass(self):
        p = self.write('s.md', rows_md([('a.one', 'Pause the plan', 'प्लान ब्रेक पर रखें', 'n'),
                                        ('b.one', 'Pause the plan', 'प्लान ब्रेक पर रखें', 'n')]))
        rc, out = self.run_cmd(['same', '--output', p])
        self.assertEqual(rc, 0, out)
        self.assertIn('1 same-meaning groups, 0 with different words', out)

    def test_note_names_group_and_containment_passes(self):
        p = self.write('s.md', rows_md([
            ('x.row.title', 'Row title', 'प्लान ब्रेक पर रखें', 'n'),
            ('x.bar.title', 'Bar title', 'प्लान रोकें', 'same string as the Manage row title `.row.title` (same meaning)'),
            ('y.short', 'Short', 'अभी जानकारी नहीं मिल पाई', 'n'),
            ('y.long', 'Long', 'अभी जानकारी नहीं मिल पाई, पिछली जानकारी दिख रही है', 'same meaning as `y.short`')]))
        rc, out = self.run_cmd(['same', '--output', p])
        self.assertEqual(rc, 1)
        self.assertIn('x.bar.title "प्लान रोकें"; x.row.title', out)
        self.assertNotIn('y.long "', out)   # one holds the other whole

    def test_slot_map_group_and_on_purpose(self):
        p = self.write('s.md', rows_md([('k.a', 'A', 'चालू है', 'n'), ('k.b', 'B', 'नेट चालू', 'n'),
                                        ('k.c', 'C', 'एक', 'n'), ('k.d', 'D', 'दो', 'words differ on purpose: shorter bar')]))
        sm = self.write('sm.md', '| slot | label key | same-meaning group |\n|---|---|---|\n'
                                 '| bar.status | `k.a` | net-on |\n| chat.status | `k.b` | net-on |\n\n'
                                 'Same-meaning group pair: `k.c`, `k.d`\n')
        rc, out = self.run_cmd(['same', '--output', p, '--slot-map', sm])
        self.assertEqual(rc, 1)
        self.assertIn('DIFFERENT WORDS (slot map group): k.a "चालू है"; k.b "नेट चालू"', out)
        self.assertIn('KEPT ON PURPOSE (slot map group): k.c', out)


if __name__ == '__main__':
    unittest.main()


class FromKeys(WordsSync):
    def test_from_keys_places_values_only(self):
        # R-34, R-50: the key name is the old string, but only as a string-table value; "⟦key⟧" is unique.
        open(os.path.join(self.repo, 'Table.kt'), 'w').write(
            'val T = mapOf(\n    "b.one" to "b.one",\n    "b.two" to "⟦b.two⟧",\n    "b.three" to "b.three",\n)\n'
            'const val K = "b.one"\nval list = listOf("b.three", "b.three")\nval x = "⟦b.two⟧"\n')
        open(os.path.join(self.repo, 'b.json'), 'w').write('{"b.three": "b.three"}\n')
        out_md = self.write('o.md', output([('b.one', 'पहला'), ('b.two', 'दूसरा\\nलाइन'), ('b.three', 'तीसरा'),
                                             ('b.four', 'चौथा')]))
        rc, out = self.run_cmd(['apply', '--from-keys', '--output', out_md, '--repo', self.repo, '--base', self.base])
        self.assertEqual(rc, 1, out)
        text = open(os.path.join(self.repo, 'Table.kt')).read()
        self.assertIn('"b.one" to "पहला"', text)
        self.assertIn('const val K = "b.one"', text)
        self.assertIn('"b.two" to "दूसरा\\nलाइन"', text)
        self.assertIn('val x = "दूसरा\\nलाइन"', text)
        self.assertIn('APPLIED b.two (⟦b.two⟧, 2 places)', out)
        self.assertIn('FOR UI-BUILDER b.three: key name found 2 times', out)
        self.assertIn('FOR UI-BUILDER b.four: key name found 0 times', out)
        self.assertIn('"b.three" to "b.three"', text)

    def test_apply_needs_old_or_from_keys(self):
        with self.assertRaises(SystemExit):
            with contextlib.redirect_stderr(io.StringIO()):
                ws.main(['apply', '--output', self.old, '--repo', self.repo, '--base', self.base])


class Placeholders(WordsSync):
    def test_lists_and_flags_raw(self):
        # R-36: a {placeholder} nobody filled shows raw on the screen.
        d = os.path.join(self.d, 'capture')
        os.makedirs(d)
        open(os.path.join(d, 's1.xml'), 'w').write('<node text="आपके 12 दिन"/>\n<node text="{restart_date} को चालू"/>\n')
        rc, out = self.run_cmd(['placeholders', '--output', self.old, d])
        self.assertEqual(rc, 1, out)
        self.assertIn('PLACEHOLDER {days_left}: 1 key(s): a.support', out)
        self.assertIn('RAW {restart_date} in', out)
        self.assertNotIn('RAW {days_left}', out)
        rc, out = self.run_cmd(['placeholders', '--output', self.old])
        self.assertEqual(rc, 0, out)
        self.assertIn('placeholders: 2 in old.md', out)
