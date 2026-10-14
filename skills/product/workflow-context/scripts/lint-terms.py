#!/usr/bin/env python3
"""lint-terms.py — cross-folder word checks for the workflow context folders (machine output).

Usage:  lint-terms.py [--review] [--since <git ref>] <04-workflow-context dir>
  Reads every <slug>/<SLUG>-TERMINOLOGY.md (its tables with "Plain name" and "Identifier" columns, outside
  "Words that clash" and "Proposed terms") and every folder's main files (00-core.md, 01-actions.md,
  02-lifecycles.md, the terminology file, steps/*.md).
  --review: print the review lines. Without it, each review tag prints one count line (`COUNT: <TAG> <n>`).
  --since <ref>: review lines only for terminology rows changed since that git ref (untracked files count as
  changed).

Output: one tagged line per finding, `<TAG>: <folder>/<file>:<line>: <message>`.
  Errors (exit 1 if any):
    TERMSPLIT: one backticked identifier given different plain names in two folders' terminology files, where
               neither row names the other folder. Pick one name and link the other row to the word's home; or, if
               the identifier is a different thing in each folder (two services' flags of one name), say so in
               both rows and name the other folder (WRITING-RULES.md, "Which file wins").
    LEGACY:    a "legacy … service / registry / portal" phrase that System Terminology §9 doesn't name.
  Review (printed with --review):
    TERMDUP:   one plain name defined in two folders, where neither row links to the other folder. A word two
               folders use has one home, the upstream folder by core §8's hand-off direction; the other folder's
               row says "see `<folder>` terminology" (WRITING-RULES.md, "Which file wins").
  LINT:        --since names a ref git can't diff against (exit 2).
  The last line is `lint-terms: N error(s) in M folder(s)`.
"""
import os, re, sys, glob, subprocess

MAIN = ('00-core.md', '01-actions.md', '02-lifecycles.md')


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def plain(text):
    return re.sub(r'\s+', ' ', re.sub(r'[*`]|\[([^\]]*)\]\([^)]*\)', lambda m: m.group(1) or '', text)).strip()


def term_rows(path):
    """Yield (line, plain name, [identifiers], row text) from the rows that define words."""
    skip, hdr = False, None
    for i, l in enumerate(open(path, encoding='utf-8'), 1):
        if l.startswith('#'):
            skip = bool(re.search(r'clash|proposed|deprecated|retired', l, re.I)); hdr = None; continue
        if not l.startswith('|'):
            hdr = None; continue
        c = cells(l)
        if hdr is None:
            low = [x.lower() for x in c]
            hdr = (low.index('plain name') if 'plain name' in low else -1,
                   low.index('identifier') if 'identifier' in low else -1)
            continue
        if skip or set(l.strip()) <= set('|-: ') or hdr[0] < 0 or hdr[0] >= len(c):
            continue
        name = plain(c[hdr[0]])
        ids = re.findall(r'`([^`]+)`', c[hdr[1]]) if 0 <= hdr[1] < len(c) else []
        if name and name.lower() not in ('none', '—', '-'):
            yield i, name, [x.strip() for x in ids if x.strip()], l


def changed(path, since, cache={}):
    if path in cache:
        return cache[path]
    d = os.path.dirname(path)
    got = None
    try:
        if subprocess.run(['git', '-C', d, 'ls-files', '--error-unmatch', path], capture_output=True).returncode == 0:
            r = subprocess.run(['git', '-C', d, 'diff', '-U0', since, '--', path], capture_output=True, text=True)
            if r.returncode != 0:
                print(f'LINT: --since {since}: {r.stderr.strip()}'); sys.exit(2)
            got = set()
            for m in re.finditer(r'^@@ -\S+ \+(\d+)(?:,(\d+))? @@', r.stdout, re.M):
                a, n = int(m.group(1)), int(m.group(2) or 1)
                got.update(range(a, a + n))
    except OSError:
        pass
    cache[path] = got
    return got


