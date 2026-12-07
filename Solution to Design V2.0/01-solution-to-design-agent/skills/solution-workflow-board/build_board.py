#!/usr/bin/env python3
"""Build SOLUTION_WORKFLOW.html from a run's files, then check the page against them.

    python3 build_board.py <run_dir> [--out <run_dir>/SOLUTION_WORKFLOW.html] [--now "YYYY-MM-DD HH:MM"]

Reads <run_dir>/SOLUTION_WORKFLOW.md (required), WORKFLOW_CRITIQUE.md, PRD_TRACE.md and
MISSION_NOTEBOOK.md (each optional: a missing one shows "Not written yet" and raises WB-MISSING-INPUT),
and fills template.html beside this file. Python stdlib only.

Parsing is by structure, not heading wording: workflow sections by their section number (the "§n"
token, or a leading "n." number), falling back to what the section holds (a table whose first column
is CC-/S-/PRD- ids, a "### HF-" block, a "### DD-" block, a stateDiagram). Tables are read by their
header names, falling back to column position. Anything a section holds that has no slot in the
template (notes, extra tables, extra fields) is quoted below that block, never dropped.

The page opens with the Review brief (workflow §0: ten plain-words parts, screens shown where the md
references images, decisions as cards); every technical section follows inside the folded "Details for the
team". Images are embedded as data: URIs, so the page is one self-contained file.

Self-check: the written page is parsed with html.parser and compared, table by table and cell by
cell, with the source tables; every HF- flow, DD- decision (and its options), mermaid block, step,
builder-owned flag, critique table row and app-facing PRD_TRACE.md row must be on the page. Each miss
is printed as "MISS: ..."; exit 1 when there is any.
"""
import argparse
import base64
import datetime
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / 'template.html'
WF, CR, TR, NB = 'SOLUTION_WORKFLOW.md', 'WORKFLOW_CRITIQUE.md', 'PRD_TRACE.md', 'MISSION_NOTEBOOK.md'
USER_APPS = {'csp', 'customer', 'technician'}
VERDICTS = ('PASS', 'PUSHBACK', 'BLOCK')


# ---------------------------------------------------------------- markdown

def split_cells(line):
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|') and not s.endswith('\\|'):
        s = s[:-1]
    return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', s)]


def is_sep(cells):
    return bool(cells) and all(re.fullmatch(r':?-{2,}:?', c) for c in cells)


LIST_RE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
FENCE_RE = re.compile(r'^\s*(```+|~~~+)\s*([\w-]*)')


def md_blocks(text):
    """Blocks: ('code', lang, body) ('table', header|None, rows) ('quote', blocks) ('heading', level, text)
    ('list', ordered, [items]) ('para', [lines]). A run of table rows with no header row, right after a
    table of the same width, continues that table (a blank line inside a table)."""
    lines = (text or '').split('\n')
    out, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        m = FENCE_RE.match(ln)
        if m:
            fence, lang, body = m.group(1), m.group(2), []
            i += 1
            while i < n and not lines[i].strip().startswith(fence[:3]):
                body.append(lines[i])
                i += 1
            i += 1
            out.append(('code', lang, '\n'.join(body)))
            continue
        if ln.lstrip().startswith('|'):
            rows = []
            while i < n and lines[i].lstrip().startswith('|'):
                rows.append(split_cells(lines[i]))
                i += 1
            if len(rows) >= 2 and is_sep(rows[1]):
                out.append(['table', rows[0], [r for r in rows[2:] if not is_sep(r)]])
            else:
                body = [r for r in rows if not is_sep(r)]
                last = next((b for b in reversed(out) if b[0] == 'table'), None)
                if out and out[-1] is last and last[1] and all(len(r) == len(last[1]) for r in body):
                    last[2].extend(body)
                else:
                    out.append(['table', None, body])
            continue
        if ln.startswith('>'):
            q = []
            while i < n and lines[i].startswith('>'):
                q.append(re.sub(r'^>\s?', '', lines[i]))
                i += 1
            out.append(('quote', md_blocks('\n'.join(q))))
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', ln)
        if m:
            out.append(('heading', len(m.group(1)), m.group(2).strip()))
            i += 1
            continue
        m = LIST_RE.match(ln)
        if m:
            ordered = m.group(2)[0].isdigit()
            items = []
            while i < n:
                mm = LIST_RE.match(lines[i])
                if mm and mm.group(2)[0].isdigit() == ordered:
                    items.append(mm.group(3))
                elif mm:
                    break
                elif lines[i].startswith((' ', '\t')) and lines[i].strip() and items:
                    items[-1] += ' ' + lines[i].strip()
                else:
                    break
                i += 1
            out.append(('list', ordered, items))
            continue
        para = []
        while i < n and lines[i].strip() and not (FENCE_RE.match(lines[i]) or lines[i].lstrip().startswith('|')
                                                   or lines[i].startswith('>') or LIST_RE.match(lines[i])
                                                   or re.match(r'^#{1,6}\s', lines[i])):
            para.append(lines[i])
            i += 1
        out.append(('para', para))
    return [tuple(b) if isinstance(b, list) else b for b in out]


IMG_MD = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)\)')
LINK_MD = re.compile(r'(?<!!)\[([^\]]+)\]\(([^)\s]+)\)')
IMAGE_ONLY = re.compile(r'^\s*(?:!\[[^\]]*\]\([^)\s]+\)\s*)+$')


def _img(m):
    alt, src = m.group(1), m.group(2)
    a = html.escape(html.unescape(alt), quote=True)
    cap = f'<span class="cap">{alt}</span>' if alt else ''
    return f'<span class="shot"><img alt="{a}" src="{src}" data-img="{src}" loading="lazy">{cap}</span>'


def inline(s):
    """Escape, then `code`, ![image](path), [link](url), bare https URLs, **bold** and *italic*."""
    out = []
    for k, part in enumerate(re.split(r'(`[^`]*`)', s or '')):
        if k % 2:
            out.append('<code>' + html.escape(part[1:-1], quote=False) + '</code>')
            continue
        t = html.escape(part, quote=False).replace('"', '&quot;')
        t = IMG_MD.sub(_img, t)
        t = LINK_MD.sub(r'<a href="\2">\1</a>', t)
        t = re.sub(r'(?<![="\w/>])(https?://[^\s<]+[^\s<.,;:)])', r'<a href="\1">\1</a>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'(?<![*\w])\*(?![\s*])([^*]+?)(?<![\s*])\*(?![*\w])', r'<i>\1</i>', t)
        out.append(t)
    return ''.join(out)


def esc(s):
    return html.escape(s or '', quote=True)


def render_blocks(blocks, src=None):
    o = []
    for b in blocks:
        kind = b[0]
        if kind == 'code':
            if b[1].lower() == 'mermaid':
                o.append(f'<pre class="mermaid" data-from="{esc(src or "")}">{html.escape(b[2].strip(), quote=False)}</pre>')
            else:
                o.append(f'<pre><code>{html.escape(b[2], quote=False)}</code></pre>')
        elif kind == 'table':
            o.append(render_table(b[1], b[2]))
        elif kind == 'quote':
            o.append('<blockquote>' + render_blocks(b[1], src) + '</blockquote>')
        elif kind == 'heading':
            lvl = min(6, max(3, b[1] + 1))
            o.append(f'<h{lvl}>{inline(b[2])}</h{lvl}>')
        elif kind == 'list':
            tag = 'ol' if b[1] else 'ul'
            o.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in b[2]) + f'</{tag}>')
        elif kind == 'para':
            shots = all(IMAGE_ONLY.match(x) for x in b[1])
            o.append(('<p class="shots">' if shots else '<p>') + ('' if shots else '<br>').join(inline(x) for x in b[1]) + '</p>')
    return '\n'.join(o)


