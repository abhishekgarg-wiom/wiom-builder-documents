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

  apply  --from-keys --output OUTPUT.md --repo CLONE --base COMMIT
         First insertion (F8 builds with the keys): each key's old string is
         its marker "⟦key⟧" (replaced wherever it sits), else the key name
         itself, matched only as a string-table value ("k" to "<here>",
         "k": "<here>"), never as a key constant or in a test list. A key
         found 0 or 2+ times as a value is left for ui-builder.

  placeholders --output OUTPUT.md [--column "Hindi string"] [FILE|DIR ...]
         Every {placeholder} in OUTPUT.md's strings, with its keys; and each
         one still raw in the given capture dumps or texts (a folder is read
         whole), with file:line. Exit 1 when any is left raw.

  uses   --repo CLONE --base COMMIT TERM [TERM ...]
         Every string literal in today's app (the base commit) that holds a term,
         with its file and line. Run it for every new word before it is proposed:
         a term today's app already uses for another state is a clash to show
         the builder. Exit 1 when any term is already used.

  quote  --output OUTPUT.md [--column "English string"] [--repo CLONE --base COMMIT] KEY [KEY ...]
         Each key's words exactly as OUTPUT.md holds them (a key may end in * for
         a family). Paste these into a message: never quote app words from
         memory. With --repo, each string is also looked up in the branch's
         files and marked NOT IN THE APP when missing. Exit 1 on an unknown key
         or a string not in the app.
  quote  --repo CLONE --base COMMIT TEXT [TEXT ...]
         Before copy has run (no OUTPUT.md): each shipped string, by its exact
         text, with every file:line that holds it at the base commit. Exit 1
         when a text is not in today's app (find it first with `uses`).

  same   --output OUTPUT.md [--slot-map SLOT_KEY_MAP.md] [--column "English string"]
         Same-meaning lines must use matching words. Keys are grouped when their
         "English meaning" cells are the same, when a Notes cell says "same
         string as" or "same meaning" and names the other keys, or when the
         slot map gives them one group (a "same meaning" or "group" column, or a
         line "Same-meaning group <name>: `k1`, `k2`"). Exit 1 when the strings
         of one group differ, unless one holds the other whole or a Notes cell
         of the group says "differs on purpose" (then listed as KEPT ON PURPOSE).

