"""board.py: one case board of the review canvas (Solution to Design V3.0, F9).

A board is one case: its heading, "When this happens", "What the customer gets", the legend for the review marks,
then the phone screens left to right with labelled arrows (the tap or event that opens the next screen). One screen
may branch into several labelled arrows; a branch to another board ends in a "see case" card. Arrows follow the
Design canvas type's diagrams rules: one small <svg> per straight segment, a unique marker id per head.
"""
import re
import html as _h

FW, FH = 380, 820          # device frame (360x800 screen + 9px bezel + 1px border)
Y0 = 340                   # top of the first phone row
ROWP = 1360                # row pitch (frame + caption + the note under it + gap)
STROKE = "#8a8378"
LBL = "#3E3750"
FONT = "font-family:'Noto Sans','Noto Sans Devanagari',sans-serif"


CODES = {"HF": "Happy flow", "CC": "Corner case", "DD": "Design decision"}
CODE_RX = re.compile(r"\b(HF|CC|DD)-(\d+)\b")


def plain(t):
    """HF-1 -> Happy flow 1 (procedure owner, 2026-12-10: "type the full form for better understanding of everyone")."""
    return CODE_RX.sub(lambda m: f"{CODES[m[1]]} {m[2]}", t)


def plain_html(h):
    """plain() on the text of an html string, never inside tags (links keep their #case-HF-1 form)."""
    return "".join(x if x.startswith("<") else plain(x) for x in re.split(r"(<[^>]*>)", h))


URL_RX = re.compile(r"https?://[^\s<>\"']+")


def links(h):
    """Every web address in the text of an html string becomes a link that opens in a new tab (2026-12-11, STA-128:
    links showed as plain text). Text already inside an <a> and the tags themselves are left alone. Escape plain text
    first (html.escape(t, quote=False)); trailing punctuation stays outside the link."""
    out, depth = [], 0
    for x in re.split(r"(<[^>]*>)", str(h)):
        if x.startswith("<"):
            if re.match(r"<a[\s>]", x, re.I):
                depth += 1
            elif re.match(r"</a\s*>", x, re.I):
                depth = max(0, depth - 1)
            out.append(x)
            continue
        if depth:
            out.append(x)
            continue
        def wrap(m):
            u = m[0]
            tail = re.search(r"(?:&quot;|&#x27;|&#39;|[.,;:!?)\]])+$", u)
            tail = tail[0] if tail else ""
            u = u[: len(u) - len(tail)]
            return f'<a href="{u}" target="_blank" rel="noopener" style="color:#B0007A">{u}</a>{tail}'
        out.append(URL_RX.sub(wrap, x))
    return "".join(out)


def esc_links(t):
    """plain text to html, with its web addresses as links."""
    return links(_h.escape(str(t), quote=False))


class Node:
    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    @property
    def r(self): return self.x + self.w

    @property
    def my(self): return self.y + self.h // 2

    @property
    def b(self): return self.y + self.h

    @property
    def mx(self): return self.x + self.w // 2