def render_table(header, rows):
    width = max([len(header or [])] + [len(r) for r in rows])
    o = ['<div class="tbl"><table>']
    if header:
        o.append('<thead><tr>' + ''.join(f'<th>{inline(h)}</th>' for h in header) + '</tr></thead>')
    o.append('<tbody>')
    for r in rows:
        r = r + [''] * (width - len(r))
        o.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)


def h_clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'\*\*|`', '', s or '')).strip().lower()


def split_sections(text):
    """(preamble, [(heading, body)]) on '## ' headings."""
    parts = re.split(r'^## +(.*)$', text, flags=re.M)
    return parts[0], [(parts[k].strip(), parts[k + 1]) for k in range(1, len(parts), 2)]


def sec_token(heading):
    m = re.search(r'§\s*([0-9]+[a-z]?|[A-Z])\b', heading)
    if m:
        return '§' + m.group(1)
    m = re.match(r'^\s*([0-9]+)[.):]\s', heading)
    return '§' + m.group(1) if m else None


def first_col_ids(body, prefix):
    for b in md_blocks(body):
        if b[0] == 'table' and b[2] and re.fullmatch(prefix + r'\d+', h_clean(b[2][0][0]).upper()):
            return True
    return False


def workflow_sections(text):
    """{'§n': (heading, body)} plus [(heading, body)] of unnumbered sections, in file order."""
    _pre, secs = split_sections(text)
    found, loose = {}, []
    for heading, body in secs:
        tok = sec_token(heading)
        if tok and tok not in found:
            found[tok] = (heading, body)
        else:
            loose.append((heading, body))
    guesses = [('§3', lambda b: re.search(r'^### +HF-\d+', b, re.M)),
               ('§6', lambda b: re.search(r'^### +DD-\d+', b, re.M)),
               ('§4', lambda b: first_col_ids(b, 'CC-')),
               ('§5', lambda b: first_col_ids(b, 'S-')),
               ('§7', lambda b: first_col_ids(b, 'PRD-')),
               ('§2', lambda b: 'stateDiagram' in b),
               ('§8', lambda b: any(x[0] == 'table' and x[1] and 'covered' in h_clean(' '.join(x[1]))
                                    for x in md_blocks(b)))]
    still = []
    for heading, body in loose:
        for tok, test in guesses:
            if tok not in found and test(body):
                found[tok] = (heading, body)
                break
        else:
            still.append((heading, body))
    return found, still


def h3_blocks(body, id_prefix):
    """(preamble, [(id, title, block_body)], others) for '### ' blocks; others are non-matching ### blocks."""
    parts = re.split(r'^### +(.*)$', body, flags=re.M)
    items, others = [], []
    for k in range(1, len(parts), 2):
        m = re.match(rf'({id_prefix}-\d+)\b\s*[·:.\-—]*\s*(.*)$', parts[k].strip())
        if m:
            items.append((m.group(1), m.group(2).strip(), parts[k + 1]))
        else:
            others.append((parts[k].strip(), parts[k + 1]))
    return parts[0], items, others


def header_fields(pre):
    """Key: value pairs from the header lines (segments split on ' · ')."""
    f = {}
    for ln in pre.split('\n'):
        for seg in re.split(r'\s+·\s+', ln):
            m = re.match(r'^\s*([A-Za-z][A-Za-z ]{1,30}):\s*(.+)$', seg)
            if m and m.group(1).strip().lower() not in f:
                f[m.group(1).strip().lower()] = m.group(2).strip()
    return f


# ---------------------------------------------------------------- the Review brief (§0)

BRIEF_PARTS = [('problem', 'The problem'), ('objective', 'The objective'), ('customer', 'Who the customer is'),
               ('jobs', 'Jobs to be done'), ('journey-today', "Today's journey"), ('journey-new', 'The new journey'),
               ('helps', 'How it helps'), ('decisions', 'Decisions for you'), ('risks', 'Risks and open items'),
               ('links', 'Links')]


def brief_key(heading):
    h = re.sub(r'^\s*\d+[.)]\s*', '', h_clean(heading)).replace('\u2019', "'").rstrip(':. ')
    return next((k for k, name in BRIEF_PARTS if h == name.lower() or h.startswith(name.lower() + ' ')), None)


ASK_HEAD = re.compile(r'^\s*\*\*(\d+)\.\s*(.+?)\*\*\s*$')
ASK_OPT = re.compile(r'^\s*(?:[-*]\s+)?\*\*([A-Z])[.)]\*\*\s*(.*)$')
ASK_WHY = re.compile(r'^\s*(?:[-*]\s+)?[*_]{0,2}Why\s+([A-Z])\s*:\s*[*_]{0,2}\s*(.*)$')
ASK_END = re.compile(r'^\s*(#{1,6}\s|\*\*[^*]+\*\*\s*:?\s*$|Decided already\b)', re.I)


def ask_segments(text):
    """[('md', text) | ('ask', {n, title, pre, opts, why, post})], in file order. A question is a bold
    "**n. ...**" line with "**A.**" option lines under it (the same rule as s2dcheck.py asks)."""
    segs, md, cur = [], [], None

    def close():
        nonlocal cur
        if cur is not None:
            if cur['opts']:
                segs.append(('ask', cur))
            else:
                md.extend(cur['raw'])
            cur = None

    def flush_md():
        if md:
            segs.append(('md', '\n'.join(md)))
            md.clear()
    for ln in (text or '').split('\n'):
        m = ASK_HEAD.match(ln)
        if m and not ASK_OPT.match(ln):
            close()
            flush_md()
            cur = {'n': m.group(1), 'title': m.group(2), 'pre': [], 'opts': [], 'why': [], 'post': [], 'raw': [ln]}
            continue
        if cur is None:
            md.append(ln)
            continue
        mo, mw = ASK_OPT.match(ln), ASK_WHY.match(ln)
        if mo:
            cur['opts'].append((mo.group(1), mo.group(2)))
        elif mw:
            cur['why'].append((mw.group(1), mw.group(2)))
        elif ASK_END.match(ln):
            close()
            flush_md()
            md.append(ln)
            continue
        else:
            (cur['post'] if cur['opts'] else cur['pre']).append(ln)
        cur['raw'].append(ln)
    close()
    flush_md()
    return segs


# ---------------------------------------------------------------- template filling

MARK = re.compile(r'<!-- *(/?)(REPEAT|OPTIONAL)\b[^>]*-->')


def _close(frag, start, kind):
    depth = 1
    for m in MARK.finditer(frag, start):
        if m.group(2) != kind:
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m
    raise ValueError(f'template: unclosed {kind}')


def subst(text, ctx):
    return re.sub(r'\{\{([A-Z0-9_]+)\}\}', lambda m: str(ctx[m.group(1)]) if m.group(1) in ctx else m.group(0), text)


def fill(frag, ctx, its=None):
    """Fill placeholders; each REPEAT takes the next list from ctx['_repeats'] (one ctx per row);
    each OPTIONAL the next entry of ctx['_optional']: falsy deletes, True keeps, a str replaces."""
    if its is None:
        its = (iter(ctx.get('_repeats', [])), iter(ctx.get('_optional', [])))
    out, i = [], 0
    while True:
        m = MARK.search(frag, i)
        if not m or m.group(1):
            out.append(subst(frag[i:], ctx))
            break
        out.append(subst(frag[i:m.start()], ctx))
        end = _close(frag, m.end(), m.group(2))
        inner = frag[m.end():end.start()]
        if m.group(2) == 'REPEAT':
            out.append(''.join(fill(inner, row) for row in next(its[0], [])))
        else:
            opt = next(its[1], None)
            if opt is True:
                out.append(fill(inner, ctx, its))
            elif isinstance(opt, str):
                out.append(opt)
        i = end.end()
    return ''.join(out)


