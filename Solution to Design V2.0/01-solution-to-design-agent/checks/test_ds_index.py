"""Tests for ds_index.py: the index lists every heading and table with its line, and skips code blocks.

Run: python3 -m unittest discover -s "Solution to Design V2.0/01-solution-to-design-agent/checks" -v
"""
import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import ds_index


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = ds_index.main([str(a) for a in argv])
    return code, out.getvalue()


class DsIndex(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        ds = self.tmp / 'ds' / 'components' / 'wiom-chip'
        ds.mkdir(parents=True)
        (ds / 'SKILL.md').write_text(
            '# Chip\n\nIntro.\n\n## 3. Variants\n\n| Variant | Use |\n|---|---|\n| Filter | lists |\n\n'
            '```\n# not a heading\n| not | a table |\n```\n\n### 3.1 Sizes\n', encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_index_lists_headings_and_tables_with_lines(self):
        out = self.tmp / 'DS_INDEX.md'
        code, msg = run(out, self.tmp / 'ds')
        self.assertEqual(code, 0, msg)
        text = out.read_text(encoding='utf-8')
        self.assertIn('- L1 · Chip', text)
        self.assertIn('- L5 ·   3. Variants', text)
        self.assertIn('- L7 · table: Variant | Use', text)
        self.assertIn('- L16 ·     3.1 Sizes', text)
        self.assertNotIn('not a heading', text)
        self.assertNotIn('not | a table', text)

    def test_missing_dir_fails(self):
        code, msg = run(self.tmp / 'x.md', self.tmp / 'nope')
        self.assertEqual(code, 1)
        self.assertIn('FAIL', msg)

    def test_the_folder_copy_indexes(self):
        out = self.tmp / 'real.md'
        code, msg = run(out)
        self.assertEqual(code, 0, msg)
        self.assertIn('wiom-design-foundations', out.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
