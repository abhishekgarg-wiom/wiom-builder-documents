#!/usr/bin/env python3
"""words_sync: keep the app's words equal to copy's OUTPUT.md, without a build lane.

  check  --output OUTPUT.md --repo CLONE --base COMMIT
         Every string in OUTPUT.md's "Hindi string" column appears, as written,
         in a file the run's branch changed (base..HEAD plus the working tree).
         Exit 1 on any missing string.

  apply  --old OLD_OUTPUT.md --output OUTPUT.md --repo CLONE --base COMMIT
         For each key whose string changed between the two OUTPUT versions,
         replace the old string with the new one in the branch's files. A
         same-meaning group (n keys that shared one old string and all move to
         the same new string) is replaced in all n places when it is found
         exactly n times. Any other string found zero times or more than once
         is not touched: it is reported for ui-builder. Exit 1 if anything is left for ui-builder.

  uses   --repo CLONE --base COMMIT TERM [TERM ...]
         Every string literal in today's app (the base commit) that holds a term,
         with its file and line. Run it for every new word before it is proposed:
         a term today's app already uses for another state is a clash to show
         the builder. Exit 1 when any term is already used.

Keys are read as the first cell (`key`, or `key` · `.suffix` for a list
variant). Placeholders such as {days_left} are kept as written; the check
also accepts a filled-in value in their place (a mock that hard-codes a date).
"""
import argparse, os, re, subprocess, sys

KEY_CELL = re.compile(r'^`([^`]+)`(?:\s*·\s*`(\.[^`]+)`)?$')


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def read_output(path):
    """Return {key: string} from every table whose header has 'Hindi string'."""
    words, col = {}, None
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            col = None
            continue
        row = cells(line)
        if any(c.lower() == 'hindi string' for c in row):
            col = [c.lower() for c in row].index('hindi string')
            continue
        if col is None or set(''.join(row)) <= set('-: '):
            continue
        m = KEY_CELL.match(row[0])
        if m and col < len(row) and row[col]:
            words[m.group(1) + (m.group(2) or '')] = row[col]
    return words


def branch_files(repo, base):
    out = subprocess.run(['git', '-C', repo, 'diff', '--name-only', base],
                         capture_output=True, text=True, check=True).stdout
    new = subprocess.run(['git', '-C', repo, 'ls-files', '--others', '--exclude-standard'],
                         capture_output=True, text=True, check=True).stdout
    files = sorted(set(out.split()) | set(new.split()))
    return [f for f in files if os.path.isfile(os.path.join(repo, f))]


def literal(s):
    """The string as it sits inside a Kotlin/Java/JSON double-quoted literal."""
    return s.replace('\\', '\\\\').replace('"', '\\"')


def load(repo, files):
    texts = {}
    for f in files:
        try:
            texts[f] = open(os.path.join(repo, f), encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            pass
    return texts


def count(texts, s):
    lit = '"' + literal(s) + '"'
    return {f: t.count(lit) for f, t in texts.items() if lit in t}


def pattern(s):
    """A placeholder ({days_left}) also matches a filled-in value, as in a mock."""
    parts = re.split(r'(\{[^{}]+\})', literal(s))
    body = ''.join('(?:%s|[^"\\n]{1,40}?)' % re.escape(x) if i % 2 else re.escape(x)
                   for i, x in enumerate(parts))
    return re.compile('"' + body + '"')


def found(texts, s):
    if count(texts, s):
        return True
    if '{' not in s:
        return False
    rx = pattern(s)
    return any(rx.search(t) for t in texts.values())


def cmd_check(a):
    words = read_output(a.output)
    texts = load(a.repo, branch_files(a.repo, a.base))
    missing = [k for k, s in words.items() if not found(texts, s)]
    for k in missing:
        print(f'MISSING {k}: "{words[k]}"')
    print(f'words check: {len(words) - len(missing)}/{len(words)} in the app'
          + (' — PASS' if not missing else ' — FAIL'))
    return 1 if missing else 0


def cmd_apply(a):
    old, new = read_output(a.old), read_output(a.output)
    files = branch_files(a.repo, a.base)
    texts = load(a.repo, files)
    changed = {k: (old[k], s) for k, s in new.items() if k in old and old[k] != s}
    added = [k for k in new if k not in old]
    left, done = [], []
    group = {}  # old string -> keys that had it (a same-meaning group)
    for k, (o, n) in changed.items():
        group.setdefault(o, []).append(k)
    for k, (o, n) in changed.items():
        hits = count(texts, o)
        total = sum(hits.values())
        keys = group[o]
        same = {changed[x][1] for x in keys} == {n}
        if total > 1 and same and total == len(keys):
            if k == keys[0]:
                for f in hits:
                    texts[f] = texts[f].replace('"' + literal(o) + '"', '"' + literal(n) + '"')
                done.append(f'APPLIED {", ".join(keys)} (same-meaning group, {total} places)')
            continue
        if total != 1:
            if not total and count(texts, n):
                done.append(f'ALREADY {k}')
                continue
            left.append(f'{k}: old string found {total} times')
            continue
        f = next(iter(hits))
        texts[f] = texts[f].replace('"' + literal(o) + '"', '"' + literal(n) + '"')
        done.append(f'APPLIED {k} in {f}')
    if not a.dry_run:
        for f, t in texts.items():
            p = os.path.join(a.repo, f)
            if open(p, encoding='utf-8').read() != t:
                open(p, 'w', encoding='utf-8').write(t)
    for line in done:
        print(line)
    for k in added:
        left.append(f'{k}: new key, needs a field in the app')
    for line in left:
        print('FOR UI-BUILDER ' + line)
    print(f'words apply: {len(changed)} changed, {len(done)} placed, {len(left)} for ui-builder'
          + (' (dry run)' if a.dry_run else ''))
    return 1 if left else 0


def cmd_uses(a):
    hits_any = False
    for term in a.terms:
        out = subprocess.run(['git', '-C', a.repo, 'grep', '-n', '-F', term, a.base, '--',
                              '*.kt', '*.java', '*.xml', '*.json', '*.swift'],
                             capture_output=True, text=True).stdout
        lines = [l for l in out.splitlines() if '"' in l and '/test/' not in l and 'Test.' not in l]
        print(f'{term}: {len(lines)} use(s) in today\'s app')
        for l in lines[:12]:
            parts = l.split(':', 3)
            path, line, code = (parts[1], parts[2], parts[3]) if len(parts) == 4 else (l, '', l)
            m = re.findall(r'"([^"\n]*' + re.escape(term) + r'[^"\n]*)"', code)
            print(f'  {path}:{line}  "{m[0] if m else code.strip()[:80]}"')
        hits_any = hits_any or bool(lines)
    print('terms: ' + ('ALREADY USED, show each use to the builder' if hits_any else 'none used today'))
    return 1 if hits_any else 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = p.add_subparsers(dest='cmd', required=True)
    u = sub.add_parser('uses')
    u.add_argument('--repo', required=True)
    u.add_argument('--base', required=True)
    u.add_argument('terms', nargs='+')
    for name in ('check', 'apply'):
        s = sub.add_parser(name)
        s.add_argument('--output', required=True)
        s.add_argument('--repo', required=True)
        s.add_argument('--base', required=True)
        if name == 'apply':
            s.add_argument('--old', required=True)
            s.add_argument('--dry-run', action='store_true')
    a = p.parse_args(argv)
    return {'check': cmd_check, 'apply': cmd_apply, 'uses': cmd_uses}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