def insert_extra(frag, pre='', post=''):
    """pre right after the first </h2> or </h3>; post before the last </details> or closing tag."""
    if pre:
        m = re.search(r'</h[23]>|</summary>', frag) or re.search(r'>', frag)
        k = m.end() if m else 0
        frag = frag[:k] + '\n' + pre + frag[k:]
    if post:
        k = frag.rfind('</details>')
        if k < 0:
            k = max(frag.rfind('</section>'), frag.rfind('</div>'))
        frag = frag[:k] + post + '\n' + frag[k:]
    return frag


def map_columns(header, spec):
    """spec: [(placeholder, [keywords])]. -> ({placeholder: source index}, [unmapped source indexes])."""
    hs = [h_clean(h) for h in (header or [])]
    used, got = set(), {}
    for pos, (ph, keys) in enumerate(spec):
        for j, h in enumerate(hs):
            if j not in used and any(k in h for k in keys):
                got[ph] = j
                used.add(j)
                break
    for pos, (ph, _keys) in enumerate(spec):
        if ph not in got and pos < max(len(hs), 1) and pos not in used:
            got[ph] = pos
            used.add(pos)
    width = len(hs)
    return got, [j for j in range(width) if j not in used]


def add_columns(frag, header, extra_idx):
    if not extra_idx:
        return frag
    th = ''.join(f'<th>{inline(header[j])}</th>' for j in extra_idx)
    return frag.replace('</tr></thead>', th + '</tr></thead>', 1)


def row_ctx(row, colmap, extra_idx, wrap_td=True):
    ctx = {ph: inline(row[j]) if j < len(row) else '' for ph, j in colmap.items()}
    ctx['_tail'] = ''.join(f'<td>{inline(row[j]) if j < len(row) else ""}</td>' for j in extra_idx)
    return ctx


def fill_rows(snippet, rows_ctx):
    """Fill a one-row snippet per row, adding extra cells before </tr>."""
    out = []
    for c in rows_ctx:
        r = fill(snippet, c)
        if c.get('_tail'):
            k = r.rfind('</tr>')
            r = r[:k] + c['_tail'] + r[k:]
        out.append(r)
    return ''.join(out)


def replace_repeat(frag, k, html_rows):
    """Replace the k-th top-level REPEAT block of frag with ready html."""
    i, seen = 0, 0
    while True:
        m = MARK.search(frag, i)
        if not m:
            raise ValueError('template: REPEAT not found')
        end = _close(frag, m.end(), m.group(2))
        if m.group(2) == 'REPEAT' and not m.group(1):
            if seen == k:
                return frag[:m.start()] + html_rows + frag[end.end():], frag[m.end():end.start()]
            seen += 1
        i = end.end()


def repeat_snippet(frag, k=0):
    return replace_repeat(frag, k, '')[1]


# ---------------------------------------------------------------- build

