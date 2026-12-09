#!/usr/bin/env python3
"""Build the concept page from concept.json.

Plain words: one white page a problem owner reads in about 10 minutes: the problem, the two
concepts side by side, today's real app screens with numbered notes on what each
concept changes, the comparison, and a call box on each part. "Copy my reply"
gives one text to paste back to the agent.

    python3 build_concept_page.py <run>/concept.json [out.html]
"""
import base64, html, io, json, os, sys

try:
    from PIL import Image
except Exception:
    Image = None


def e(x):
    return html.escape(str(x if x is not None else ""))


KIND = {"change": ("Changes", "#B4005F"), "add": ("New", "#00804A"), "remove": ("Removed", "#6B6480")}
RES = {"proven": "ok", "shown": "ok", "none": "ok", "pass": "ok", "partly": "mid", "weak": "mid", "minor": "mid",
       "concerns": "mid", "not proven": "bad", "cannot show": "bad", "major": "bad"}
CHECK_NAMES = [("job", "Does it do the customer's job?"), ("metric", "The number that moves first"),
               ("gaps", "What it leaves out"), ("values", "Is it the Wiom way?"), ("critic", "Independent check")]
POINT_NAMES = [("goal", "Goal"), ("customer_effort", "Customer effort"), ("risk", "Risk"), ("team_effort", "Team effort")]


def img_data(path, width=300):
    raw = open(path, "rb").read()
    if Image is None:
        return "data:image/png;base64," + base64.b64encode(raw).decode()
    im = Image.open(io.BytesIO(raw)).convert("RGB")
    w, h = im.size
    buf = io.BytesIO()
    im.resize((width, round(h * width / w))).save(buf, "WEBP", quality=74)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def phone(s, base, marks=(), small=False):
    """A real screen in a phone frame, with numbered boxes for the notes."""
    p = os.path.join(base, s.get("img") or "")
    if not s.get("img") or not os.path.exists(p):
        return f'<div class="ph{" sm" if small else ""} none"><span>{e(s.get("caption"))}</span></div>'
    w, h = (Image.open(p).size if Image else (1, 2))
    boxes = ""
    for n, ch in marks:
        b = ch.get("box")
        col = KIND.get(ch.get("kind"), KIND["change"])[1]
        if b and w and h:
            l, t, ww, hh = b[0] / w * 100, b[1] / h * 100, (b[2] - b[0]) / w * 100, (b[3] - b[1]) / h * 100
            boxes += f'<i class="mk" style="left:{l:.2f}%;top:{t:.2f}%;width:{ww:.2f}%;height:{hh:.2f}%;border-color:{col}"><b style="background:{col}">{n}</b></i>'
    return (f'<figure class="ph{" sm" if small else ""}"><div class="scr" style="aspect-ratio:{w}/{h};background-image:url({img_data(p)})">{boxes}</div>'
            f'<figcaption>{e(s.get("caption"))}</figcaption></figure>')


def chart(steps, today, proposed=False):
    """A flow chart: one box per step, who acts, arrows; today's pain in red, proposed new steps in pink."""
    out = []
    for i, st in enumerate(steps):
        if i:
            out.append('<span class="fa">→</span>')
        cls = "fs" + (" pain" if st.get("pain") else "") + (" newstep" if proposed and st.get("new") else "")
        pain = f'<em class="pn">{e(st["pain"])}</em>' if st.get("pain") else ""
        tag = '<em class="nw">new</em>' if proposed and st.get("new") else ""
        out.append(f'<div class="{cls}"><span class="who">{e(st.get("who"))}</span><p>{e(st.get("step"))}</p>{pain}{tag}</div>')
    return f'<div class="fc">{"".join(out)}</div>'


LANE_ORDER = ["customer", "engineer", "partner", "system", "Wiom"]


def swimlane(steps, proposed=False):
    """A detailed flow chart: one column per actor, one row per step, arrows down; branches beside the step."""
    actors = []
    for st in steps:
        w = str(st.get("who", "")).strip()
        if w and w not in actors:
            actors.append(w)
    actors.sort(key=lambda a: LANE_ORDER.index(a) if a in LANE_ORDER else 99)
    n = len(actors)
    head = "".join(f'<div class="ln-h">{e(a)}</div>' for a in actors) + '<div class="ln-h br">If something goes wrong</div>'
    rows = []
    for i, st in enumerate(steps, 1):
        col = actors.index(str(st.get("who", "")).strip()) if str(st.get("who", "")).strip() in actors else 0
        cls = "nd" + (" pain" if st.get("pain") else "") + (" newstep" if proposed and st.get("new") else "")
        tag = (f'<em class="pn">{e(st["pain"])}</em>' if st.get("pain") else "") + ('<em class="nw">new</em>' if proposed and st.get("new") else "")
        cells = "".join(
            (f'<div class="ln-c"><div class="{cls}"><span class="no">{i}</span>{e(st.get("step"))}{tag}</div>{"<i class=dn>↓</i>" if i < len(steps) else ""}</div>' if j == col
             else '<div class="ln-c"><span class="rail"></span></div>') for j in range(n))
        br = "".join(f'<div class="bx {e(b.get("kind", "alt"))}"><b>If</b> {e(b.get("if"))} <b>→</b> {e(b.get("then"))}</div>' for b in st.get("branches") or [])
        rows.append(f'{cells}<div class="ln-c br">{br}</div>')
    return f'<div class="sw-wrap"><div class="sl" style="grid-template-columns:repeat({n},minmax(120px,1fr)) minmax(180px,1.3fr)">{head}{"".join(rows)}</div></div>'


LANE_COL = {"customer": ("#D9008D", "#FFE6F5"), "engineer": ("#2563EB", "#E8F0FE"), "partner": ("#0F8A7E", "#E2F5F2"), "system": ("#5B5568", "#EFEDF2"), "wiom": ("#6D28D9", "#F1EAFE")}


def _wrap(text, n):
    out, line = [], ""
    for w in str(text or "").split():
        if line and len(line) + 1 + len(w) > n:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    if line:
        out.append(line)
    return out or [""]


_FC = [0]


