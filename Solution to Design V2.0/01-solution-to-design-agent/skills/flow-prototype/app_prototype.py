#!/usr/bin/env python3
"""The tech hand-over's clickable prototype: the real app's captures, played like the app.

    python3 app_prototype.py build  <handoff.json | capture dir> OUT/prototype.html [--embed auto|yes|no]
                                    [--scale 0.5] [--quality 82] [--png]
    python3 app_prototype.py shots  OUT/prototype.html SHOT_DIR [--screen ID] [--query hot|sheet] [--tag NAME]
    python3 app_prototype.py responsive OUT/handoff.html OUT/handoff.responsive.html [--proto prototype.html]

build: reads the apk-handoff kit's output (capture/flow.json, its PNGs and recorded taps; with handoff.json
also prototype.start, prototype.order, the page title and the HF/CC names of its tables) and writes one
standalone page. Every screen is a capture, shown at the device's own aspect; every tap target is a
recorded tap, placed by its bounds_px over the capture (percent of device_px, so it scales exactly); Android
Back follows the recorded BACK key, else the previous screen. Desktop: the app in a phone frame, true size
when the window allows, with the flow picker and the screen's notes beside it; arrows step, Backspace goes
back, T shows the tap areas. Phone (600 px and less): full screen, no frame, no sideways scroll; the flow
picker opens from a small "Flows" tab at the bottom. Screens are grouped by their id's flow prefix
(hf1-, cc7-; flow-prototype step 2): happy flows, unusual situations, and the start screens; a screen's
"cases" (a states index) are named in its note. Images are embedded (one file): with Pillow, each capture as
WebP at --scale of the device's pixels (540x1200 for 1080x2400) and --quality, sharp in the desktop phone
frame (342 screens: about 17 MB); --png keeps the PNGs as they are. Only when they would still pass 25 MB
(or the PNGs, without Pillow) are they written into OUT_screens/ beside the page.
No external URL anywhere in the page.

shots: the 3-width check. Renders the page at 1440x900, 768x1024 and 390x844 with headless Chrome (a
viewport under Chrome's 500 px window minimum is rendered inside an iframe of that exact size), saves
one PNG per width, and checks: no sideways overflow, the capture is loaded and wholly on screen, every
tap target is drawn, and a tap on the first target opens its screen. Look at the PNGs too.

responsive: the kit's handoff.html is not edited. This writes a copy with a viewport tag and CSS that
stops sideways overflow on a phone (long hashes wrap, one-column cards, gallery in two columns), plus
an optional link to prototype.html. Limit: it fixes layout only; the kit's page still loads its web fonts.
"""
import argparse
import base64
import html as htmllib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
EMBED_LIMIT = 25 * 1024 * 1024
WIDTHS = [(1440, 900), (768, 1024), (390, 844)]


def plain(s):
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", str(s or "")))).strip()


def hotspot_pct(bounds_px, device_px):
    """[x1, y1, x2, y2] in device pixels -> [left, top, width, height] in percent of the screen."""
    W, H = device_px
    x1, y1, x2, y2 = bounds_px
    return [round(x1 / W * 100, 3), round(y1 / H * 100, 3), round((x2 - x1) / W * 100, 3), round((y2 - y1) / H * 100, 3)]


def flow_of(sid):
    """('happy'|'unusual'|'start', group id) from the id's flow prefix."""
    m = re.match(r"(hf|cc)(\d+)(?=-|$)", sid, re.I)
    if not m:
        return "start", "start"
    return ("happy" if m.group(1).lower() == "hf" else "unusual"), f"{m.group(1).upper()}-{int(m.group(2))}"


def names_from(sections):
    """HF-n / CC-n -> a short name, from handoff.json tables whose first column is the id."""
    out = {}
    for s in sections or []:
        if s.get("kind") != "table":
            continue
        cols = [plain(c).lower() for c in s.get("columns", [])]
        pick = next((cols.index(c) for c in ("name", "scenario", "what the user meets") if c in cols), 1)
        for r in s.get("rows", []):
            key = plain(r[0]) if r else ""
            if re.fullmatch(r"(HF|CC)-\d+", key) and len(r) > pick and key not in out:
                out[key] = plain(r[pick])[:70]
    return out


