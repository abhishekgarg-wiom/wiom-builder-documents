#!/usr/bin/env python3
"""Optional mission records and source provenance; never an execution/readiness engine."""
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
CORE_SOURCES = (
    'AGENTS.md', 'CLAUDE.md', 'wiom-v1/AGENTS.md', 'wiom-v1/arc/AUTHORITY.md',
    'wiom-v1/foundation/README.md', 'wiom-v1/foundation/SOURCE_MAP.md',
    'wiom-v1/boundaries/INDEX.md', 'wiom-v1/evaluations/VERIFICATION.md',
    'context/organisation/WIOM_ORG_CONTEXT.md',
    'context/organisation/SOURCES_AND_DECISIONS.md', 'context/context-index.md',
    'context/00-global-context/00-Wiom-Company-Context.md',
    'context/00-global-context/02-Wiom-Strategic-Tradeoffs.md',
    'context/00-global-context/Wiom-Operational-Terminology.md',
    'context/00-global-context/Wiom-System-Terminology.md',
)


def source_path(name):
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT.resolve()):
        raise ValueError('Source must be inside the library; record external code revisions in the mission.')
    if not path.is_file():
        raise ValueError(f'Missing source: {name}')
    return path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot(names=None):
    """Only declared dependencies, never every document in every skill family."""
    return {str(source_path(name).relative_to(ROOT.resolve())): digest(source_path(name))
            for name in sorted(set(CORE_SOURCES if names is None else names))}


def source_files():
    """CI checks the parallel package plus its core; missions lock only their dependencies."""
    paths = {source_path(name) for name in CORE_SOURCES}
    paths.update(BASE.rglob('*.md'))
    paths.update(BASE.rglob('*.py'))
    paths.update(p for p in BASE.rglob('builder.json'))
    paths.update((ROOT / '.github').rglob('*.yml'))
    paths.update((ROOT / '.github').rglob('*.md'))
    return sorted(paths)


def package_snapshot():
    # The manifest is shared with Linux CI; Windows separators must not rewrite it.
    return dict(sorted((p.relative_to(ROOT).as_posix(), digest(p)) for p in source_files()))


def refresh():
    value = {'schema': 2, 'scope': 'Parallel package and core sources; not semantic approval',
             'files': package_snapshot()}
    (BASE / 'sources.json').write_text(json.dumps(value, indent=2) + '\n')
    print(f'Recorded {len(value["files"])} package/core files; review the diff before committing.')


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
    required = ['README.md', 'START.md', 'AGENTS.md', 'arc/AUTHORITY.md',
                'boundaries/INDEX.md', 'foundation/SOURCE_MAP.md', 'missions/README.md',
                'PILOT_READINESS.md', 'evaluations/AGENCY_PROBES.md',
                'systems/REPOSITORIES.md', 'methods/README.md', 'evaluations/VERIFICATION.md']
    required += [f'arc/{stage}/README.md' for stage in STAGES]
    errors += [f'Missing {name}' for name in required if not (BASE / name).is_file()]
    try:
        stored = json.loads((BASE / 'sources.json').read_text())['files']
        if not isinstance(stored, dict):
            raise ValueError('Manifest files must be a mapping.')
        errors += [f'Package/core drift: {name}' for name in drift(stored, package_snapshot())]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(f'Invalid manifest or core source: {exc}')
    for error in errors:
        print(error)
    if not errors:
        print('PASS: local package structure, links and fingerprints; not mission readiness.')
    return not errors


def new_mission(name, parent=None, request='', sources=()):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Use a simple lowercase name, for example install-delay.')
    locked = snapshot(list(CORE_SOURCES) + list(sources))
    text = (BASE / 'missions' / 'templates' / 'mission.md').read_text().replace('{{name}}', name)
    if request:
        text += '\n## Original request (verbatim; targets/authority are not inferred)\n' + request + '\n'
    parent = Path(parent) if parent is not None else ROOT / 'missions'
    if parent.is_symlink():
        raise ValueError('Mission parent must not be a symlink.')
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / name
    destination.mkdir(exist_ok=False)
    (destination / 'mission.md').write_text(text)
    (destination / 'context-lock.json').write_text(json.dumps(
        {'schema': 2, 'files': locked, 'note': 'Relevant source fingerprints; not proof of reading'}, indent=2) + '\n')
    print(f'Created {destination}. One editable record; no agent executed and no readiness claimed.')
    return destination


def read_lock(folder):
    data = json.loads((folder / 'context-lock.json').read_text())
    if data.get('schema') not in (1, 2) or not isinstance(data.get('files'), dict):
        raise ValueError('Unsupported or malformed context lock; original retained.')
    if not all(isinstance(k, str) and isinstance(v, str) for k, v in data['files'].items()):
        raise ValueError('Context lock must map source paths to hash strings.')
    return data


def status(folder):
    folder = Path(folder)
    if folder.is_file():
        records = [folder]
        folder = folder.parent
    else:
        records = sorted(folder.glob('*.md')) if folder.is_dir() else []
    if not records:
        raise ValueError('Provide a mission folder with Markdown records, or one record file.')
    print('Records: ' + ', '.join(p.name for p in records))
    for record in records:
        for line in record.read_text().splitlines():
            if line.startswith(('Stage:', 'Status:', 'Requested endpoint:')):
                print(line)
    if not (folder / 'context-lock.json').exists():
        print('No source lock: source drift not checked. Custom records are supported; no readiness inferred.')
        return None
    recorded = read_lock(folder)['files']
    # Missing sources are findings; never silently remove them from the lock.
    names = set(recorded) | set(CORE_SOURCES)
    current = {}
    for name in names:
        try:
            current.update(snapshot([name]))
        except ValueError:
            current[name] = None
    changed = drift(recorded, current)
    print(f'Relevant source drift: {len(changed)} file(s). Lock unchanged; assess only affected decisions.')
    for name in changed:
        print(f'  {name}')
    print('Record claims are self-reported; no readiness or independent review inferred.')
    return changed


def track_sources(folder, sources):
    folder = Path(folder)
    new = snapshot(sources)  # Validate all inputs before any write.
    data = read_lock(folder)
    conflicts = [name for name, value in new.items()
                 if name in data['files'] and data['files'][name] != value]
    if conflicts:
        raise ValueError('Already tracked sources changed; assess impact rather than overwrite: ' + ', '.join(conflicts))
    data['files'].update(new)
    (folder / 'context-lock.json').write_text(json.dumps(data, indent=2) + '\n')
    print('Added relevant sources; record why they apply and what was actually read in the mission.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    subs.add_parser('check')
    subs.add_parser('refresh-sources')
    create = subs.add_parser('new')
    create.add_argument('name')
    create.add_argument('--request-file', type=Path)
    create.add_argument('--source', action='append', default=[])
    subs.add_parser('status').add_argument('folder')
    track = subs.add_parser('track')
    track.add_argument('folder')
    track.add_argument('--source', action='append', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'check':
            return 0 if check() else 1
        if args.command == 'refresh-sources':
            refresh()
        elif args.command == 'new':
            request = args.request_file.read_text() if args.request_file else ''
            new_mission(args.name, request=request, sources=args.source)
        elif args.command == 'status':
            status(args.folder)
        elif args.command == 'track':
            track_sources(args.folder, args.source)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Cannot complete: {exc}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
