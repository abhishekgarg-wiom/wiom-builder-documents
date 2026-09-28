#!/usr/bin/env python3
"""Wiom V1 local helper. Standard library only. Does not call an LLM or deploy code."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime, timezone
import zipfile

ROOT = Path(__file__).resolve().parents[2]
ENDPOINTS = ('concept', 'design', 'implementation', 'release')


def now():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_json(path, data):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(path)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def context(root=ROOT):
    registry = read_json(root / 'v1/context/registry.json')
    rows = []
    for item in registry['sources']:
        path = (root / item['path']).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError(f"Missing or unsafe source: {item['path']}")
        rows.append({'id': item['id'], 'path': item['path'], 'sha256': digest(path)})
    return {'version': 1, 'captured_at': now(), 'sources': rows}


def git(repo, *args):
    result = subprocess.run(['git', '-C', str(repo), *args], text=True,
                            capture_output=True, check=False)
    if result.returncode:
        raise ValueError(f'Cannot inspect repository {repo}: {result.stderr.strip()}')
    return result.stdout


def repo_snapshot(repo):
    repo = Path(repo).resolve()
    top = Path(git(repo, 'rev-parse', '--show-toplevel').strip()).resolve()
    if top != repo:
        raise ValueError(f'Use the actual Git root: {top}')
    paths = git(repo, 'ls-files', '-z', '--cached', '--others', '--exclude-standard').split('\0')
    h = hashlib.sha256()
    for name in sorted(set(paths)):
        if not name or name.startswith(('docs/missions/', 'missions/')):
            continue
        p = repo / name
        h.update(name.encode())
        if p.is_symlink():
            h.update(b'link:' + os.readlink(p).encode())
        elif p.is_file():
            h.update(str(p.stat().st_mode & 0o777).encode())
            h.update(p.read_bytes())
        elif p.is_dir():
            # Hash nested content, not just a dirty flag that can stay unchanged.
            h.update(b'submodule:' + json.dumps(repo_snapshot(p), sort_keys=True).encode())
        else:
            h.update(b'deleted')
    return {'path': str(repo), 'head': git(repo, 'rev-parse', 'HEAD').strip(),
            'tree_sha256': h.hexdigest()}


def snapshot(mission, evidence):
    h = hashlib.sha256()
    for name in ('mission.md', 'design.md', 'context-lock.json'):
        h.update(name.encode() + (mission / name).read_bytes())
    # Bind the review to the acceptance, checks, findings and release claims too.
    # The reviewer record itself is excluded to avoid a circular hash.
    claims = {key: value for key, value in evidence.items() if key != 'review'}
    h.update(json.dumps(claims, sort_keys=True, ensure_ascii=False).encode())
    for repo in evidence.get('repositories', []):
        current = repo_snapshot(repo['path'])
        h.update(json.dumps(current, sort_keys=True).encode())
    return h.hexdigest()


def new_mission(root, name, problem, endpoint, workspace=None):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
        raise ValueError('Use a short name such as fix-install-reminders (letters, numbers, hyphens).')
    if not problem.strip():
        raise ValueError('Describe the problem in one sentence to begin.')
    if workspace:
        workspace = Path(workspace).resolve()
        if not workspace.is_dir():
            raise ValueError('Workspace folder does not exist.')
        base = workspace / 'docs/missions'
        if not base.resolve().is_relative_to(workspace):
            raise ValueError('Mission folder must stay inside the workspace.')
    else:
        base = root / 'missions'
        if not base.resolve().is_relative_to(root.resolve()):
            raise ValueError('Mission folder must stay inside the library.')
    lock = context(root)
    target = base / name
    if target.exists() or target.is_symlink():
        raise ValueError(f'Mission already exists. Resume it: {target}')
    target.mkdir(parents=True, exist_ok=False)
    for filename in ('mission.md', 'design.md', 'verification.md'):
        content = (root / 'v1/templates' / filename).read_text(encoding='utf-8')
        content = content.replace('{{name}}', name).replace('{{endpoint}}', endpoint)
        content = content.replace('{{library}}', str(root)).replace('{{problem}}', problem.strip())
        (target / filename).write_text(content, encoding='utf-8')
    write_json(target / 'context-lock.json', lock)
    data = {
        'version': 1, 'endpoint': endpoint, 'author': '',
        'problem_acceptance': {'accepted': False, 'by': '', 'reference': ''},
        'repositories': [], 'checks': [], 'findings': [], 'review': None,
        'deployment': None, 'outcome': None,
    }
    write_json(target / 'evidence.json', data)
    (target / 'START.md').write_text(
        f'Read `{root / "skills/wiom-mission/SKILL.md"}` and continue the Wiom V1 mission '
        f'in `{target}`. Requested endpoint: {endpoint}. Read its mission record first. '
        'Investigate unknowns; ask only for material missing intent or authority.\n', encoding='utf-8')
    return target


def artifact_errors(mission, artifacts):
    errors = []
    if not isinstance(artifacts, list) or not artifacts:
        return ['missing evidence artifacts']
    for a in artifacts:
        if not isinstance(a, dict) or not a.get('path') or not a.get('sha256'):
            errors.append('artifact requires path and sha256')
            continue
        p = (mission / a['path']).resolve()
        if not p.is_file():
            errors.append(f'missing artifact: {a["path"]}')
        elif digest(p) != a['sha256']:
            errors.append(f'changed artifact: {a["path"]}')
    return errors


def check(mission, root=ROOT, endpoint=None):
    mission = Path(mission).resolve()
    e = read_json(mission / 'evidence.json')
    errors = []
    endpoint = endpoint or e.get('endpoint')
    if endpoint not in ENDPOINTS:
        return ['Unknown endpoint.']
    if e.get('version') != 1:
        errors.append('Unsupported evidence format.')
    if not e.get('author'):
        errors.append('Record the work author.')
    acceptance = e.get('problem_acceptance') or {}
    if acceptance.get('accepted') is not True or not acceptance.get('by') or not acceptance.get('reference'):
        errors.append('Problem acceptance needs an owner and source reference.')
    lock = read_json(mission / 'context-lock.json')
    expected = {x['path']: x['sha256'] for x in context(root)['sources']}
    locked = {x['path']: x['sha256'] for x in lock.get('sources', [])}
    if expected != locked:
        errors.append('Context changed or lock incomplete. Assess drift and refresh context before review.')
    for change in e.get('context_changes', []):
        if not change.get('impact') or change['impact'] == 'pending assessment':
            errors.append('Refreshed context still needs a recorded impact assessment.')
    current = snapshot(mission, e)
    review = e.get('review') or {}
    if (review.get('independent') is not True or not review.get('reviewer')
            or review.get('reviewer') == e.get('author')):
        errors.append('Independent reviewer must be identified and distinct from the author.')
    if review.get('verdict') != 'PASS' or review.get('endpoint') != endpoint:
        errors.append('Independent PASS for this exact endpoint is missing.')
    if review.get('snapshot') != current:
        errors.append('Review is missing or stale for the current mission/code snapshot.')
    errors += ['Review: ' + x for x in artifact_errors(mission, review.get('artifacts'))]
    review_artifacts = review.get('artifacts') or []
    if not any(isinstance(a, dict) and a.get('path')
               and (mission / a['path']).resolve() == mission / 'verification.md'
               for a in review_artifacts):
        errors.append('Independent review must include the hashed verification.md report.')
    checks = e.get('checks')
    if not isinstance(checks, list):
        return errors + ['checks must be a list']
    required = {'foundation', 'boundaries', 'existing-system', 'architecture', 'concept'}
    if endpoint != 'concept':
        required |= {'design', 'regression-plan'}
    if endpoint in ('implementation', 'release'):
        required |= {'tests', 'runtime', 'regression'}
        repos = e.get('repositories')
        if not isinstance(repos, list) or not repos:
            errors.append('Implementation needs actual Git repositories and reviewed snapshots.')
        else:
            for repo in repos:
                if repo_snapshot(repo['path']) != repo:
                    errors.append(f'Repository changed since evidence capture: {repo["path"]}')
    ids = [c.get('id') for c in checks if isinstance(c, dict)]
    if any(not i or not isinstance(i, str) for i in ids):
        errors.append('Every check needs a nonempty string ID.')
    if len(ids) != len(set(ids)):
        errors.append('Check IDs must be unique.')
    kinds = set()
    for c in checks:
        if not isinstance(c, dict):
            errors.append('Invalid check record.')
            continue
        kind = c.get('kind')
        if c.get('status') == 'pass':
            kinds.add(kind)
        elif c.get('status') == 'na' and c.get('reason') and c.get('reviewed_by') == review.get('reviewer'):
            if kind not in {'tests', 'regression', 'concept', 'foundation', 'boundaries', 'architecture', 'existing-system'}:
                kinds.add(kind)
            else:
                errors.append(f'{kind} cannot be waived; scope it to the actual change.')
        else:
            errors.append(f'Check {c.get("id", "?")} is incomplete/failed or N/A lacks independent rationale.')
        if not c.get('requirement') or not c.get('result'):
            errors.append(f'Check {c.get("id", "?")} needs requirement and observed result.')
        errors += [f'Check {c.get("id", "?")}: ' + x for x in artifact_errors(mission, c.get('artifacts'))]
        if kind in ('tests', 'regression') and (c.get('status') == 'pass'):
            if not c.get('command') or type(c.get('exit_code')) is not int or c['exit_code'] != 0 or not c.get('environment'):
                errors.append(f'{kind} needs actual command, environment and zero exit code.')
    for missing in sorted(required - kinds):
        errors.append(f'Missing completed check: {missing}')
    for f in e.get('findings', []):
        if f.get('blocking') is True and f.get('status') != 'resolved':
            errors.append(f'Open blocking finding: {f.get("id", "?")}')
        if f.get('status') == 'resolved' and not f.get('resolution'):
            errors.append(f'Finding {f.get("id", "?")} has no resolution evidence.')
    if endpoint == 'release':
        d = e.get('deployment') or {}
        auth = d.get('authorization') or {}
        if any(not auth.get(k) for k in ('by', 'reference', 'environment', 'scope')):
            errors.append('Release authorization needs owner, reference, environment and scope.')
        if any(not d.get(k) for k in ('revision', 'deployed_at', 'rollback')):
            errors.append('Actual deployment revision, time and rollback are required.')
        errors += ['Deployment: ' + x for x in artifact_errors(mission, d.get('artifacts'))]
        o = e.get('outcome') or {}
        if o.get('status') not in ('improved', 'not-improved', 'inconclusive'):
            errors.append('Outcome not evaluated; report released / measurement pending.')
        if any(not o.get(k) for k in ('baseline', 'cohort', 'denominator', 'window', 'result', 'guardrails', 'next_decision')):
            errors.append('Outcome needs baseline/cohort/denominator/window/result/guardrails/next decision.')
        errors += ['Outcome: ' + x for x in artifact_errors(mission, o.get('artifacts'))]
    return errors


def doctor(root=ROOT):
    errors = []
    try:
        rows = context(root)['sources']
    except (ValueError, KeyError, OSError) as ex:
        return [str(ex)]
    for folder in ('.agents/skills/wiom-mission', '.claude/skills/wiom-mission'):
        if not (root / folder / 'SKILL.md').is_file():
            errors.append(f'Missing discoverable entry: {folder}')
    for p in (root / 'v1').rglob('*.md'):
        text = p.read_text(encoding='utf-8')
        for raw in re.findall(r'\]\(([^)]+)\)', text):
            link = raw.strip('<>').split('#', 1)[0]
            if not link or '://' in link or link.startswith('mailto:'):
                continue
            if not (p.parent / link).exists():
                errors.append(f'Broken link in {p.relative_to(root)}: {link}')
    sk = (root / 'skills/wiom-mission/SKILL.md').read_text(encoding='utf-8')
    if not sk.startswith('---\nname: wiom-mission\n') or 'description:' not in sk.split('---')[1]:
        errors.append('Invalid mission skill frontmatter.')
    print(f'Inspected {len(rows)} registered sources and V1 links. No live application checked.')
    return errors


def bundle(root, output):
    output = Path(output).resolve()
    if output.exists():
        raise ValueError('Bundle already exists; choose a new output filename.')
    # Include tracked library plus scoped new V1 files; never arbitrary untracked workspace data.
    names = set(git(root, 'ls-files', '-z').split('\0'))
    for base in ('v1', 'skills/wiom-mission', '.agents/skills', '.claude/skills'):
        names.update(str(p.relative_to(root)) for p in (root / base).rglob('*') if p.is_file())
    names.update(('AGENTS.md', 'START_HERE.md', 'START_HERE.html'))
    # Materialize internal directory symlinks for ZIP tools that do not restore symlinks.
    for name in list(names) + ['.agents/skills/wiom-mission', '.claude/skills/wiom-mission', 'plugin/skills/wiom-mission']:
        p = root / name
        if p.is_symlink() and p.is_dir() and p.resolve().is_relative_to(root.resolve()):
            names.update(str(child.relative_to(root)) for child in p.rglob('*') if child.is_file())
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as z:
        for name in sorted(names):
            if not name or name.startswith(('missions/', '.git/')) or any(x in Path(name).parts for x in ('__pycache__', '.DS_Store')):
                continue
            p = root / name
            if p.is_file() and p.resolve().is_relative_to(root.resolve()):
                z.write(p, 'wiom-builder-documents/' + name)
    return output


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='cmd', required=True)
    sub.add_parser('doctor')
    n = sub.add_parser('new')
    n.add_argument('--name', required=True)
    n.add_argument('--problem', required=True)
    n.add_argument('--endpoint', choices=ENDPOINTS, default='concept')
    n.add_argument('--workspace', type=Path)
    for command in ('check', 'snapshot', 'refresh-context'):
        c = sub.add_parser(command)
        c.add_argument('mission', type=Path)
        if command == 'check':
            c.add_argument('--endpoint', choices=ENDPOINTS)
    a = sub.add_parser('artifact')
    a.add_argument('path', type=Path)
    b = sub.add_parser('bundle')
    b.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    try:
        if args.cmd == 'new':
            target = new_mission(ROOT, args.name, args.problem, args.endpoint, args.workspace)
            print(f'Mission created. Give this file to your coding agent:\n{target / "START.md"}')
        elif args.cmd in ('doctor', 'check'):
            errors = doctor() if args.cmd == 'doctor' else check(args.mission, endpoint=args.endpoint)
            if errors:
                print('NOT READY\n' + '\n'.join('- ' + x for x in errors))
                return 1
            print('PASS — local consistency checks only; independent judgment and runtime evidence remain required.')
        elif args.cmd == 'snapshot':
            e = read_json(args.mission / 'evidence.json')
            print(json.dumps({'snapshot': snapshot(args.mission, e),
                              'repositories': [repo_snapshot(r['path']) for r in e.get('repositories', [])]}, indent=2))
        elif args.cmd == 'artifact':
            print(json.dumps({'path': str(args.path.resolve()), 'sha256': digest(args.path)}, indent=2))
        elif args.cmd == 'refresh-context':
            old = read_json(args.mission / 'context-lock.json')
            fresh = context()
            before = {x['path']: x['sha256'] for x in old['sources']}
            after = {x['path']: x['sha256'] for x in fresh['sources']}
            changed = [x for x in sorted(before.keys() | after.keys()) if before.get(x) != after.get(x)]
            if not changed:
                print('No local context changes. Remote freshness still requires verification.')
                return 0
            write_json(args.mission / 'context-lock.json', fresh)
            e = read_json(args.mission / 'evidence.json')
            e['review'] = None
            e.setdefault('context_changes', []).append({'at': now(), 'paths': changed, 'impact': 'pending assessment'})
            write_json(args.mission / 'evidence.json', e)
            print('Context refreshed; independent review reopened. Assess these changes:\n' + '\n'.join(changed))
        elif args.cmd == 'bundle':
            print(bundle(ROOT, args.output))
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as ex:
        print(f'Cannot complete: {ex}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