Keys are read as the first cell (`key`, or `key` · `.suffix` for a list
variant). Placeholders such as {days_left} are kept as written; the check
also accepts a filled-in value in their place (a mock that hard-codes a date).
A line break, written \\n in OUTPUT.md, matches the \\n escape in the app's
source (Kotlin, Java, JSON, strings.xml); a string with a real backslash
followed by n matches too.
"""
import argparse, os, re, subprocess, sys

KEY_CELL = re.compile(r'^`([^`]+)`(?:\s*·\s*`(\.[^`]+)`)?$')


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def read_output(path, column='hindi string'):
    """Return {key: string} from every table whose header has the column ('Hindi string' by default)."""
    words, col, column = {}, None, column.lower()
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            col = None
            continue
        row = cells(line)
        if any(c.lower() == column for c in row):
            col = [c.lower() for c in row].index(column)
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
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


def literals(s):
    """Every form the string may take in source, most likely first: a \\n written in OUTPUT.md is a line
    break (the \\n escape in source); taken as a backslash and an n, it is \\\\n in source."""
    forms = [literal(s.replace('\\n', '\n')), literal(s)]
    return list(dict.fromkeys(forms))


def paired(old, new):
    """[(old literal, new literal)] per source form, so a replacement keeps the form the source uses."""
    nl = lambda x: x.replace('\\n', '\n')
    return list(dict.fromkeys([(literal(nl(old)), literal(nl(new))), (literal(old), literal(new))]))


def load(repo, files):
    texts = {}
    for f in files:
        try:
            texts[f] = open(os.path.join(repo, f), encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            pass
    return texts


def count(texts, s, lit=None):
    """{file: hits} of the string in any of its source forms (or of one given literal)."""
    out = {}
    for form in ([lit] if lit else literals(s)):
        q = '"' + form + '"'
        for f, t in texts.items():
            if q in t:
                out[f] = out.get(f, 0) + t.count(q)
    return out


def pattern(lit):
    """A placeholder ({days_left}) also matches a filled-in value, as in a mock."""
    parts = re.split(r'(\{[^{}]+\})', lit)
    body = ''.join('(?:%s|[^"\\n]{1,40}?)' % re.escape(x) if i % 2 else re.escape(x)
                   for i, x in enumerate(parts))
    return re.compile('"' + body + '"')


def found(texts, s):
    if count(texts, s):
        return True
    if '{' not in s:
        return False
    return any(pattern(lit).search(t) for lit in literals(s) for t in texts.values())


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
                    for lo, ln in paired(o, n):
                        texts[f] = texts[f].replace('"' + lo + '"', '"' + ln + '"')
                done.append(f'APPLIED {", ".join(keys)} (same-meaning group, {total} places)')
            continue
        if total != 1:
            if not total and count(texts, n):
                done.append(f'ALREADY {k}')
                continue
            left.append(f'{k}: old string found {total} times')
            continue
        f = next(iter(hits))
        for lo, ln in paired(o, n):
            texts[f] = texts[f].replace('"' + lo + '"', '"' + ln + '"')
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


VALUE_AT = r'(\bto\s+|:\s*)'   # a string-table value: Kotlin `"k" to "<v>"`, JSON `"k": "<v>"`


def cmd_apply_from_keys(a):
    """apply --from-keys: the old side of each key is "⟦key⟧" or the key name as a string-table value (R-34, R-50)."""
    new = read_output(a.output)
    texts = load(a.repo, branch_files(a.repo, a.base))
    left, done = [], []
    for k, n in new.items():
        nl = '"' + literal(n.replace('\\n', '\n')) + '"'
        mark = '"⟦' + literal(k) + '⟧"'
        hits = {f: t.count(mark) for f, t in texts.items() if mark in t}
        if hits:
            for f in hits:
                texts[f] = texts[f].replace(mark, nl)
            done.append(f'APPLIED {k} (⟦{k}⟧, {sum(hits.values())} places)')
            continue
        val = re.compile(VALUE_AT + '"' + re.escape(literal(k)) + '"')
        hits = {f: len(val.findall(t)) for f, t in texts.items() if val.search(t)}
        total = sum(hits.values())
        if total == 1:
            f = next(iter(hits))
            texts[f] = val.sub(lambda m: m.group(1) + nl, texts[f])
            done.append(f'APPLIED {k} in {f}')
        elif not total and found(texts, n):
            done.append(f'ALREADY {k}')
        else:
            left.append(f'{k}: key name found {total} times as a string-table value (write the literal as "⟦{k}⟧")')
    if not a.dry_run:
        for f, t in texts.items():
            p = os.path.join(a.repo, f)
            if open(p, encoding='utf-8').read() != t:
                open(p, 'w', encoding='utf-8').write(t)
    for line in done:
        print(line)
    for line in left:
        print('FOR UI-BUILDER ' + line)
    print(f'words apply --from-keys: {len(new)} keys, {len(done)} placed, {len(left)} for ui-builder'
          + (' (dry run)' if a.dry_run else ''))
    return 1 if left else 0


PLACEHOLDER = re.compile(r'\{[^{}\n]+\}')


def cmd_placeholders(a):
    """Every {placeholder} OUTPUT.md's strings hold, and each one left raw in a capture dump or text (R-36)."""
    words = read_output(a.output, a.column)
    where = {}
    for k, s in words.items():
        for ph in PLACEHOLDER.findall(s):
            where.setdefault(ph, []).append(k)
    for ph, ks in sorted(where.items()):
        print(f'PLACEHOLDER {ph}: {len(ks)} key(s): ' + ', '.join(ks[:8]) + (' …' if len(ks) > 8 else ''))
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs)
        else:
            files.append(p)
    raw = 0
    for f in files:
        try:
            lines = open(f, encoding='utf-8').read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(lines, 1):
            for ph in where:
                if ph in line:
                    raw += 1
                    print(f'RAW {ph} in {f}:{i} (keys {", ".join(where[ph][:4])}): nothing filled it')
    print(f'placeholders: {len(where)} in {os.path.basename(a.output)}; {len(files)} file(s) read, {raw} left raw'
          + (' — FAIL' if raw else (' — PASS' if files else '')))
    return 1 if raw else 0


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


