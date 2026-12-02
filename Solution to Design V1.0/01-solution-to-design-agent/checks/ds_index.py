#!/usr/bin/env python3
"""Write the design-system index a run's components lane (F3, E3) reads first.

    python3 ds_index.py <out.md> [<design-system skills dir>]

The copied design system is about 30 files and 16,000 lines. The components lane
(ui-elements-agent) must cite the exact skill and section behind every choice, and
spent most of F3's 1 h 42 m of the first run finding them. This script writes a table
of contents of the copy: every file with its line count, every heading and every
table with the line it starts on. It restates no rule and makes no choice, so
nothing is lost: the lane uses it to open the right sections (Read with offset and
limit) and still quotes the skill itself.

The default directory is this folder's copy, the one both sides' components lanes
read: csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # Solution to Design V1.0/
DEFAULT = ROOT / 'csp-design-builder' / '02-implementation-design-agent' / 'skills' / 'wiom-design-system' / 'skills'


def index_file(path):
    """Return (line count, entries) for one Markdown file; entries are (line, kind, text)."""
    lines = path.read_text(encoding='utf-8').splitlines()
    entries, fence, in_table = [], False, False
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith('```'):
            fence = not fence
            in_table = False
            continue
        if fence:
            continue
        if s.startswith('#'):
            level = len(s) - len(s.lstrip('#'))
            if 1 <= level <= 4 and s[level:level + 1] == ' ':
                entries.append((n, 'h' + str(level), s[level + 1:].strip()))
            in_table = False
        elif s.startswith('|'):
            if not in_table:
                cells = [c.strip() for c in s.strip('|').split('|')]
                entries.append((n, 'table', ' | '.join(c for c in cells if c)[:120]))
            in_table = True
        else:
            in_table = False
    return len(lines), entries


def build(ds_dir):
    files = sorted(p for p in ds_dir.rglob('*.md') if p.is_file())
    total = 0
    body = []
    for p in files:
        count, entries = index_file(p)
        total += count
        rel = p.relative_to(ROOT) if p.is_relative_to(ROOT) else p
        body.append(f'### `{rel}` ({count} lines)')
        body.append('')
        for n, kind, text in entries:
            if kind == 'table':
                body.append(f'- L{n} · table: {text}')
            else:
                indent = '  ' * (int(kind[1]) - 1)
                body.append(f'- L{n} · {indent}{text}')
        body.append('')
    head = [
        '# Design-system index',
        '> **In plain words** · A table of contents of the design system, so the agent can find the right part quickly.',
        '> - **What you need to do:** nothing. This is the agent\'s working file.',
        '',
        f'Source: `{ds_dir.relative_to(ROOT) if ds_dir.is_relative_to(ROOT) else ds_dir}` · {len(files)} files · {total} lines.',
        'A table of contents only: every heading and every table with the line it starts on. It restates no rule.',
        'Open the sections a slot needs (Read with offset and limit) and cite the skill itself, never this file.',
        '',
    ]
    return '\n'.join(head + body) + '\n', len(files), total


def main(argv):
    if not argv or len(argv) > 2 or any(a.startswith('-') for a in argv):
        print(__doc__.strip().splitlines()[2].strip())
        return 2
    out = Path(argv[0])
    ds_dir = Path(argv[1]).resolve() if len(argv) == 2 else DEFAULT
    if not ds_dir.is_dir():
        print(f'ds_index: FAIL — no such directory: {ds_dir}')
        return 1
    text, nfiles, nlines = build(ds_dir)
    if nfiles == 0:
        print(f'ds_index: FAIL — no Markdown files under {ds_dir}')
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding='utf-8')
    print(f'ds_index: PASS — {nfiles} files, {nlines} lines indexed → {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
