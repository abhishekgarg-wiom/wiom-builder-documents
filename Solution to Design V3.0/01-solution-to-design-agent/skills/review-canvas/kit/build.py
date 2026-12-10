#!/usr/bin/env python3
"""build.py: the review canvas from a spec (Solution to Design V3.0, S4f and F9).

    python3 build.py SPEC.json OUT_DIR          writes OUT_DIR/project/ (boards in page folders) + canvas.json;
                                                only boards whose content changed are rewritten (OUT_DIR/changed.txt)
    python3 build.py SPEC.json OUT_DIR --check  only checks the spec

SPEC.json (paths relative to it):
  {"title": "...", "screens": "screens.py",        # the run's own screens module, built on kit/parts.py
   "stage": "Review 1" | "Review 2",                # the reply's first line, as the working prototype writes it
   "canvas_url": "https://claude.ai/artifact/...",  # optional: navigation links open boards by #artboard-
   "prototype_url": "https://claude.ai/artifact/...",   # the working prototype: "Play this journey" and "Give your input";
                                                    # required at Review 1 and 2

   "hierarchy": ["../SCREEN_HIERARCHY.md"],         # slot ids -> the "What changed" notes
   "pages": [{"id": "overview", "name": "Overview"}, ...],
   "overview": {"heading": "...", "what": "...", "how": "...",
                "groups": [{"title": "...", "sub": "...", "board": "pw/hf1.dc.html",
                            "cases": [["CC-1", "Save refused", "pw/cc01.dc.html"], ...]}]},
   "boards": [{"path": "pw/hf1.dc.html", "page": "password", "title": "...", "ids": ["HF-1"], "case": "HF-1",
               "heading": "...", "when": "...", "gets": "...", "gap": 280,
               "screens": [{"key": "a", "col": 0, "row": 0, "screen": "manage", "args": [], "kwargs": {},
                            "name": "caption", "note": "small caption line", "tags": [], "shipped_words": false}],
               "links":   [{"key": "x", "col": 3, "row": 1, "title": "Save refused", "sub": "on the password page"}],
               "dev": ["What development needs to do for this case, one line each"],   # required at Reviews 1 and 2
               "flows":   [{"from": "a", "to": "b", "label": "taps Save"},
                           {"from": "b", "branch": [["c", "accepted"], ["x", "refused"]]},
                           {"from": "c", "down": "d", "label": "same moment"}]}],
   "decisions": [{"id": "DD-1", "board": "pw/hf1.dc.html", "q": "...", "sug": "a", "why": "...",
                  "opts": [{"k": "a", "t": "...", "goal": "...", "effort": "...", "risk": "...", "team": "...",
                            "screen": "fn", "args": [], "kwargs": {}}]}]}

The check fails: a board without heading, when or gets; a screen without a name; an arrow not left to right on one
row, or without a label; a branch whose targets are not in one column, or an arrow without its case; a down arrow
leaving its column; a key used twice; a decision without four rows on every option, a valid suggestion, a why, or a
screen per option. The build fails: a change (an orange frame) with no description (slot= found in the hierarchy,
or what=); new words over the copy limits (parts.LIMITS) on a screen not marked "shipped_words".
"""
import importlib.util, json, os, re, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board import Board, Y0, ROWP, FW, FH, frame, plain
import decisions as DEC
import html as _H
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "working-prototype", "kit"))
from brief import check_brief  # one brief.json feeds the working prototype and this canvas

ROW_KEYS = ("goal", "effort", "risk", "team")


