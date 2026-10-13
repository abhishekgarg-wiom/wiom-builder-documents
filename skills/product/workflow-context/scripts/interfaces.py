#!/usr/bin/env python3
"""interfaces.py — list candidate interfaces for a workflow's interface inventory (machine output, no judgement).

Usage:  interfaces.py <src> <seeds> [--out <file>] [--min-hits N] [--app "<Name>=<snapshot folder>" ...] [--server <repo> ...]
  src:    the run's snapshot folder (holds one folder per repo)
  seeds:  comma-separated seed terms and endpoint fragments, or @file with one per line. Matching ignores case.
  --min-hits: a candidate must hold at least N different seeds (default 1); use 2 when seeds include common words.
            Assignment files are always listed. The output says how many candidates the threshold left out.
  --expand-modules: also list every screen, sheet or dialog in the same folder as a kept screen, even with no seed: a wizard's steps often never name the workflow (a 2026-10-09 run
            missed 23 install-wizard screens without this).
  --app:    rename an app's snapshot folder (defaults: Customer app=CustomerApp-KOTLIN, CSP app=wiom-csp-app,
            Technician app=Technician-App, Wiom Hub=wiom-hub). A missing app folder or --server path is an error
            (exit 1), so a misnamed snapshot can't pass as "no candidates".
  --server: server repos whose presenter code decides what a screen shows (feeds, chat intents, message
            templates, mappings), e.g. csp-os-yaml/services/csp-gateway-service booking-service-java

For each app (Android: screens, sheets, dialogs, pages; label JSON files; strings.xml; experiment and remote-config
assignment) and for Wiom Hub (menu entries, containers, components, pages), it lists every candidate whose text
holds a seed, with the seeds it holds. Interface readers open each candidate; the author decides what is
design-level. A candidate this script misses is a gap in the seeds: add the term and re-run.
"""
import os, re, sys, json

APPS = {
    'Customer app': 'CustomerApp-KOTLIN',
    'CSP app': 'wiom-csp-app',
    'Technician app': 'Technician-App',
}
HUB = 'wiom-hub'
SKIP_DIRS = {'build', '.git', 'node_modules', 'test', 'androidTest', '.gradle', 'dist', 'generated'}
SCREEN_RE = re.compile(r'(Screen|Sheet|BottomSheet|Dialog|Page|Drilldown|Content|Card|Banner|Tab)\w*\.kt$')
PRESENTER_RE = re.compile(r'(Feed|Presenter|Mapping|Mapper|Intent|Template|Message|Notification|Label|Banner|Card|History)\w*\.(java|kt|py|cs)$')
ASSIGN_RE = re.compile(r'(Experiment|RemoteConfig|FeatureFlag|AbTest)\w*\.kt$')


def walk(root, pred):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if pred(f, d):
                yield os.path.join(d, f)


def hits(path, seeds):
    try:
        t = open(path, encoding='utf-8', errors='ignore').read().lower()
    except OSError:
        return []
    return [s for s in seeds if s in t]


def rel(p, src):
    return os.path.relpath(p, src)


MIN_HITS = [1]
EXPAND = [False]
MODULE_RE = re.compile(r'^(.*?/feature/[^/]+/)')
DROPPED = {}


def keep(title, rows):
    kept = [r for r in rows if r[0] == 'assignment' or len(r[2]) >= MIN_HITS[0]]
    DROPPED[title] = len(rows) - len(kept)
    return kept