def main():
    args = sys.argv[1:]
    show_review = '--review' in args
    since = ''
    if '--since' in args:
        k = args.index('--since')
        if k + 1 >= len(args):
            print(__doc__); sys.exit(2)
        since = args[k + 1]; del args[k:k + 2]
    args = [a for a in args if a != '--review']
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__); sys.exit(2)
    root = os.path.realpath(args[0])
    gdir = os.path.join(os.path.dirname(root), '00-global-context')
    folders = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)) and not d.startswith(('.', '_')))
    errors = 0
    review = []

    def rel(p):
        return os.path.relpath(p, root)

    # ---------- TERMSPLIT and TERMDUP
    by_id = {}     # identifier -> {folder: [(name, path, line)]}
    by_name = {}   # plain name (lower) -> {folder: [(path, line, row)]}
    for d in folders:
        tf = os.path.join(root, d, d.upper() + '-TERMINOLOGY.md')
        if not os.path.exists(tf):
            continue
        for i, name, ids, row in term_rows(tf):
            for x in ids:
                by_id.setdefault(x, {}).setdefault(d, []).append((name, tf, i, row))
            by_name.setdefault(name.lower(), {}).setdefault(d, []).append((tf, i, row))
    def words(n):
        # a row may name several words ("14-day cap, day-5 auto-close"); a bracketed note is not part of a name
        n = re.sub(r'\s*\([^)]*\)', '', n.lower())
        return {w.strip() for w in re.split(r',\s*|\s+/\s+|\s+and\s+', n) if w.strip()}
    for x in sorted(by_id):
        per = by_id[x]
        # a value of three characters or fewer (`CSP`, `E`, `J4N`) names different things in different fields
        if len(per) < 2 or len(x) <= 3:
            continue
        names = {d: set().union(*[words(n) for n, _, _, _ in v]) for d, v in per.items()}
        ds = sorted(names)

        def settled(a, b):
            # same name; or a row of one folder names the other folder: a link to the word's home ("see `<folder>`
            # terminology"), or a stated distinction (the identifier is a different thing there)
            return bool(names[a] & names[b]) or any(b in r for _, _, _, r in per[a]) or any(a in r for _, _, _, r in per[b])
        if all(settled(a, b) for k, a in enumerate(ds) for b in ds[k + 1:]):
            continue
        shown = '; '.join(f'{d}: "{" / ".join(sorted({n for n, _, _, _ in per[d]}))}"' for d in sorted(per))
        first = sorted(per)[0]
        _, p, i, _ = per[first][0]
        print(f'TERMSPLIT: {rel(p)}:{i}: `{x}` has different plain names: {shown}')
        errors += 1
    for name in sorted(by_name):
        per = by_name[name]
        if len(per) < 2:
            continue
        ds = sorted(per)
        for d in ds:
            for p, i, row in per[d]:
                others = [o for o in ds if o != d]
                # a row that links to another folder (or is linked from it) is the "see <folder>" pattern
                linked = any(o in row for o in others) or any(d in r for o in others for _, _, r in per[o])
                if not linked:
                    review.append(('TERMDUP', p, i, f'TERMDUP: {rel(p)}:{i}: "{name}" is also defined in '
                                   f'{", ".join(others)}: one home, the other row says "see `<folder>` terminology"'))

    # ---------- LEGACY
    sysf = os.path.join(gdir, 'Wiom-System-Terminology.md')
    legacy = set()
    if os.path.exists(sysf):
        sec9 = re.search(r'## 9\. Legacy systems(.*?)(?:\n## |\Z)', open(sysf, encoding='utf-8').read(), re.S)
        for row in re.findall(r'^\| \*\*([^*]+)\*\*', sec9.group(1) if sec9 else '', re.M):
            legacy.add(row.strip().lower())
    else:
        print(f'LEGACY: System Terminology not found: {sysf}'); errors += 1
    # "service task" and "service record" are work items and records, not systems
    phrase = re.compile(r'\blegacy((?: [\w-]+){1,3}?) (service|registry|portal)s?\b(?! (?:task|record)s?\b)', re.I)
    for d in folders:
        fs = [os.path.join(root, d, f) for f in MAIN] + [os.path.join(root, d, d.upper() + '-TERMINOLOGY.md')]
        fs += sorted(glob.glob(os.path.join(root, d, 'steps', '*.md')))
        for f in fs:
            if not os.path.exists(f):
                continue
            fence = False
            lines = open(f, encoding='utf-8').read().split('\n')
            for i, l in enumerate(lines, 1):
                if l.strip().startswith('```'):
                    fence = not fence
                if fence:
                    continue
                # prose is wrapped: read each line with the next one's first words
                nxt = ' '.join(lines[i].split()[:4]) if i < len(lines) else ''
                text = re.sub(r'`[^`]*`', '', l.rstrip())
                full = text + ' ' + re.sub(r'`[^`]*`', '', nxt)
                for m in phrase.finditer(re.sub(r'[*_]', '', full)):
                    if m.start() >= len(text):
                        continue
                    ph = f'legacy{m.group(1)} {m.group(2)}'.lower()
                    if ph not in legacy:
                        print(f'LEGACY: {rel(f)}:{i}: "{ph}" is not a System Terminology §9 name '
                              f'({", ".join(sorted(legacy))})')
                        errors += 1

    if since:
        review = [r for r in review if (lambda c: c is None or r[2] in c)(changed(r[1], since))]
    if show_review:
        for r in review:
            print(r[3])
    counts = {}
    for r in review:
        counts[r[0]] = counts.get(r[0], 0) + 1
    for tag in sorted(counts):
        print(f'COUNT: {tag} {counts[tag]} review line(s){" since " + since if since else ""}'
              f'{"" if show_review else " (--review prints them)"}')
    print(f'lint-terms: {errors} error(s) in {len(folders)} folder(s)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