def load_screens(path):
    spec = importlib.util.spec_from_file_location("run_screens", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec.loader.exec_module(mod)
    return mod


def flat(path):
    return path.replace("/", "-")


def anchor(path):
    return re.sub(r"[^A-Za-z0-9_-]", "-", flat(path)[: -len(".dc.html")])


def play(spec, case=None, q=None, step=None):
    """a link into the working prototype: at a case and step, or at a panel (reply, brief, ptab-choices).
    Letters, digits and dashes only (#case-<id>-step-<n>): the claude.ai viewer passes that form on, as it does the
    canvas's own #page-<id>, where '=' and '&' may not survive (2026-12-10: links opened the prototype's first case)."""
    u = spec.get("prototype_url")
    if not u:
        return None
    if case:
        return u + "#case-" + re.sub(r"[^A-Za-z0-9_-]", "-", case) + (f"-step-{int(step)}" if step else "")
    return u + ("#" + q if q else "")


def href(spec, path):
    url = spec.get("canvas_url")
    return f"{url}#artboard-{anchor(path)}" if url else "/" + flat(path)


def hierarchy(spec, base):
    """slot id -> its intent, from the hierarchy files' slot tables: | n | slot.id | role | intent | ..."""
    slots = {}
    for rel in spec.get("hierarchy", []):
        p = os.path.join(base, rel)
        if not os.path.exists(p):
            continue
        for ln in open(p, encoding="utf-8"):
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            if len(c) >= 4 and re.fullmatch(r"\d+", c[0]) and re.fullmatch(r"[\w.-]+", c[1]):
                slots[c[1]] = re.split(r";|\s\(pending|\s`\(", c[3])[0].strip().rstrip(".")
    return slots


def check(spec):
    errs = []
    for b in spec.get("boards", []):
        p = b.get("path", "?")
        for k in ("heading", "when", "gets", "page", "title"):
            if not b.get(k):
                errs.append(f"{p}: no {k}")
        keys = {}
        for s in b.get("screens", []) + b.get("links", []):
            if s["key"] in keys:
                errs.append(f"{p}: key {s['key']} used twice")
            keys[s["key"]] = s
        for s in b.get("screens", []):
            if not s.get("name"):
                errs.append(f"{p}: screen {s['key']} has no name")
        for f in b.get("flows", []):
            a = keys.get(f.get("from"))
            if not a:
                errs.append(f"{p}: flow from unknown key {f.get('from')}")
                continue
            if "to" in f:
                t = keys.get(f["to"])
                if not t or t["row"] != a["row"] or t["col"] <= a["col"]:
                    errs.append(f"{p}: arrow {f['from']} to {f['to']} must go right on the same row")
                if not f.get("label"):
                    errs.append(f"{p}: arrow {f['from']} to {f['to']} has no label (name the tap or event)")
            elif "branch" in f:
                ts = [keys.get(k) for k, _l in f["branch"]]
                if None in ts:
                    errs.append(f"{p}: branch from {f['from']} names an unknown key")
                elif len({t["col"] for t in ts}) != 1 or ts[0]["col"] <= a["col"]:
                    errs.append(f"{p}: branch from {f['from']}: targets must share one column to its right")
                if any(not l for _k, l in f["branch"]):
                    errs.append(f"{p}: branch from {f['from']}: every arrow names its case")
            elif "down" in f:
                t = keys.get(f["down"])
                if not t or t["col"] != a["col"] or t["row"] <= a["row"]:
                    errs.append(f"{p}: down arrow {f['from']} to {f['down']} must stay in one column")
    if spec.get("stage") in ("Review 1", "Review 2") or spec.get("brief"):
        if not spec.get("brief"):
            errs.append('no "brief": Reviews 1 and 2 open with the designer\'s brief (problem, objective, customer, '
                        'three jobs, today\'s flow, the solution, how it helps)')
        elif not spec.get("overview"):
            errs.append('"brief" needs an "overview": the brief sits at the top of the overview board')
        for bs in spec.get("boards", []):
            if not [d for d in bs.get("dev", []) + [x for sc in bs.get("screens", []) for x in sc.get("dev", [])] if str(d).strip()]:
                errs.append(f'{bs.get("path")}: no "dev" lines (the note below the board: what development needs to do; '
                            'write "Nothing: today\'s screens only" when so)')
        if not str(spec.get("prototype_url", "")).startswith("https://"):
            errs.append('no "prototype_url": at Reviews 1 and 2 every board has "Play this journey" and "Give your input" '
                        '(the working prototype, published first)')
    paths = {b["path"] for b in spec.get("boards", [])}
    for d in spec.get("decisions", []):
        w = f"decision {d.get('id', '?')}"
        if d.get("board") not in paths:
            errs.append(f"{w}: board {d.get('board')} is not on the canvas")
        if not d.get("q") or not d.get("why"):
            errs.append(f"{w}: needs its question and a why")
        ks = [o.get("k") for o in d.get("opts", [])]
        if len(ks) < 2 or d.get("sug") not in ks:
            errs.append(f"{w}: needs two or more options and a suggestion among them")
        for o in d.get("opts", []):
            miss = [r for r in ROW_KEYS if not str(o.get(r, "")).strip()]
            if miss:
                errs.append(f"{w} option {o.get('k')}: missing {', '.join(miss)} (write \"Not measured.\" when unknown)")
            if not o.get("screen"):
                errs.append(f"{w} option {o.get('k')}: no screen (the pill swaps to it)")
    return errs


def run_screen(S, s, slots, where, errs):
    import parts
    parts.take()
    html = getattr(S, s["screen"])(*s.get("args", []), **s.get("kwargs", {}))
    chg, lint = parts.take()
    notes = []
    for i, c in enumerate(chg, 1):
        text = slots.get(c["slot"]) if c["slot"] else None
        text = text or c["what"]
        if c["slot"] and c["slot"] not in slots and not c["what"]:
            errs.append(f"{where}: change {i} names slot {c['slot']}, not in the hierarchy files")
        elif not text:
            errs.append(f"{where}: change {i} ({c['kind']}) has no description: give slot= or what=")
        notes.append((f"{c['kind']} {i}", text or "?"))
    if lint and not s.get("shipped_words"):
        errs += [f"{where}: {l}" for l in lint]
    return html, notes


def load_brief(spec, base):
    b = spec.get("brief")
    if isinstance(b, str):
        p = os.path.join(base, b)
        return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    return b or {}


def _e(t):
    return _H.escape(str(t))


def _h(text, w, line=20, cpl=None):
    """height of a text card: header + body lines (about 8 px a character at 14 px)."""
    n = max(1, -(-len(re.sub(r"<[^>]+>", "", text)) * 8 // max(80, w - 40)))
    return 70 + n * line


def draw_brief(b, B, spec, S, slots, errs, y, W=2272):
    """The designer's brief at the top of the overview board. Returns the next free y."""
    X = 64
    sec = lambda yy, t, sub="": b.raw_card(
        f'<div style="position:absolute;left:{X}px;top:{yy}px;width:{W}px;font-family:\'Noto Sans\',sans-serif">'
        f'<div style="font-size:26px;line-height:34px;font-weight:700;color:#161021">{t}</div>'
        + (f'<div style="font-size:15px;line-height:22px;color:#5C5570;margin-top:2px">{sub}</div>' if sub else "") + '</div>',
        X + W, yy + 60) or yy + 70
    y = sec(y, "Before you review", "What a designer needs to know first. Read this, then open the journeys below.")
    half = (W - 32) // 2
    o = B.get("objective", {})
    obj = "".join(f'<div><b>{k}:</b> {_e(o[v])}</div>' for k, v in (("Measure", "measure"), ("Today", "today"), ("Target", "target")) if o.get(v))
    hp = max(_h(B["problem"], half), 70 + 22 * len(re.findall('<div>', obj)) + 20)
    b.textcard(X, y, half, hp, "The problem", _e(B["problem"]))
    b.textcard(X + half + 32, y, half, hp, "The objective", obj, tone="#FFFFFF")
    y += hp + 32
    hc = _h(B["customer"], W)
    b.textcard(X, y, W, hc, "Who the customer is", _e(B["customer"]))
    y += hc + 32
    jw = (W - 64) // 3
    J = B.get("jobs", {})
    hj = max(_h(J.get(k, ""), jw) for k in ("functional", "emotional", "social"))
    for i, (k, t) in enumerate((("functional", "Job: functional"), ("emotional", "Job: emotional"), ("social", "Job: social"))):
        b.textcard(X + i * (jw + 32), y, jw, hj, t, _e(J.get(k, "")), tone="#FFF5FB", border="#FFB2E4")
    y += hj + 56
    tf = B.get("today_flow", {})
    st = tf.get("steps", [])
    if st:
        y = sec(y, "Today's journey", "As the customer lives it today. Red = where it breaks. Below a step: what happens when it goes wrong.")
        cw, gap = 300, 120
        ch = max(_h((s.get("who", "") + s["l"] + (" Breaks here: " + s["pain"] if s.get("pain") else "")), cw) for s in st) + 10
        nodes = []
        for i, s in enumerate(st):
            body = _e(s["l"]) + (f'<div style="color:#B3141F;margin-top:6px;font-weight:600">Breaks here: {_e(s["pain"])}</div>' if s.get("pain") else "")
            nodes.append(b.textcard(X + i * (cw + gap), y, cw, ch, _e(s.get("who") or f"Step {i + 1}"), body, tone="#FFFFFF",
                                    border="#D92130" if s.get("pain") else "#D7D3E0"))
        end = b.textcard(X + len(st) * (cw + gap), y, cw, ch, "How it ends", _e(tf.get("end", "")), tone="#F7F5FA", border="#352D42")
        for i in range(len(st)):
            b.arrow(nodes[i], nodes[i + 1] if i + 1 < len(st) else end, "then" if i + 1 < len(st) else "")
        below = {}
        yb = y + ch
        for br in tf.get("branches", []):
            a = below.get(br["at"], nodes[br["at"]])
            hb = _h(br["l"], cw)
            n = b.textcard(a.x, a.b + 110, cw, hb, "If " + _e(br["if"]), _e(br["l"]), tone="#FFFFFF", border="#B9B3C4")
            b.vert(a, n, "if " + _e(br["if"]))
            below[br["at"]] = n
            yb = max(yb, n.b)
        y = yb + 56
    ts = spec.get("today_screens", [])
    if ts:
        y = sec(y, "Today's screens", "Today's app as it is, rebuilt from its screenshots. Nothing here is new.")
        for i, s in enumerate(ts):
            html, notes = run_screen(S, s, slots, f"today screen {s.get('screen')}", errs)
            b.phone(X + i * (FW + 80), 0, html, _e(s.get("name", "")), "today's screen, no change", y=y, changes=None)
        y += FH + 200
    y = sec(y, "The new solution")
    hs = max(_h(B["solution"], half), sum(_h(h, half) - 50 for h in B.get("helps", [])) + 40)
    b.textcard(X, y, half, hs, "The solution in words", _e(B["solution"]), tone="#FFFFFF")
    b.textcard(X + half + 32, y, half, hs, "How it helps", "".join(f"<div style='margin-bottom:6px'>· {_e(h)}</div>" for h in B.get("helps", [])), tone="#E1FAED", border="#9BE3BF")
    y += hs + 32
    ds = spec.get("decisions", [])
    if ds:
        items = "".join(f'<div style="margin-bottom:6px">{n}. <a href="{_e(href(spec, f"choices/d{n}.dc.html"))}" '
                        f'style="color:#B0007A;text-decoration:none;font-weight:600">{_e(d["q"])} &#8594;</a></div>' for n, d in enumerate(ds, 1))
        hd = 110 + 30 * len(ds) + 50
        b.textcard(X, y, W, hd, "What you decide here (" + str(len(ds)) + ")", items + '<div style="margin-top:8px">The <b>Design choices</b> page shows the options of each choice side by side, with the goal, customer effort, risk and team effort and the suggestion in notes below them. <b>Give your input in the prototype</b>: '
                   + (f'<a href="{_e(play(spec, q="reply"))}" style="color:#B0007A;font-weight:600">open it</a>, ' if play(spec) else '')
                   + 'pick an option on each choice beside the phones (or write something new), add notes, then press Copy my reply and paste it in the chat. You can also pick on the choice cards here in Play mode, or leave a comment on any screen.</div>', tone="#FFF5FB", border="#D9008D")
        y += hd + 32
    return sec(y + 24, "Every journey and case", "Each card opens its board. Orange dashed frames on a screen mark what is new or changed against today.") + 20


def stickies(notes, bb, y):
    """Sticky notes below a case board, one under each screen (procedure owner, 2026-12-10: "sticky note kind of box
    below artboard to mentioned the changed and all", "below each screen"): what changed on that screen (from its
    marks) and what development needs to do for it (the screen's "dev"); one more for the board's own "dev" lines
    (backend, messages, tracking). Returns the height they take."""
    W = 380
    est = lambda ls: min(int(W * 4 / 3), 60 + sum(-(-len(l) * 9 // (W - 50)) for l in ls) * 26)
    key, tops, hmax = anchor(bb.path), {}, 0
    for i, (x, text, fill) in enumerate(getattr(bb, "optnotes", []), 1):
        notes[f"o{i}-{key}"] = {"x": x, "y": y, "w": W, "size": "s", "fill": fill, "page": bb.page, "text": text}
        hmax = max(hmax, est(text.split("\n")))
    for n, (x, yy, name, chg, dev) in enumerate(sorted(getattr(bb, "shots", []), key=lambda t: (t[1], t[0])), 1):
        lines = [name] + ([f"Changed: {t} · {c}" for t, c in chg] or ["No change: today's screen"]) + [f"Build: {d}" for d in dev]
        top = tops.get(x, y)
        h = est(lines)
        notes[f"s{n}-{key}"] = {"x": x, "y": top, "w": W, "size": "s", "page": bb.page,
                                "fill": "orange" if chg else ("blue" if dev else "gray"), "text": "\n".join(lines)}
        tops[x] = top + h + 40
        hmax = max(hmax, tops[x] - y)
    dev = getattr(bb, "dev", [])
    if dev:
        x = max([t[0] for t in getattr(bb, "shots", [])] or [0]) + W + 80 + 200
        lines = ["Across this case (backend, messages, tracking)"] + [f"{i}. {d}" for i, d in enumerate(dev, 1)]
        notes[f"dev-{key}"] = {"x": x, "y": y, "w": 520, "size": "s", "fill": "blue", "page": bb.page, "text": "\n".join(lines)}
        hmax = max(hmax, min(700, 60 + sum(-(-len(l) * 9 // 470) for l in lines) * 26))
    return hmax


def build(spec_path, out):
    spec = json.load(open(spec_path, encoding="utf-8"))
    errs = check(spec)
    if errs:
        print("check: FAIL\n  " + "\n  ".join(errs))
        return 1
    base = os.path.dirname(os.path.abspath(spec_path))
    S = load_screens(os.path.join(base, spec["screens"]))
    slots = hierarchy(spec, base)
    store = "s2d-canvas:" + re.sub(r"\W+", "-", spec["title"]).strip("-").lower()
    case_order = [b["path"] for b in spec["boards"]]
    boards, extra, errs = [], [], []   # extra: (path, page, title, html, w, h, beside)
    ov = spec.get("overview")
    if ov:
        b = Board("Main.dc.html", "Overview: all journeys and cases", "overview", ["overview"], ov["heading"], ov["what"],
                  ov.get("how"), labels=("What is here:", "How it is drawn:"))
        if spec.get("decisions"):
            b.nav = [("Your reply: picks, notes and Copy my reply", href(spec, "Reply.dc.html"))]
        y, JX, CX = 340, 64, 684
        B = load_brief(spec, os.path.dirname(os.path.abspath(spec_path)))
        if spec.get("brief"):
            be = check_brief(B, "brief")
            if be:
                print("check: FAIL\n  " + "\n  ".join(be))
                return 1
            b.nav = ([("&#9654; Open the prototype", play(spec, q="brief"))] if play(spec) else []) + \
                ([("Your reply", href(spec, "Reply.dc.html"))] if spec.get("decisions") else [])
            y = draw_brief(b, B, spec, S, slots, errs, y)
        for g in ov.get("groups", []):
            cases = g["cases"] or [["", "(main journey only)"]]
            total = len(cases) * 76 + (len(cases) - 1) * 20
            kids = [b.textcard(CX, y + i * 96, 900, 76, c[0], c[1], href=href(spec, c[2]) if len(c) > 2 else None)
                    for i, c in enumerate(cases)]
            jn = b.textcard(JX, y + total // 2 - 80, 420, 160, g["title"], g.get("sub", ""), tone="#FFE5F6",
                            border="#FFB2E4", href=href(spec, g["board"]) if g.get("board") else None)
            b.branch(jn, [(k, "", 1) for k in kids], g["title"])
            y += total + 120
        boards.append(b)
    for i, bs in enumerate(spec["boards"]):
        b = Board(bs["path"], bs["title"], bs["page"], bs.get("ids", []), bs["heading"], bs["when"], bs["gets"])
        b.nav = ([("&#9654; Play this journey", play(spec, bs["case"]))] if play(spec) and bs.get("case") else []) + [("Overview", href(spec, "Main.dc.html"))]
        if i:
            b.nav.append(("&#8249; previous case", href(spec, case_order[i - 1])))
        if i + 1 < len(case_order):
            b.nav.append(("next case &#8250;", href(spec, case_order[i + 1])))
        gap = bs.get("gap", 280)
        X = lambda c: 64 + c * (FW + gap)
        nodes = {}
        for s in bs.get("screens", []):
            html, notes = run_screen(S, s, slots, f"{bs['path']} screen {s['key']}", errs)
            stp = s.get("step", [x["key"] for x in bs.get("screens", [])].index(s["key"]) + 1)
            pu = play(spec, bs["case"], step=stp) if play(spec) and bs.get("case") else None
            nodes[s["key"]] = b.phone(X(s["col"]), s["row"], html, s["name"], s.get("note", ""), s.get("tags", []), changes=notes,
                                      dev=s.get("dev", []), play=pu)
        for l in bs.get("links", []):
            nodes[l["key"]] = b.linkcard(X(l["col"]), Y0 + l["row"] * ROWP + FH // 2, l["title"], l.get("sub", ""))
        for f in bs.get("flows", []):
            a = nodes[f["from"]]
            if "to" in f:
                b.arrow(a, nodes[f["to"]], f["label"], f.get("lines", 1))
            elif "branch" in f:
                b.branch(a, [(nodes[k], l, 1) for k, l in f["branch"]], f.get("aria", "screen"))
            else:
                b.vert(a, nodes[f["down"]], f.get("label", ""))
        b.dev = bs.get("dev", [])
        boards.append(b)
    ds = spec.get("decisions", [])
    titles = {bs["path"]: bs["title"] for bs in spec["boards"]}
    pages = {bs["path"]: bs["page"] for bs in spec["boards"]}
    for n, d in enumerate(ds, 1):
        phones = {}
        for o in d["opts"]:
            html, _notes = run_screen(S, o, slots, f"decision {d['id']} option {o['k']}", errs)
            phones[o["k"]] = frame(html)
        path = os.path.dirname(d["board"]) + f"/choice-{n}.dc.html" if "/" in d["board"] else f"choice-{n}.dc.html"
        nav = ([("&#9654; Give your input in the prototype", play(spec, q="ptab-choices"))] if play(spec) else []) + \
            [("Overview", href(spec, "Main.dc.html")), ("the case", href(spec, d["board"])), ("Your reply", href(spec, "Reply.dc.html"))]
        html, w, h = DEC.decision_board(d, store, titles[d["board"]], phones, n, nav)
        extra.append((path, pages[d["board"]], f"Choice {n}: {d['q']}", html, w, h, d["board"]))
    # the Design choices page (procedure owner, 2026-12-10: "a page where design choice are required and add the reasons
    # like goals etc everything in the note so i can make the visual choice"): one board per choice, its options side
    # by side, each option's four rows and the suggestion in sticky notes below.
    if ds and not any(pg["id"] == "choices" for pg in spec["pages"]):
        spec["pages"].append({"id": "choices", "name": "Design choices"})
    L = lambda k: str(k).upper()
    for n, d in enumerate(ds, 1):
        b = Board(f"choices/d{n}.dc.html", f"Choice {n}: {d['q']}", "choices", [f"Choice {n}"], _e(d["q"]),
                  _e(titles[d["board"]]), f"{L(d['sug'])}. {_e(d.get('why', ''))}", labels=("For:", "Suggested:"), legend=False)
        b.nav = ([("&#9654; Give your input in the prototype", play(spec, q="ptab-choices"))] if play(spec) else []) + \
            [("Overview", href(spec, "Main.dc.html")), ("the case", href(spec, d["board"]))]
        b.optnotes = []
        for i, o in enumerate(d["opts"]):
            html, _n = run_screen(S, o, slots, f"choice {n} option {o['k']}", errs)
            x = 64 + i * (FW + 160)
            sug = o["k"] == d["sug"]
            b.phone(x, 0, html, f"{L(o['k'])} · {_e(o['t'])}" + (" (suggested)" if sug else ""), "", [], changes=None,
                    play=play(spec, q="ptab-choices"))
            b.optnotes.append((x, "\n".join([f"{L(o['k'])} · {o['t']}" + (" (suggested)" if sug else ""),
                                              f"Goal: {o['goal']}", f"Customer effort: {o['effort']}",
                                              f"Risk: {o['risk']}", f"Team effort: {o['team']}"]), "green" if sug else "gray"))
        b.optnotes.append((64 + len(d["opts"]) * (FW + 160), "\n".join([
            f"Why {L(d['sug'])} is suggested: {d.get('why', '')}",
            "How to answer: pick an option in the prototype (Give your input, top right), or comment on the option you want here. "
            "Something new is welcome too."]), "pink"))
        boards.append(b)
    if ds:
        rd = [dict(d, case=titles[d["board"]]) for d in ds]
        html, w, h = DEC.reply_board(rd, store, spec.get("stage", "Review"), spec["title"],
                                     ([("&#9654; Give your input in the prototype", play(spec, q="reply"))] if play(spec) else []) + [("Overview", href(spec, "Main.dc.html"))])
        extra.append(("Reply.dc.html", "overview", "Your reply", html, w, h, "Main.dc.html"))
    if errs:
        print("build: FAIL\n  " + "\n  ".join(errs))
        return 1
    proj = os.path.join(out, "project")
    os.makedirs(proj, exist_ok=True)
    old = os.path.join(proj, "canvas.json")
    at = (json.load(open(old))["createdOnFiles"]["at"] if os.path.exists(old)
          else datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"))
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": at}, "title": spec["title"], "launch": {"view": "canvas"},
              "pages": spec["pages"], "boards": {}, "order": [], "notes": {}, "designSystems": []}
    changed, ypage, placed = [], {}, {}

    def write(path, html):
        p = os.path.join(proj, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != html:
            open(p, "w", encoding="utf-8").write(html)
            changed.append(path)

    for bb in boards:
        html, W, H = bb.html()
        write(bb.path, html)
        yy = ypage.get(bb.page, 0)
        canvas["boards"][bb.path] = {"x": 0, "y": yy, "w": W, "h": H, "title": plain(bb.title), "page": bb.page}
        canvas["order"].append(bb.path)
        placed[bb.path] = (W, yy, H)
        nh = stickies(canvas["notes"], bb, yy + H + 40)
        ypage[bb.page] = yy + H + 160 + (nh + 60 if nh else 0)
    side = {}
    for path, page, title, html, w, h, beside in extra:
        write(path, html)
        W, yy, H = placed[beside]
        x = W + 160 + side.get(beside, 0)
        side[beside] = side.get(beside, 0) + w + 80
        canvas["boards"][path] = {"x": x, "y": yy, "w": w, "h": h, "title": plain(title), "page": page, "is_interactive": True}
        canvas["order"].append(path)
    for n in canvas["notes"].values():   # full words for codes on every note too
        n["text"] = plain(n["text"])
    idx = json.dumps(canvas, ensure_ascii=False, indent=1)
    if not os.path.exists(old) or open(old, encoding="utf-8").read() != idx:
        open(old, "w", encoding="utf-8").write(idx)
        changed.append("canvas.json")
    open(os.path.join(out, "changed.txt"), "w").write("\n".join(changed) + ("\n" if changed else ""))
    print(f"{len(canvas['boards'])} boards; changed: {', '.join(changed) if changed else 'none'}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    if "--check" in sys.argv:
        e = check(json.load(open(sys.argv[1], encoding="utf-8")))
        print("check: PASS" if not e else "check: FAIL\n  " + "\n  ".join(e))
        sys.exit(1 if e else 0)
    sys.exit(build(sys.argv[1], sys.argv[2]))