def section(title, rows):
    rows = keep(title, rows)
    out = [f'\n## {title}\n']
    if DROPPED.get(title):
        out.append(f'{DROPPED[title]} more held fewer than {MIN_HITS[0]} seeds and are left out (lower --min-hits to see them).\n')
    if not rows:
        return out + ['No candidates.\n']
    out.append('| Kind | Candidate | Seeds found | Path |')
    out.append('|---|---|---|---|')
    for kind, name, hs, path in sorted(rows, key=lambda r: (r[0], -len(r[2]), r[1])):
        out.append(f"| {kind} | {name} | {', '.join(hs[:6])}{' …' if len(hs) > 6 else ''} | `{path}` |")
    return out + ['']


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    src, seeds_arg = a[0], a[1]
    out_file = None; servers = []
    rest = a[2:]
    while rest:
        k = rest.pop(0)
        if k == '--out': out_file = rest.pop(0)
        elif k == '--min-hits': MIN_HITS[0] = int(rest.pop(0))
        elif k == '--expand-modules': EXPAND[0] = True
        elif k == '--app':
            name, folder = rest.pop(0).split('=', 1)
            if name.strip() == 'Wiom Hub': globals()['HUB'] = folder.strip()
            else: APPS[name.strip()] = folder.strip()
        elif k == '--server':
            while rest and not rest[0].startswith('--'): servers.append(rest.pop(0))
    if seeds_arg.startswith('@'):
        seeds = [l.strip().lower() for l in open(seeds_arg[1:]) if l.strip() and not l.startswith('#')]
    else:
        seeds = [s.strip().lower() for s in seeds_arg.split(',') if s.strip()]
    seeds = list(dict.fromkeys(seeds))
    missing = [r for r in list(APPS.values()) + [HUB] + servers if not os.path.isdir(os.path.join(src, r))]
    if missing:
        print('FAIL: not in the snapshot (rename with --app, or fix --server): ' + ', '.join(missing), file=sys.stderr)
        sys.exit(1)
    lines = ['# Interface candidates', '',
             f'Seeds: {", ".join(seeds)}', '',
             'Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open '
             'each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".']
    total = 0
    for title, repo in APPS.items():
        root = os.path.join(src, repo)
        if not os.path.isdir(root):
            lines += [f'\n## {title}\n', f'Repo `{repo}` not in the snapshot.\n']; continue
        rows = []
        for p in walk(root, lambda f, d: SCREEN_RE.search(f) and '/src/main/' in d + '/'):
            hs = hits(p, seeds)
            if hs: rows.append(('screen', os.path.basename(p)[:-3], hs, rel(p, src)))
        for p in walk(root, lambda f, d: f.endswith('.json') and 'label' in f.lower()):
            hs = hits(p, seeds)
            if hs: rows.append(('label file', os.path.basename(p), hs, rel(p, src)))
        for p in walk(root, lambda f, d: f == 'strings.xml' and '/src/main/' in d + '/'):
            hs = hits(p, seeds)
            if hs: rows.append(('strings', os.path.basename(os.path.dirname(p)) + '/strings.xml', hs, rel(p, src)))
        if EXPAND[0]:
            kept = [r for r in rows if r[0] == 'screen' and len(r[2]) >= MIN_HITS[0]]
            mods = {os.path.dirname(r[3]) + '/' for r in kept}
            have = {r[3] for r in rows}
            for p in walk(root, lambda f, d: SCREEN_RE.search(f) and '/src/main/' in d + '/'):
                rp = rel(p, src)
                if os.path.dirname(rp) + '/' in mods and (rp not in have or len(next(r for r in rows if r[3] == rp)[2]) < MIN_HITS[0]):
                    rows = [r for r in rows if r[3] != rp]
                    rows.append(('module screen', os.path.basename(p)[:-3], (hits(p, seeds) or ['(same module)']) + ['(module)'] * MIN_HITS[0], rp))
        for p in walk(root, lambda f, d: ASSIGN_RE.search(f) and '/src/main/' in d + '/'):
            rows.append(('assignment', os.path.basename(p)[:-3], hits(p, seeds) or ['(always listed)'], rel(p, src)))
        lines += section(f'{title} (`{repo}`)', rows)
        total += len(keep(f'{title} (`{repo}`)', rows))
    root = os.path.join(src, HUB)
    if os.path.isdir(root):
        rows = []
        menus = os.path.join(root, 'src', 'constants', 'Menus.tsx')
        if os.path.exists(menus):
            for i, l in enumerate(open(menus, encoding='utf-8', errors='ignore'), 1):
                hs = [s for s in seeds if s in l.lower()]
                if hs: rows.append(('menu entry', l.strip()[:60].replace('|', '/'), hs, f'{rel(menus, src)}:{i}'))
        for p in walk(root, lambda f, d: f.endswith(('.tsx', '.ts')) and '/src/' in d + '/' and '/src/api' not in d):
            hs = hits(p, seeds)
            if hs: rows.append(('page or component', os.path.basename(p), hs, rel(p, src)))
        lines += section(f'Wiom Hub (`{HUB}`)', rows)
        total += len(keep(f'Wiom Hub (`{HUB}`)', rows))
    for s in servers:
        root = os.path.join(src, s)
        rows = []
        for p in walk(root, lambda f, d: PRESENTER_RE.search(f) and '/main/' in d + '/'):
            hs = hits(p, seeds)
            if hs: rows.append(('presenter', os.path.basename(p), hs, rel(p, src)))
        lines += section(f'Server presenters (`{s}`)', rows)
        total += len(keep(f'Server presenters (`{s}`)', rows))
    lines.append(f'\nCandidates: {total} (left out by --min-hits {MIN_HITS[0]}: {sum(DROPPED.values())})\n')
    text = '\n'.join(lines)
    if out_file:
        open(out_file, 'w').write(text); print(f'{total} candidates → {out_file}')
    else:
        print(text)


if __name__ == '__main__':
    main()