def quote_shipped(a):
    """quote without OUTPUT.md: each text as today's app (the base commit) holds it, with file:line."""
    bad = 0
    for text in a.keys:
        hits = []
        for lit in literals(text):
            out = subprocess.run(['git', '-C', a.repo, 'grep', '-n', '-F', '"' + lit + '"', a.base, '--'],
                                 capture_output=True, text=True).stdout
            hits += [l.split(':', 3) for l in out.splitlines()]
        print(f'"{text}"' + ('' if hits else '  NOT IN THE APP at the base commit (find it with `uses`)'))
        for parts in hits[:12]:
            print(f'  {parts[1]}:{parts[2]}' if len(parts) >= 3 else f'  {parts}')
        bad += not hits
    print('quote: ' + ('PASS, quote these words as they are (shipped today)' if not bad else f'FAIL ({bad})'))
    return 1 if bad else 0


def cmd_quote(a):
    import fnmatch
    if not a.output:
        return quote_shipped(a)
    words = read_output(a.output, a.column)
    texts = load(a.repo, branch_files(a.repo, a.base)) if a.repo else None
    bad = 0
    for want in a.keys:
        keys = [k for k in words if fnmatch.fnmatchcase(k, want)] if '*' in want else ([want] if want in words else [])
        if not keys:
            print(f'UNKNOWN {want}: no such key in {os.path.basename(a.output)}')
            bad += 1
        for k in keys:
            miss = texts is not None and not found(texts, words[k])
            print(f'{k}: "{words[k]}"' + ('  NOT IN THE APP' if miss else ''))
            bad += miss
    print('quote: ' + ('PASS, quote these words as they are' if not bad else f'FAIL ({bad})'))
    return 1 if bad else 0


SAME_NOTE = re.compile(r'same (?:string|words?) as|same meaning|same-meaning', re.I)


def read_rows(path):
    """Every table row with a key first cell: (key, {column name: cell})."""
    rows, head = [], None
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            head = None
            continue
        row = cells(line)
        if set(''.join(row)) <= set('-: '):
            continue
        m = KEY_CELL.match(row[0])
        if not m:
            if not any(c.startswith('`') for c in row):
                head = [c.lower() for c in row]
            continue
        if head:
            rows.append((m.group(1) + (m.group(2) or ''), dict(zip(head, row))))
    return rows


def groups_of(output, slot_map=None):
    """Same-meaning groups: list of (why, [keys])."""
    rows = read_rows(output)
    keys = {k for k, _ in rows}
    groups = {}
    for k, r in rows:
        meaning = re.sub(r'[^\w ]', '', r.get('english meaning', '').lower()).strip()
        meaning = re.sub(r'\s+', ' ', meaning)
        if meaning:
            groups.setdefault(('same English meaning', meaning), set()).add(k)
        notes = ' '.join(v for c, v in r.items() if c in ('notes', 'context'))
        for part in re.split(r'[·;]', notes):
            if SAME_NOTE.search(part):
                named = {x for x in re.findall(r'`\.?([^`\s]+)`', part)}
                named = {x for x in keys if any(x == n or x.endswith('.' + n) for n in named)} - {k}
                if named:
                    groups.setdefault(('a note says same meaning', k), {k}).update(named)
    if slot_map:
        for line in open(slot_map, encoding='utf-8'):
            m = re.match(r'^\W*same[- ]meaning group\s+([^:]+):(.*)$', line.strip(), re.I)
            if m:
                groups.setdefault(('slot map group', m.group(1).strip()), set()).update(
                    x for x in re.findall(r'`([^`]+)`', m.group(2)) if x in keys)
        head, col = None, None
        for line in open(slot_map, encoding='utf-8'):
            if not line.startswith('|'):
                head = col = None
                continue
            row = cells(line)
            low = [c.lower() for c in row]
            g = next((i for i, c in enumerate(low) if 'same meaning' in c or 'same-meaning' in c or c == 'group'), None)
            if g is not None and not any(c.startswith('`') for c in row):
                col = g
                continue
            if col is None or set(''.join(row)) <= set('-: ') or col >= len(row):
                continue
            name = row[col].strip('` ')
            if name and name not in ('—', '-', 'n/a', 'N/A'):
                for x in re.findall(r'`([^`]+)`', ' | '.join(row[:col] + row[col + 1:])):
                    if x in keys:
                        groups.setdefault(('slot map group', name), set()).add(x)
    out, seen = [], set()
    for (why, name), ks in groups.items():
        ks = tuple(sorted(ks))
        if len(ks) > 1 and ks not in seen:
            seen.add(ks)
            out.append((why, list(ks)))
    return out


