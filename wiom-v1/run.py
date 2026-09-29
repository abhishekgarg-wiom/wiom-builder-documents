#!/usr/bin/env python3
"""Local records and provenance helper. Never a readiness or execution engine."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
STAGES = ('01-observe', '02-prioritise', '03-define-problem',
          '04-conceptual-solution', '05-implement', '06-release', '07-measure-learn')
SOURCE_ROOTS = ('context', 'v1', 'skills/product/wiom-agents',
                'skills/code-generation', 'Wiom Design Builder V.0', 'analytics')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_files():
    """Explicit dependency families; excludes archives, generated links and private runs."""
    paths = set()
    for name in SOURCE_ROOTS:
        for path in (ROOT / name).rglob('*'):
            relative = path.relative_to(ROOT)
            if any(part in ('_archive', '__pycache__', 'node_modules', 'runs')
                   for part in relative.parts):
                continue
            if path.is_file() and not path.is_symlink() and path.suffix in ('.md', '.txt', '.json', '.py'):
                paths.add(path)
    paths.update(BASE.rglob('*.md'))
    paths.update(BASE.rglob('*.py'))
    paths.update((ROOT / '.github').rglob('*.yml'))
    paths.update((ROOT / '.github').rglob('*.md'))
    paths.update(ROOT / name for name in ('AGENTS.md', 'CLAUDE.md'))
    paths.update((BASE / 'evaluations').glob('test_*.py'))
    return sorted(paths)


def snapshot():
    return {str(p.relative_to(ROOT)): digest(p) for p in source_files()}


def refresh():
    value = {'schema': 1, 'scope': 'Local source families; hashes are not approval or proof of reading',
             'files': snapshot()}
    (BASE / 'sources.json').write_text(json.dumps(value, indent=2) + '\n')
    print(f'Recorded {len(value["files"])} sources. Review manifest diff; policy authority is unchanged.')


def link_errors():
    errors = []
    for path in BASE.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if '://' in target or target.startswith('#'):
                continue
            target = unquote(target.split('#')[0])
            if not (path.parent / target).exists():
                errors.append(f'{path.relative_to(ROOT)}: missing link {target}')
    return errors


def drift(old, current):
    return [name for name in sorted(set(old) | set(current)) if old.get(name) != current.get(name)]


def check():
    errors = link_errors()
    required = ['README.md', 'START.md', 'AGENTS.md', 'GOVERNING_PRINCIPLE.md',
                'REVIEW.md', 'arc/AUTHORITY.md', 'boundaries/INDEX.md',
                'foundation/SOURCE_MAP.md', 'missions/README.md',
                'CONFLICT_LOG.md', 'evaluations/AGENCY_PROBES.md',
                'SOURCES.md', 'boundaries/INTERPRETATION.md',
                'foundation/README.md', 'systems/README.md',
                'systems/REPOSITORIES.md', 'methods/README.md',
                'boundaries/README.md', 'evaluations/VERIFICATION.md']
    required += [f'arc/{stage}/README.md' for stage in STAGES]
    required += [f'missions/templates/{name}.md' for name in ('mission', 'design', 'verification')]
    for name in required:
        if not (BASE / name).is_file():
            errors.append(f'Missing {name}')
    try:
        stored = json.loads((BASE / 'sources.json').read_text())['files']
        changed = drift(stored, snapshot())
        errors += [f'Source changed since reviewed manifest: {name}' for name in changed]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f'Invalid source manifest: {exc}')
    for error in errors:
        print(error)
    if not errors:
        print('PASS: local structure, links and source fingerprints. No semantic/pilot/release approval.')
    return not errors


def new_mission(name, parent=None):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Use a simple lowercase name, for example install-delay.')
    parent = Path(parent) if parent is not None else ROOT / 'missions'
    if parent.is_symlink():
        raise ValueError('Mission parent must not be a symlink.')
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / name
    destination.mkdir(exist_ok=False)
    for filename in ('mission.md', 'design.md', 'verification.md'):
        text = (BASE / 'missions' / 'templates' / filename).read_text().replace('{{name}}', name)
        (destination / filename).write_text(text)
    (destination / 'context-lock.json').write_text(json.dumps(
        {'schema': 1, 'files': snapshot(), 'note': 'Not proof of reading or currency'}, indent=2) + '\n')
    print(f'Created {destination}. Read AGENTS.md; no agent was executed.')
    return destination


def status(folder):
    folder = Path(folder)
    files = [folder / name for name in ('mission.md', 'design.md', 'verification.md', 'context-lock.json')]
    if not all(p.is_file() for p in files):
        raise ValueError('Expected the three mission records and context-lock.json.')
    recorded = json.loads((folder / 'context-lock.json').read_text())['files']
    changed = drift(recorded, snapshot())
    for line in (folder / 'mission.md').read_text().splitlines():
        if line.startswith(('Stage:', 'Status:', 'Requested endpoint:')):
            print(line)
    print(f'Source drift: {len(changed)} file(s). Revisit affected decisions; lock unchanged.')
    print('Read GOVERNING_PRINCIPLE.md on resume. Log conflicts; review changed instructions before use.')
    for name in changed:
        print(f'  {name}')
    print('Record contents are self-reported. No readiness or independent review inferred.')
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    subs.add_parser('check')
    subs.add_parser('refresh-sources')
    subs.add_parser('new').add_argument('name')
    subs.add_parser('status').add_argument('folder')
    args = parser.parse_args()
    try:
        if args.command == 'check':
            return 0 if check() else 1
        if args.command == 'refresh-sources':
            refresh()
        elif args.command == 'new':
            if not check():
                return 1
            new_mission(args.name)
        elif args.command == 'status':
            status(args.folder)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Cannot complete: {exc}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
