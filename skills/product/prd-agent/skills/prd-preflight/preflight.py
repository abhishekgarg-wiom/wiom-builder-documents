#!/usr/bin/env python3
"""Access check for the PRD agent, run before the first owner message.

Usage (from the work folder):
  python3 preflight.py --run <run folder> [--repos repos] [--org wiom-tech]

Checks what a script can check: Python, the run folder is writable, git works,
the two repos the agent always needs are present or can be cloned
(wiom-builder-documents for context and the CSP OS, customers-os for the
Customer OS), and the named context and OS files are there. Writes the result
to <run folder>/preflight.md. The agent adds the rows a script cannot test
(data tool, Linear, sub-agents) to the same file.

Exit code 1 when a must-have fails: stop and tell the owner what is missing.
"""
import argparse, datetime, os, pathlib, shutil, subprocess, sys

CONTEXT = [
    'context/00-global-context/00-Wiom-Company-Context.md',
    'context/00-global-context/02-Wiom-Strategic-Tradeoffs.md',
    'context/00-global-context/Wiom-System-Terminology.md',
    'context/00-global-context/Wiom-Operational-Terminology.md',
    'context/01-solution-context/13-CSP-Persona.md',
    'context/01-solution-context/14-Customer-Persona.md',
]
CSP_OS = 'context/02-os-context/01-csp-os'
CUSTOMER_OS = 'os-specs'

def clone(org, name, repos):
    dest = repos / name
    if (dest / '.git').exists():
        r = subprocess.run(['git', '-C', str(dest), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True)
        return r.returncode == 0, f'present at {r.stdout.strip()}' if r.returncode == 0 else 'folder exists but is not a working clone'
    r = subprocess.run(['git', 'clone', '-q', '--depth', '1', f'https://github.com/{org}/{name}', str(dest)],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return False, 'clone refused: ' + (r.stderr.strip().splitlines() or ['no reason given'])[-1][:160]
    h = subprocess.run(['git', '-C', str(dest), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    return True, f'cloned at {h}'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--repos', default='repos')
    ap.add_argument('--org', default='wiom-tech')
    a = ap.parse_args()
    run, repos = pathlib.Path(a.run), pathlib.Path(a.repos)
    rows = []  # (check, must-have?, ok, detail)

    rows.append(('Python 3.8 or later', True, sys.version_info >= (3, 8), sys.version.split()[0]))
    try:
        run.mkdir(parents=True, exist_ok=True); repos.mkdir(parents=True, exist_ok=True)
        t = run / '.write-test'; t.write_text('ok'); t.unlink()
        rows.append(('Run folder and repos folder writable', True, True, f'{run} , {repos}'))
    except OSError as e:
        rows.append(('Run folder and repos folder writable', True, False, str(e)[:160]))
        return finish(run, rows, can_write=False)
    git = shutil.which('git')
    rows.append(('git installed', True, bool(git), git or 'not found'))
    if git:
        ok, d = clone(a.org, 'wiom-builder-documents', repos)
        rows.append(('Repo wiom-builder-documents (context, CSP OS)', True, ok, d))
        if ok:
            missing = [p for p in CONTEXT if not (repos / 'wiom-builder-documents' / p).exists()]
            rows.append(('Context files', True, not missing, 'all present' if not missing else 'missing: ' + ', '.join(missing) + ' (names may have changed: search context/ by name)'))
            n = len(list((repos / 'wiom-builder-documents' / CSP_OS).glob('*.md')))
            rows.append(('CSP OS files', True, n > 0, f'{n} files in {CSP_OS}'))
        ok, d = clone(a.org, 'customers-os', repos)
        rows.append(('Repo customers-os (Customer OS)', True, ok, d))
        if ok:
            n = len(list((repos / 'customers-os' / CUSTOMER_OS).rglob('*.md')))
            rows.append(('Customer OS files', True, n > 0, f'{n} files in customers-os/{CUSTOMER_OS}'))
    return finish(run, rows)

def finish(run, rows, can_write=True):
    must_fail = [r for r in rows if r[1] and not r[2]]
    lines = [f'# Access check', '', f'Run: {datetime.datetime.now().isoformat(timespec="minutes")}', '',
             '| Check | Must have | Result | Detail |', '| --- | --- | --- | --- |']
    lines += [f'| {c} | {"yes" if m else "no"} | {"ok" if ok else "FAIL"} | {d} |' for c, m, ok, d in rows]
    lines += ['| Data tool (Metabase or Wiom Analytics) | no | to fill | agent runs one small query |',
              '| Linear (through linear-router) | no | to fill | agent reads the team list |',
              '| Sub-agents | no | to fill | agent starts one with a one-line task |', '',
              'Result: ' + ('STOP: ' + '; '.join(r[0] for r in must_fail) if must_fail else 'script checks passed')]
    text = '\n'.join(lines) + '\n'
    if can_write:
        (run / 'preflight.md').write_text(text)
    print(text)
    return 1 if must_fail else 0

if __name__ == '__main__':
    sys.exit(main())