class Board:
    def __init__(self, path, title, page, ids, heading, when, outcome=None,
                 labels=("When this happens:", "What the customer gets:"), legend=True, lang="hi"):
        self.lw, self.lo = labels
        self.legend, self.lang = legend, lang
        self.nav = []   # [(text, href)]: Overview, previous case, next case
        self.path, self.title, self.page, self.ids = path, title, page, ids
        self.heading, self.when, self.outcome = heading, when, outcome
        self.arrows, self.cards, self.labels = [], [], []
        self.n = 0
        self.maxx, self.maxy = 1600, 400
        self.index = []   # (kind, name, sid, tags)
        self.changelog = []   # (screen name, tag, text): every change on this board
        self.shots = []       # (x, y, name, changes, dev): each screen and its note

    # ---------- placement
    def _grow(self, x, y):
        self.maxx = max(self.maxx, x)
        self.maxy = max(self.maxy, y)

    NOTE = {"orange": ("#FFF1E6", "#F5B98A"), "gray": ("#F4F2F7", "#D7D3E0"), "green": ("#E8F8EF", "#9BE3BF"),
            "pink": ("#FFEAF6", "#FFB2E4"), "blue": ("#EAF1FF", "#B7CCF5")}

    def sticky(self, x, y, w, parts, tone):
        """A note on the artboard itself, under its screen (procedure owner, 2026-12-10: "notes should be inside the
        artboard below the screens"). parts: [(heading or None, [lines])]. Returns its height."""
        bg, bd = self.NOTE[tone]
        per = max(20, (w - 36) // 8)
        rows = sum((1 if hd else 0) + sum(-(-len(_strip(l)) // per) for l in ls) for hd, ls in parts)
        h = 28 + rows * 20 + 6 * len(parts)
        body = "".join((f'<div style="font-size:13px;line-height:20px;font-weight:700;color:#161021;margin-top:{6 if i else 0}px">{hd}</div>' if hd else "")
                       + "".join(f'<div style="font-size:13px;line-height:20px;color:#3E3750">{links(l)}</div>' for l in ls)
                       for i, (hd, ls) in enumerate(parts))
        self.cards.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;min-height:{h}px;box-sizing:border-box;background:{bg};'
                          f'border:1px solid {bd};border-radius:4px;box-shadow:0 2px 6px rgba(22,16,33,.08);padding:12px 16px;{FONT}">{body}</div>')
        self._grow(x + w, y + h)
        return h

    def devbox(self, dev):
        """The case's own build work (backend, messages, tracking), one note at the bottom of the board."""
        if dev:
            self.sticky(64, self.maxy + 60, max(self.maxx - 64, 1200),
                        [("Across this case (backend, messages, tracking)", [f"{i}. {_h.escape(d)}" for i, d in enumerate(dev, 1)])], "blue")

    def phone(self, x, row, scr, name, sid="", tags=(), y=None, changes=None, dev=None, play=None, note=None):
        """changes: [(tag, text)] for the "What changed" note under the screen; [] = today's screen, unchanged;
        None = no note (an overview or a decision variant)."""
        y = Y0 + row * ROWP if y is None else y
        self.cards.append(
            f'<div style="position:absolute;left:{x}px;top:{y}px;width:{FW}px;height:{FH}px;box-sizing:border-box;'
            f'background:#E9E6EF;border:1px solid #CFCAD8;border-radius:40px;padding:9px">'
            f'<div style="width:360px;height:800px;border-radius:30px;overflow:hidden">{scr}</div></div>')
        tg = "".join(
            f'<span style="display:inline-block;background:#F1E5FF;color:#5A12AB;border-radius:6px;padding:0 6px;'
            f'margin:4px 6px 0 0;font-size:12px;line-height:18px;font-weight:600">{t}</span>' for t in tags)
        pl = (f'<a href="{_h.escape(play, quote=True)}" target="_blank" rel="noopener" style="float:right;font-size:13px;line-height:20px;'
              f'font-weight:700;color:#B0007A;text-decoration:none">&#9654; Play from here</a>') if play else ""
        if play:   # the whole screen opens the prototype at this step (in Play mode; the caption link always does)
            self.labels.append(f'<a href="{_h.escape(play, quote=True)}" target="_blank" rel="noopener" aria-label="Play {_strip(name)} in the prototype" '
                               f'style="position:absolute;left:{x}px;top:{y}px;width:{FW}px;height:{FH}px;display:block;border-radius:40px"></a>')
        # the screen's name above its frame, big enough to read from afar (procedure owner, 2026-12-10)
        self.labels.append(f'<div style="position:absolute;left:{x}px;top:{y - 76}px;width:{FW}px;height:68px;display:flex;align-items:flex-end;'
                           f'font-size:22px;line-height:28px;font-weight:700;color:#161021;{FONT}">{name}</div>')
        # what changed and what to build sit once, in the note under this screen (below)
        cap = pl + f'<div style="font-size:13px;line-height:20px;color:{LBL}">{links(sid)}</div>{tg}'
        self.labels.append(f'<div style="position:absolute;left:{x}px;top:{y + FH + 14}px;width:{FW}px;{FONT}">{cap}</div>')
        self._grow(x + FW, y + FH + 14 + 50)
        # the note under the screen: what changed and what to build (or, on a choice, the option's four rows)
        if note:
            self.sticky(x, y + FH + 56, FW, note[0], note[1])
        elif changes is not None:
            chg = [f'<b style="color:#B8460A">{_h.escape(t)}</b> · {_h.escape(c)}' for t, c in changes]
            parts = [("What changed", chg) if chg else (None, ["No change: today's screen"])]
            if dev:
                parts.append(("What to build", [_h.escape(d) for d in dev]))
            self.sticky(x, y + FH + 56, FW, parts, "orange" if chg else ("blue" if dev else "gray"))
        self.changelog += [(name, t, w) for t, w in (changes or [])]
        if changes is not None:
            self.shots.append((x, y, name, list(changes), list(dev or [])))
        self.index.append(("screen", name, sid, list(tags)))
        return Node(x, y, FW, FH)

    def linkcard(self, x, ymid, title, sub="", w=FW, h=120):
        y = ymid - h // 2
        self.cards.append(
            f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;'
            f'border:2px dashed #B9B3C4;border-radius:16px;background:#FFFFFF;padding:18px 20px;{FONT}">'
            f'<div style="font-size:16px;line-height:24px;font-weight:700;color:#B0007A">&#8594; see case: {title}</div>'
            f'<div style="font-size:13px;line-height:18px;color:{LBL};margin-top:4px">{sub}</div></div>')
        self._grow(x + w, y + h)
        return Node(x, y, w, h)

    def textcard(self, x, y, w, h, head, body, tone="#F7F5FA", border="#D7D3E0", ymid=None, href=None):
        if ymid is not None:
            y = ymid - h // 2
        hd = (f'<a href="{_h.escape(href, quote=True)}" style="color:#B0007A;text-decoration:none">{head} &#8594;</a>'
              if href else head)
        self.cards.append(
            f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;'
            f'border:1px solid {border};border-radius:16px;background:{tone};padding:18px 20px;{FONT}">'
            f'<div style="font-size:16px;line-height:24px;font-weight:700;color:#161021">{hd}</div>'
            f'<div style="font-size:14px;line-height:20px;color:{LBL};margin-top:6px">{links(body)}</div></div>')
        self._grow(x + w, y + h)
        return Node(x, y, w, h)

    def raw_card(self, html, x2, y2):
        self.cards.append(html)
        self._grow(x2, y2)

    # ---------- arrows
    def _seg(self, x1, y1, x2, y2, head, aria):
        """straight segment from (x1,y1) to (x2,y2); head at (x2,y2)."""
        hd = 4 if head else 0
        if y1 == y2:
            n = abs(x2 - x1)
            left = min(x1, x2)
            d = f"M 0 4 L {n - hd} 4" if x2 > x1 else f"M {n} 4 L {hd} 4"
            w, hh, top = n, 8, y1 - 4
        else:
            assert x1 == x2, (x1, y1, x2, y2)
            n = abs(y2 - y1)
            left, top = x1 - 4, min(y1, y2)
            d = f"M 4 0 L 4 {n - hd}" if y2 > y1 else f"M 4 {n} L 4 {hd}"
            w, hh = 8, n
        if head:
            self.n += 1
            mid = f"dc-arrow-head-filled-{self.n}"
            defs = (f'<defs><marker id="{mid}" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible">'
                    f'<path d="M0 0 L4 2 L0 4 Z" fill="{STROKE}" stroke="none" style="stroke: none; fill: {STROKE}; fill: context-stroke"/></marker></defs>')
            p = f'<path d="{d}" marker-end="url(#{mid})"></path>'
            a = f'role="img" aria-label="{_h.escape(aria, quote=True)}"'
        else:
            defs, p, a = "", f'<path d="{d}"></path>', 'aria-hidden="true"'
        self.arrows.append(
            f'<svg {a} width="{w}" height="{hh}" viewBox="0 0 {w} {hh}" preserveAspectRatio="none" '
            f'style="position: absolute; left: {left}px; top: {top}px; width: {w}px; height: {hh}px; overflow: visible; fill: none; '
            f'stroke: {STROKE}; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round">{defs}{p}</svg>')

    def label(self, x1, x2, y, text, lines=1, below=False):
        if not text:
            return
        w = x2 - x1 - 24
        top = y + 12 if below else y - 12 - 16 * lines
        self.labels.append(
            f'<div style="position:absolute;left:{x1 + 12}px;top:{top}px;width:{w}px;font-size:13px;line-height:16px;'
            f'text-align:center;color:{LBL};font-weight:600;{FONT}">{text}</div>')

    def arrow(self, a, b, text, lines=1, aria=None):
        """horizontal arrow from a's right edge middle to b's left edge middle (same mid y)."""
        assert a.my == b.my, (a.my, b.my, text)
        self._seg(a.r, a.my, b.x - 1, b.my, True, aria or f"From {a.x} to next screen: {_strip(text)}")
        self.label(a.r, b.x, a.my, text, lines)

    def branch(self, a, kids, aria_from="screen"):
        """kids: list of (node, text, lines). All kids share the same left x."""
        cx = kids[0][0].x
        xm = (a.r + cx) // 2
        self._seg(a.r, a.my, xm, a.my, False, "")
        ys = [k[0].my for k in kids] + [a.my]
        if min(ys) != max(ys):
            self._seg(xm, min(ys), xm, max(ys), False, "")
        for node, text, lines in kids:
            self._seg(xm, node.my, node.x - 1, node.my, True, f"Branch from {aria_from}: {_strip(text)}")
            self.label(xm, node.x, node.my, text, lines)

    def vert(self, a, b, text, lines=1):
        """vertical arrow from a bottom middle to b top middle (same mid x); label beside."""
        assert a.mx == b.mx
        self._seg(a.mx, a.b, b.mx, b.y - 1, True, _strip(text))
        self.labels.append(
            f'<div style="position:absolute;left:{a.mx + 12}px;top:{(a.b + b.y) // 2 - 8 * lines}px;width:260px;font-size:13px;'
            f'line-height:16px;color:{LBL};font-weight:600;{FONT}">{text}</div>')

    def devnote(self, dev):
        """The note below the board's screens (procedure owner, 2026-12-10: "add note below each artboard that what is
        change and what needs to be done in the developement"): every change on the board, then the work for development."""
        x, y = 64, self.maxy + 80
        w = max(self.maxx - 64, 1600)
        half = (w - 32) // 2
        ch = "".join(f'<li style="margin-bottom:6px"><b>{_h.escape(n)}</b>, <b style="color:#B8460A">{_h.escape(t)}</b>: {esc_links(c)}</li>'
                     for n, t, c in self.changelog) or "<li>Nothing: every screen here is today's app as it is.</li>"
        dv = "".join(f'<li style="margin-bottom:6px">{esc_links(d)}</li>' for d in dev)
        n = max(len(self.changelog) or 1, len(dev))
        h = 110 + n * 30
        box = lambda xx, head, body, tone, border: (
            f'<div style="position:absolute;left:{xx}px;top:{y}px;width:{half}px;height:{h}px;box-sizing:border-box;border:1px solid {border};'
            f'border-radius:16px;background:{tone};padding:20px 24px;{FONT}"><div style="font-size:18px;line-height:26px;font-weight:700;color:#161021">{head}</div>'
            f'<ol style="margin:10px 0 0;padding-left:22px;font-size:15px;line-height:22px;color:#3E3750">{body}</ol></div>')
        self.cards.append(box(x, "What changes on this board", ch, "#FFF8F1", "#F5C9A6"))
        self.cards.append(box(x + half + 32, "What development needs to do", dv, "#EEF4FF", "#B7CCF5"))
        self._grow(x + w, y + h)

    # ---------- output
    def html(self):
        W = self.maxx + 64
        H = self.maxy + 64
        ids = "".join(
            f'<span style="display:inline-block;background:#161021;color:#FAF9FC;border-radius:6px;padding:0 8px;margin-right:8px;'
            f'font-size:13px;line-height:22px;font-weight:600">{i}</span>' for i in self.ids)
        nav = " · ".join(f'<a href="{_h.escape(h, quote=True)}" style="color:#B0007A;text-decoration:none;font-weight:600">{t}</a>'
                         for t, h in self.nav)
        head = (f'<div style="position:absolute;left:64px;top:64px;width:{W - 128}px;{FONT}">'
                + (f'<div style="float:right;font-size:15px;line-height:22px">{nav}</div>' if nav else "")
                + f'<div>{ids}</div>'
                f'<div style="font-size:32px;line-height:40px;font-weight:700;color:#161021;margin-top:10px">{self.heading}</div>'
                f'<div style="font-size:18px;line-height:26px;color:#3E3750;margin-top:8px;max-width:1700px"><b>{self.lw}</b> {links(self.when)}</div>'
                + (f'<div style="font-size:16px;line-height:24px;color:#3E3750;margin-top:4px;max-width:1700px"><b>{self.lo}</b> {links(self.outcome)}</div>' if self.outcome else "")
                + (f'<div style="margin-top:10px;font-size:15px;line-height:22px;color:#3E3750"><span style="display:inline-block;width:28px;height:14px;border:2px dashed #E8590C;border-radius:4px;vertical-align:middle;margin-right:8px"></span><b style="color:#E8590C">Orange dashed frame</b> = new or changed against today\'s app. Everything without it is today\'s app as it is.</div>' if self.legend else "")
                + '</div>')
        body = plain_html("\n".join(self.arrows + self.cards + self.labels))
        head = plain_html(head)
        return f'''<!doctype html>
<html lang="{self.lang}">
<head>
<meta charset="utf-8">
<title>{self.title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@300;400;500;600;700&amp;family=Noto+Sans+Devanagari:wght@300;400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0..1,0&amp;display=block">
<style>
body{{margin:0}}
:root{{color-scheme:only light}}html,body{{background:#FFFFFF;color:#161021}}
textarea,input,select,button{{color-scheme:only light;background-color:#FFFFFF;color:#161021}}
</style>
</helmet>
<div style="position: relative; width: {W}px; height: {H}px; background: #FFFFFF; color: #161021; overflow: hidden; {FONT}">
{head}
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''', W, H


def frame(scr):
    """A phone frame around one 360x800 screen, in the flow (for decision variants)."""
    return (f'<div style="width:{FW}px;height:{FH}px;box-sizing:border-box;background:#E9E6EF;border:1px solid #CFCAD8;'
            f'border-radius:40px;padding:9px"><div style="width:360px;height:800px;border-radius:30px;overflow:hidden">{scr}</div></div>')


def _strip(t):
    import re
    return re.sub(r"<[^>]+>", "", t).replace("&#8594;", "to")
