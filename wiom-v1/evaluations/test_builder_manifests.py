"""Repository-side access/path contracts; not a test of the live Builder resolver."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

class BuilderManifests(unittest.TestCase):
    def test_documents_resolve_and_are_readable(self):
        for stage in ('problem-definition', 'conceptual-solution'):
            base = ROOT / 'wiom-v1' / stage
            m = json.loads((base / 'builder.json').read_text())
            excluded = [p.rstrip('/') for p in m['read']['exclude']]
            def blocked(path):
                return any(path == x or path.startswith(x + '/') for x in excluded)
            for path in m['instructions'] + [d['path'] for d in m['documents']]:
                resolved = ((base / path) if path.startswith('.') else (ROOT / path)).resolve()
                relative = str(resolved.relative_to(ROOT))
                self.assertTrue(resolved.is_file(), (stage, path))
                self.assertFalse(blocked(relative), (stage, path))
            for d in ROOT.rglob('*'):
                if d.is_dir() and d.name in ('_archive', '_maintainer', 'tests', 'evaluations') and '.git' not in d.parts:
                    relative = str(d.relative_to(ROOT))
                    if stage == 'problem-definition' and relative == 'wiom-v1/evaluations':
                        # The diagnosis guide is operational context, not evaluator answers.
                        self.assertFalse(blocked(relative + '/VERIFICATION.md'))
                        for child in d.iterdir():
                            if child.name not in ('VERIFICATION.md', 'README.md', '__pycache__'):
                                self.assertTrue(blocked(str(child.relative_to(ROOT))), (stage, child))
                    else:
                        self.assertTrue(blocked(relative), (stage, d))
            for path in ('wiom-v1/problem-definition/EXAMPLES.md', 'wiom-v1/problem-definition/VALIDATION.md'):
                self.assertTrue(blocked(path))
            for path in ('skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md', 'Wiom Design Builder V.0/doctrines/Unified_Attention_Framework_v1_5.md', 'context/02-os-context/01-csp-os/Demand_Allocation_OS_v2.md', 'context/04-workflow-context/netbox-recovery/00-core.md'):
                self.assertTrue((ROOT / path).is_file(), path)
                self.assertFalse(blocked(path), (stage, path))
            self.assertEqual(len(m['rubric']), 11 if stage == 'problem-definition' else 10)

if __name__ == '__main__':
    unittest.main()