def flowchart(steps, proposed=False, title=""):
    """A flow chart in the Review 1 prototype's style: left to right, Start pill, the main path in brand pink,
    a bold end box, and dashed boxes below a step for what happens when something goes wrong."""
    _FC[0] += 1
    k = _FC[0]
    BR, INK, RED = "#D9008D", "#352D42", "#D92130"
    X0, DX, W = 10, 170, 150

    def wrap(t, n, m=4):
        return _wrap(t, n)[:m]

    def node(x, y, w, h, kind, lines, stroke, tag="", sub=(), subcol=RED, size=12):
        if kind == "start":
            shp = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h // 2}" fill="#fff" stroke="{stroke}" stroke-width="1.5"/>'
        elif kind == "end":
            shp = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{stroke}" stroke-width="3"/>'
        elif kind == "sit":
            shp = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{stroke}" stroke-width="1.2" stroke-dasharray="4 3"/>'
        else:
            shp = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{stroke}" stroke-width="1.5"/>'
        n = len(lines) + len(sub)
        y0 = y + h / 2 - (n - 1) * 13 / 2 + 4
        t = "".join(f'<text x="{x + w / 2}" y="{y0 + i * 13}" text-anchor="middle" font-size="{size}" fill="{INK}">{e(l)}</text>' for i, l in enumerate(lines))
        t += "".join(f'<text x="{x + w / 2}" y="{y0 + (len(lines) + i) * 13}" text-anchor="middle" font-size="11" font-weight="700" fill="{subcol}">{e(l)}</text>' for i, l in enumerate(sub))
        tg = f'<text x="{x}" y="{y - 6}" font-size="10.5" font-weight="700" fill="{BR if "NEW" in tag else "#6E6579"}" letter-spacing=".04em">{e(tag)}</text>' if tag else ""
        return f'<g>{shp}{t}{tg}</g>'

    def edge(pts, happy, label="", col=None):
        c = col or (BR if happy else INK)
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        out = f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{2 if happy else 1.2}" marker-end="url(#{"ah" if happy else "an"}{k})"/>'
        if label:
            (x1, y1), (x2, y2) = pts[-2], pts[-1]
            out += f'<text x="{x2 + 6}" y="{(y1 + y2) / 2 + 4}" font-size="11" fill="{c}" class="elab">{e(label)}</text>'
        return out

    TOP = 34
    nodes, edges = [], []
    hs = []
    for st in steps:
        hs.append(max(48, (len(wrap(st.get("step"), 22)) + len(wrap(st.get("pain"), 24, 2) if st.get("pain") else [])) * 13 + 18))
    H = max(hs + [48])
    cy = TOP + H / 2
    nodes.append(node(X0, cy - 24, W, 48, "start", ["Start"], BR))
    xs = []
    for i, st in enumerate(steps):
        x = X0 + (i + 1) * DX
        xs.append(x)
        pain, new = st.get("pain"), proposed and st.get("new")
        tag = f"{i + 1} · {str(st.get('who', '')).upper()}" + (" · NEW" if new else "")
        nodes.append(node(x, TOP + (H - hs[i]) / 2, W, hs[i], "step", wrap(st.get("step"), 22), RED if pain else BR, tag,
                          wrap(pain, 24, 2) if pain else ()))
    xe = X0 + (len(steps) + 1) * DX
    nodes.append(node(xe, cy - 30, W + 20, 60, "end", ["Done"], BR))
    pts_x = [X0 + W] + [x for x in xs] + [xe]
    for i in range(len(pts_x) - 1):
        a = pts_x[i] if i == 0 else xs[i - 1] + W
        edges.append(edge([(a, cy), (pts_x[i + 1], cy)], True))
    # branches below their step
    cx, maxy = X0, TOP + H + 20
    btop = TOP + H + 74
    for i, st in enumerate(steps):
        brs = st.get("branches") or []
        if not brs:
            continue
        cx = max(cx, xs[i] - 5 - (len(brs) - 1) * 80)
        for b in brs:
            err = b.get("kind") == "error"
            col = RED if err else INK
            ol = wrap(b.get("then"), 22)
            bh = max(48, len(ol) * 13 + 22)
            bx = cx + 5
            sx = xs[i] + W / 2
            edges.append(edge([(sx, TOP + (H + hs[i]) / 2), (sx, btop - 34), (bx + W / 2, btop - 34), (bx + W / 2, btop)], False, "if " + str(b.get("if", "")), col))
            nodes.append(node(bx, btop, W, bh, "sit", ol, col, size=11.5))
            maxy = max(maxy, btop + bh + 16)
            cx += 165
    Wd = max(xe + W + 40, cx + 20)
    defs = (f'<defs><marker id="ah{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{BR}"/></marker>'
            f'<marker id="an{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>')
    cap = ("Today, left to right on the pink line. Red boxes: where it breaks today. Dashed boxes: what happens when something goes wrong at the step above them."
           if not proposed else f"{title}: the steps left to right on the pink line; NEW marks a step the concept adds. Dashed boxes: what happens when something goes wrong at the step above them (red: an error).")
    return (f'<figure class="fc"><div class="fcs"><svg viewBox="0 0 {Wd} {maxy}" width="{Wd}" height="{maxy}" role="img" aria-label="{e(cap)}" '
            f'font-family="Noto Sans, system-ui, sans-serif">{defs}{"".join(edges)}{"".join(nodes)}</svg></div><figcaption>{e(cap)}</figcaption></figure>')


def legend(steps_all):
    who = []
    for steps in steps_all:
        for st in steps:
            w = str(st.get("who", "")).strip()
            if w and w not in who:
                who.append(w)
    chips = "".join(f'<span class="lg"><i style="background:{LANE_COL.get(w.lower(), ("#7a6a92",))[0]}"></i>{e(w[:1].upper() + w[1:])}</span>' for w in who)
    return (f'<div class="legend">{chips}<span class="lg"><i class="sq pain"></i>Breaks today</span><span class="lg"><i class="sq new"></i>New step</span>'
            '<span class="lg"><i class="dia"></i>Something goes wrong?</span><span class="lg"><i class="sq err"></i>Error path</span><span class="lg"><i class="sq alt"></i>Other path</span></div>')


def call_box(part, label):
    return (f'<div class="call act" data-part="{e(part)}" data-label="{e(label)}"><div class="acth"><span class="badge-act">✋ Your call</span><b>{e(label)}: do you agree?</b><span class="done-tick">✓ Done</span></div>'
            f'<div class="opts"><label class="opt"><input type="radio" name="call-{e(part)}" value="Agree"> Agree</label>'
            f'<label class="opt"><input type="radio" name="call-{e(part)}" value="Change"> Change something</label></div>'
            f'<textarea rows="2" hidden placeholder="I wish... / What if... One or two lines."></textarea></div>')


def recorded(c, part):
    rows = (c.get("calls") or {}).get(part) or []
    if not rows:
        return ""
    last = rows[-1]
    return f'<p class="said">Round {e(last.get("round"))}: {e(last.get("who"))} said <b>{e(last["call"])}</b>{": " + e(last["why"]) if last.get("why") else ""}</p>'


def build(c, base):
    today = {s["id"]: s for s in c["today"]}
    P = c["problem"]
    g = P["goal"]
    agreed = c.get("status") == "agreed" and c.get("decision")
    pick = (c.get("decision") or {}).get("pick")

    # 1. The problem
    nums = "".join(f'<div class="num"><b>{e(n["value"])}</b><span>{e(n["label"])}</span></div>' for n in P.get("numbers") or [])
    jobs = P.get("jobs") or {}
    jl = "".join(f'<div class="job"><h4>{t}</h4><p>{e(jobs.get(k))}</p></div>' for k, t in
                 (("functional", "Functional: get it done"), ("emotional", "Emotional: how they want to feel"), ("social", "Social: how they want to be seen")))
    unk = "".join(f'<li>{e(u["what"])} <span class="mute">· {e(u["owner"])}</span></li>' for u in P.get("unknowns") or [])
    terms = "".join(f'<div><dt>{e(t["term"])}</dt><dd>{e(t["means"])}</dd></div>' for t in c.get("terms") or [])
    problem = f"""<section id="problem"><h2><span class="n">1</span>The problem</h2>
<h4>Problem statement</h4><p class="lead">{e(P["statement"])}</p>
{f'<div class="nums">{nums}</div>' if nums else ''}
<div class="grid3"><div class="card"><h3>Who has it</h3><p>{e(P["who"])}</p></div><div class="card"><h3>What goes wrong</h3><p>{e(P["what_goes_wrong"])}</p></div><div class="card"><h3>Why it happens</h3><p>{e(P["why"])}</p></div></div>
<div class="goal"><span>Objective</span><b>{e(g["metric"])}: {e(g["today"])} today → {e(g["target"])}</b><em>{e(g["by"])}</em></div>
<h3 class="sub">Jobs to be done</h3><div class="grid3">{jl}</div>
{f'<h3 class="sub">Still unknown</h3><ul class="unk">{unk}</ul>' if unk else ''}
<h3 class="sub">Not part of this work</h3><ul class="unk">{"".join(f"<li>{e(x)}</li>" for x in P.get("out_of_scope") or [])}</ul>
<details class="terms"><summary>Words used here</summary><dl>{terms}</dl></details>
{recorded(c, "problem")}{call_box("problem", "The problem") if not agreed else ""}</section>"""

    # 2. Today
    gallery = "".join(phone(s, base, small=True) for s in c["today"])
    todaysec = f"""<section id="today"><h2><span class="n">2</span>Today</h2>
<h4>Today's flow</h4>{chart(c.get("today_flow") or [], today)}
<h4>Today's design</h4><p class="mute">{"No screenshots were available: today's screens are described in words." if c.get("today_source") == "words" else "Real screens from today's app."}</p><div class="gal">{gallery}</div></section>"""

    # 3. Two concepts
    cards = []
    for x in c["concepts"]:
        k = x["key"]
        checks = "".join(f'<li class="{RES.get((x["checks"].get(key) or {}).get("result"), "mid")}"><span class="dot"></span><b>{name}</b> <span class="res">{e((x["checks"].get(key) or {}).get("result"))}</span><br>{e((x["checks"].get(key) or {}).get("line"))}</li>' for key, name in CHECK_NAMES)
        good = "".join(f"<li>{e(s_)}</li>" for s_ in x["good"])
        bad = "".join(f"<li>{e(s_)}</li>" for s_ in x["bad"])
        out = "".join(f'<li>{e(o["what"])} <span class="mute">· {e(o["owner"])}</span></li>' for o in x.get("outside_app") or [])
        tag = ""
        if agreed:
            tag = '<span class="tag ok">Agreed</span>' if k == pick else '<span class="tag no">Not chosen</span>'
        elif k == c["suggested"]:
            tag = '<span class="tag sug">Suggested</span>'
        files = " · ".join(e(f) for f in x.get("files") or [])
        cards.append(f"""<article class="concept" id="c{k}"><div class="ch"><span class="key">{k}</span><h3>{e(x["name"])}</h3>{tag}</div>
<p class="idea">{e(x["idea"])}</p>
<h4>Solution in words</h4><p class="words">{e(x.get("solution_words"))}</p>
<div class="bet"><b>The bet:</b> {e((x.get("bet") or {}).get("believe"))} <span>We will know when: {e((x.get("bet") or {}).get("know_when"))}</span></div>
<h4>Proposed flow</h4>{chart(x["steps"], today, proposed=True)}
<div class="two"><div><h4>For the goal</h4><p>{e(x["helps_goal"])}</p></div><div><h4>For the customer</h4><p>{e(x["for_customer"])}</p></div></div>
<div class="two"><div><h4>Good</h4><ul class="good">{good}</ul></div><div><h4>Watch out</h4><ul class="bad">{bad}</ul></div></div>
{f'<h4>Needed outside the app</h4><ul class="out">{out}</ul>' if out else ''}
<div class="risk"><b>Riskiest guess:</b> {e((x.get("riskiest") or {}).get("assumption"))}<br><b>Cheapest check:</b> {e((x.get("riskiest") or {}).get("test"))}</div>
<h4>Checks</h4><ul class="checks">{checks}</ul>
{f'<p class="files">Full detail: {files}</p>' if files else ''}
{recorded(c, k)}{call_box(k, "Concept " + k) if not agreed else ""}</article>""")
    single = f'<p class="note">Only one concept: {e(c["single_reason"])}</p>' if c.get("single_reason") else ""
    ways = "Two ways to solve it" if len(c["concepts"]) > 1 else "The way to solve it"
    concepts = f"""<section id="concepts"><h2><span class="n">3</span>{ways}</h2>{single}<div class="pair">{"".join(cards)}</div>
<details class="all"><summary>Other directions looked at ({len(c.get("considered") or [])})</summary><ul>{"".join(f"<li><b>{e(d['name'])}</b>: {e(d['why_not'])}</li>" for d in c.get("considered") or [])}</ul></details></section>"""

    # Flow charts, separate and detailed
    tabs = [("today", "Today", flowchart(c.get("today_flow") or []))] + [(f"c{x['key']}", f"Concept {x['key']}: {x['name']}", flowchart(x["steps"], proposed=True, title=f"Concept {x['key']}: {x['name']}")) for x in c["concepts"]]
    fbtn = "".join(f'<button type="button" class="ft" data-f="{k}" aria-pressed="{str(i == 0).lower()}">{e(t)}</button>' for i, (k, t, _) in enumerate(tabs))
    fbody = "".join(f'<div class="fl" data-f="{k}"{"" if i == 0 else " hidden"}>{h}</div>' for i, (k, t, h) in enumerate(tabs))
    flows = f"""<section id="flows"><h2><span class="n">★</span>Flow charts</h2>
<p class="mute">Each flow from start to done: every step and who does it, and what happens when something goes wrong. Switch between today and each concept.</p>
<div class="switch">{fbtn}</div>{fbody}</section>"""

    # 4. Today vs proposed design
    blocks = []
    for x in c["concepts"]:
        marks_by = {}
        for i, ch in enumerate(x.get("changes") or [], 1):
            marks_by.setdefault(ch["screen"], []).append((i, ch))
        rows = []
        for d in x.get("drafts") or []:
            t = today.get(d.get("today"))
            left = phone(t, base) if t else '<div class="ph none"><span>New screen</span></div>'
            right = phone({"img": d["draft"], "caption": "Proposed (draft)"}, base)
            rows.append(f'<div class="vs"><div><div class="lab">Today</div>{left}</div><div class="arrow">→</div><div><div class="lab new">Proposed</div>{right}</div><div class="vsn"><h4>{e(d["caption"])}</h4><p>{e(d["note"])}</p></div></div>')
        blocks.append(f'<div class="onapp" data-c="{x["key"]}"{" hidden" if x["key"] != c["suggested"] else ""}>{"".join(rows)}</div>')
    switch = "".join(f'<button type="button" class="sw" data-c="{x["key"]}" aria-pressed="{str(x["key"] == c["suggested"]).lower()}">Concept {x["key"]}: {e(x["name"])}</button>' for x in c["concepts"])
    proto = ""
    pj = os.path.join(base, "prototype.json")
    pflows = json.load(open(pj, encoding="utf-8")).get("flows", []) if os.path.exists(pj) else []
    def _pf(f):
        stp = "".join("<li>" + e(st.get("caption")) + "</li>" for st in f.get("steps") or [])
        return (f'<div class="pf"><span class="key sm">{e(f.get("concept"))}</span><div><b>{e(f.get("name"))}</b> '
                f'<span class="mute">· {len(f.get("steps") or [])} screens</span><ol class="pfs">{stp}</ol></div></div>')
    fl_ = "".join(_pf(f) for f in pflows)
    if c.get("prototype_url"):
        protosec = f"""<section id="proto"><h2><span class="n">5</span>Prototype</h2>
<p class="mute">Tap through the main flow of each concept, on a phone-sized screen, to feel how it works. Share this link with stakeholders before they make their call.</p>
<p><a class="protobtn" href="{e(c["prototype_url"])}" target="_blank" rel="noopener">Open the click-through prototype ↗</a></p>
{f'<div class="pflows">{fl_}</div>' if fl_ else ''}
<p class="hint"><b>How to use it:</b> tap the highlighted area on each screen, or use Next and Back. Switch flows at the top. These are rough drafts to judge the idea, not final screens.</p>
<p class="hint"><b>Want another flow?</b> Ask for it in your reply (step 3, "Prototype of another flow"). The agent adds it in about 15 minutes and the link stays the same.</p></section>"""
    else:
        protosec = """<section id="proto"><h2><span class="n">5</span>Prototype</h2><p class="mute">The click-through is not ready yet. The agent adds it here, on this page, as soon as it is built.</p></section>"""
    onapp = f"""<section id="app"><h2><span class="n">4</span>Today vs proposed design</h2>
<p class="mute">Rough drafts, to agree the idea. Solution to Design draws the real screens. To tap through them, see <a href="#proto">5. Prototype</a>.</p>
<div class="switch">{switch}</div>{"".join(blocks)}</section>"""

    # 5. Alignment
    rows_ = []
    for a in c.get("alignments") or []:
        link = f'<a href="{e(a["link"])}">link</a>' if a.get("link") else '<span class="mute">no link</span>'
        rule = f'<br><span class="mute">Rule: {e(a["rule"])}</span>' if a.get("rule") else ""
        rows_.append(f'<tr><td>{e(a.get("suggestion") or "Not given")}</td><td>{e(a.get("conflict") or "Not given")}{rule}</td><td><b>{e(a["what"])}</b></td>'
                     f'<td>{e(a["owner"])}<br><span class="mute">reported by {e(a["reported_by"])}, {e(a["when"])}</span><br><i>&ldquo;{e(a["words"])}&rdquo;</i></td><td>{link}</td></tr>')
    al = "".join(rows_)
    ST = {"open": ("Needs alignment", "warn"), "new": ("With the critic", "warn"), "aligned": ("Aligned", "ok"), "changed": ("Concept changed", "ok"), "decided_against": ("Decided against the critic", "mid")}
    parts = []
    for g in c.get("challenges") or []:
        label, cls = ST.get(g.get("status"), (g.get("status"), ""))
        who = f" with {e(g['owner'])}" if g.get("owner") and g.get("status") == "open" else ""
        rule = f' <span class="mute">({e(g["rule"])})</span>' if g.get("rule") else ""
        nxt = f"<p><b>Next:</b> {e(g['next'])}</p>" if g.get("next") else ""
        rsn = f"<p><b>Reason:</b> {e(g['reason'])}</p>" if g.get("reason") else ""
        parts.append(f'<div class="chal {cls}"><p><span class="st">{label}{who}</span> <span class="mute">suggested by {e(g.get("by"))}</span></p><p><b>Suggestion:</b> {e(g["suggestion"])}</p><p><b>Conflict:</b> {e(g.get("concern"))}{rule}</p>{nxt}{rsn}</div>')
    ch_ = "".join(parts)
    align = f"""<section id="align"><h2><span class="n">6</span>Alignment</h2>
<p class="mute">Each row: what was suggested, what it went against (a rule or a concern), and what the owner agreed. Agreements are kept as facts and go to Solution to Design, so nobody asks again. Open items never block: each says who to align with and what to do.</p>
{f'<h4>Agreed with owners</h4><div class="scroll"><table class="al"><tr><th>The suggestion</th><th>The conflict</th><th>What was agreed</th><th>Owner, their words</th><th>Proof</th></tr>{al}</table></div>' if al else '<p class="mute">No owner agreements recorded yet.</p>'}
{f'<h4>Suggestions and open questions</h4>{ch_}' if ch_ else ''}</section>"""

    # 4. Compare and pick
    head = "".join(f'<th class="{"sug" if x["key"] == c["suggested"] else ""}">{x["key"]}. {e(x["name"])}{" <em>(suggested)</em>" if x["key"] == c["suggested"] else ""}</th>' for x in c["concepts"])
    rows = "".join(f'<tr><th>{n}</th>' + "".join(f"<td>{e(v)}</td>" for v in (c["compare"].get(k) or [])) + "</tr>" for k, n in POINT_NAMES)
    qs = []
    for q in c.get("questions") or []:
        qh = "".join(f'<th class="{"sug" if o["key"] == q["suggested"] else ""}"><label><input type="radio" name="{e(q["id"])}" value="{e(o["key"])}" {"checked" if o["key"] == q["suggested"] else ""}> {e(o["key"])}. {e(o["label"])}{" <em>(suggested)</em>" if o["key"] == q["suggested"] else ""}</label></th>' for o in q["options"])
        qr = "".join(f'<tr><th>{n}</th>' + "".join(f"<td>{e(o.get(k))}</td>" for o in q["options"]) + "</tr>" for k, n in POINT_NAMES)
        qs.append(f'<div class="q act decider-only"><div class="acth"><span class="badge-act">✋ Problem owner decides</span><b>{e(q["id"])}. {e(q["text"])}</b></div><p class="hint">Pick A or B in the table. The suggested one is already picked.</p><div class="scroll"><table><tr><th></th>{qh}</tr>{qr}</table></div><p class="why"><b>Why:</b> {e(q["why"])}</p></div>')
    if agreed:
        d = c["decision"]
        decide = f'<div class="agreed"><b>Agreed: Concept {e(d["pick"])}</b><p>{e(d["who"])}, {e(d.get("when"))}: “{e(d["words"])}”</p><p class="mute">Next: Solution to Design V3 designs it, from the hand-off file.</p></div>'
    else:
        one = len(c["concepts"]) == 1
        picks = "".join(f'<label class="pick"><input type="radio" name="_pick" value="{x["key"]}"> {"Go with" if one else "Pick"} Concept {x["key"]}: {e(x["name"])}{" (suggested)" if x["key"] == c["suggested"] else ""}</label>' for x in c["concepts"])
        second = '<label class="pick"><input type="radio" name="_pick" value="second"> Add a second concept first, then I pick</label>' if one else ""
        decider = e(c["decider"])
        decide = f'''<div class="reply" id="reply" data-d="{decider}"><h3>Your reply, step by step (about 2 minutes)</h3>
<div class="whybox"><p><b>Why reply?</b> The agent only learns what you think from this reply. Nothing moves until it gets one.</p>
<p><b>How it helps you:</b> your notes change the concept now, before anyone designs screens, when a change costs minutes, not weeks. Owner agreements are saved as facts, so you are not asked again. Your name stays with each note.</p>
<p class="mute">Your calls on each part above (Agree or Change) are already in your reply. These steps finish it.</p></div>
<div class="rs"><span class="rn">1</span><div><b>Who are you?</b><p class="hint">So the agent knows if this is the decision or feedback for the decider.</p>
<label class="pick"><input type="radio" name="_role" value="decider"> I am {decider}, and I decide</label>
<label class="pick"><input type="radio" name="_role" value="reviewer" checked> I am giving feedback</label>
<input id="who" type="text" placeholder="Your name"></div></div>
<div class="rs act" id="step2" hidden><span class="rn">2</span><div><b>Your decision</b> <span class="mute">(only {decider})</span>
<p class="hint">Pick when you are happy with it. If something must change first, choose the last option: the agent changes it and asks again. Your answers to "Other choices" above are included.</p>
{picks}{second}<label class="pick"><input type="radio" name="_pick" value="" checked> Not yet: change something first</label></div></div>
<div class="rs"><span class="rn" id="n3">2</span><div><b>Anything to add?</b> <span class="mute">(optional, open only what you need)</span>
<details class="more"><summary><b>An owner already agreed to something</b>, for example Satyam or Nishit</summary><p class="hint">Fill this when an owner of a rule has said yes to something this concept needs. It is saved as a fact, so nobody asks again.</p>
<div class="agrid"><input id="a_owner" placeholder="Owner, for example Satyam"><input id="a_sugg" placeholder="What was suggested"><input id="a_conf" placeholder="What it went against (rule or concern)"><input id="a_what" placeholder="What they agreed"><input id="a_words" placeholder="Their words"><input id="a_link" placeholder="Slack or Linear link (optional)"></div></details>
<details class="more"><summary><b>Suggest a different solution or a change</b></summary><p class="hint">The agent checks it against the problem and today's rules, and asks you questions if it is not convinced. It never blocks the work.</p><textarea id="sugg" placeholder="What you suggest, and why"></textarea></details>
<details class="more" id="protobox"><summary><b>Prototype of another flow</b> to show stakeholders</summary><p class="hint">The main flow of each concept is already in 5. Prototype. Name 1 or 2 more flows, for example "code not received". The agent adds them in about 15 minutes, at the same link.</p><textarea id="proto" placeholder="Which flow or flows, and for which concept"></textarea></details>
<details class="more"><summary><b>Anything else</b></summary><textarea id="note" placeholder="Any other note"></textarea></details></div></div>
<div class="rs"><span class="rn" id="n4">3</span><div><b>Copy and send</b>
<p class="hint" id="sendhint">Copy, then send it to {decider} (Slack or WhatsApp).</p>
<pre id="out"></pre><button id="copy" type="button">Copy my reply</button> <span id="st" role="status"></span>
<div class="nextbox"><b>After you copy</b><ol id="nexthint"></ol></div></div></div></div>'''
    compare = f'''<section id="decide"><h2><span class="n">7</span>Compare and pick</h2>
<div class="scroll"><table class="cmp"><tr><th></th>{head}</tr>{rows}</table></div>
<p class="why"><b>Why {e(c["suggested"])}:</b> {e(c["why"])}</p>
{f'<h3 class="sub">Other choices</h3>{"".join(qs)}' if qs else ''}{decide}</section>'''

    sx = next(x for x in c["concepts"] if x["key"] == (pick or c["suggested"]))
    if agreed:
        bluf = f'<div class="bluf ok"><b>Agreed: Concept {e(pick)}, {e(sx["name"])}.</b> {e(sx["idea"])}</div>'
    else:
        bluf = (f'<div class="bluf"><b>We suggest Concept {e(sx["key"])}: {e(sx["name"])}.</b> {e(c["why"])}'
                f'<br><span>You decide: read the page, make your call on each part, {"pick A or B" if len(c["concepts"]) > 1 else "go with this concept or ask for a second one"}, then <a href="#reply">copy your reply</a>.</span></div>')
    src = "".join(f'<li>{e(s["name"])}: <code>{e(s["ref"])}</code></li>' for s in c.get("sources") or [])
    foot = f'<section id="src"><details><summary>Where this comes from</summary><ul class="mute small">{src}</ul></details></section>'

    terms_js = json.dumps([{"term": t["term"], "means": t["means"]} for t in c.get("terms") or []], ensure_ascii=False).replace("</", "<\\/")
    qids = json.dumps([q["id"] for q in c.get("questions") or []])
    mode = "Light mode" if c.get("mode") == "light" else "Full mode"
    status = f"{mode} · " + ("Agreed" if agreed else f"Draft · round {c.get('round', 1)} · for {c['decider']} to pick")
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Concept: {e(c["title"])}</title>
<style>
:root{{--ink:#161021;--mute:#5c5470;--line:#E8E3EE;--soft:#F8F6FA;--pink:#D9008D;--pinks:#FFE6F5;--ok:#00804A;--oks:#E3F6EC;--warn:#A15C00;--warns:#FFF3DC;--bad:#B00020;--bads:#FDE8EC}}
*{{box-sizing:border-box}}html{{scroll-padding-top:64px}}body{{margin:0;background:#fff;color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari",sans-serif}}
header{{max-width:1040px;margin:auto;padding:28px max(4vw,16px) 6px}}.eb{{color:var(--pink);font-weight:800;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase}}
h1{{font-size:clamp(26px,4vw,36px);line-height:1.15;margin:6px 0}}h2{{font-size:24px;margin:0 0 14px;display:flex;align-items:center;gap:10px}}h3{{font-size:17px;margin:0 0 6px}}h4{{font-size:14px;margin:14px 0 4px;color:var(--mute);text-transform:uppercase;letter-spacing:.04em}}
.n{{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--pink);color:#fff;font-size:15px}}
nav{{position:sticky;top:0;z-index:4;background:#fff;border-bottom:1px solid var(--line)}}nav div{{max-width:1040px;margin:auto;display:flex;gap:4px;overflow-x:auto;padding:8px max(4vw,16px)}}nav a{{flex:none;color:var(--ink);text-decoration:none;font-size:14px;padding:6px 12px;border-radius:999px}}nav a:hover{{background:var(--pinks)}}
main{{max-width:1040px;margin:auto;padding:0 max(4vw,16px) 120px}}section{{padding:30px 0;border-bottom:1px solid var(--line)}}
.lead{{font-size:19px;margin:0 0 16px}}.mute{{color:var(--mute)}}.small{{font-size:13px}}
.nums{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:0 0 16px}}.num{{border-top:3px solid var(--pink);padding-top:6px}}.num b{{display:block;font-size:26px;color:var(--pink)}}.num span{{font-size:14px;color:var(--mute)}}
.grid3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.card,.job{{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:14px 16px}}.card p,.job p{{margin:0}}.job h4{{margin:0 0 4px}}
.goal{{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:baseline;border:2px solid var(--ok);border-radius:14px;padding:12px 16px;margin:16px 0}}.goal span{{font-weight:800;color:var(--ok)}}.goal em{{color:var(--mute);font-style:normal}}
h3.sub{{margin:20px 0 8px}}.unk{{margin:0;padding-left:20px}}
details.terms{{margin:16px 0 0;background:var(--soft);border-radius:12px;padding:10px 14px}}details.terms summary{{cursor:pointer;font-weight:700}}dl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:6px 16px;margin:8px 0 0}}dt{{font-weight:700}}dd{{margin:0;color:var(--mute);font-size:14px}}
.pair{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:16px}}.concept{{border:1px solid var(--line);border-radius:18px;padding:18px;background:#fff;box-shadow:0 1px 4px rgba(22,16,33,.05)}}
.ch{{display:flex;align-items:center;gap:10px;flex-wrap:wrap}}.ch h3{{margin:0;font-size:20px}}.key{{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:10px;background:var(--ink);color:#fff;font-weight:800}}
.tag{{font-size:12px;font-weight:800;padding:3px 10px;border-radius:999px}}.tag.sug{{background:var(--pinks);color:var(--pink)}}.tag.ok{{background:var(--oks);color:var(--ok)}}.tag.no{{background:var(--soft);color:var(--mute)}}
.idea{{font-size:17px;margin:10px 0}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.two p{{margin:0}}
ol.flow{{list-style:none;counter-reset:s;margin:0;padding:0}}ol.flow li{{counter-increment:s;position:relative;padding:6px 0 6px 38px;border-left:2px solid var(--line);margin-left:13px}}ol.flow li::before{{content:counter(s);position:absolute;left:-14px;top:5px;width:26px;height:26px;border-radius:50%;background:#fff;border:2px solid var(--line);display:grid;place-items:center;font-size:13px;font-weight:700}}ol.flow li.new::before{{border-color:var(--pink);color:var(--pink)}}ol.flow em{{font-style:normal;font-size:12px;color:var(--pink);font-weight:700}}
.who{{display:inline-block;font-size:12px;font-weight:700;background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:0 6px;margin-right:6px;color:var(--mute)}}
ul.good,ul.bad,ul.out{{margin:0;padding-left:18px}}ul.good li::marker{{color:var(--ok)}}ul.bad li::marker{{color:var(--warn)}}
ul.checks{{list-style:none;margin:0;padding:0}}ul.checks li{{padding:6px 0 6px 18px;position:relative;font-size:14.5px;border-top:1px solid var(--line)}}.dot{{position:absolute;left:0;top:13px;width:9px;height:9px;border-radius:50%}}.ok .dot{{background:var(--ok)}}.mid .dot{{background:#E0A100}}.bad .dot{{background:var(--bad)}}.res{{font-size:12px;font-weight:700;color:var(--mute);text-transform:uppercase}}
.files{{font-size:12.5px;color:var(--mute);margin:10px 0 0}}
.switch{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}}.sw{{font:inherit;font-size:14px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer}}.sw[aria-pressed=true]{{background:var(--ink);color:#fff;border-color:var(--ink)}}
.scrrow{{display:grid;grid-template-columns:220px 1fr;gap:20px;align-items:start;padding:14px 0;border-top:1px solid var(--line)}}.scrrow h4{{margin-top:0}}@media(max-width:620px){{.scrrow{{grid-template-columns:1fr}}.two{{grid-template-columns:1fr}}}}
.ph.none{{display:grid;place-items:center;aspect-ratio:9/19;border:2px dashed var(--line);border-radius:20px;padding:10px;text-align:center;font-size:13px;color:var(--mute);background:var(--soft)}}.ph.sm.none{{width:120px}}
.ph{{margin:0;width:220px}}.ph.sm{{width:120px}}.scr{{position:relative;width:100%;background-size:100% 100%;border:6px solid #1d1726;border-radius:24px;box-shadow:0 4px 14px rgba(22,16,33,.14)}}.ph.sm .scr{{border-width:4px;border-radius:14px}}figcaption{{font-size:12.5px;color:var(--mute);text-align:center;margin-top:4px}}
.mk{{position:absolute;border:3px solid;border-radius:8px}}.mk b{{position:absolute;top:-12px;left:-12px;width:22px;height:22px;border-radius:50%;color:#fff;font-size:12px;display:grid;place-items:center;font-style:normal}}
ol.notes{{list-style:none;margin:8px 0 0;padding:0}}ol.notes li{{padding:6px 0;display:flex;gap:8px;align-items:baseline}}.badge{{flex:none;width:22px;height:22px;border-radius:50%;color:#fff;font-size:12px;display:inline-grid;place-items:center}}.kind{{font-weight:800;font-size:13px}}
details.all{{margin-top:14px}}details.all summary{{cursor:pointer;color:var(--mute)}}.gal{{display:flex;flex-wrap:wrap;gap:12px;margin-top:10px}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;font-size:14.5px;min-width:150px}}tr:first-child th{{background:var(--soft)}}th.sug{{background:var(--pinks)!important}}tr th:first-child{{min-width:110px;color:var(--mute)}}
.why{{margin:12px 0}}.q{{border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:0 0 12px}}.qt b{{color:var(--pink)}}
.reply{{background:var(--soft);border-radius:16px;padding:16px 18px;margin-top:18px}}.pick{{display:block;margin:6px 0;cursor:pointer}}textarea{{width:100%;font:inherit;padding:10px;border:1px solid var(--line);border-radius:10px;margin:8px 0}}
pre{{white-space:pre-wrap;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:14px}}#copy,#copy2{{font:inherit;font-weight:700;border:0;border-radius:12px;padding:12px 22px;background:var(--pink);color:#fff;cursor:pointer;min-height:46px}}
.fc{{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px;margin:6px 0 12px}}.fs{{flex:1 1 130px;max-width:190px;background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:8px 10px;font-size:14px}}.fs p{{margin:4px 0 0}}.fs.pain{{border-color:var(--bad);background:var(--bads)}}.fs.newstep{{border-color:var(--pink);background:var(--pinks)}}.fa{{align-self:center;color:#7a6a92;font-size:18px}}.pn{{display:block;font-style:normal;font-size:12.5px;color:var(--bad);font-weight:700;margin-top:4px}}.nw{{display:block;font-style:normal;font-size:11.5px;color:var(--pink);font-weight:800;margin-top:4px;text-transform:uppercase}}
.words{{font-size:15.5px;margin:0 0 6px}}
.vs{{display:grid;grid-template-columns:auto auto auto 1fr;gap:14px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}}.vs .ph{{width:190px}}.lab{{font-size:12px;font-weight:800;text-transform:uppercase;color:var(--mute);margin-bottom:4px;letter-spacing:.05em}}.lab.new{{color:var(--pink)}}.arrow{{font-size:26px;color:var(--pink)}}.vsn h4{{margin-top:0}}@media(max-width:760px){{.vs{{grid-template-columns:1fr 1fr}}.arrow{{display:none}}.vsn{{grid-column:1/-1}}.vs .ph{{width:100%}}}}
.rs{{display:grid;grid-template-columns:32px 1fr;gap:12px;padding:14px 0;border-top:1px solid var(--line)}}.rn{{width:30px;height:30px;border-radius:50%;background:var(--pink);color:#fff;font-weight:800;display:grid;place-items:center}}.rs input[type=text]{{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;width:min(320px,100%);margin-top:6px}}.hint{{font-size:14px;color:var(--mute);margin:4px 0 8px}}
details.more{{margin:10px 0;border:1px solid var(--line);border-radius:10px;padding:8px 12px;background:#fff}}details.more summary{{cursor:pointer}}.agrid{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}}.agrid input{{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px}}@media(max-width:600px){{.agrid{{grid-template-columns:1fr}}}}
.protobtn{{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;font-weight:700;padding:10px 18px;border-radius:12px}}
table.al td{{font-size:14px}}.chal{{border:1px solid var(--line);border-left:4px solid #E0A100;border-radius:10px;padding:10px 14px;margin:0 0 10px}}.chal.ok{{border-left-color:var(--ok)}}.chal p{{margin:2px 0}}.chal .st{{font-size:12px;font-weight:800;text-transform:uppercase;color:var(--warn)}}.chal.ok .st{{color:var(--ok)}}
.sw-wrap{{overflow-x:auto;border:1px solid var(--line);border-radius:14px;padding:12px;background:#fff}}.sl{{display:grid;gap:0 10px;min-width:640px}}
[hidden]{{display:none!important}}
.whybox{{background:var(--soft);border-radius:12px;padding:10px 14px;margin:0 0 12px}}.whybox p{{margin:4px 0}}.nextbox{{margin-top:12px;border:1.5px dashed var(--line);border-radius:12px;padding:10px 14px;background:#fff}}.nextbox ol{{margin:6px 0 0;padding-left:20px}}.nextbox li{{margin:3px 0}}
.pflows{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:12px 0}}.pf{{display:flex;gap:10px;border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:#fff}}.key.sm{{width:26px;height:26px;border-radius:8px;font-size:13px;flex:none}}.pfs{{margin:6px 0 0;padding-left:18px;font-size:14px;color:var(--mute)}}
.fc{{margin:12px 0 0;color:#352D42}}#flows .fc{{width:min(96vw,1500px);position:relative;left:50%;transform:translateX(-50%)}}#flows .fc figcaption{{margin-left:auto;margin-right:auto}}.fcs{{overflow-x:auto;overflow-y:hidden;border:1px solid #e8e4f0;border-radius:12px;background:#fff;padding:6px}}.fc svg{{display:block;max-width:none}}.fc figcaption{{font-size:13px;color:#4a4458;margin:8px 2px;max-width:900px;line-height:1.5}}.elab{{paint-order:stroke;stroke:#fff;stroke-width:4px;font-weight:600}}
.ln-h{{font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:var(--mute);text-align:center;padding:6px 4px 10px;border-bottom:2px solid var(--line);margin-bottom:8px}}.ln-h.br{{text-align:left;color:var(--warn)}}
.ln-c{{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;min-height:70px;position:relative}}.ln-c.br{{align-items:stretch;gap:6px;padding-top:4px}}
.rail{{width:2px;background:var(--line);flex:1;opacity:.5}}.nd{{width:100%;background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:8px 10px;font-size:14px;position:relative}}.nd.pain{{border-color:var(--bad);background:var(--bads)}}.nd.newstep{{border-color:var(--pink);background:var(--pinks)}}
.no{{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--ink);color:#fff;font-size:11px;font-weight:800;margin-right:6px}}.dn{{color:#7a6a92;font-style:normal;font-size:16px;line-height:1.2}}
.bx{{font-size:13px;border-radius:8px;padding:6px 8px;background:var(--warns);border:1px solid #F0D58A}}.bx.error{{background:var(--bads);border-color:#F3B3BF}}
.ft{{font:inherit;font-size:14px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer}}.ft[aria-pressed=true]{{background:var(--ink);color:#fff;border-color:var(--ink)}}
.bluf{{margin:14px 0 4px;border-left:5px solid var(--pink);background:var(--pinks);border-radius:12px;padding:12px 16px;font-size:16.5px}}.bluf span{{font-size:14.5px;color:var(--mute)}}.bluf.ok{{border-color:var(--ok);background:var(--oks)}}
.bet{{background:var(--soft);border-radius:10px;padding:10px 12px;margin:12px 0 0;font-size:15px}}.bet span{{display:block;color:var(--mute);font-size:14px;margin-top:2px}}
.risk{{background:var(--warns);border-radius:10px;padding:10px 12px;margin:14px 0 0;font-size:14.5px}}
.act{{background:var(--pinks);border:2px solid var(--pink);border-radius:14px;padding:14px 16px;margin:18px 0 0;box-shadow:0 2px 10px rgba(217,0,141,.12)}}
.acth{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;font-size:16px}}.badge-act{{background:var(--pink);color:#fff;font-weight:800;font-size:12.5px;letter-spacing:.03em;padding:4px 10px;border-radius:999px}}
.call .opts{{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}}.call .opt{{cursor:pointer;display:inline-flex;gap:8px;align-items:center;background:#fff;border:1.5px solid var(--line);border-radius:10px;padding:10px 14px;font-weight:600;min-height:44px}}.call .opt:has(input:checked){{border-color:var(--pink);background:#fff}}
.call textarea{{width:100%;margin:10px 0 0;background:#fff}}.call.need textarea{{border-color:var(--bad)}}
.done-tick{{display:none;margin-left:auto;color:var(--ok);font-weight:800}}.act.done{{background:var(--oks);border-color:var(--ok);box-shadow:none}}.act.done .badge-act{{background:var(--ok)}}.act.done .done-tick{{display:inline}}
.rs.act{{padding:14px;margin:8px 0}}.q.act table{{background:#fff}}
.said{{font-size:14px;background:var(--soft);border-radius:8px;padding:6px 10px;margin:12px 0 0}}.agreed{{border:2px solid var(--ok);border-radius:14px;padding:14px 16px;background:var(--oks)}}.agreed p{{margin:4px 0 0}}.note{{background:var(--warns);border-radius:10px;padding:8px 12px}}
.dock{{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid var(--line);padding:10px max(4vw,16px);display:flex;gap:12px;align-items:center;justify-content:space-between;z-index:5;box-shadow:0 -4px 14px rgba(22,16,33,.07)}}#dockt{{font-size:14px;color:var(--mute);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}}
.tm{{text-decoration:underline dotted #7a6a92;text-underline-offset:3px;cursor:help;position:relative}}.tm.on::after{{content:attr(data-m);position:absolute;left:0;top:1.6em;z-index:6;width:max-content;max-width:260px;background:var(--ink);color:#fff;font-size:13px;line-height:1.4;padding:6px 10px;border-radius:8px}}
code{{font-size:12.5px}}
</style></head><body>
<header><div class="eb">Concept · {e(status)}</div><h1>{e(c["title"])}</h1><p class="mute">{e(c["app"])} · decided by {e(c["decider"])} · about 10 minutes to read</p>
{bluf}</header>
<nav><div><a href="#problem">1. Problem</a><a href="#today">2. Today</a><a href="#concepts">3. {"Two ways" if len(c["concepts"]) > 1 else "The concept"}</a><a href="#flows">Flow charts</a><a href="#app">4. Today vs proposed</a><a href="#proto">5. Prototype</a><a href="#align">6. Alignment</a><a href="#decide">7. Pick</a></div></nav>
<main>{problem}{todaysec}{concepts}{flows}{onapp}{protosec}{align}{compare}{foot}</main>
{"" if agreed else '<div class="dock"><span id="dockt"></span><button type="button" id="copy2">Copy my reply</button></div>'}
<script>
document.querySelectorAll('.ft').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.ft').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.fl').forEach(d=>d.hidden=d.dataset.f!==b.dataset.f)}});
document.querySelectorAll('.sw').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.sw').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.onapp').forEach(d=>d.hidden=d.dataset.c!==b.dataset.c)}});
const TERMS={terms_js};
(function(){{const V=[];TERMS.forEach(t=>{{const m=t.term.match(/^(.*?)\\s*\\((.*)\\)$/);(m?[m[1],m[2]]:[t.term]).forEach(w=>V.push([w,t.means]))}});if(!V.length)return;
V.sort((a,b)=>b[0].length-a[0].length);const esc=w=>w.replace(/[.*+?^${{}}()|[\\]\\\\]/g,'\\\\$&');const RE=new RegExp('\\\\b('+V.map(v=>esc(v[0])).join('|')+')s?\\\\b','gi');
const mean=w=>{{const l=w.toLowerCase();const v=V.find(v=>l===v[0].toLowerCase()||l===v[0].toLowerCase()+'s');return v?v[1]:''}};
const W=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT,{{acceptNode:n=>n.parentElement.closest('svg,details.terms,pre,textarea,script,label,.tm,button,h2,code')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}});
const N=[],SEEN=new WeakMap();while(W.nextNode())N.push(W.currentNode);N.forEach(n=>{{const t=n.nodeValue;RE.lastIndex=0;if(!RE.test(t))return;const box=n.parentElement.closest('article,.card,.job,.q,section');if(!SEEN.has(box))SEEN.set(box,new Set());const sn=SEEN.get(box);const f=document.createDocumentFragment();let i=0;t.replace(RE,(m,_,o)=>{{const k=mean(m);if(sn.has(k))return m;sn.add(k);f.append(t.slice(i,o));const a=document.createElement('span');a.className='tm';a.tabIndex=0;a.dataset.m=k;a.title=k;a.textContent=m;f.append(a);i=o+m.length}});f.append(t.slice(i));n.replaceWith(f)}});
document.addEventListener('click',ev=>{{const x=ev.target.closest('.tm');document.querySelectorAll('.tm.on').forEach(y=>{{if(y!==x)y.classList.remove('on')}});if(x)x.classList.toggle('on')}})}})();
const out=document.getElementById('out');
if(out){{
const K='cd-'+location.pathname+document.title;let S={{}};try{{S=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(x){{}}
const save=()=>{{try{{localStorage.setItem(K,JSON.stringify(S))}}catch(x){{}}}};
document.querySelectorAll('.call').forEach(d=>{{const p=d.dataset.part,ta=d.querySelector('textarea'),v=S[p]||{{}};if(v.c){{const i=d.querySelector('input[value="'+v.c+'"]');if(i)i.checked=true}}ta.value=v.w||'';ta.hidden=v.c!=='Change';
d.querySelectorAll('input').forEach(i=>i.addEventListener('change',()=>{{S[p]={{c:i.value,w:ta.value}};ta.hidden=i.value!=='Change';if(!ta.hidden)ta.focus();save();upd()}}));ta.oninput=()=>{{S[p]=Object.assign(S[p]||{{}},{{w:ta.value}});save();upd()}}}});
const Q={qids};
function role(){{const r=document.querySelector('input[name=_role]:checked');const d=r&&r.value==='decider';document.getElementById('step2').hidden=!d;document.getElementById('n3').textContent=d?'3':'2';document.getElementById('n4').textContent=d?'4':'3';document.getElementById('nexthint').innerHTML=d?'<li>Paste it in Claude Code, where the agent is running, and press Enter.</li><li>In about 10 to 20 minutes the agent answers every note, updates this page (same link) and tells you what changed.</li><li>If you picked a concept, it writes the hand-off file for Solution to Design instead, and the run ends.</li>':'<li>Send it to '+document.getElementById('reply').dataset.d+' on Slack or WhatsApp.</li><li>They paste it to the agent. Within the next round your note shows on this page, under the part it is about, with what changed.</li><li>If you hear nothing in a day, remind them: notes are only read once they are pasted.</li>';document.getElementById('sendhint').textContent=d?'Copy, then paste it in Claude Code, where the agent is running.':'Copy, then send it to '+document.getElementById('reply').dataset.d+' (Slack or WhatsApp). They paste it to the agent.';if(!d){{const n=document.querySelector('input[name=_pick][value=""]');if(n)n.checked=true}}}}
function text(){{role();const L=[];const nm=(document.getElementById('who').value||'').trim();if(nm)L.push('From: '+nm);const pk=document.querySelector('input[name=_pick]:checked');if(pk&&pk.value)L.push(pk.value==='second'?'Add a second concept':'Pick: Concept '+pk.value);
document.querySelectorAll('.call').forEach(d=>{{const v=S[d.dataset.part];if(!v||!v.c)return;const w=(v.w||'').trim().replace(/\\s+/g,' ');const need=v.c==='Change'&&w.split(' ').length<3;d.classList.toggle('need',need);L.push(d.dataset.label+': '+v.c+(v.c==='Change'?': '+(need?'[say what to change]':w):''))}});
const dd=document.querySelector('input[name=_role]:checked');const a=(dd&&dd.value==='decider'?Q:[]).map(q=>{{const c=document.querySelector('input[name="'+q+'"]:checked');return c?q+' '+c.value:''}}).filter(Boolean);if(a.length)L.push(a.join(', '));
const g=id=>(document.getElementById(id).value||'').trim().replace(/\\s+/g,' ');if(g('a_owner')&&g('a_what'))L.push('Aligned with '+g('a_owner')+': '+g('a_what')+'.'+(g('a_sugg')?' Suggestion: '+g('a_sugg')+'.':'')+(g('a_conf')?' Conflict: '+g('a_conf')+'.':'')+' Words: "'+(g('a_words')||g('a_what'))+'"'+(g('a_link')?' Link: '+g('a_link'):''));
if(g('sugg'))L.push('Suggestion: '+g('sugg'));if(g('proto'))L.push('Prototype: '+g('proto'));const n=document.getElementById('note').value.trim();if(n)L.push('Note: '+n);return L.join('\\n')}}
function upd(){{const t=text();out.textContent=t;const cs=[...document.querySelectorAll('.call')];let n=0;cs.forEach(x=>{{const v=S[x.dataset.part];const ok=v&&v.c&&!(v.c==='Change'&&(v.w||'').trim().split(/\\s+/).length<3);x.classList.toggle('done',!!ok);if(ok)n++}});
const d=document.getElementById('dockt');if(d)d.innerHTML='<b>Your calls: '+n+' of '+cs.length+' done</b>'+(n<cs.length?' · the pink boxes need you':' · now copy your reply')}}
document.addEventListener('change',upd);document.addEventListener('input',upd);upd();
function say(x){{document.getElementById('st').textContent=x;const d=document.getElementById('dockt');if(d){{d.textContent=x;setTimeout(upd,3500)}}}}
document.getElementById('copy').onclick=()=>{{const t=text();if(t.includes('[say what to change]')){{say('Say what to change for each Change first.');return}}navigator.clipboard.writeText(t).then(()=>say('Copied. Paste it to the agent.'),()=>{{const r=document.createRange();r.selectNodeContents(out);getSelection().removeAllRanges();getSelection().addRange(r);say('Selected. Press Cmd+C or Ctrl+C.')}})}};
document.getElementById('copy2').onclick=()=>document.getElementById('copy').click();
}}
</script></body></html>'''


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    c = json.load(open(sys.argv[1], encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(base, "CONCEPT_PAGE.html")
    open(out, "w", encoding="utf-8").write(build(c, base))
    print(f"wrote {out}")