class Board:
    def __init__(self, run, now=None):
        self.run = Path(run)
        self.now = now or datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
        self.flags = []          # WB- flags raised while building
        self.expect = []         # what the self-check must find
        self.counts = {}

    def read(self, name):
        p = self.run / name
        return p.read_text(encoding='utf-8') if p.is_file() else None

    def missing(self, what):
        self.flags.append(f'WB-MISSING-INPUT {what}')
        return f'<p class="gap">Not written yet: <code>{esc(what)}</code></p>'

    # -- expectations
    def expect_table(self, scope, header, rows, by_id=False):
        self.expect.append(('table', scope, header, rows, by_id))

    def build(self):
        tpl = TEMPLATE.read_text(encoding='utf-8')
        wf = self.read(WF)
        if wf is None:
            raise SystemExit(f'no {WF} in {self.run}')
        self.wf = wf
        self.cr = self.read(CR)
        self.tr = self.read(TR)
        self.nb = self.read(NB) or ''
        self.pre, _ = split_sections(wf)
        self.secs, self.loose = workflow_sections(wf)
        self.hdr = header_fields(self.pre)
        self.status = self.hdr.get('status', '')
        if not self.status:
            self.flags.append('WB-MISSING-INPUT SOLUTION_WORKFLOW.md header Status line')

        out = tpl
        # sections first, each with its own context
        def do_section(m):
            whole = m.group(0)
            open_tag = re.match(r'<section\b[^>]*>', whole).group(0)
            src = re.search(r'data-src="([^"]*)"', open_tag).group(1)
            sid = re.search(r'\bid="([^"]*)"', open_tag)
            sid = sid.group(1) if sid else ''
            if sid == 'decide':
                return self.sec_decide(whole) + self.loose_sections()
            if src.startswith(CR):
                return self.sec_critic(whole)
            tok = re.search(r'§\S+', src)
            tok = tok.group(0) if tok else ''
            fn = {'§0': self.sec_brief, '§1': self.sec_table, '§2': self.sec_states, '§3': self.sec_flows,
                  '§4': self.sec_table, '§5': self.sec_screens, '§6': self.sec_dds, '§7': self.sec_table,
                  '§F': self.sec_flags, '§9': self.sec_table, '§8': self.sec_trace, '§10': self.sec_text}.get(tok)
            return fn(whole, tok) if fn else whole
        out = re.sub(r'<section\b[^>]*\bdata-src="[^"]*"[^>]*>.*?</section>', do_section, out, flags=re.S)
        # top-level OPTIONAL wrappers: keep what is inside (an empty inside means the section was dropped)
        out = re.sub(r'<!-- *OPTIONAL\b[^>]*-->\s*', '', out)
        out = re.sub(r'\s*<!-- */OPTIONAL *-->', '', out)
        out = self.fill_header(out)
        out = self.embed_images(out)
        self.html = out
        return out

    # -- header and footer
    def fill_header(self, out):
        prd = self.hdr.get('prd of record', '')
        mv = re.search(r'\bv\d+(?:\.\d+)*\b', prd)
        apps = self.hdr.get('apps', '')
        title = ''
        mf = re.match(r'(\S+\.md)', prd)
        if mf and (self.run / mf.group(1)).is_file():
            t = re.search(r'^# +(.+)$', (self.run / mf.group(1)).read_text(encoding='utf-8'), re.M)
            title = t.group(1).strip() if t else ''
        if not title:
            t = re.search(r'^# +(.+)$', self.wf, re.M)
            title = t.group(1).strip() if t else self.run.name
        ctx = {'PRD_TITLE': inline(title), 'STATUS_CLASS': 'ok' if self.status.upper().startswith('CONFIRMED') else 'draft',
               'WORKFLOW_STATUS': esc(self.status) or 'unknown', 'PRD_VERSION': esc(mv.group(0) if mv else prd or '?'),
               'APPS': esc(apps or '?'), 'BUILDER': esc(self.hdr.get('builder', '?')), 'SLUG': esc(self.run.name),
               'GENERATED_AT': esc(self.now)}
        out = subst(out, ctx)
        # the workflow's own plain-words block and its other header lines, quoted under the chips
        blocks = md_blocks(self.pre)
        quote = [b for b in blocks if b[0] == 'quote']
        rest = [b for b in blocks if b[0] not in ('quote', 'heading')]
        extra = ''
        if quote:
            extra += f'<div class="plain" data-src="{WF} plain words">' + render_blocks(quote) + '</div>'
        if rest:
            extra += (f'<details data-src="{WF} header"><summary>Sources</summary>' + render_blocks(rest)
                      + '</details>')
        return out.replace('</div>\n  <nav class="toc">', '</div>\n  ' + extra + '\n  <nav class="toc">', 1) if extra else out

    def loose_sections(self):
        o = []
        for heading, body in self.loose:
            if re.search(r'§\s*G\b', heading):
                continue
            src = f'{WF} ## {heading}'
            o.append(f'\n<section data-src="{esc(src)}">\n  <h2>{inline(heading)}</h2>\n'
                     + self.blocks_html(body, src) + '\n</section>')
        return ''.join(o)

    def blocks_html(self, body, src, skip=()):
        """Render blocks and record their tables for the check."""
        blocks = [b for b in md_blocks(body) if b not in skip]
        for b in blocks:
            if b[0] == 'table':
                self.expect_table(src, b[1], b[2])
        return render_blocks(blocks, src)

    def src_of(self, tok):
        return f'{WF} {tok}'

    def body(self, tok):
        return self.secs.get(tok, (None, None))[1]

    # -- the Review brief
    def sec_brief(self, whole, tok):
        body = self.body(tok)
        src = self.src_of(tok)
        if body is None:
            return whole.replace('{{BRIEF}}', self.missing(src + ' Review brief'))
        pieces = re.split(r'^### +(.*)$', body, flags=re.M)
        lead, parts, extra = pieces[0], {}, []
        for k in range(1, len(pieces), 2):
            key = brief_key(pieces[k])
            if key and key not in parts:
                parts[key] = (pieces[k], pieces[k + 1])
            else:
                extra.append((pieces[k], pieces[k + 1]))
        o = []
        if lead.strip():
            lb = md_blocks(lead)
            if len(lb) == 1 and lb[0][0] == 'para':
                o.append('<p class="lead">' + '<br>'.join(inline(x) for x in lb[0][1]) + '</p>')
            else:
                o.append(self.blocks_html(lead, src))
        if not parts:
            self.flags.append(f'WB-MISSING-INPUT {src} Review brief (the ten parts)')
            o.append(f'<p class="gap">The Review brief is not written yet: <code>{esc(src)}</code> has none of its ten '
                     'parts. The technical sections below are complete.</p>')
            return whole.replace('{{BRIEF}}', '\n'.join(o))
        o.append('<ul class="parts-nav">' + ''.join(f'<li><a href="#b-{k}">{i}. {esc(name)}</a></li>'
                                                   for i, (k, name) in enumerate(BRIEF_PARTS, 1)) + '</ul>')
        for i, (key, name) in enumerate(BRIEF_PARTS, 1):
            psrc = f'{src} {name}'
            if key not in parts:
                self.flags.append(f'WB-MISSING-INPUT {psrc}')
                inner = f'<p class="gap">Not written yet: <code>{esc(psrc)}</code></p>'
            else:
                self.expect.append(('brief_part', psrc))
                inner = self.brief_decisions(parts[key][1], psrc) if key == 'decisions' else self.blocks_html(parts[key][1], psrc)
                self.expect_images(parts[key][1])
            o.append(f'<div class="part" id="b-{key}" data-src="{esc(psrc)}"><h2><span class="num">{i}</span>'
                     f'{esc(name)}</h2>\n{inner}</div>')
        for h, b in extra:
            xsrc = f'{src} {h_clean(h)}'
            self.expect_images(b)
            o.append(f'<div class="part" data-src="{esc(xsrc)}"><h2>{inline(h)}</h2>\n{self.blocks_html(b, xsrc)}</div>')
        self.expect_images(lead)
        return whole.replace('{{BRIEF}}', '\n'.join(o))

    def brief_decisions(self, body, src):
        o = []
        for kind, x in ask_segments(body):
            if kind == 'md':
                o.append(self.blocks_html(x, src))
                continue
            sug = [k for k, t in x['opts'] if re.search(r'\(suggested\)', t, re.I)]
            lis = []
            for k, t in x['opts']:
                is_sug = re.search(r'\(suggested\)', t, re.I)
                t = re.sub(r'\s*\(suggested\)', '', t, flags=re.I)
                tag = ' <span class="tag">Suggested</span>' if is_sug else ''
                lis.append(f'<li class="opt{" sug" if is_sug else ""}" data-k="{k}"><b class="k">{k}.</b> {inline(t)}{tag}</li>')
            why = ''.join(f'<p class="why"><b>Why {k}:</b> {inline(t)}</p>' for k, t in x['why'])
            o.append(f'<div class="ask" data-ask="{esc(x["n"])}"><h3>{esc(x["n"])}. {inline(x["title"])}</h3>'
                     + self.blocks_html('\n'.join(x['pre']), src) + '<ul class="opts">' + ''.join(lis) + '</ul>'
                     + why + self.blocks_html('\n'.join(x['post']), src) + '</div>')
            self.expect.append(('ask', x['n'], len(x['opts']), sug[0] if len(sug) == 1 else None))
            if len(sug) != 1 or not x['why'] or x['why'][0][0] != sug[0]:
                self.flags.append(f'WB-ASK {src} question {x["n"]}: needs one "(suggested)" option and a matching '
                                  '"Why <letter>:" line (s2dcheck.py asks)')
        return '\n'.join(o)

    def expect_images(self, text):
        for m in IMG_MD.finditer(text or ''):
            if not m.group(2).startswith(('http://', 'https://', 'data:')):
                self.expect.append(('img', m.group(2)))

    IMG_MAX = 3 * 1024 * 1024
    MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif',
            '.svg': 'image/svg+xml'}

    def embed_images(self, page):
        """Every <img data-img="path"> under the run folder becomes a data: URI: one self-contained file."""
        cache = {}

        def one(m):
            tag = m.group(0)
            rel = html.unescape(m.group(1))
            if rel.startswith(('http://', 'https://', 'data:')):
                return tag
            if rel not in cache:
                f = self.run / rel
                mime = self.MIME.get(f.suffix.lower())
                if not f.is_file() or not mime:
                    self.flags.append(f'WB-MISSING-IMAGE {rel}')
                    cache[rel] = None
                elif f.stat().st_size > self.IMG_MAX:
                    self.flags.append(f'WB-IMAGE-TOO-LARGE {rel} (over 3 MB: linked, not embedded)')
                    cache[rel] = None
                else:
                    cache[rel] = f'data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode('ascii')
            if cache[rel] is None:
                return tag
            return re.sub(r'\bsrc="[^"]*"', lambda _m: f'src="{cache[rel]}"', tag, count=1)
        return re.sub(r'<img\b[^>]*\bdata-img="([^"]*)"[^>]*>', one, page)

    # -- section fillers
    def sec_text(self, whole, tok):
        body = self.body(tok)
        content = self.missing(self.src_of(tok)) if body is None else self.blocks_html(body, self.src_of(tok))
        return whole.replace('{{S10_NOTES}}', content)

    SPECS = {
        '§1': [('ACTOR', ['actor']), ('APP', ['app']), ('CAN_DO', ['can do', 'what they']), ('PRD_IDS', ['prd id'])],
        '§4': [('CC_ID', ['cc-', 'id']), ('CC_CLASS', ['class']), ('CC_FROM', ['from']), ('CC_TRIGGER', ['trigger']),
               ('CC_PRD', ['prd says', 'prd']), ('CC_OUTCOME', ['outcome'])],
        '§7': [('PRD_Q_ID', ['prd-', 'id']), ('PRD_Q', ['question']), ('OWNER', ['owner']), ('BLOCKS', ['block']),
               ('MEANWHILE', ['meanwhile'])],
        '§9': [('OUT_WHAT', ['what']), ('OUT_WHY', ['why']), ('OUT_OWNER', ['who', 'own'])],
        '§2': [('STATE', ['state']), ('UNDERSTAND', ['understand']), ('PRD_IDS', ['prd id'])],
        '§8': [('T_ID', ['prd id', 'id']), ('T_COVERED', ['covered']), ('T_NOTE', ['note'])],
        '§5': [('S_ID', ['s-', 'id']), ('S_NAME', ['name']), ('APP', ['app']), ('NEW_OR_EXT', ['new or', 'extends', 'new']),
               ('FLOWS', ['flow']), ('ENTRY', ['entry'])],
    }
    MAIN = {  # how to find the section's main table among its tables
        '§1': lambda h, r: 'actor' in h, '§2': lambda h, r: 'state' in h,
        '§4': lambda h, r: bool(r) and re.fullmatch(r'CC-\d+', h_clean(r[0][0]).upper() or ''),
        '§5': lambda h, r: bool(r) and re.fullmatch(r'S-\d+', h_clean(r[0][0]).upper() or ''),
        '§7': lambda h, r: bool(r) and re.fullmatch(r'PRD-\d+', h_clean(r[0][0]).upper() or ''),
        '§8': lambda h, r: 'covered' in h, '§9': lambda h, r: 'what' in h or 'own' in h,
    }

    def main_table(self, tok, blocks):
        tables = [b for b in blocks if b[0] == 'table']
        for b in tables:
            if self.MAIN[tok](h_clean(' | '.join(b[1] or [])), b[2]):
                return b
        return tables[0] if tables else None

    def table_into(self, whole, tok, rows_hook=None, k=0, sort=None):
        """Fill the section's k-th REPEAT with the main table's rows; the rest of the body around it."""
        src = self.src_of(tok)
        body = self.body(tok)
        if body is None:
            whole, _ = replace_repeat(whole, k, '')
            return insert_extra(whole, pre=self.missing(src))
        blocks = md_blocks(body)
        main = self.main_table(tok, blocks)
        if main is None:
            whole, _ = replace_repeat(whole, k, '')
            return insert_extra(whole, pre=self.missing(src + ' table'), post=self.blocks_html(body, src))
        idx = blocks.index(main)
        header, rows = main[1] or [], main[2]
        colmap, extra_idx = map_columns(header, self.SPECS[tok])
        snippet = repeat_snippet(whole, k)
        rows_out = sorted(rows, key=sort) if sort else rows
        ctxs = [row_ctx(r, colmap, extra_idx) for r in rows_out]
        if rows_hook:
            for r, c in zip(rows_out, ctxs):
                rows_hook(r, c, colmap)
        whole, _ = replace_repeat(whole, k, fill_rows(snippet, ctxs))
        whole = add_columns(whole, header, extra_idx)
        self.expect_table(src, header, rows, by_id=True)
        pre = render_blocks(blocks[:idx], src)
        post = render_blocks(blocks[idx + 1:], src)
        for b in blocks[:idx] + blocks[idx + 1:]:
            if b[0] == 'table':
                self.expect_table(src, b[1], b[2])
        self.counts[tok] = rows
        return insert_extra(whole, pre=pre, post=post)

    def sec_table(self, whole, tok):
        sort = None
        if tok == '§4':   # grouped by class, file order inside a class
            def sort(r, ci=map_columns(self.main_header('§4'), self.SPECS['§4'])[0].get('CC_CLASS', 1)):
                m = re.search(r'\d+', r[ci] if ci < len(r) else '')
                return int(m.group(0)) if m else 99
        return self.table_into(whole, tok, sort=sort)

    def main_header(self, tok):
        body = self.body(tok)
        t = self.main_table(tok, md_blocks(body)) if body is not None else None
        return (t[1] or []) if t else []

    def sec_states(self, whole, tok):
        body = self.body(tok)
        src = self.src_of(tok)
        if body is None:
            whole = whole.replace('{{S2_MERMAID}}', '')
            return self.table_into(whole, tok)
        blocks = md_blocks(body)
        mer = next((b for b in blocks if b[0] == 'code' and b[1].lower() == 'mermaid'), None)
        if mer is None:
            whole = re.sub(r'<pre class="mermaid"[^>]*>\{\{S2_MERMAID\}\}</pre>', self.missing(src + ' mermaid'), whole)
        else:
            whole = whole.replace('{{S2_MERMAID}}', html.escape(mer[2].strip(), quote=False))
            self.expect.append(('mermaid', src, mer[2].strip()))
            body = body.replace('```mermaid\n' + mer[2] + '\n```', '', 1)
        self.secs[tok] = (self.secs[tok][0], body)
        return self.table_into(whole, tok)

    def sec_screens(self, whole, tok):
        imgs = [p for p in self.run.glob('*/baseline/*') if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp')]

        def hook(r, c, colmap):
            sid = h_clean(r[colmap['S_ID']]) if colmap.get('S_ID', 99) < len(r) else ''
            ext = r[colmap['NEW_OR_EXT']] if colmap.get('NEW_OR_EXT', 99) < len(r) else ''
            norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
            hit = next((p for p in imgs if norm(p.stem) in (norm(sid),) or (norm(p.stem) and norm(p.stem) in norm(ext))), None)
            c['S_NAME_ATTR'] = esc(r[colmap['S_NAME']]) if colmap.get('S_NAME', 99) < len(r) else ''
            if hit:
                c['BASELINE_IMG'] = esc(str(hit.relative_to(self.run)))
                c['_optional'] = [True]
            elif h_clean(ext).startswith('new'):
                c['_optional'] = ['Nothing ships today']
            else:
                c['_optional'] = ['No capture: see "New or extends"']
        body = self.body(tok)
        if body is not None:
            rows = (self.main_table(tok, md_blocks(body)) or (0, 0, []))[2]
            cm = map_columns(self.main_header(tok), self.SPECS[tok])[0]
            kinds = [h_clean(r[cm['NEW_OR_EXT']]) if cm.get('NEW_OR_EXT', 99) < len(r) else '' for r in rows]
            self.counts['screens_new'] = sum(k.startswith('new') for k in kinds)
            self.counts['screens_ext'] = sum(k.startswith('extend') for k in kinds)
            self.counts['screens_other'] = len(kinds) - self.counts['screens_new'] - self.counts['screens_ext']
        # the alt text quotes the name as text, not html
        whole = whole.replace('alt="Shipped today: {{S_NAME}}"', 'alt="Shipped today: {{S_NAME_ATTR}}"')
        return self.table_into(whole, tok, rows_hook=hook)

    def sec_flows(self, whole, tok):
        body = self.body(tok)
        src = self.src_of(tok)
        if body is None:
            whole, _ = replace_repeat(whole, 0, '')
            return insert_extra(whole, pre=self.missing(src))
        pre, items, others = h3_blocks(body, 'HF')
        flow_snip = repeat_snippet(whole, 0)
        tbody_row = re.search(r'<tbody>\s*(<tr>.*?</tr>)', flow_snip, re.S).group(1)
        spec = [('APP', ['app']), ('ACTOR', ['actor']), ('STARTS', ['start']), ('ENDS', ['end']), ('PRD_IDS', ['prd id'])]
        rows_html = []
        for hid, name, b in items:
            fsrc = f'{src} {hid}'
            blocks = md_blocks(b)
            table = next((x for x in blocks if x[0] == 'table'), None)
            steps = next((x for x in blocks if x[0] == 'list' and x[1]), None)
            mer = next((x for x in blocks if x[0] == 'code' and x[1].lower() == 'mermaid'), None)
            rest = [x for x in blocks if x is not table and x is not steps and x is not mer]
            if steps is not None:   # drop a short label paragraph right before the steps ("Steps")
                k = blocks.index(steps)
                if k and blocks[k - 1][0] == 'para' and len(blocks[k - 1][1]) == 1 \
                        and len(blocks[k - 1][1][0].split()) <= 3 and not re.search(r'[A-Z]+-\d', blocks[k - 1][1][0]):
                    rest = [x for x in rest if x is not blocks[k - 1]]
            snip = flow_snip
            ctx = {'HF_ID': esc(hid), 'HF_NAME': inline(name),
                   'HF_MERMAID': html.escape(mer[2].strip(), quote=False) if mer else '',
                   '_repeats': [[{'STEP': inline(s)} for s in (steps[2] if steps else [])]]}
            if table:
                colmap, extra_idx = map_columns(table[1], spec)
                trs = fill_rows(tbody_row, [row_ctx(r, colmap, extra_idx) for r in table[2]])
                snip = add_columns(snip.replace(tbody_row, trs, 1), table[1] or [], extra_idx)
                self.expect_table(fsrc, table[1], table[2])
            else:
                snip = snip.replace(tbody_row, '', 1)
            if mer is None:
                snip = re.sub(r'<pre class="mermaid"[^>]*>\{\{HF_MERMAID\}\}</pre>', self.missing(fsrc + ' mermaid'), snip)
            else:
                self.expect.append(('mermaid', fsrc, mer[2].strip()))
            filled = fill(snip, ctx)
            for x in rest:
                if x[0] == 'table':
                    self.expect_table(fsrc, x[1], x[2])
            filled = insert_extra(filled, post=render_blocks(rest, fsrc)) if rest else filled
            self.expect.append(('flow', hid, len(steps[2]) if steps else 0))
            rows_html.append(filled)
        whole, _ = replace_repeat(whole, 0, ''.join(rows_html))
        self.counts['hf'] = [i[0] for i in items]
        extra_pre = self.blocks_html(pre, src)
        extra_post = ''.join(f'<h3>{inline(h)}</h3>' + self.blocks_html(b, src) for h, b in others)
        return insert_extra(whole, pre=extra_pre, post=extra_post)

    def notebook_rulings(self):
        r = {}
        for ln in self.nb.split('\n'):
            m = re.search(r'\bRULING (DD-\d+)\b(.*)$', ln)
            if m:
                r[m.group(1)] = ('RULING ' + m.group(1) + m.group(2)).split(' — ')[0].strip()
        return r

    def sec_dds(self, whole, tok):
        body = self.body(tok)
        src = self.src_of(tok)
        if body is None:
            whole, _ = replace_repeat(whole, 0, '')
            return insert_extra(whole, pre=self.missing(src))
        pre, items, others = h3_blocks(body, 'DD')
        snip = repeat_snippet(whole, 0)
        nb = self.notebook_rulings()
        out, n_open = [], 0
        for did, q, b in items:
            dsrc = f'{src} {did}'
            fields, opts, extras, in_opts = {}, [], [], False
            for ln in b.split('\n'):
                if not ln.strip():
                    in_opts = False
                    continue
                lm = LIST_RE.match(ln)
                if lm and (in_opts or not opts):
                    if in_opts or re.match(r'\(?[a-z]\)', lm.group(3)):
                        opts.append(lm.group(3))
                        in_opts = True
                        continue
                km = re.match(r'^([A-Z][A-Za-z ()/-]{1,40}?):\s*(.*)$', ln)
                key = km.group(1).strip().lower() if km else ''
                slot = next((s for s, keys in (('why', ('why',)), ('rec', ('recommend',)), ('prd', ('prd id',)),
                                                ('ruling', ('ruling',)), ('opts', ('option',)))
                             if any(key.startswith(k) for k in keys)), None) if km else None
                if slot == 'opts':
                    in_opts = True
                    if km.group(2).strip():
                        extras.append(ln)
                    continue
                in_opts = False
                if slot and slot not in fields:
                    fields[slot] = km.group(2).strip()
                else:
                    extras.append(ln)
            ruling = fields.get('ruling', '')
            removed = re.search(r'\(removed\b', q, re.I)
            ruled = did in nb or re.search(r'\bruled\b|\bsettled\b|not a choice|^\([a-z]\)', ruling, re.I)
            if not removed and not ruled:
                n_open += 1
            ruling_html = inline(ruling) if ruling else '<span class="gap">no Ruling line</span>'
            if did in nb:
                ruling_html += f' · notebook: {inline(nb[did])}'
            ctx = {'DD_ID': esc(did), 'DD_QUESTION': inline(q), 'DD_WHY': inline(fields.get('why', '')),
                   'DD_RECOMMENDATION': inline(fields.get('rec', '')), 'PRD_IDS': inline(fields.get('prd', '')),
                   'DD_RULING': ruling_html, '_repeats': [[{'DD_OPTION': inline(o)} for o in opts]]}
            filled = fill(snip, ctx)
            if extras:
                filled = insert_extra(filled, post=''.join('<p>' + self.kv(x) + '</p>' for x in extras))
            self.expect.append(('dd', did, len(opts)))
            out.append(filled)
        whole, _ = replace_repeat(whole, 0, ''.join(out))
        self.counts['dd'] = [i[0] for i in items]
        self.counts['dd_open'] = n_open
        return insert_extra(whole, pre=self.blocks_html(pre, src),
                            post=''.join(f'<h3>{inline(h)}</h3>' + self.blocks_html(b, src) for h, b in others))

    @staticmethod
    def kv(line):
        m = re.match(r'^([A-Z][A-Za-z ()/-]{1,40}?):\s*(.*)$', line)
        return f'<b>{inline(m.group(1))}:</b> {inline(m.group(2))}' if m else inline(line)

    def builder_flags(self):
        body = self.body('§F')
        if body is None:
            return None
        lines = []
        for b in md_blocks(body):
            if b[0] == 'list':
                lines += [x for x in b[2] if re.search(r'\bowner:?\s*(the\s+)?builder\b', x, re.I)]
        return lines

    def sec_flags(self, whole, tok):
        lines = self.builder_flags()
        if lines is None:
            self.flags.append(f'WB-MISSING-INPUT {self.src_of("§F")}')
            return ''
        if not lines:
            return ''
        rows = []
        for x in lines:
            m = re.match(r'^`?([A-Z]{1,5}-[A-Z0-9][A-Z0-9-]*)`?\s*[·:,]?\s*(.*)$', x)
            rows.append({'FLAG_ID': esc(m.group(1)), 'FLAG_TEXT': inline(m.group(2))} if m
                        else {'FLAG_ID': 'builder', 'FLAG_TEXT': inline(x)})
        self.expect.append(('flags', len(lines)))
        return fill(whole, {'_repeats': [rows]})

    def sec_trace(self, whole, tok):
        out = self.table_into(whole, tok)
        n = len(self.counts.get('§8', []))
        return out.replace('{{N_TRACE}}', str(n))

    def verdict(self):
        if self.cr is None:
            return None
        # A critique gains a round each time it is re-run, appended at the end: the last verdict is the current one.
        _pre, secs = split_sections(self.cr)
        found = None
        for h, b in secs:
            if 'verdict' in h.lower():
                m = re.search(r'\b(' + '|'.join(VERDICTS) + r')\b', h + '\n' + b)
                if m:
                    found = m.group(1)
        if found:
            return found
        ms = re.findall(r'verdict\W{0,6}(' + '|'.join(VERDICTS) + r')\b', self.cr, re.I)
        return ms[-1].upper() if ms else None

    def sec_decide(self, whole):
        # counts come from the sections, so parse them first
        def rows(tok):
            body = self.body(tok)
            t = self.main_table(tok, md_blocks(body)) if body is not None else None
            return t[2] if t else []
        hf = [i for i in h3_blocks(self.body('§3') or '', 'HF')[1] if not re.search(r'\(removed\b', i[1], re.I)]
        q = rows('§7')
        cm = map_columns(self.main_header('§7'), self.SPECS['§7'])[0]
        mi = cm.get('MEANWHILE', 4)
        prd_open = sum(1 for r in q if not re.match(r'\s*\**\s*(answered|superseded|closed|moot|withdrawn|removed|resolved)',
                                                    r[mi] if mi < len(r) else '', re.I))
        scr = rows('§5')
        cm5 = map_columns(self.main_header('§5'), self.SPECS['§5'])[0]
        kinds = [h_clean(r[cm5.get('NEW_OR_EXT', 3)]) if cm5.get('NEW_OR_EXT', 3) < len(r) else '' for r in scr]
        n_new, n_ext = sum(k.startswith('new') for k in kinds), sum(k.startswith('extend') for k in kinds)
        # open decisions: same rule as sec_dds
        nb = self.notebook_rulings()
        dd_open = 0
        for did, qq, b in h3_blocks(self.body('§6') or '', 'DD')[1]:
            rm = re.search(r'^Ruling:\s*(.*)$', b, re.M | re.I)
            ruling = rm.group(1) if rm else ''
            if re.search(r'\(removed\b', qq, re.I) or did in nb or \
                    re.search(r'\bruled\b|\bsettled\b|not a choice|^\([a-z]\)', ruling, re.I):
                continue
            dd_open += 1
        v = self.verdict()
        self.counts['verdict'] = v
        ctx = {'N_HF': len(hf), 'N_SCREENS_NEW': n_new, 'N_SCREENS_EXT': n_ext, 'N_DD_OPEN': dd_open,
               'N_PRD_OPEN': prd_open, 'CRITIC_VERDICT': v or 'MISSING'}
        self.counts.update(n_hf=len(hf), n_new=n_new, n_ext=n_ext, n_other=len(kinds) - n_new - n_ext,
                           dd_open=dd_open, prd_open=prd_open, n_prd=len(q))
        out = fill(whole, ctx)
        if len(kinds) - n_new - n_ext:
            out = out.replace("changes to today's screens</div>",
                              f"changes to today's screens · {len(kinds) - n_new - n_ext} other surfaces</div>", 1)
        if v is None:
            out = insert_extra(out, post=self.missing(CR + ' verdict'))
        return out

    def sec_critic(self, whole):
        v = self.counts.get('verdict') or self.verdict()
        whole = whole.replace('{{CRITIC_VERDICT}}', v or 'MISSING')
        if self.cr is None:
            whole, _ = replace_repeat(whole, 0, '')
            return insert_extra(whole, pre=self.missing(CR))
        pre, secs = split_sections(self.cr)
        pre_blocks = [b for b in md_blocks(pre) if b[0] != 'heading']
        items = []
        for h, b in secs:
            items.append({'CRITIC_FINDING': f'<h3>{inline(h)}</h3>' + self.blocks_html(b, CR)})
            for hh in re.findall(r'^#{3,6} +(.+)$', b, re.M):
                self.expect.append(('critic_heading', hh.strip()))
        self.expect.append(('critic_items', len(items)))
        whole = fill(whole, {'_repeats': [items]})
        return insert_extra(whole, pre=render_blocks(pre_blocks, CR))


# ---------------------------------------------------------------- self-check

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}