def cmd_same(a):
    words = read_output(a.output, a.column)
    bad = 0
    groups = groups_of(a.output, a.slot_map)
    notes = {k: ' '.join(r.values()) for k, r in read_rows(a.output)}
    for why, ks in groups:
        strings = sorted({words[k] for k in ks if k in words}, key=len)
        # one line that holds the other whole (a short title and its longer note) uses the same words
        if len(strings) < 2 or all(x in strings[-1] for x in strings):
            continue
        listed = '; '.join(f'{k} "{words.get(k, "")}"' for k in ks)
        if any(re.search(r'differs? on purpose', notes.get(k, ''), re.I) for k in ks):
            print(f'KEPT ON PURPOSE ({why}): {listed}')
            continue
        bad += 1
        print(f'DIFFERENT WORDS ({why}): {listed}')
    print(f'same: {len(groups)} same-meaning groups, {bad} with different words' + (' — PASS' if not bad else ' — FAIL'))
    return 1 if bad else 0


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
            s.add_argument('--old', help='the OUTPUT.md the app was built with (or --from-keys)')
            s.add_argument('--from-keys', action='store_true',
                           help='first insertion: the old string is "⟦key⟧" or the key name as a string-table value')
            s.add_argument('--dry-run', action='store_true')
    q = sub.add_parser('quote')
    q.add_argument('--output', help="copy's OUTPUT.md; without it, quote shipped strings by text (needs --repo --base)")
    q.add_argument('--column', default='hindi string')
    q.add_argument('--repo')
    q.add_argument('--base')
    q.add_argument('keys', nargs='+')
    h = sub.add_parser('placeholders')
    h.add_argument('--output', required=True)
    h.add_argument('--column', default='hindi string')
    h.add_argument('paths', nargs='*', help='capture dumps or texts (a folder is read whole) to search for raw placeholders')
    m = sub.add_parser('same')
    m.add_argument('--output', required=True)
    m.add_argument('--slot-map')
    m.add_argument('--column', default='hindi string')
    a = p.parse_args(argv)
    if a.cmd == 'apply' and bool(a.old) == bool(a.from_keys):
        p.error('apply needs --old OLD_OUTPUT.md, or --from-keys for a first insertion (not both)')
    if a.cmd == 'apply' and a.from_keys:
        return cmd_apply_from_keys(a)
    if a.cmd == 'quote' and bool(a.repo) != bool(a.base):
        p.error('quote: --repo and --base go together')
    if a.cmd == 'quote' and not a.output and not a.repo:
        p.error('quote needs --output OUTPUT.md (copy\'s words), or --repo and --base to quote shipped strings by text '
                '(before copy has run; `uses` finds them by a word)')
    return {'check': cmd_check, 'apply': cmd_apply, 'uses': cmd_uses, 'quote': cmd_quote, 'same': cmd_same,
            'placeholders': cmd_placeholders}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
