"""Map provenance, inventory completeness and links, not semantic/code validation."""
import hashlib
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote
ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / 'context/03-interdependence-context'
class InterdependenceMap(unittest.TestCase):
    def test_sources_and_all_handoff_rows(self):
        data = json.loads((MAP / 'sources.json').read_text())
        actual = []
        for path, meta in data['sources'].items():
            f = ROOT / path
            self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(), meta['sha256'], path)
            if f.name != '00-core.md':
                continue
            section = f.read_text().split('## 8.')[1].split('## 9.')[0]
            for line in section.splitlines():
                c = [x.strip() for x in line.split('|')[1:-1]]
                if len(c) == 5 and c[0] in ('In', 'Out', 'Shared'):
                    actual.append(dict(source=path, workflow=f.parent.name, direction=c[0], other_workflow=c[1], what_crosses=c[2], record_and_owner=c[3], step=c[4]))
        self.assertEqual(actual, data['handoff_rows'])
        self.assertEqual(len(actual), 67)
        self.assertEqual(len({row['workflow'] for row in actual}), 5)
    def test_map_links_and_pair_sources(self):
        for f in MAP.glob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', f.read_text()):
                if '://' in target or target.startswith('#'):
                    continue
                path, _, anchor = unquote(target).partition('#')
                dest = f.parent / path
                self.assertTrue(dest.is_file(), (f, target))
                if anchor:
                    headings = [re.sub(r'[^\w\- ]', '', x.lstrip('#').strip().lower()).replace(' ', '-') for x in dest.read_text().splitlines() if x.startswith('#')]
                    self.assertIn(anchor, headings, (f, target))
        self.assertEqual(len(re.findall(r'^## H\d+', (MAP / 'HANDOFFS.md').read_text(), re.M)), 9)
