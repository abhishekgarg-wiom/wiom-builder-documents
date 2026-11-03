#!/usr/bin/env python3
"""Assemble the APK handoff page: one self-contained HTML file.

    python3 build_handoff.py HANDOFF.json OUT.html

HANDOFF.json (format: ../reference/handoff-format.md) names the capture folder
(capture.py's output), the truth file (apk_truth.py's output) and holds the written
content: sources, the spec-vs-APK differences, the PRD gaps, the checklist, the
questions. The prototype is built only from the capture folder:

  - every captured screen is the APK's own screenshot;
  - every tap target is the bounds of the node that was tapped during capture;
  - layout bounds and the measured spacing come from the same screen's UI dump;
  - a screen the capture could not reach is listed as blocked, never drawn.

So the prototype cannot show anything the APK did not show. The script refuses to
build when a link points at a screen that was not captured, or when a section cites
a capture that does not exist.
"""
import base64
import json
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


def write_parity(out_path, flow, screens, pages, sections):
    """PARITY.md: what the page shows against what the APK showed. Publish only when it says PASS."""
    rows, fails = [], []
    for sid, s in flow["screens"].items():
        ok = sid in screens and screens[sid]["img"].startswith("data:image/")
        rows.append(f"| {sid} | {s['title']} | captured {s.get('captured', '')} | {'shown as its capture' if ok else 'MISSING'} |")
        if not ok:
            fails.append(f"screen {sid} is captured but not shown")
    for b in flow.get("blocked", []):
        rows.append(f"| {b['id']} | {b['title']} | blocked | listed as blocked: {b['reason'][:90]} |")
        if not b.get("reason"):
            fails.append(f"blocked screen {b['id']} has no reason")
    for l in flow["links"]:
        if not l.get("code"):
            fails.append(f"link {l['from']} → {l['to']} has no code note")
    lines = ["# Parity — handoff page vs APK", "",
             f"Result: **{'PASS' if not fails else 'FAIL'}**", "",
             "| Id | Screen | In the APK | On the page |", "|---|---|---|---|", *rows, "",
             f"Links: {len(flow['links'])}, every one a recorded tap or key in the capture run.",
             f"Live pages: {', '.join(pages) or 'none'} (the same file the APK opens).", ""]
    lines += [f"- FAIL: {f}" for f in fails]
    Path(str(out_path) + ".parity.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"parity: {'PASS' if not fails else 'FAIL'} → {out_path.name}.parity.md")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    spec_path, out_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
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

    truth = json.loads((base / H["truth"]).read_text(encoding="utf-8")) if H.get("truth") else {}
    data = {
        "page": H["page"], "sections": H.get("sections", []),
        "proto": {"device": [w_dp, h_dp], "start": P.get("start") or next(iter(screens)),
                  "order": P.get("order") or list(screens), "screens": screens, "links": flow["links"],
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
    html = tpl.replace("__TITLE__", H["page"]["title"]).replace("/*__DATA__*/null", blob)
    out_path.write_text(html, encoding="utf-8")
    write_parity(out_path, flow, screens, pages, data["sections"])
    print(f"wrote {out_path} ({out_path.stat().st_size / 1024:.0f} KB): {len(screens)} screens, "
          f"{len(flow['links'])} links, {len(flow.get('blocked', []))} blocked, {len(data['sections'])} sections")


if __name__ == "__main__":
    main()