class Node:
    __slots__ = ('tag', 'attrs', 'kids', 'parent')

    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.kids, self.parent = tag, dict(attrs), [], parent

    def text(self):
        return ''.join(k if isinstance(k, str) else k.text() for k in self.kids)

    def walk(self):
        for k in self.kids:
            if isinstance(k, Node):
                yield k
                yield from k.walk()

    def find(self, tag=None, **attrs):
        for n in self.walk():
            if (tag is None or n.tag == tag) and all(
                    (v in n.attrs.get(a.rstrip('_'), '').split()) if a == 'class_' else n.attrs.get(a) == v
                    for a, v in attrs.items()):
                yield n


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('#root', {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def parse_html(text):
    t = Tree()
    t.feed(text)
    t.close()
    return t.root


def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def md_text(cell):
    """The text a reader sees for a markdown cell, read through the same parser as the page."""
    return norm(parse_html(inline(cell)).text())


def own_tables(container):
    """Tables whose nearest data-src ancestor is container, in page order."""
    out = []
    for t in container.find('table'):
        p = t.parent
        while p is not None and p is not container and 'data-src' not in p.attrs:
            p = p.parent
        if p is container:
            out.append(t)
    return out


def body_rows(table):
    return [tr for tr in table.find('tr') if tr.parent is not None and tr.parent.tag == 'tbody']


def trace_rows(text):
    """[(id, app, shows)] from PRD_TRACE.md §1 (by its ID / App / Shows header names)."""
    _pre, secs = split_sections(text)
    body = next((b for h, b in secs if sec_token(h) == '§1'), text)
    out = []
    for b in md_blocks(body):
        if b[0] != 'table' or not b[1]:
            continue
        hs = [h_clean(h) for h in b[1]]
        if 'id' not in hs or 'app' not in hs:
            continue
        ci, ca = hs.index('id'), hs.index('app')
        cs = hs.index('shows') if 'shows' in hs else None
        for r in b[2]:
            if max(ci, ca) < len(r):
                out.append((md_text(r[ci]), h_clean(r[ca]), h_clean(r[cs]) if cs is not None and cs < len(r) else ''))
    return out


def self_check(board, page):
    root = parse_html(page)
    misses = []
    by_src = {}
    for n in root.find():
        if 'data-src' in n.attrs:
            by_src.setdefault(n.attrs['data-src'], n)
    # 1 no placeholder left
    for n in root.walk():
        for k in n.kids:
            if isinstance(k, str) and '{{' in k and n.tag not in ('script', 'style'):
                misses.append(f'placeholder left in <{n.tag}>: {norm(k)[:60]}')
        for a, v in n.attrs.items():
            if v and '{{' in v:
                misses.append(f'placeholder left in <{n.tag} {a}="{v[:40]}">')
    # 2 stamp
    meta = next(root.find('meta', name='workflow-version'), None)
    if meta is None or meta.attrs.get('content') != (board.status or 'unknown'):
        misses.append(f'meta workflow-version is "{meta.attrs.get("content") if meta else None}", '
                      f'the workflow header says "{board.status}"')
    # 3 opens with the Review brief and its question; the technical sections sit in the folded details
    first = next(root.find('section'), None)
    if first is None or first.attrs.get('id') != 'brief' or next(first.find('p', class_='question'), None) is None:
        misses.append('the page does not open with the Review brief and its question')
    team = next(root.find('details', id='team'), None)
    if team is None or 'open' in team.attrs or next(team.find('section', id='decide'), None) is None:
        misses.append('the technical sections are not inside the folded "Details for the team" (closed by default)')
    # 4 tables, row by row and cell by cell
    used = {}
    n_tables = n_rows = n_cells = 0
    for kind, *rest in board.expect:
        if kind != 'table':
            continue
        scope, header, rows, by_id = rest
        cont = by_src.get(scope)
        if cont is None:
            misses.append(f'{scope}: no block with data-src="{scope}" on the page')
            continue
        k = used.get(scope, 0)
        used[scope] = k + 1
        tabs = own_tables(cont)
        if k >= len(tabs):
            misses.append(f'{scope}: table {k + 1} (header {" | ".join(header or [])[:60]}) is not on the page')
            continue
        n_tables += 1
        prow = body_rows(tabs[k])
        if len(prow) != len(rows):
            misses.append(f'{scope}: table {k + 1} has {len(rows)} rows in the file, {len(prow)} on the page')
        page_cells = [[norm(td.text()) for td in tr.find('td') if td.parent is tr] for tr in prow]
        ids = [md_text(r[0]) if r else '' for r in rows]
        keyed = by_id and len(set(ids)) == len(ids)
        index = {}
        for pc in page_cells:
            if pc:
                index.setdefault(pc[0], pc)
        for i, r in enumerate(rows):
            pc = index.get(ids[i]) if keyed else (page_cells[i] if i < len(page_cells) else None)
            label = ids[i] or f'row {i + 1}'
            if pc is None:
                misses.append(f'{scope}: row "{label}" is not on the page')
                continue
            n_rows += 1
            for j, cell in enumerate(r):
                want = md_text(cell)
                if not want:
                    continue
                n_cells += 1
                if want not in pc:
                    col = (header or [])[j] if j < len(header or []) else f'column {j + 1}'
                    misses.append(f'{scope}: row "{label}", cell "{h_clean(col)}" differs or is missing on the page '
                                  f'(file: "{want[:70]}")')
    # 5 flows, decisions, mermaid, flags, critique
    for kind, *rest in board.expect:
        if kind == 'flow':
            hid, n_steps = rest
            div = next(root.find('div', id=hid), None)
            if div is None:
                misses.append(f'{hid}: no happy-flow block on the page')
                continue
            ol = next(div.find('ol', class_='steps'), None)
            got = len([li for li in ol.find('li') if li.parent is ol]) if ol else 0
            if got != n_steps:
                misses.append(f'{hid}: {n_steps} steps in the file, {got} on the page')
        elif kind == 'dd':
            did, n_opts = rest
            div = next(root.find('div', id=did), None)
            if div is None:
                misses.append(f'{did}: no decision card on the page')
                continue
            ul = next(div.find('ul'), None)
            got = len([li for li in ul.find('li') if li.parent is ul]) if ul else 0
            if got != n_opts:
                misses.append(f'{did}: {n_opts} options in the file, {got} on the page')
        elif kind == 'mermaid':
            src, code = rest
            pres = [p for p in root.find('pre', class_='mermaid') if p.attrs.get('data-from') == src]
            if not any(p.text().strip() == code for p in pres):
                misses.append(f'{src}: its mermaid block is not on the page verbatim')
        elif kind == 'flags':
            sec = next(root.find('section', id='flags'), None)
            ul = next(sec.find('ul'), None) if sec else None
            got = len([li for li in ul.find('li') if li.parent is ul]) if ul else 0
            if got != rest[0]:
                misses.append(f'§F: {rest[0]} builder-owned flag lines in the file, {got} on the page')
        elif kind == 'critic_items':
            sec = next(root.find('section', id='critic'), None)
            ol = next(sec.find('ol'), None) if sec else None
            got = len([li for li in ol.find('li') if li.parent is ol]) if ol else 0
            if got != rest[0]:
                misses.append(f'{CR}: {rest[0]} sections in the file, {got} on the page')
        elif kind == 'brief_part':
            if rest[0] not in by_src or next(root.find('section', id='brief'), None) is None:
                misses.append(f'{rest[0]}: this part of the Review brief is not on the page')
        elif kind == 'ask':
            n, n_opts, sug = rest
            div = next((d for d in root.find('div', class_='ask') if d.attrs.get('data-ask') == n), None)
            if div is None:
                misses.append(f'§0 Decisions for you: question {n} has no card on the page')
                continue
            opts = list(div.find('li', class_='opt'))
            if len(opts) != n_opts:
                misses.append(f'§0 Decisions for you: question {n} has {n_opts} options in the file, {len(opts)} on the page')
            got = [o.attrs.get('data-k') for o in opts if 'sug' in o.attrs.get('class', '').split()]
            if sug and got != [sug]:
                misses.append(f'§0 Decisions for you: question {n} suggests {sug} in the file, {got or "none"} on the page')
        elif kind == 'img':
            imgs = [i for i in root.find('img') if i.attrs.get('data-img') == rest[0]]
            if not imgs:
                misses.append(f'§0: the image {rest[0]} is not on the page')
            elif not imgs[0].attrs.get('src', '').startswith('data:'):
                misses.append(f'§0: the image {rest[0]} is not in the run folder (or too large), so the page cannot show it')
        elif kind == 'critic_heading':
            sec = next(root.find('section', id='critic'), None)
            heads = {norm(h.text()) for h in sec.walk() if h.tag in ('h3', 'h4', 'h5', 'h6')} if sec else set()
            if md_text(rest[0]) not in heads:
                misses.append(f'{CR}: heading "{rest[0]}" is not on the page')
    # 6 every app-facing PRD_TRACE.md row has a row in the page's trace map
    n_trace = 0
    if board.tr is not None:
        tt = next(root.find('table', id='traceTable'), None)
        on_page = set()
        for tr in (body_rows(tt) if tt else []):
            td = next(tr.find('td'), None)
            on_page.add(norm(td.text()) if td else '')
        in_file = {md_text(r[0]) for r in board.counts.get('§8', []) if r}
        seen = set()
        for rid, app, shows in trace_rows(board.tr):
            apps = {a.strip() for a in app.split('+')}
            if not (apps & USER_APPS) or shows == 'none' or rid in seen:
                continue
            seen.add(rid)
            n_trace += 1
            if rid not in on_page:
                why = ('; it is missing from SOLUTION_WORKFLOW.md §8 too (a workflow gap)' if rid not in in_file
                       else '')
                misses.append(f'{TR}: app-facing row "{rid}" has no row in the page\'s trace map{why}')
    return misses, dict(tables=n_tables, rows=n_rows, cells=n_cells, trace=n_trace)


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description='Build and self-check SOLUTION_WORKFLOW.html for a run.')
    ap.add_argument('run_dir')
    ap.add_argument('--out', help='output path (default <run_dir>/SOLUTION_WORKFLOW.html)')
    ap.add_argument('--now', help='generated-at stamp (default: the clock)')
    a = ap.parse_args(argv)
    run = Path(a.run_dir)
    if not (run / WF).is_file():
        print(f'board: no {WF} in {run}')
        return 2
    b = Board(run, a.now)
    page = b.build()
    out = Path(a.out) if a.out else run / 'SOLUTION_WORKFLOW.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    c = b.counts
    print(f'board: wrote {out}')
    print(f'board: {c.get("n_hf", 0)} happy flows · {c.get("n_new", 0)} new + {c.get("n_ext", 0)} extended screens'
          f'{" + %d other" % c["n_other"] if c.get("n_other") else ""} · {len(c.get("dd", []))} decisions '
          f'({c.get("dd_open", 0)} open) · {c.get("n_prd", 0)} PRD questions ({c.get("prd_open", 0)} open) · '
          f'{len(c.get("§8", []))} trace rows · critic {c.get("verdict") or "MISSING"}')
    for f in b.flags:
        print(f'flag: {f}')
    misses, n = self_check(b, out.read_text(encoding='utf-8'))
    for m in misses:
        print(f'MISS: {m}')
    print(f'self-check: {"PASS" if not misses else "FAIL (%d misses)" % len(misses)} · {n["tables"]} tables, '
          f'{n["rows"]} rows, {n["cells"]} cells compared · {n["trace"]} app-facing trace rows found')
    return 1 if misses else 0


if __name__ == '__main__':
    sys.exit(main())