def load(src):
    src = Path(src).resolve()
    H = {}
    if src.is_dir():
        cap = src
    elif src.name == "flow.json":
        cap = src.parent
    else:
        H = json.loads(src.read_text(encoding="utf-8"))
        cap = (src.parent / H["capture"]).resolve()
    flow = json.loads((cap / "flow.json").read_text(encoding="utf-8"))
    return H, cap, flow


def build_data(H, cap, flow):
    P = H.get("prototype", {})
    order = [s for s in (P.get("order") or list(flow["screens"])) if s in flow["screens"]]
    order += [s for s in flow["screens"] if s not in order]
    start = P.get("start") if P.get("start") in flow["screens"] else order[0]
    dev = flow.get("device_px") or [1080, 2400]
    dens = flow.get("density") or 2.625
    names = names_from(H.get("sections"))
    screens, links, back, seen = {}, [], {}, set()
    for sid in order:
        s = flow["screens"][sid]
        note = plain(s.get("note"))
        if s.get("cases"):
            note = (note + " · " if note else "") + "Shows the end state of " + ", ".join(map(plain, s["cases"]))
        screens[sid] = {"t": plain(s.get("title")) or sid, "file": plain(s.get("file")), "note": note,
                        "png": s["png"], "g": flow_of(sid)[1]}
    for i, l in enumerate(flow["links"]):
        if l["from"] not in screens or l["to"] not in screens:
            sys.exit(f"link {l['from']} -> {l['to']} names a screen that was not captured")
        item = {"i": i, "f": l["from"], "t": l["to"], "lab": plain(l.get("label")), "code": plain(l.get("code"))}
        if l.get("bounds_px"):
            item["b"] = hotspot_pct(l["bounds_px"], dev)
            key = (l["from"], tuple(l["bounds_px"]))
            if key in seen:      # the same spot recorded twice (two walks): one tap area, the other listed
                item["alt"] = True
            seen.add(key)
        elif l.get("key") == "BACK":
            item["back"] = True
            back.setdefault(l["from"], l["to"])
        links.append(item)
    groups, by = [], {}
    for sid in order:
        kind, gid = flow_of(sid)
        if gid not in by:
            by[gid] = {"id": gid, "kind": kind, "name": names.get(gid, ""), "screens": [], "blocked": []}
            groups.append(by[gid])
        by[gid]["screens"].append(sid)
    for b in flow.get("blocked", []):
        kind, gid = flow_of(b.get("id", ""))
        if gid not in by:   # a flow none of whose screens could be captured
            by[gid] = {"id": gid, "kind": kind, "name": names.get(gid, ""), "screens": [], "blocked": []}
            groups.append(by[gid])
        by[gid]["blocked"].append({"t": plain(b.get("title")) or b.get("id"), "why": plain(b.get("reason"))})
    page = H.get("page", {})
    inst = flow.get("installed") or {}
    sub = " · ".join(x for x in (f"{len(order)} screens", f"{sum(1 for l in links if 'b' in l and not l.get('alt'))} tap areas",
                                 f"{len(flow.get('blocked', []))} blocked",
                                 f"{flow.get('package', '')} {inst.get('versionName', '')}".strip()) if x)
    return {"title": plain(page.get("title")) or "App prototype", "brand": plain(page.get("brand")) or "Prototype",
            "sub": sub, "device": dev, "dp": [round(dev[0] / dens, 1), round(dev[1] / dens, 1)],
            "start": start, "order": order, "screens": screens, "links": links, "back": back, "groups": groups}


def webp(path, scale=0.5, quality=82):
    """The capture as WebP bytes at scale of its pixels, or None without Pillow (or on any image error)."""
    try:
        from PIL import Image
        import io
        im = Image.open(path).convert("RGB")
        if scale and scale != 1:
            im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=quality, method=4)
        return buf.getvalue()
    except Exception:
        return None


