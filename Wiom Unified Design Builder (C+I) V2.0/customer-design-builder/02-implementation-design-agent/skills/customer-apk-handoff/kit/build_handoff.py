#!/usr/bin/env python3
"""Assemble the APK handoff page: one self-contained HTML file.

    python3 build_handoff.py HANDOFF.json OUT.html [PAGE_URL]

Writes three files: OUT.html (the page), OUT.html.parity.md (the page against the APK)
and OUT.md (the review file: the page's content as Markdown, for reading and commenting
where the page cannot be opened). PAGE_URL is the published page's link; pass it once
the page is published, so the review file names it. It changes nothing in OUT.html.

HANDOFF.json (format: ../reference/handoff-format.md) names the capture folder
(capture.py's output), the truth file (apk_truth.py's output) and holds the written
content: sources, the spec-vs-APK differences, the PRD gaps, the checklist, the
questions. The prototype is built only from the capture folder:

  - every captured screen is the APK's own screenshot;
  - every tap target is the bounds of the node that was tapped during capture;
  - layout bounds and the measured spacing come from the same screen's UI dump;
  - a screen the capture could not reach is listed as blocked, never drawn.

The screen list is grouped by the screen id's flow prefix (hf1-, cc7-; anything else is a
start screen): Start, Main journeys (HF = Happy Flow), Unusual situations (CC = Corner
Case). A group's plain name and theme come from prototype.groups in handoff.json, else from
a table whose first column names the HF / CC id; themes are titled by prototype.themes.

page.links {"everyone": url, "canvas": url} draws the "Also see" strip at the top. With
page.kind "built-app" (the hand-over page "the built app, every screen") the build stops
unless both links are given, and the page takes the standard title and eyebrow.

So the prototype cannot show anything the APK did not show. The script refuses to
build when a link or the prototype's own settings point at a screen that was not
captured, or when a section cites a capture that does not exist. The parity report
fails when a captured screen is left out of the prototype, and says how many tap
targets the prototype has and which screens they reach.
"""
import base64
import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent


def jpeg_uri(png, width=822, quality=82):
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "x.jpg"
        r = subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", str(quality),
                            "--resampleWidth", str(width), str(png), "--out", str(out)], capture_output=True)
        if r.returncode or not out.exists():  # not macOS: embed the PNG as is
            return "data:image/png;base64," + base64.b64encode(Path(png).read_bytes()).decode()
        return "data:image/jpeg;base64," + base64.b64encode(out.read_bytes()).decode()


def nodes_dp(xml_path, dens):
    if not xml_path or not Path(xml_path).exists():
        return []
    xml = Path(xml_path).read_text(encoding="utf-8", errors="replace")
    out = []
    for m in re.finditer(r"<node [^>]*?/?>", xml):
        n = m.group(0)
        get = lambda k: (re.search(rf' {k}="([^"]*)"', n) or [None, ""])[1]
        b = [int(v) for v in re.findall(r"\d+", get("bounds"))]
        if len(b) != 4 or b[2] <= b[0] or b[3] <= b[1]:
            continue
        t = re.sub(r"&#(\d+);", lambda mm: chr(int(mm.group(1))), get("text") or get("content-desc"))
        out.append({"b": [round(b[0] / dens, 1), round(b[1] / dens, 1), round((b[2] - b[0]) / dens, 1),
                          round((b[3] - b[1]) / dens, 1)], "t": t[:80], "c": get("clickable") == "true"})
    return out


def measure(nodes, sel, w_dp):
    """The component's rect and its gaps to the nearest neighbours, all in dp."""
    hit = next((n for n in nodes if sel["text_contains"] in n["t"]), None)
    if not hit:
        return None
    x, y, w, h = hit["b"]
    box = [n for n in nodes if n["c"] and n["b"][0] <= x and n["b"][1] <= y
           and n["b"][0] + n["b"][2] >= x + w and n["b"][1] + n["b"][3] >= y + h and n["b"][2] < w_dp - 1]
    comp = min(box, key=lambda n: n["b"][2] * n["b"][3]) if box else hit
    cx, cy, cw, ch = comp["b"]
    inside = lambda n: n["b"][0] >= cx - 0.5 and n["b"][1] >= cy - 0.5 and n["b"][0] + n["b"][2] <= cx + cw + 0.5 and n["b"][1] + n["b"][3] <= cy + ch + 0.5
    others = [n for n in nodes if not inside(n) and n["b"][2] < w_dp - 1 and n["b"][3] < 600]
    above = [n for n in others if n["b"][1] + n["b"][3] <= cy + 0.5]
    below = [n for n in others if n["b"][1] >= cy + ch - 0.5]
    a = max(above, key=lambda n: n["b"][1] + n["b"][3]) if above else None
    b = min(below, key=lambda n: n["b"][1]) if below else None
    return {"label": sel.get("label", ""), "rect": comp["b"],
            "above": round(cy - (a["b"][1] + a["b"][3]), 1) if a else None, "above_of": a and a["t"],
            "below": round(b["b"][1] - (cy + ch), 1) if b else None, "below_of": b and b["t"],
            "left": round(cx, 1), "right": round(w_dp - cx - cw, 1)}


