#!/usr/bin/env python3
"""Check a PRD's behaviour grid against its map. Usage: check_grid.py <run-folder>

Fails when: a new behaviour (N) does not meet some map state, event or call in
a grid row or a "does not meet" line; a row has an empty cell, a bad Kind, or
is core-path with no Test; IDs repeat; a row or line names an unknown ID.
"""
import re, sys, pathlib

def tables(text, heading):
    m = re.search(r'^## ' + re.escape(heading) + r'\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m: return None
    rows = []
    for line in m.group(1).splitlines():
        if line.strip().startswith('|'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if all(re.fullmatch(r':?-+:?', c) for c in cells): continue
            rows.append(cells)
    return [r for r in rows[1:] if r[0] != rows[0][0]] if rows else []  # sub-tables may repeat the header

def ids(cell, pat):
    out = set()
    for a, lo, hi in re.findall(r'\b(' + pat + r')(\d+)\s*(?:-|to)\s*(?:' + pat + r')?(\d+)\b', cell):
        out |= {f'{a}{i}' for i in range(int(lo), int(hi) + 1)}
    out |= {a + n for a, n in re.findall(r'\b(' + pat + r')(\d+)\b', cell)}
    return out

def main(folder):
    f = pathlib.Path(folder); errs = []
    mp = (f / 'map.md').read_text(); prd = (f / 'prd.md').read_text()
    map_ids = set(re.findall(r'^\|\s*(M-[SECUK]\d+)\s*\|', mp, re.M))
    must = {i for i in map_ids if i[2] in 'SEC'}
    if not must: errs.append('map.md has no M-S, M-E or M-C items')
    nb = tables(prd, 'New behaviours'); grid = tables(prd, 'Behaviour grid'); dnm = tables(prd, 'Does not meet') or []
    if nb is None or grid is None:
        print('FAIL: prd.md needs "## New behaviours" and "## Behaviour grid"'); return 1
    ns = [r[0] for r in nb if re.fullmatch(r'N\d+', r[0])]
    if len(ns) != len(set(ns)): errs.append('repeated N id')
    covered = {n: set() for n in ns}; seen = set(); core_no_test = 0
    for r in grid:
        if len(r) < 11: errs.append(f'row {r[0]}: needs 11 cells, has {len(r)}'); continue
        g, n, meets, kind, core, test = r[0], r[1], r[2], r[8], r[9].lower(), r[10]
        if g in seen: errs.append(f'{g}: repeated id')
        seen.add(g)
        for i, c in enumerate(r[:10]):
            if not c: errs.append(f'{g}: empty cell {i + 1}')
        if not re.match(r'(new|today|never|decision)\b', kind): errs.append(f'{g}: Kind "{kind}"')
        if re.match(r'decision\b.*open', kind): errs.append(f'{g}: open owner decision (allowed only if listed on the Gate 2 page)')
        if core not in ('yes', 'no'): errs.append(f'{g}: Core must be yes or no')
        if core == 'yes' and len(test) < 10: core_no_test += 1; errs.append(f'{g}: core-path row with no Test')
        row_ns = ids(n, 'N'); row_ms = ids(meets, r'M-[SECUK]')
        for x in row_ns - set(ns): errs.append(f'{g}: unknown {x}')
        for x in row_ms - map_ids: errs.append(f'{g}: unknown {x}')
        if not row_ms and 'main' not in meets.lower(): errs.append(f'{g}: Meets names no map item')
        for x in row_ns & set(ns): covered[x] |= row_ms
    unch = tables(prd, 'Unchanged') or []
    for r in unch + dnm:
        if len(r) < 3: continue
        if len(r[2]) < 15: errs.append(f'line {r[0]} {r[1]}: no reason or behaviour stated')
        for x in ids(r[0], 'N') - set(ns): errs.append(f'line {r[0]} {r[1]}: unknown {x}')
        for x in ids(r[1], r'M-[SECUK]') - map_ids: errs.append(f'line {r[0]} {r[1]}: unknown {x}')
        for x in ids(r[0], 'N') & set(ns): covered[x] |= ids(r[1], r'M-[SECUK]')
    for n in ns:
        miss = sorted(must - covered[n], key=lambda s: (s[2], int(s[3:])))
        if miss: errs.append(f'{n}: no row or does-not-meet line for {", ".join(miss)}')
    words = len(prd.split())
    print(f'map items {len(map_ids)} (must cover {len(must)}) · new behaviours {len(ns)} · rows {len(grid)} · unchanged lines {len(unch)} · does-not-meet lines {len(dnm)} · PRD words {words}')
    if len(grid) > 40 and len(ns) <= 3: print(f'NOTE: {len(grid)} rows for {len(ns)} new behaviours; aim for about 40 by grouping map items that share an outcome')
    opens = [e for e in errs if 'open owner decision' in e]
    hard = [e for e in errs if e not in opens]
    for e in errs: print(('NOTE: ' if e in opens else 'FAIL: ') + e)
    print('PASS' if not hard else f'{len(hard)} failures')
    return 1 if hard else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