def build(src, out, embed="auto", scale=0.5, quality=82, png=False):
    H, cap, flow = load(src)
    data = build_data(H, cap, flow)
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    pngs = {sid: cap / s["png"] for sid, s in data["screens"].items()}
    for sid, p in pngs.items():
        if not p.is_file():
            sys.exit(f"screen {sid}: capture {p} is missing")
    imgs = {}                       # sid -> (bytes, ext, mime); a screen Pillow cannot read (or no Pillow) stays a PNG
    for sid, p in pngs.items():
        w = None if png else webp(p, scale, quality)
        imgs[sid] = (w, "webp", "image/webp") if w else (p.read_bytes(), "png", "image/png")
    png = all(ext == "png" for _, ext, _ in imgs.values())
    total = sum(len(b) for b, _, _ in imgs.values())
    inline = embed == "yes" or (embed == "auto" and total * 4 / 3 <= EMBED_LIMIT)
    folder = out.parent / (out.stem + "_screens")
    if not inline:
        folder.mkdir(exist_ok=True)
    for sid, (b, ext, mime) in imgs.items():
        scr = data["screens"][sid]
        if inline:
            scr["img"] = f"data:{mime};base64," + base64.b64encode(b).decode()
        else:
            (folder / f"{sid}.{ext}").write_bytes(b)
            scr["img"] = f"{folder.name}/{sid}.{ext}"
        del scr["png"]
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = TEMPLATE.replace("__TITLE__", htmllib.escape(data["title"])).replace("__DATA__", blob)
    out.write_text(page, encoding="utf-8")
    taps = sum(1 for l in data["links"] if "b" in l and not l.get("alt"))
    kind = "PNG" if png else f"WebP at {scale:g}x, quality {quality}"
    print(f"wrote {out} ({out.stat().st_size / 1048576:.1f} MB, {kind} images {'embedded' if inline else 'in ' + folder.name}): "
          f"{len(data['order'])} screens, {taps} tap areas, {len(data['links'])} links, {len(data['groups'])} flows")
    return data


# ---------- the 3-width check ----------