def proto_walk(flow, screens, pages, start):
    """What the prototype lets a reviewer do: its tap targets, and the screens they reach from the start screen."""
    taps = [l for l in flow["links"] if l.get("bounds_dp")]

    def moves(sid):  # a tap target, Android Back, or a live page's own control that goes to a capture
        out = [l["to"] for l in flow["links"] if l["from"] == sid and (l.get("bounds_dp") or l.get("key") == "BACK")]
        live = screens.get(sid, {}).get("live") or {}
        return out + [h["go"] for h in pages.get(live.get("page"), {}).get("hooks", []) if h.get("go")]

    reached, todo = {start}, [start]
    while todo:
        for to in moves(todo.pop()):
            if to not in reached:
                reached.add(to)
                todo.append(to)
    return taps, reached


def write_parity(out_path, flow, screens, pages, sections, start, order):
    """PARITY.md: what the page shows against what the APK showed. Publish only when it says PASS."""
    rows, fails = [], []
    for sid, s in flow["screens"].items():
        ok = sid in screens and screens[sid]["img"].startswith("data:image/")
        shown = "MISSING" if not ok else "shown as its capture" if sid in order else "LEFT OUT of the prototype"
        rows.append(f"| {sid} | {s['title']} | captured {s.get('captured', '')} | {shown} |")
        if not ok:
            fails.append(f"screen {sid} is captured but not shown")
        elif sid not in order:
            fails.append(f"screen {sid} is captured but left out of the prototype: add it to prototype.order in handoff.json")
    for b in flow.get("blocked", []):
        rows.append(f"| {b['id']} | {b['title']} | blocked | listed as blocked: {b['reason'][:90]} |")
        if not b.get("reason"):
            fails.append(f"blocked screen {b['id']} has no reason")
    for l in flow["links"]:
        if not l.get("code"):
            fails.append(f"link {l['from']} → {l['to']} has no code note")
    lines = ["# Parity: handoff page vs APK", "",
             f"Result: **{'PASS' if not fails else 'FAIL'}**", "",
             "| Id | Screen | In the APK | On the page |", "|---|---|---|---|", *rows, "",
             f"Links: {len(flow['links'])}, every one a recorded tap or key in the capture run.",
             f"Live pages: {', '.join(pages) or 'none'} (the same file the APK opens).", ""]
    taps, reached = proto_walk(flow, screens, pages, start)
    name = lambda sid: f"{flow['screens'][sid]['title']} (`{sid}`)"
    listed = [sid for sid in dict.fromkeys(order) if sid in flow["screens"]]
    lines += ["## Prototype", "",
              f"- Opens on: {name(start)}",
              f"- Screens in it: {len(listed)} of {len(flow['screens'])} captured, each one the APK's own screenshot",
              f"- Tap targets: {len(taps)}, each where the capture run tapped the APK",
              f"- Reached by tapping through from the first screen: {', '.join(name(s) for s in listed if s in reached)}",
              f"- Opened from the screen list only: {', '.join(name(s) for s in listed if s not in reached) or 'none'}"]
    if not taps and len(flow["screens"]) > 1:
        lines.append("- No tap targets: the prototype can only be stepped through from its screen list. Where the APK moves "
                     "between these screens by a tap, capture that move (a flow step with `from` and `tap`) and rebuild.")
    lines.append("")
    lines += [f"- FAIL: {f}" for f in fails]
    Path(str(out_path) + ".parity.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"parity: {'PASS' if not fails else 'FAIL'} → {out_path.name}.parity.md")
    return not fails


SEV = {"b": "Blocker", "h": "High", "m": "Medium", "l": "Low", "q": "Question"}
STATUS = {"ok": "Passes in APK", "fail": "Fails in APK", "open": "Not checked", "blocked": "Capture blocked"}
SHORT = {"ok": "pass", "fail": "fail", "open": "not checked", "blocked": "capture blocked"}


def md(fragment):
    """One HTML fragment, as handoff.json holds it, as one line of Markdown."""
    s = str("" if fragment is None else fragment)
    s = re.sub(r"<br\s*/?>|</(?:p|li|div|h\d)>", " ", s, flags=re.I)
    s = re.sub(r"<code\b[^>]*>(.*?)</code>", lambda m: "`" + m.group(1) + "`", s, flags=re.I | re.S)
    s = re.sub(r"<a\b[^>]*?href=[\"']([^\"']*)[\"'][^>]*>(.*?)</a>", r"[\2](\1)", s, flags=re.I | re.S)
    s = re.sub(r"</?(?:b|strong)\b[^>]*>", "**", s, flags=re.I)
    s = re.sub(r"</?(?:em|i)\b[^>]*>", "*", s, flags=re.I)
    s = htmllib.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", " ", s).strip()


def md_table(columns, rows):
    cell = lambda c: md(c).replace("|", "\\|")
    return ["| " + " | ".join(cell(c) for c in columns) + " |", "|" + "---|" * len(columns),
            *("| " + " | ".join(cell(c) for c in r) + " |" for r in rows), ""]


BUILT_APP = "the built app, every screen"
BUILT_APP_EYEBROW = "The built app · every screen, beside the approved design"
LINKS = (("everyone", "Prototype for everyone"), ("canvas", "Design canvas"))
KIND_TITLE = {"start": "Start", "happy": "Main journeys (HF = Happy Flow)", "unusual": "Unusual situations (CC = Corner Case)"}


def plain_text(s):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", str(s or "")))).strip()


def flow_of(sid):
    """('happy'|'unusual'|'start', group id) from the screen id's flow prefix: hf1-x is HF-1, cc12-y is CC-12."""
    m = re.match(r"(hf|cc)(\d+)(?=-|_|$)", str(sid), re.I)
    if not m:
        return "start", "start"
    return ("happy" if m.group(1).lower() == "hf" else "unusual"), f"{m.group(1).upper()}-{int(m.group(2))}"


def names_from_tables(sections):
    """HF-n / CC-n -> a short plain name, from table sections whose first column starts with the id."""
    out = {}
    for s in sections or []:
        if s.get("kind") != "table":
            continue
        cols = [plain_text(c).lower() for c in s.get("columns", [])]
        pick = next((cols.index(c) for c in ("name", "title", "scenario", "what the user meets") if c in cols), 1)
        for r in s.get("rows", []):
            m = re.match(r"(HF|CC)-(\d+)\b", plain_text(r[0]) if r else "")
            key = m and f"{m.group(1)}-{int(m.group(2))}"
            if key and len(r) > pick and key not in out:
                out[key] = plain_text(r[pick])[:90]
    return out


def nav_groups(P, sections, flow, order):
    """The grouped screen list: [{id, kind, title, theme, screens, blocked}], start first, then the main
    journeys, then the unusual situations sorted by prototype.themes order (no theme last)."""
    given = P.get("groups") or {}
    themes = P.get("themes") or {}
    names = names_from_tables(sections)
    groups, by = [], {}

    def grp(sid):
        kind, gid = flow_of(sid)
        if gid not in by:
            g = given.get(gid) or {}
            g = {"title": g} if isinstance(g, str) else g
            th = g.get("theme") or ""
            by[gid] = {"id": gid, "kind": kind, "title": plain_text(g.get("title")) or names.get(gid, ""),
                       "theme": th, "themeTitle": plain_text(themes.get(th, th)), "screens": [], "blocked": []}
            groups.append(by[gid])
        return by[gid]

    for sid in dict.fromkeys(order):
        grp(sid)["screens"].append(sid)
    for b in flow.get("blocked", []):
        grp(b.get("id", ""))["blocked"].append({"title": b.get("title") or b.get("id"), "reason": b.get("reason", "")})
    rank = {k: i for i, k in enumerate(themes)}
    kinds = {"start": 0, "happy": 1, "unusual": 2}
    num = lambda g: int(g["id"].split("-")[1]) if "-" in g["id"] else 0
    groups.sort(key=lambda g: (kinds[g["kind"]], (rank.get(g["theme"], len(rank)) if g["theme"] else len(rank) + 1)
                               if g["kind"] == "unusual" else 0, num(g)))
    return groups


def page_setup(page, sections):
    """Page title, eyebrow and cross-links. Returns (page, warnings); exits on a hand-over page without both links."""
    page, warn = dict(page), []
    links = {k: str(v).strip() for k, v in (page.get("links") or {}).items() if str(v or "").strip()}
    for k, v in links.items():
        if not re.match(r"https?://", v):
            sys.exit(f"page.links.{k} must be an http(s) address, not {v!r}")
    missing = [k for k, _ in LINKS if k not in links]
    if page.get("kind") == "built-app":
        if missing:
            sys.exit(f"the built app page (page.kind built-app) needs both cross-links: add page.links."
                     f"{' and page.links.'.join(missing)} to handoff.json (the prototype for everyone and the design canvas)")
        name = plain_text(page.get("name") or page.get("brand") or page.get("title"))
        if BUILT_APP not in page.get("title", ""):
            page["title"] = f"{page['ticket'] + ' ' if page.get('ticket') else ''}{name}: {BUILT_APP}"
        page["eyebrow"] = BUILT_APP_EYEBROW
        said = [k for k in ("title", "headline", "lede", "proto_intro") if re.search(r"\bpass [EF]\b", plain_text(page.get(k)), re.I)]
        if said:
            warn.append(f"the built app page still says 'pass E/F' in page.{', page.'.join(said)}: name it the built app")
    elif links and missing:
        warn.append(f"page.links has no {' or '.join(missing)}: the strip shows only the links given")
    page["links"] = [{"label": lab, "url": links[k]} for k, lab in LINKS if k in links]
    return page, warn


def write_review(out_path, H, flow, screens, truth, cap_dir, parity_ok, url, pages, start, order):
    """OUT.md: the page's content as Markdown, from the same handoff.json, capture and truth files."""
    taps, reached = proto_walk(flow, screens, pages, start)
    page, sections, ident = H["page"], H.get("sections", []), truth.get("identity", {})
    env, inst, blocked, tokens = flow.get("environment", {}), flow.get("installed", {}), flow.get("blocked", []), truth.get("tokens", {})
    rel = lambda p: os.path.relpath(p, out_path.parent).replace(os.sep, "/").replace(" ", "%20")
    count = lambda pairs: ", ".join(f"{n} {label}" for label, n in pairs if n) or "none"

    gaps = [r for s in sections if s["kind"] == "gaps" for r in s.get("rows", [])]
    checks = [st for s in sections if s["kind"] == "checklist" for _, items in s.get("groups", []) for _, st in items]
    asks = [q for s in sections if s["kind"] == "questions" for q in s.get("items", [])]
    apk = " · ".join(x for x in (Path(ident["file"]).name if ident.get("file") else "",
                                 f"{ident.get('package') or flow.get('package', '')} {ident.get('versionName') or inst.get('versionName', '')}".strip(),
                                 f"SHA-256 `{ident['sha256']}`" if ident.get("sha256") else "") if x)
    L = [f"# {md(page['title'])}: review file", "",
         f"The content of the handoff page `{out_path.name}` as Markdown, written by `build_handoff.py` from the same "
         "`handoff.json`, capture folder and truth file. Use it to read and comment where the page cannot be opened; "
         "the page is the one to click through. Never edit this file: change `handoff.json` and rebuild.", "",
         *md_table(["Field", "Value"], [
             ["Handoff page", url or "Not published yet. Rebuild with the page's link once it is."],
             *([["Also see", " · ".join(f"[{l['label']}]({l['url']})" for l in page["links"])]] if page.get("links") else []),
             ["Parity with the APK", f"{'PASS' if parity_ok else 'FAIL'} (`{out_path.name}.parity.md`)"],
             ["APK", apk or "not known"],
             ["Captured", f"{env.get('date', '')} on {env.get('emulator', 'an emulator')}".strip()],
             *page.get("meta", [])])]
    if page.get("lede"):
        L += [md(page["lede"]), ""]
    L += ["## At a glance", "",
          f"- Screens: {len(flow['screens'])} captured, {len(blocked)} blocked" + (" (" + ", ".join(b["title"] for b in blocked) + ")" if blocked else ""),
          f"- Prototype, on the page: opens on “{flow['screens'][start]['title']}”; {len(set(order))} screens, {len(taps)} tap targets; "
          f"{len(reached)} screens reached by tapping through from the first",
          f"- Gaps: {count((SEV[k].lower(), sum(r[0] == k for r in gaps)) for k in SEV)}",
          f"- Checklist: {count((SHORT[k], checks.count(k)) for k in SHORT)}",
          f"- Open questions: {len(asks)}", ""]
    if page.get("sources"):
        L += ["## Sources", "", *md_table(["Source", "Title", "Version"], [[x.get("k"), x.get("t"), x.get("d")] for x in page["sources"]])]
    if page.get("facts"):
        L += ["## Facts", "", *(f"- {md(f['html'])}" + (f" ({f['ref']})" if f.get("ref") else "") for f in page["facts"]), ""]
    if page.get("status"):
        L += ["## Status", ""]
    for st in page.get("status", []):
        L += [f"### {md(st['title'])}", "", *(f"- {md(i)}" for i in st["items"]), ""]

    for n, s in enumerate(sections, 2):  # the page numbers its sections from 2; 1 is the prototype
        L += [f"## {n} · {md(s.get('eyebrow'))}: {md(s.get('title'))}", ""]
        if s.get("intro"):
            L += [md(s["intro"]), ""]
        kind = s["kind"]
        if kind == "screens":
            rows = []
            for sid, f in flow["screens"].items():
                m = screens.get(sid, {}).get("measure")
                meas = (f"{m['label']}: {m['rect'][2]}×{m['rect'][3]}dp; {m['above']}dp to “{m['above_of'] or 'edge'}” above, "
                        f"{m['below']}dp to “{m['below_of'] or 'next tap target'}” below, {m['left']}/{m['right']}dp sides") if m else ""
                rows.append([f"<b>{f['title']}</b>", f.get("file"), (f.get("activity") or "").split("/")[-1], meas,
                             f"Captured {f.get('captured', '')}".strip(), f"<a href=\"{rel(cap_dir / f['png'])}\">{f['png']}</a>"])
            rows += [[f"<b>{b['title']}</b>", b.get("file"), "", b.get("reason"), "Blocked", ""] for b in blocked]
            L += md_table(["Screen", "File", "Activity", "Measured in the APK, or why it is blocked", "Status", "Capture"], rows)
        elif kind == "table":
            L += md_table(s["columns"], s["rows"])
        elif kind == "kv":
            for c in s["cards"]:
                L += [f"### {md(c['title'])}", "", *(f"- **{md(k)}**: {md(v)}" for k, v in c["items"]), ""]
        elif kind == "tokens":
            miss = "Not in APK"
            for head, key, look in (("Colours", "colors", lambda k: tokens.get("colors", {}).get(k)),
                                    ("Type styles", "type", lambda k: (lambda v: v and f"{v['size']} / {v['line']} · {v['weight']}")(tokens.get("type", {}).get(k))),
                                    ("Spacing and radius", "spacing", lambda k: tokens.get("spacing", {}).get(k) or tokens.get("radius", {}).get(k))):
                if s.get(key):
                    L += [f"### {head}", "", *md_table(["Token", "Value in APK", "Used for"], [[k, look(k) or miss, u] for k, u in s[key]])]
            if s.get("extra"):
                L += [md(s["extra"]), ""]
        elif kind == "code":
            for t in s["tabs"]:
                fence = "~~~~" if "```" in t["code"] else "```"
                L += [f"### {md(t['t'])} · {md(t['src'])}", "", md(t.get("meta")), "", fence, t["code"].rstrip("\n"), fence, ""]
        elif kind == "mermaid":
            L += ["```mermaid", s["code"].rstrip("\n"), "```", ""]
            if s.get("table"):
                L += md_table(s["table"]["columns"], s["table"]["rows"])
        elif kind == "gaps":
            L += md_table(["#", "Severity", *s["columns"]],
                          [[f"{s.get('prefix') or 'G'}-{i:02d}", SEV[r[0]], *r[1:]] for i, r in enumerate(s["rows"], 1)])
        elif kind == "checklist":
            for title, items in s["groups"]:
                L += [f"### {md(title)}", "", *md_table(["Item", "In the APK"], [[text, STATUS[st]] for text, st in items])]
        elif kind == "questions":
            L += [*(f"{i}. {md(q)} (for: {md(who)})" for i, (q, who) in enumerate(s["items"], 1)), ""]
        elif kind == "html":
            L += [md(s["html"]), ""]
        if s.get("note"):
            L += [f"Note: {md(s['note'])}", ""]
    for f in page.get("footer", []):
        L += [md(f), ""]
    review = out_path.with_suffix(".md")
    review.write_text("\n".join(L).rstrip("\n") + "\n", encoding="utf-8")
    print(f"review file → {review.name}")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    spec_path, out_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    url = sys.argv[3] if len(sys.argv) > 3 else ""
    base = spec_path.parent
    H = json.loads(spec_path.read_text(encoding="utf-8"))
    cap_dir = (base / H["capture"]).resolve()
    flow = json.loads((cap_dir / "flow.json").read_text(encoding="utf-8"))
    dens = flow["density"]
    w_dp, h_dp = round(flow["device_px"][0] / dens, 1), round(flow["device_px"][1] / dens, 1)
    P = H.get("prototype", {})

    screens = {}
    for sid, s in flow["screens"].items():
        nd = nodes_dp(cap_dir / s["xml"] if s.get("xml") else None, dens)
        scr = {"title": s["title"], "file": s.get("file", ""), "activity": s.get("activity", ""),
               "note": s.get("note", ""), "img": jpeg_uri(cap_dir / s["png"]), "nodes": nd}
        m = P.get("measure", {}).get(sid)
        if m:
            scr["measure"] = measure(nd, m, w_dp)
        c = P.get("compare", {}).get(sid)
        if c:
            scr["compare"] = {"img": jpeg_uri(base / c["img"]), "label": c["label"]}
        lv = P.get("live", {}).get(sid)
        if lv:
            scr["live"] = lv
        screens[sid] = scr
    for l in flow["links"]:
        if l["from"] not in screens or l["to"] not in screens:
            sys.exit(f"link {l['from']} → {l['to']} names a screen that was not captured")
    pages = {}
    for pid, pg in P.get("pages", {}).items():
        pages[pid] = {"html": (base / pg["file"]).read_text(encoding="utf-8"), "hooks": pg.get("hooks", [])}
        for hk in pg.get("hooks", []):
            if hk.get("go") and hk["go"] not in screens:
                sys.exit(f"page {pid} hook goes to {hk['go']}, which was not captured")

    start, order = P.get("start") or next(iter(screens)), P.get("order") or list(screens)
    for sid in [start, *order]:
        if sid not in screens:
            sys.exit(f"the prototype names screen {sid}, which was not captured")

    truth = json.loads((base / H["truth"]).read_text(encoding="utf-8")) if H.get("truth") else {}
    page, warns = page_setup(H["page"], H.get("sections", []))
    H = {**H, "page": page}
    groups = nav_groups(P, H.get("sections", []), flow, order)
    data = {
        "page": page, "sections": H.get("sections", []),
        "proto": {"device": [w_dp, h_dp], "start": start, "groups": groups,
                  "kindTitle": KIND_TITLE,
                  "order": order, "screens": screens, "links": flow["links"],
                  "blocked": flow.get("blocked", []), "pages": pages, "env": flow.get("environment", {}),
                  "installed": flow.get("installed", {}), "package": flow.get("package", "")},
        "truth": {"identity": truth.get("identity", {}), "activities": truth.get("activities", []),
                  "tokens": truth.get("tokens", {})},
    }
    for s in data["sections"]:
        for ref in s.get("captures", []):
            if ref not in screens:
                sys.exit(f"section {s.get('id')} cites capture {ref}, which does not exist")
    tpl = (KIT / "template.html").read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("__TITLE__", htmllib.escape(plain_text(page["title"]))).replace("/*__DATA__*/null", blob)
    out_path.write_text(html, encoding="utf-8")
    parity_ok = write_parity(out_path, flow, screens, pages, data["sections"], start, order)
    write_review(out_path, H, flow, screens, truth, cap_dir, parity_ok, url, pages, start, order)
    print(f"wrote {out_path} ({out_path.stat().st_size / 1024:.0f} KB): {len(screens)} screens, "
          f"{len(flow['links'])} links, {len(flow.get('blocked', []))} blocked, {len(data['sections'])} sections, "
          f"{sum(g['kind'] != 'start' for g in groups)} journeys and situations in the screen list"
          + (f", links: {', '.join(l['label'] for l in page['links'])}" if page["links"] else ", no cross-links"))
    for w in warns:
        print(f"WARNING: {w}")


if __name__ == "__main__":
    main()