PROBE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff}
iframe{border:0;display:block;width:%(w)dpx;height:%(h)dpx}</style></head><body>
<iframe id="f" src="%(src)s"></iframe><pre id="R"></pre><script>
const f=document.getElementById('f');
f.addEventListener('load',()=>setTimeout(()=>{const r={};try{const w=f.contentWindow,d=f.contentDocument,de=d.documentElement;
r.iw=w.innerWidth;r.sw=de.scrollWidth;r.ih=w.innerHeight;
const img=d.querySelector('#scr img.cap');r.img=!!(img&&img.complete&&img.naturalWidth>0);
const b=d.getElementById('scr').getBoundingClientRect();r.box=[b.left,b.top,b.width,b.height].map(Math.round);
r.inview=b.left>=-1&&b.top>=-1&&b.right<=w.innerWidth+1&&b.bottom<=w.innerHeight+1;
r.ratio=+(b.width/b.height).toFixed(4);r.cur=w.PROTO&&w.PROTO.cur();r.hot=d.querySelectorAll('#scr .hot').length;
r.want=w.PROTO&&w.PROTO.taps(r.cur);const h=d.querySelector('#scr .hot');
if(h&&%(tap)d){const to=h.dataset.to;h.click();setTimeout(()=>{r.tapTo=to;r.after=w.PROTO.cur();done(r)},400);return}}catch(e){r.err=String(e)}done(r)},%(wait)d));
function done(r){document.getElementById('R').textContent=JSON.stringify(r)}
</script></body></html>"""


def run_chrome(args, timeout=90):
    return subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--allow-file-access-from-files",
                           "--virtual-time-budget=6000", *args], capture_output=True, text=True, timeout=timeout)


def shots(page, outdir, screen=None, query="", tag="prototype"):
    page, outdir = Path(page).resolve(), Path(outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    src = page.as_uri() + (f"?{query}" if query else "") + (f"#{screen}" if screen else "")
    ok = True
    with tempfile.TemporaryDirectory() as td:
        for w, h in WIDTHS:
            probe = Path(td) / f"probe-{w}.html"
            win = f"{max(w, 500)},{h}"
            raw = Path(td) / f"raw-{w}.png"
            probe.write_text(PROBE % {"w": w, "h": h, "src": src, "wait": 1500, "tap": 0}, encoding="utf-8")
            run_chrome([f"--window-size={win}", f"--screenshot={raw}", probe.as_uri()])
            shot = outdir / f"{tag}-{w}x{h}.png"
            crop(raw, shot, w, h)
            probe.write_text(PROBE % {"w": w, "h": h, "src": src, "wait": 1500, "tap": 1}, encoding="utf-8")
            dom = run_chrome([f"--window-size={win}", "--dump-dom", probe.as_uri()]).stdout
            m = re.search(r'<pre id="R">(.*?)</pre>', dom, re.S)
            r = json.loads(htmllib.unescape(m.group(1))) if m and m.group(1).strip() else {"err": "no result"}
            fails = []
            if r.get("err"):
                fails.append(r["err"])
            else:
                if r["sw"] > r["iw"]:
                    fails.append(f"sideways overflow: page {r['sw']} px wide in a {r['iw']} px viewport")
                if not r["img"]:
                    fails.append("capture not loaded")
                if not r["inview"]:
                    fails.append(f"screen not wholly on screen: {r['box']}")
                if r["hot"] != r["want"]:
                    fails.append(f"{r['hot']} tap areas drawn, {r['want']} recorded")
                if r.get("tapTo") and r.get("after") != r["tapTo"]:
                    fails.append(f"tap went to {r.get('after')}, not {r['tapTo']}")
            ok &= not fails
            print(f"{w}x{h}: {'PASS' if not fails else 'FAIL'} → {shot}" + (f"  (screen {r.get('cur')}, box {r.get('box')}, ratio {r.get('ratio')}, "
                  f"tap → {r.get('after')})" if not r.get("err") else "") + "".join(f"\n  - {x}" for x in fails))
    print(f"shots: {'PASS' if ok else 'FAIL'}: now look at the PNGs: the app in a phone on desktop, the app full screen on the phone")
    return ok


def crop(raw, out, w, h):
    try:
        from PIL import Image
        im = Image.open(raw)
        k = im.width / max(w, 500)
        im.crop((0, 0, round(w * k), round(h * k))).save(out)
    except Exception:
        shutil.copyfile(raw, out)


# ---------- the kit page, made to fit a phone ----------

RESP_CSS = """<style id="s2d-responsive">
html{overflow-x:clip}
.meta span,.lede,.src .d,.src .t,.stat li,.fact,.phone-cap,.sec-head p{overflow-wrap:anywhere;min-width:0}
.cards,.chk-groups{grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr))}
.shot{min-width:0}.shot b,.shot span{overflow-wrap:anywhere;max-width:100%}
@media (max-width:600px){
 .hero h1{font-size:28px}.lede{font-size:15px}h2{font-size:23px}
 .cards,.chk-groups{grid-template-columns:minmax(0,1fr)}
 .gallery{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
 .shot img{max-width:100%}
 .fact{white-space:normal}.facts{display:grid}
 .ctl-row{grid-template-columns:minmax(0,1fr)}
 section.sec{padding-top:36px}
}
.s2d-proto-link{display:block;margin:12px 0 0;padding:12px 16px;border-radius:12px;background:var(--accent-soft);color:var(--accent-ink);font-weight:600;text-decoration:none}
</style>"""


def responsive(src, out, proto=None):
    s = Path(src).read_text(encoding="utf-8")
    head = '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    if 'name="viewport"' in s:
        head = ""
    s = re.sub(r"(<title>)", lambda m: head + m.group(1), s, count=1) if "<title>" in s else head + s
    if not s.lstrip().lower().startswith("<!doctype"):
        s = "<!DOCTYPE html>\n" + s
    s = s.replace("</style>", "</style>\n" + RESP_CSS, 1)
    if proto:
        link = (f'<a class="s2d-proto-link" href="{htmllib.escape(proto)}">Open the full-screen prototype '
                f'(the app as a phone on desktop, full screen on a phone)</a>')
        anchor = '<p id="protoIntro"></p>'
        s = s.replace(anchor, anchor + link, 1) if anchor in s else s.replace("<body>", "<body>" + link, 1)
    Path(out).write_text(s, encoding="utf-8")
    print(f"wrote {out} (the kit's page plus a viewport tag and phone CSS; the kit's file is unchanged)")


# ---------- the page ----------

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__</title>
<style>
:root{--bg:#F3F0F5;--panel:#fff;--ink:#1B1424;--ink2:#5A5266;--ink3:#8A8297;--line:#E4DEEA;--acc:#D9008D;--accsoft:#FCE6F3;
 --top:56px;--pad:20px;--side:300px;--ar:.45;--maxh:900px;--edge:#000;
 font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari",sans-serif}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}
button{font:inherit;color:inherit}
header.top{height:var(--top);display:flex;align-items:center;gap:14px;padding:0 24px;border-bottom:1px solid var(--line);background:var(--panel);min-width:0}
header.top b{font-size:14px;white-space:nowrap}
header.top .t{font-size:14px;color:var(--ink2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0;flex:1}
header.top .s{font-size:12px;color:var(--ink3);white-space:nowrap}
main{height:calc(100dvh - var(--top));display:grid;grid-template-columns:var(--side) auto var(--side);grid-template-areas:"pick phone info";
 justify-content:center;gap:28px;padding:var(--pad) 24px;min-height:0}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;overflow:auto;min-height:0;font-size:13.5px;line-height:1.45}
#pick{grid-area:pick}#info{grid-area:info}
.phone-col{grid-area:phone;display:flex;flex-direction:column;align-items:center;gap:10px;min-height:0}
/* the screen: device aspect, true size (dp = css px) when the window allows */
.phone{--sh:min(var(--maxh),calc(100dvh - var(--top) - 2*var(--pad) - 24px - 26px));--sw:calc(var(--sh)*var(--ar));
 padding:12px;background:#0E0D10;border-radius:calc(var(--sw)*.12);box-shadow:0 0 0 1px #2c2731,0 24px 60px rgba(30,10,40,.32)}
#scr{position:relative;width:var(--sw);height:var(--sh);overflow:hidden;border-radius:calc(var(--sw)*.09);background:#000;
 touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
#scr img.cap{position:absolute;inset:0;width:100%;height:100%;display:block;-webkit-user-drag:none}
#scr .hot{position:absolute;border:0;padding:0;margin:0;background:transparent;cursor:pointer;border-radius:6px;z-index:2}
#scr.show .hot,#scr.hint .hot,#scr .hot.lit{outline:2px dashed rgba(217,0,141,.9);outline-offset:-2px;background:rgba(217,0,141,.12)}
#scr .hot:focus-visible{outline:3px solid var(--acc)}
.cap-line{font-size:12px;color:var(--ink3);text-align:center;max-width:calc(var(--sw) + 24px)}
h2{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);margin:12px 0 6px}h2:first-child{margin-top:0}
.flow{display:block;width:100%;text-align:left;border:1px solid transparent;background:none;border-radius:10px;padding:7px 9px;cursor:pointer}
.flow:hover{background:var(--bg)}.flow:disabled{cursor:default;color:var(--ink3)}.flow.on{border-color:var(--acc);background:var(--accsoft)}
.flow small,.step small{display:block;color:var(--ink3);font-size:12px}
.steps{list-style:none;margin:2px 0 8px 10px;padding:0 0 0 8px;border-left:2px solid var(--line)}
.step{display:block;width:100%;text-align:left;border:0;background:none;border-radius:8px;padding:4px 8px;cursor:pointer;font-size:13px}
.step:hover{background:var(--bg)}.step[aria-current="true"]{color:var(--acc);font-weight:600}
.step.blk{cursor:default;color:var(--ink3);text-decoration:line-through}
.k{font-size:12px;color:var(--ink3)}.ttl{font-size:16px;font-weight:700;margin:2px 0 4px}
.note{background:var(--bg);border-radius:8px;padding:8px 10px;margin:8px 0;font-size:12.5px}
.ctrls{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}
.btn{border:1px solid var(--line);background:var(--panel);border-radius:9px;padding:6px 10px;cursor:pointer;font-size:13px;font-weight:600}
.btn:hover{border-color:var(--ink3)}
.tog{display:flex;gap:8px;align-items:center;font-size:13px;cursor:pointer;margin:6px 0}
.taps{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.taps button{width:100%;text-align:left;border:1px solid var(--line);background:none;border-radius:8px;padding:6px 8px;cursor:pointer;font-size:12.5px}
.taps button:hover{border-color:var(--acc)}
.code{font-family:ui-monospace,Menlo,monospace;font-size:11.5px;background:#F6F2F9;border-left:3px solid #5A2DB6;border-radius:6px;padding:7px 9px;overflow-wrap:anywhere}
.keys{font-size:12px;color:var(--ink3);margin-top:10px}
#fab,#sheet,#veil{display:none}
/* mid width: phone, and one side column */
@media (min-width:601px) and (max-width:1179px){
 main{grid-template-columns:auto minmax(250px,300px);grid-template-rows:minmax(0,1fr) minmax(0,auto);grid-template-areas:"phone pick" "phone info";gap:18px}
 .phone{--sh:min(var(--maxh),calc(100dvh - var(--top) - 2*var(--pad) - 24px - 26px),calc((100vw - 300px - 18px - 48px - 24px)/var(--ar)))}
 #info{max-height:45dvh}
 header.top .s{display:none}
}
/* phone: the app, full screen */
@media (max-width:600px){
 header.top,#pick,#info,.cap-line{display:none}
 main{position:fixed;inset:0;height:100dvh;display:grid;place-items:center;padding:0;gap:0;grid-template-columns:100%;grid-template-areas:"phone";background:var(--edge)}
 .phone{--sw:min(100vw,calc(100dvh*var(--ar)));--sh:calc(var(--sw)/var(--ar));padding:0;border-radius:0;box-shadow:none;background:none}
 #scr{border-radius:0}
 #fab{display:block;position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom,0px) + 3px);z-index:20;
  border:0;border-radius:999px;background:rgba(20,16,26,.62);color:#fff;font-size:11.5px;font-weight:600;padding:3px 12px;backdrop-filter:blur(6px)}
 #veil{position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:29}#veil.on{display:block}
 #sheet{display:block;position:fixed;left:0;right:0;bottom:0;z-index:30;max-height:78dvh;overflow:auto;background:var(--panel);
  border-radius:16px 16px 0 0;padding:10px 14px calc(14px + env(safe-area-inset-bottom,0px));transform:translateY(105%);transition:transform .2s;font-size:14px}
 #sheet.on{transform:none}
 #sheet .grab{width:40px;height:4px;border-radius:2px;background:var(--line);margin:0 auto 8px}
}
@media (prefers-reduced-motion:reduce){#sheet{transition:none}}
</style></head>
<body>
<header class="top"><b id="brand"></b><span class="t" id="title"></span><span class="s" id="sub"></span></header>
<main>
 <aside class="panel" id="pick" aria-label="Flows"></aside>
 <div class="phone-col">
  <div class="phone"><div id="scr" role="application" aria-label="App screen"><img class="cap" id="cap" alt=""></div></div>
  <div class="cap-line" id="capline"></div>
 </div>
 <aside class="panel" id="info" aria-live="polite"></aside>
</main>
<button id="fab" type="button" aria-expanded="false" aria-controls="sheet">Flows</button>
<div id="veil"></div>
<div id="sheet" role="dialog" aria-label="Flows"><div class="grab"></div><div id="sheetCtl"></div><div id="sheetPick"></div></div>
<script>
const D = __DATA__;
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const KIND = {start: "Start", happy: "Happy flows", unusual: "Unusual situations"};
let cur = null, via = null, showHot = false, hist = [];
document.documentElement.style.setProperty("--ar", (D.device[0] / D.device[1]).toFixed(5));
document.documentElement.style.setProperty("--maxh", Math.round(D.dp[1]) + "px");
$("#brand").textContent = D.brand; $("#title").textContent = D.title; $("#sub").textContent = D.sub; document.title = D.title;
const out = id => D.links.filter(l => l.f === id);
const taps = id => out(id).filter(l => l.b && !l.alt).length;
const grpOf = id => D.groups.find(g => g.screens.includes(id));
function go(id, link) { if (!D.screens[id]) return; via = link || null; if (cur && cur !== id) hist.push(cur); if (location.hash.slice(1) !== id) location.hash = id; else render(id); }
function back() {
  const b = out(cur).find(l => l.back);
  if (b) return go(b.t, b);
  const p = hist.pop(); if (p) { via = {code: "Back: the screen before"}; location.hash = p; }
}
function step(d) { const i = D.order.indexOf(cur), j = Math.min(D.order.length - 1, Math.max(0, i + d)); if (j !== i) go(D.order[j]); }
const capImg = $("#cap");
let edgeCache = {};
function edge(id) {
  if (edgeCache[id]) return document.documentElement.style.setProperty("--edge", edgeCache[id]);
  try { const c = document.createElement("canvas"), w = capImg.naturalWidth, h = capImg.naturalHeight; c.width = 1; c.height = 20;
    const x = c.getContext("2d"); x.drawImage(capImg, 0, h * .3, 1, h * .4, 0, 0, 1, 20); const p = x.getImageData(0, 0, 1, 20).data;
    const n = {}; for (let i = 0; i < p.length; i += 4) { const k = `rgb(${p[i]},${p[i+1]},${p[i+2]})`; n[k] = (n[k] || 0) + 1; }
    edgeCache[id] = Object.entries(n).sort((a, b) => b[1] - a[1])[0][0];
  } catch (e) { edgeCache[id] = "#000"; }
  document.documentElement.style.setProperty("--edge", edgeCache[id]);
}
function render(id) {
  if (!D.screens[id]) id = D.start;
  cur = id; const s = D.screens[id], scr = $("#scr");
  const swap = () => { capImg.src = s.img; capImg.alt = s.t; };
  const pre = new Image(); pre.src = s.img; (pre.decode ? pre.decode() : Promise.resolve()).catch(() => {}).then(() => { swap(); capImg.decode ? capImg.decode().then(() => edge(id)).catch(() => {}) : 0; });
  scr.querySelectorAll(".hot").forEach(h => h.remove());
  out(id).filter(l => l.b && !l.alt).forEach(l => {
    const h = document.createElement("button"); h.type = "button"; h.className = "hot"; h.dataset.to = l.t; h.dataset.i = l.i;
    h.style.cssText = `left:${l.b[0]}%;top:${l.b[1]}%;width:${l.b[2]}%;height:${l.b[3]}%`;
    h.setAttribute("aria-label", (l.lab || "Tap") + ": " + D.screens[l.t].t);
    h.addEventListener("click", e => { e.stopPropagation(); go(l.t, l); }); scr.appendChild(h);
  });
  scr.classList.toggle("show", showHot);
  $("#capline").textContent = s.t;
  drawPick(); drawInfo();
}
function pickHTML() {
  let h = "", last = "";
  for (const g of D.groups) {
    if (g.kind !== last) { h += `<h2>${KIND[g.kind]}</h2>`; last = g.kind; }
    if (!g.screens.length) { h += `<button class="flow" type="button" disabled title="${esc(g.blocked.map(b => b.why).join(' · '))}"><b>${esc(g.id)}</b>${g.name ? " · " + esc(g.name) : ""}<small>blocked: no screen captured</small></button>`; continue; }
    const on = g.screens.includes(cur), label = g.kind === "start" ? "Start screens" : g.id;
    h += `<button class="flow${on ? " on" : ""}" type="button" data-go="${esc(g.screens[0])}"><b>${esc(label)}</b>${g.name ? " · " + esc(g.name) : ""}<small>${g.screens.length} screens${g.blocked.length ? ` · ${g.blocked.length} blocked` : ""}</small></button>`;
    if (on) h += `<ul class="steps">${g.screens.map(id => `<li><button class="step" type="button" data-go="${esc(id)}" aria-current="${id === cur}">${esc(D.screens[id].t)}</button></li>`).join("")}${g.blocked.map(b => `<li><span class="step blk" title="${esc(b.why)}">Blocked: ${esc(b.t)}</span></li>`).join("")}</ul>`;
  }
  return h;
}
function ctlHTML() {
  return `<div class="ctrls"><button class="btn" type="button" data-act="prev">◀ Prev</button><button class="btn" type="button" data-act="back">Back</button><button class="btn" type="button" data-act="next">Next ▶</button><button class="btn" type="button" data-act="restart">Restart</button></div>
  <label class="tog"><input type="checkbox" data-act="hot" ${showHot ? "checked" : ""}> Show where you can tap</label>`;
}
function drawPick() { $("#pick").innerHTML = pickHTML(); $("#sheetPick").innerHTML = pickHTML(); $("#sheetCtl").innerHTML = ctlHTML(); }
function drawInfo() {
  const s = D.screens[cur], g = grpOf(cur), n = g.screens.indexOf(cur) + 1, o = out(cur), b = o.find(l => l.back);
  $("#info").innerHTML = `<div class="k">${esc(g.kind === "start" ? "Start" : g.id + (g.name ? " · " + g.name : ""))} · screen ${n} of ${g.screens.length}</div>
  <div class="ttl">${esc(s.t)}</div>${s.file ? `<div class="k">${esc(s.file)}</div>` : ""}${s.note ? `<div class="note">${esc(s.note)}</div>` : ""}
  ${ctlHTML()}
  ${via && via.code ? `<h2>What the app did</h2><div class="code">${esc(via.code)}</div>` : ""}
  <h2>From here</h2>${o.length ? `<ul class="taps">${o.map(l => `<li><button type="button" data-go="${esc(l.t)}" data-i="${l.i}">${l.back ? "Android Back" : l.b ? (l.alt ? "Same spot, other walk" : "Tap") : "Goes on"}${l.lab ? ": " + esc(l.lab) : ""} → ${esc(D.screens[l.t].t)}</button></li>`).join("")}</ul>` : `<div class="k">Nothing recorded from this screen: use the flows or Back.</div>`}
  <div class="keys">Keys: ← → step through · Backspace back · T show tap areas</div>`;
}
document.addEventListener("click", e => {
  const a = e.target.closest("[data-act]"), gb = e.target.closest("[data-go]");
  if (a && a.tagName !== "INPUT") { const k = a.dataset.act; k === "prev" ? step(-1) : k === "next" ? step(1) : k === "back" ? back() : (hist = [], go(D.start)); }
  else if (gb) { const l = gb.dataset.i != null ? D.links[+gb.dataset.i] : null; go(gb.dataset.go, l); if (gb.closest("#sheetPick")) sheet(false); }
});
document.addEventListener("change", e => { if (e.target.dataset.act === "hot") { showHot = e.target.checked; $("#scr").classList.toggle("show", showHot); drawPick(); drawInfo(); } });
document.addEventListener("mouseover", e => { const b = e.target.closest(".taps [data-i]"); document.querySelectorAll("#scr .hot").forEach(h => h.classList.toggle("lit", !!b && h.dataset.i === b.dataset.i)); });
$("#scr").addEventListener("click", () => { const s = $("#scr"); s.classList.add("hint"); setTimeout(() => s.classList.remove("hint"), 650); });
addEventListener("keydown", e => {
  if (e.target.closest && e.target.closest("input,textarea")) return;
  if (e.key === "ArrowRight") step(1); else if (e.key === "ArrowLeft") step(-1);
  else if (e.key === "Backspace" || e.key === "Escape") { e.preventDefault(); $("#sheet").classList.contains("on") ? sheet(false) : back(); }
  else if (e.key === "t" || e.key === "T") { showHot = !showHot; $("#scr").classList.toggle("show", showHot); drawPick(); drawInfo(); }
});
function sheet(on) { $("#sheet").classList.toggle("on", on); $("#veil").classList.toggle("on", on); $("#fab").setAttribute("aria-expanded", on); }
$("#fab").addEventListener("click", () => sheet(!$("#sheet").classList.contains("on")));
$("#veil").addEventListener("click", () => sheet(false));
addEventListener("hashchange", () => render(decodeURIComponent(location.hash.slice(1))));
window.PROTO = {cur: () => cur, taps, go};
const Q = new URLSearchParams(location.search); showHot = Q.has("hot");
render(decodeURIComponent(location.hash.slice(1)) || D.start);
if (Q.has("sheet")) sheet(true);
</script>
</body></html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("src"); b.add_argument("out"); b.add_argument("--embed", default="auto", choices=["auto", "yes", "no"])
    b.add_argument("--scale", type=float, default=0.5, help="WebP size as a share of the device's pixels")
    b.add_argument("--quality", type=int, default=82); b.add_argument("--png", action="store_true", help="keep the PNGs as captured")
    s = sub.add_parser("shots"); s.add_argument("page"); s.add_argument("outdir"); s.add_argument("--screen"); s.add_argument("--query", default="", help="hot (tap areas shown), sheet (phone flow sheet open)"); s.add_argument("--tag", default="prototype")
    r = sub.add_parser("responsive"); r.add_argument("src"); r.add_argument("out"); r.add_argument("--proto")
    a = ap.parse_args()
    if a.cmd == "build":
        build(a.src, a.out, a.embed, a.scale, a.quality, a.png)
    elif a.cmd == "shots":
        sys.exit(0 if shots(a.page, a.outdir, a.screen, a.query, a.tag) else 1)
    else:
        responsive(a.src, a.out, a.proto)


if __name__ == "__main__":
    main()
