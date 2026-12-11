#!/usr/bin/env python3
"""The tech hand-over's clickable prototype: the real app's captures, played like the app.

    python3 app_prototype.py build  <handoff.json | capture dir> OUT/prototype.html [--embed auto|yes|no]
                                    [--scale 0.5] [--quality 82] [--png]
                                    [--plain PLAIN_MAP.json [--apk SHA] [--partial]]
    python3 app_prototype.py plaincheck <handoff.json | capture dir> PLAIN_MAP.json [--partial]
    python3 app_prototype.py shots  OUT/prototype.html SHOT_DIR [--screen ID] [--query hot|sheet] [--tag NAME]
    python3 app_prototype.py responsive OUT/handoff.html OUT/handoff.responsive.html [--proto prototype.html]

build --plain: the prototype for everyone (the requester, designers, QA), from the same captures. Every
journey, situation and screen carries the plain title, caption and expected result PLAIN_MAP.json gives
it (format: plain_check's docstring); situations are grouped by plain theme; a step's push, WhatsApp and
app screens show as labelled channel views; a test mode for QA keeps Pass / Fail / Note per screen in the
browser and copies a plain test report naming the APK build. Only the screens the map names are shown.
The build fails when a shown screen lacks its title, caption or expected result, when a journey of the
capture is not in the map (any situation too, unless --partial), or when the finished page shows an
internal code (HF-1, CC-9, S-4, DD-2, PRD-7, a KEY_NAME, a copy key) or an em dash. plaincheck runs the
same checks without writing a page.

build: reads the apk-handoff kit's output (capture/flow.json, its PNGs and recorded taps; with handoff.json
also prototype.start, prototype.order, the page title and the HF/CC names of its tables) and writes one
standalone page. Every screen is a capture, shown at the device's own aspect; every tap target is a
recorded tap, placed by its bounds_px over the capture (percent of device_px, so it scales exactly); Android
Back follows the recorded BACK key, else the previous screen. Desktop: the app in a phone frame, true size
when the window allows, with the flow picker and the screen's notes beside it; arrows step, Backspace goes
back, T shows the tap areas. Phone (600 px and less): full screen, no frame, no sideways scroll; the flow
picker opens from a small "Flows" tab at the bottom. Screens are grouped by their id's flow prefix
(hf1-, cc7-; flow-prototype step 2): happy flows, unusual situations, and the start screens; a screen's
"cases" (a states index) are named in its note. A flow's plain name and theme come from handoff.json
prototype.groups ({"CC-4": {"title": "...", "theme": "late"}}) with prototype.themes ({"late": "Called off,
or applied late"}) titling the themes, else from the HF/CC tables; unusual situations are listed under their
themes. page.links ({"everyone": url, "canvas": url}) adds "Also see" links to the header. Images are embedded (one file): with Pillow, each capture as
WebP at --scale of the device's pixels (540x1200 for 1080x2400) and --quality, sharp in the desktop phone
frame (342 screens: about 17 MB); --png keeps the PNGs as they are. Only when they would still pass 25 MB
(or the PNGs, without Pillow) are they written into OUT_screens/ beside the page.
No external URL anywhere in the page, except the page.links it is given.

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


LINK_LABELS = (("everyone", "Prototype for everyone"), ("canvas", "Design canvas"))


def page_links(page):
    """page.links {"everyone": url, "canvas": url} -> [{"label", "url"}], http(s) only, in that order."""
    given = (page or {}).get("links") or {}
    out = []
    for k, lab in LINK_LABELS:
        u = str(given.get(k) or "").strip()
        if u:
            if not re.match(r"https?://", u):
                sys.exit(f"page.links.{k} must be an http(s) address, not {u!r}")
            out.append({"label": lab, "url": u})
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
    given, themes = P.get("groups") or {}, P.get("themes") or {}
    for gid, g in given.items():
        t = plain(g if isinstance(g, str) else g.get("title"))
        if t:
            names[gid] = t
    theme_of = {gid: g.get("theme", "") for gid, g in given.items() if isinstance(g, dict) and g.get("theme")}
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
    if theme_of:     # unusual situations under their themes, in prototype.themes order; no theme last
        rank = {k: i for i, k in enumerate(themes)}
        for g in groups:
            th = theme_of.get(g["id"], "")
            g["theme"] = plain(themes.get(th, th))
        unusual = sorted((g for g in groups if g["kind"] == "unusual"),
                         key=lambda g: rank.get(theme_of.get(g["id"], ""), len(rank)) if theme_of.get(g["id"]) else len(rank) + 1)
        groups = [g for g in groups if g["kind"] != "unusual"] + unusual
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
            "start": start, "order": order, "screens": screens, "links": links, "back": back, "groups": groups,
            "also": page_links(page)}


TEST_LABELS = [(r"^TEST\s*\u25b6", "Next step (test)"), (r"^TEST\s*\u00b7\s*WhatsApp", "WhatsApp view (test)"),
               (r"^TEST ONLY\s*\u00b7\s*WhatsApp", "WhatsApp, as the customer sees it"), (r"^TEST ONLY\s*\u00b7\s*push", "Push messages sent"),
               (r"^TEST", "")]
FONTS = ["/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Helvetica.ttc",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"]


def test_marks(xml_path):
    """The test build's own lines on a capture (text starting "TEST": the case banner, the next-step and
    WhatsApp links, the preview headers), from its UI dump: [((x1, y1, x2, y2), plain label or "")]."""
    try:
        x = Path(xml_path).read_text(encoding="utf-8")
    except Exception:
        return []
    out = []
    for n in re.findall(r"<node [^>]*>", x):
        t = re.search(r' text="([^"]*)"', n)
        b = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
        txt = htmllib.unescape(t.group(1)).strip() if t else ""
        if b and txt.startswith("TEST"):
            lab = next(l for rx, l in TEST_LABELS if re.match(rx, txt))
            out.append((tuple(int(v) for v in b.groups()), lab))
    return out


def mask_marks(im, marks):
    """Paint each mark with its own background colour (the commonest colour in its box), and write its
    plain label, if any, in grey."""
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(im)
    for (x1, y1, x2, y2), lab in marks:
        box = im.crop((x1, y1, x2, y2))
        cols = box.getcolors(max(1, box.width * box.height)) or [(1, (255, 255, 255))]
        bg = max(cols)[1]
        d.rectangle((x1, y1, x2 - 1, y2 - 1), fill=bg)
        if lab:
            size = max(12, round((y2 - y1) * .38))
            font = None
            for f in FONTS:
                try:
                    font = ImageFont.truetype(f, size)
                    break
                except Exception:
                    pass
            font = font or ImageFont.load_default()
            ink = (90, 82, 102) if sum(bg) > 380 else (235, 230, 240)
            d.text((x1 + 12, (y1 + y2) / 2), lab, fill=ink, font=font, anchor="lm")
    return im


def masked_png(path, marks):
    """The capture as PNG bytes with its test lines painted over (the bytes as they are without Pillow)."""
    try:
        from PIL import Image
        import io
        buf = io.BytesIO()
        mask_marks(Image.open(path).convert("RGB"), marks).save(buf, "PNG")
        return buf.getvalue()
    except Exception:
        return Path(path).read_bytes()


def webp(path, scale=0.5, quality=82, marks=None):
    """The capture as WebP bytes at scale of its pixels, or None without Pillow (or on any image error).
    marks: the test lines to paint over first (plain mode)."""
    try:
        from PIL import Image
        import io
        im = Image.open(path).convert("RGB")
        if marks:
            im = mask_marks(im, marks)
        if scale and scale != 1:
            im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=quality, method=4)
        return buf.getvalue()
    except Exception:
        return None


def build(src, out, embed="auto", scale=0.5, quality=82, png=False, plain=None, apk=None, partial=False):
    H, cap, flow = load(src)
    if plain:
        return build_plain(flow, cap, plain, out, embed, scale, quality, png, apk, partial)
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


# ---------- the prototype for everyone (plain mode) ----------

CHANNELS = {"app": "App", "push": "Push", "whatsapp": "WhatsApp", "sms": "SMS"}
# what a person outside the run must never read: flow, case, screen, decision and question ids (HF-1, CC-9,
# S-4, DD-2, PRD-7, ML-33), KEY_NAMES, copy keys and file names (reply-norequest.m1, home.json), the test chip
CODE_RE = re.compile(r"\b[A-Z]{1,5}-\d+[a-z]?\b|\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b"
                     r"|\b[a-z][a-z0-9]*(?:[-_][a-z0-9]+)*\.(?:m\d+|json|kt|md|xml|png)\b|\b[sS]2[dD]\b")


def codes_in(text):
    """Internal codes a plain page must not show, and em dashes."""
    t = str(text or "")
    return CODE_RE.findall(t) + (["em dash"] if "—" in t else [])


def channel_of(sid, given=None):
    if given:
        return given.lower()
    segs = sid.lower().split("-")
    return "push" if "push" in segs else "whatsapp" if "wa" in segs else "sms" if "sms" in segs else "app"


def plain_steps(fl, flow):
    """A flow's steps as lists of screen ids (one list = one moment, its channel views). Default: the
    capture's screens of the flows it covers, one per step, in capture order."""
    if fl.get("steps"):
        return [[s] if isinstance(s, str) else list(s) for s in fl["steps"]]
    cov = set(fl.get("covers") or [fl.get("id")])
    return [[s] for s in flow["screens"] if flow_of(s)[1] in cov]


def plain_check(flow, pmap, partial=False):
    """Check PLAIN_MAP.json against the capture. Returns (errors, notes).

    PLAIN_MAP.json, written at X1 from the workflow, the corner cases and the words:
      {"title": "...", "app": "Wiom customer app", "intro": "one or two plain lines",
       "groups": [{"id": "money", "title": "Money and UPI"}, ...],          # themes for situations
       "flows": [{"id": "HF-1", "kind": "journey" | "situation", "group": "money" (situations),
                  "covers": ["CC-85", ...] (optional; default [id]), "title": "...",
                  "who": "...", "when": "when this happens", "ends": "what they end with",
                  "steps": ["hf1-details", ["hf1-chat", "hf1-push", "hf1-wa"], ...]}, ...],
                  # a list in steps = one moment seen on several channels; no steps = the covered
                  # flows' captured screens, in capture order
       "screens": {"hf1-push": {"title": "...", "caption": "what's happening, one line",
                                "expect": "the expected result, in plain words",
                                "channel": "app|push|whatsapp|sms" (optional; else from the id)}}}
    """
    errs, notes = [], []
    groups = {g.get("id"): g for g in pmap.get("groups", [])}
    if not plain(pmap.get("title")):
        errs.append("the map has no title")
    for g in pmap.get("groups", []):
        if not plain(g.get("title")):
            errs.append(f"group {g.get('id')}: no title")
    seen, covered, shown = set(), set(), []
    for fl in pmap.get("flows", []):
        fid = fl.get("id") or "?"
        if fid in seen:
            errs.append(f"flow {fid}: listed twice")
        seen.add(fid)
        if fl.get("kind") not in ("journey", "situation"):
            errs.append(f"flow {fid}: kind must be journey or situation")
        if fl.get("kind") == "situation" and fl.get("group") not in groups:
            errs.append(f"flow {fid}: group {fl.get('group')!r} is not in groups")
        for k in ("title", "who", "when", "ends"):
            if not plain(fl.get(k)):
                errs.append(f"flow {fid}: no {k}")
        covered.update(fl.get("covers") or [fid])
        steps = plain_steps(fl, flow)
        if not steps:
            errs.append(f"flow {fid}: no steps, and no captured screen of its own")
        for st in steps:
            for sid in st:
                if sid not in flow["screens"]:
                    why = next((b.get("reason") for b in flow.get("blocked", []) if b.get("id") == sid), None)
                    errs.append(f"flow {fid}: screen {sid} was not captured" + (f" (blocked: {why})" if why else ""))
                elif sid not in shown:
                    shown.append(sid)
    scr = pmap.get("screens", {})
    for sid in shown:
        s = scr.get(sid) or {}
        for k, name in (("title", "plain title"), ("caption", "caption"), ("expect", "expected result")):
            if not plain(s.get(k)):
                errs.append(f"screen {sid}: no {name}")
        if s.get("channel") and s["channel"].lower() not in CHANNELS:
            errs.append(f"screen {sid}: channel {s['channel']!r} is not one of {', '.join(CHANNELS)}")
    texts = [("title", pmap.get("title")), ("app", pmap.get("app")), ("intro", pmap.get("intro"))]
    texts += [(f"group {g.get('id')}", g.get("title")) for g in pmap.get("groups", [])]
    texts += [(f"flow {fl.get('id')} {k}", fl.get(k)) for fl in pmap.get("flows", []) for k in ("title", "who", "when", "ends")]
    texts += [(f"screen {sid} {k}", (scr.get(sid) or {}).get(k)) for sid in shown for k in ("title", "caption", "expect")]
    for where, t in texts:
        bad = codes_in(t)
        if bad:
            errs.append(f"{where}: shows {', '.join(sorted(set(bad)))} (plain words only)")
    cap_groups = []
    for sid in list(flow["screens"]) + [b.get("id", "") for b in flow.get("blocked", [])]:
        kind, gid = flow_of(sid)
        if kind != "start" and gid not in cap_groups:
            cap_groups.append(gid)
    miss_j = [g for g in cap_groups if g.startswith("HF-") and g not in covered]
    miss_s = [g for g in cap_groups if g.startswith("CC-") and g not in covered]
    if miss_j:
        errs.append(f"journeys of the capture not in the map: {', '.join(miss_j)}")
    if miss_s:
        (notes if partial else errs).append(f"{len(miss_s)} situations of the capture not in the map: {', '.join(miss_s)}")
    notes.append(f"{sum(1 for f in pmap.get('flows', []) if f.get('kind') == 'journey')} journeys, "
                 f"{sum(1 for f in pmap.get('flows', []) if f.get('kind') == 'situation')} situations, "
                 f"{len(shown)} screens shown")
    return errs, notes


def build_plain_data(flow, pmap, apk=None):
    shown, pid = [], {}
    flows = []
    for fl in pmap["flows"]:
        steps = []
        for st in plain_steps(fl, flow):
            for sid in st:
                if sid not in pid:
                    pid[sid] = f"v{len(pid) + 1}"
                    shown.append(sid)
            steps.append([pid[s] for s in st])
        flows.append({"kind": fl["kind"], "group": fl.get("group", ""), "title": plain(fl["title"]), "who": plain(fl["who"]),
                      "when": plain(fl["when"]), "ends": plain(fl["ends"]), "steps": steps})
    gids = {g["id"]: f"g{i + 1}" for i, g in enumerate(pmap.get("groups", []))}
    for f in flows:
        f["group"] = gids.get(f["group"], "")
    screens = {}
    for sid in shown:
        m = pmap["screens"][sid]
        ch = channel_of(sid, m.get("channel"))
        screens[pid[sid]] = {"t": plain(m["title"]), "c": plain(m["caption"]), "e": plain(m["expect"]),
                             "ch": CHANNELS[ch], "apk": plain(flow["screens"][sid].get("apk"))[:12]}
    dev = flow.get("device_px") or [1080, 2400]
    links, seen = [], set()
    for l in flow["links"]:
        if l["from"] in pid and l["to"] in pid and l.get("bounds_px"):
            key = (l["from"], tuple(l["bounds_px"]))
            if key in seen:
                continue
            seen.add(key)
            links.append({"f": pid[l["from"]], "t": pid[l["to"]], "b": hotspot_pct(l["bounds_px"], dev)})
    from collections import Counter
    shas = Counter(s["apk"] for s in screens.values() if s["apk"])
    main_sha = (apk or (shas.most_common(1)[0][0] if shas else "")).strip()
    others = [k for k in shas if k and not main_sha.startswith(k)]
    dens = flow.get("density") or 2.625
    env = flow.get("environment") or {}
    data = {"title": plain(pmap["title"]), "app": plain(pmap.get("app")) or "The app", "intro": plain(pmap.get("intro")),
            "apk": main_sha, "apkOthers": others, "captured": plain(env.get("date")),
            "version": plain((flow.get("installed") or {}).get("versionName")),
            "device": dev, "dp": [round(dev[0] / dens, 1), round(dev[1] / dens, 1)],
            "groups": [{"id": gids[g["id"]], "title": plain(g["title"])} for g in pmap.get("groups", [])],
            "flows": flows, "screens": screens, "links": links}
    return data, {v: k for k, v in pid.items()}


def page_codes(page):
    """The self-test: every internal code or em dash the finished page would show (images left out)."""
    return codes_in(re.sub(r"data:image/[a-z]+;base64,[A-Za-z0-9+/=]+", "", page))


def build_plain(flow, cap, map_path, out, embed="auto", scale=0.5, quality=82, png=False, apk=None, partial=False):
    pmap = json.loads(Path(map_path).read_text(encoding="utf-8"))
    errs, notes = plain_check(flow, pmap, partial)
    if errs:
        sys.exit("plain map FAIL:\n  - " + "\n  - ".join(errs))
    data, back = build_plain_data(flow, pmap, apk)
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    folder = out.parent / (out.stem + "_screens")
    imgs, masked, nodump = {}, 0, []
    for p, sid in back.items():
        f = cap / flow["screens"][sid]["png"]
        if not f.is_file():
            sys.exit(f"screen {sid}: capture {f} is missing")
        sc = flow["screens"][sid]
        marks = test_marks(cap / sc["xml"]) if sc.get("xml") else []
        if sc.get("xml") and marks:
            masked += 1
        elif not sc.get("xml"):
            nodump.append(sid)
        w = None if png else webp(f, scale, quality, marks)
        imgs[p] = (w, "webp", "image/webp") if w else (masked_png(f, marks) if marks else f.read_bytes(), "png", "image/png")
    inline = embed == "yes" or (embed == "auto" and sum(len(b) for b, _, _ in imgs.values()) * 4 / 3 <= EMBED_LIMIT)
    if not inline:
        folder.mkdir(exist_ok=True)
    for p, (b, ext, mime) in imgs.items():
        if inline:
            data["screens"][p]["img"] = f"data:{mime};base64," + base64.b64encode(b).decode()
        else:
            (folder / f"{p}.{ext}").write_bytes(b)
            data["screens"][p]["img"] = f"{folder.name}/{p}.{ext}"
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = PLAIN_TEMPLATE.replace("__TITLE__", htmllib.escape(data["title"])).replace("__DATA__", blob)
    bad = page_codes(page)
    if bad:
        sys.exit(f"self-test FAIL: the page would show internal codes or em dashes: {', '.join(sorted(set(bad))[:20])}")
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size / 1048576:.1f} MB, images {'embedded' if inline else 'in ' + folder.name}): "
          f"{'; '.join(notes)}; {len(data['links'])} tap areas; APK {data['apk'] or 'unknown'}"
          + (f" (some screens from {', '.join(data['apkOthers'])})" if data["apkOthers"] else "")
          + "; self-test PASS: no internal code, no em dash"
          + f"; test lines painted over on {masked} screens"
          + (f"; {len(nodump)} screens have no UI dump, so any test line on them stays: {', '.join(nodump)}" if nodump else ""))
    return data


PLAIN_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__TITLE__</title>
<style>
:root{--bg:#F6F3F7;--panel:#fff;--ink:#161021;--ink2:#4F4759;--ink3:#857D90;--line:#E6E0EA;--acc:#D9008D;--accsoft:#FDE8F4;--ok:#0F8A4B;--oksoft:#E5F5EC;--bad:#D3271E;--badsoft:#FDECEA;
 --top:60px;--pad:18px;--ar:.45;--maxh:900px;--edge:#000;--tabs:40px;--nav:48px;
 font-family:"Noto Sans","Noto Sans Devanagari",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}
button,input,textarea{font:inherit;color:inherit}
header.top{height:var(--top);display:flex;align-items:center;gap:14px;padding:0 22px;border-bottom:1px solid var(--line);background:var(--panel);min-width:0}
.logo{width:30px;height:30px;border-radius:9px;background:var(--acc);color:#fff;display:grid;place-items:center;font-weight:800;font-size:15px;flex:none}
.htxt{min-width:0;flex:1}.htxt b{display:block;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.htxt span{display:block;font-size:12px;color:var(--ink3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.seg{display:flex;border:1px solid var(--line);border-radius:999px;padding:3px;gap:2px;flex:none;background:var(--bg)}
.seg button{white-space:nowrap;border:0;background:none;border-radius:999px;padding:6px 14px;cursor:pointer;font-size:13px;font-weight:600;color:var(--ink2)}
.seg button[aria-pressed="true"]{background:var(--panel);color:var(--acc);box-shadow:0 1px 3px rgba(22,16,33,.12)}
.build{font-size:12px;color:var(--ink2);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:5px 9px;white-space:nowrap;flex:none}
.build code{font-family:ui-monospace,Menlo,monospace;color:var(--ink)}
main{height:calc(100dvh - var(--top));display:grid;grid-template-columns:300px auto 340px;grid-template-areas:"pick phone info";
 justify-content:center;gap:26px;padding:var(--pad) 22px;min-height:0}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:14px;overflow:auto;min-height:0;font-size:14px;line-height:1.5}
#pick{grid-area:pick}#info{grid-area:info}
.phone-col{grid-area:phone;display:flex;flex-direction:column;align-items:center;gap:8px;min-height:0}
.phone{--sh:min(var(--maxh),calc(100dvh - var(--top) - 2*var(--pad) - 24px - var(--tabs) - var(--nav) - 16px));--sw:calc(var(--sh)*var(--ar));
 padding:12px;background:#0E0D10;border-radius:calc(var(--sw)*.12);box-shadow:0 0 0 1px #2c2731,0 24px 60px rgba(30,10,40,.28)}
#scr{position:relative;width:var(--sw);height:var(--sh);overflow:hidden;border-radius:calc(var(--sw)*.09);background:#000;
 touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
#scr img.cap{position:absolute;inset:0;width:100%;height:100%;display:block;-webkit-user-drag:none}
#scr .hot{position:absolute;border:0;padding:0;margin:0;background:transparent;cursor:pointer;border-radius:8px;z-index:2}
#scr.show .hot,#scr.hint .hot{outline:2px dashed rgba(217,0,141,.95);outline-offset:-2px;background:rgba(217,0,141,.14)}
#scr .hot:focus-visible{outline:3px solid var(--acc)}
.tabs{height:var(--tabs);display:flex;gap:6px;align-items:center;justify-content:center}
.tab{border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:5px 13px;cursor:pointer;font-size:13px;font-weight:600;color:var(--ink2);display:flex;gap:6px;align-items:center}
.tab[aria-selected="true"]{border-color:var(--acc);background:var(--accsoft);color:var(--acc)}
.tab i{font-style:normal;width:8px;height:8px;border-radius:50%;background:currentColor;opacity:.7}
.tabs .only{font-size:13px;color:var(--ink3)}
.nav{height:var(--nav);display:flex;gap:10px;align-items:center}
.btn{white-space:nowrap;border:1px solid var(--line);background:var(--panel);border-radius:10px;padding:8px 14px;cursor:pointer;font-size:14px;font-weight:600}
.btn:hover{border-color:var(--ink3)}.btn:disabled{opacity:.45;cursor:default}
.btn.pri{background:var(--acc);border-color:var(--acc);color:#fff}
.count{font-size:13px;color:var(--ink2);min-width:96px;text-align:center}
h2{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);margin:16px 0 6px}h2:first-child{margin-top:0}
h3{font-size:13px;color:var(--ink2);margin:12px 0 4px}
.flow{display:block;width:100%;text-align:left;border:1px solid transparent;background:none;border-radius:12px;padding:8px 10px;cursor:pointer;line-height:1.35}
.flow:hover{background:var(--bg)}.flow.on{border-color:var(--acc);background:var(--accsoft)}
.flow small{display:block;color:var(--ink3);font-size:12px;margin-top:2px}
.flow .n{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--bg);font-size:11px;font-weight:700;margin-right:6px;color:var(--ink2)}
.flow.on .n{background:var(--acc);color:#fff}
.qd{float:right;font-size:11px;font-weight:700;border-radius:999px;padding:1px 7px;background:var(--bg);color:var(--ink3)}
.qd.bad{background:var(--badsoft);color:var(--bad)}.qd.ok{background:var(--oksoft);color:var(--ok)}
.sum{background:var(--bg);border-radius:12px;padding:10px 12px;margin-bottom:12px}
.sum .ft{font-size:16px;font-weight:700;margin-bottom:6px;line-height:1.3}
.sum dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:3px 10px;font-size:13px}
.sum dt{color:var(--ink3)}.sum dd{margin:0}
.k{font-size:12px;color:var(--ink3)}.ttl{font-size:17px;font-weight:700;margin:2px 0 4px;line-height:1.3}
.cap-t{font-size:14px;color:var(--ink2)}
.exp{border-left:3px solid var(--acc);background:var(--accsoft);border-radius:8px;padding:8px 10px;margin:10px 0;font-size:13.5px}
.exp b{display:block;font-size:12px;color:var(--acc);text-transform:uppercase;letter-spacing:.05em}
.dots{display:flex;flex-wrap:wrap;gap:5px;margin:10px 0}
.dot{width:26px;height:26px;border-radius:50%;border:1px solid var(--line);background:var(--panel);font-size:11.5px;font-weight:700;cursor:pointer;color:var(--ink2)}
.dot.on{border-color:var(--acc);color:var(--acc)}.dot.pass{background:var(--oksoft);border-color:var(--ok);color:var(--ok)}.dot.fail{background:var(--badsoft);border-color:var(--bad);color:var(--bad)}
.qabox{border:1px solid var(--line);border-radius:12px;padding:10px;margin:10px 0}
.qabox .row{display:flex;gap:8px}
.qabox button{flex:1}.qabox button[aria-pressed="true"].p{background:var(--ok);border-color:var(--ok);color:#fff}
.qabox button[aria-pressed="true"].f{background:var(--bad);border-color:var(--bad);color:#fff}
textarea,input[type=text]{width:100%;border:1px solid var(--line);border-radius:10px;padding:8px;font-size:13.5px;margin-top:8px;resize:vertical;background:var(--panel)}
.prog{height:8px;border-radius:4px;background:var(--bg);overflow:hidden;margin:6px 0}.prog i{display:block;height:100%;background:var(--acc)}
.tog{display:flex;gap:8px;align-items:center;font-size:13px;cursor:pointer;margin:8px 0}
.msg{font-size:12.5px;color:var(--ok);margin-top:6px;min-height:1em}
.hint2{font-size:12px;color:var(--ink3);margin-top:10px}
#ptop,#pbot,#sheet,#veil{display:none}
.qaonly{display:none}body.qamode .qaonly{display:block}body.qamode .walkonly{display:none}
@media (min-width:601px) and (max-width:1179px){
 main{grid-template-columns:auto minmax(260px,320px);grid-template-rows:minmax(0,1fr) minmax(0,1fr);grid-template-areas:"phone info" "phone pick";gap:16px;padding:var(--pad) 16px}
 .phone{--sh:min(var(--maxh),calc(100dvh - var(--top) - 2*var(--pad) - 24px - var(--tabs) - var(--nav) - 16px),calc((100vw - 320px - 16px - 32px - 24px)/var(--ar)))}
 .build,.htxt span{display:none}
}
@media (max-width:600px){
 header.top,#pick,#info,.phone-col .tabs,.phone-col .nav{display:none}
 main{position:fixed;left:0;right:0;top:var(--tabs);bottom:calc(var(--nav) + env(safe-area-inset-bottom,0px));height:auto;display:grid;place-items:center;padding:0;gap:0;grid-template-columns:100%;grid-template-areas:"phone";background:var(--edge)}
 .phone{--sw:min(100vw,calc((100dvh - var(--tabs) - var(--nav) - env(safe-area-inset-bottom,0px))*var(--ar)));--sh:calc(var(--sw)/var(--ar));padding:0;border-radius:0;box-shadow:none;background:none}
 #scr{border-radius:0}
 #ptop{display:flex;position:fixed;top:0;left:0;right:0;height:var(--tabs);background:var(--panel);border-bottom:1px solid var(--line);z-index:10;overflow-x:auto;padding:0 8px}
 #ptop .tab{padding:3px 10px;font-size:12.5px;flex:none}
 #pbot{display:flex;position:fixed;bottom:0;left:0;right:0;height:calc(var(--nav) + env(safe-area-inset-bottom,0px));padding:6px 8px calc(6px + env(safe-area-inset-bottom,0px));gap:8px;background:var(--panel);border-top:1px solid var(--line);z-index:10}
 #pbot .btn{padding:6px 12px}#pbot .mid{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:13px}
 #veil{position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:29}#veil.on{display:block}
 #sheet{display:block;position:fixed;left:0;right:0;bottom:0;z-index:30;max-height:85dvh;overflow:auto;background:var(--panel);
  border-radius:18px 18px 0 0;padding:10px 14px calc(16px + env(safe-area-inset-bottom,0px));transform:translateY(105%);transition:transform .2s;font-size:14px;line-height:1.5}
 #sheet.on{transform:none}
 #sheet .grab{width:40px;height:4px;border-radius:2px;background:var(--line);margin:0 auto 10px}
 #sheet .seg{margin:0 0 12px;width:max-content}
}
@media (prefers-reduced-motion:reduce){#sheet{transition:none}}
</style></head>
<body>
<header class="top"><div class="logo" aria-hidden="true">w</div><div class="htxt"><b id="title"></b><span id="intro"></span></div>
 <div class="seg" role="group" aria-label="Mode"><button type="button" data-mode="walk">Walk through</button><button type="button" data-mode="qa">Test (QA)</button></div>
 <span class="build" id="build"></span></header>
<main>
 <aside class="panel" id="pick" aria-label="Journeys and situations"></aside>
 <div class="phone-col">
  <div class="tabs" role="tablist" aria-label="Where the customer sees it"></div>
  <div class="phone"><div id="scr" role="application" aria-label="App screen"><img class="cap" id="cap" alt=""></div></div>
  <div class="nav"><button class="btn" type="button" data-act="prev">Back</button><span class="count" id="count"></span><button class="btn pri" type="button" data-act="next">Next</button></div>
 </div>
 <aside class="panel" id="info" aria-live="polite"></aside>
</main>
<div id="ptop" class="tabs" role="tablist" aria-label="Where the customer sees it"></div>
<div id="pbot"><button class="btn" type="button" data-act="prev">Back</button><button class="btn mid" type="button" id="more" aria-expanded="false" aria-controls="sheet"></button><button class="btn pri" type="button" data-act="next">Next</button></div>
<div id="veil"></div>
<div id="sheet" role="dialog" aria-label="Details and journeys"><div class="grab"></div><div class="seg" role="group" aria-label="Mode"><button type="button" data-mode="walk">Walk through</button><button type="button" data-mode="qa">Test (QA)</button></div><div id="sInfo"></div><div id="sPick"></div></div>
<script>
const D = __DATA__;
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const linkify = s => esc(s).replace(/\bhttps?:\/\/[^\s<>"]+/g, u => { const m = u.match(/^(.*?)([.,;:!?)\]]*)$/); return `<a href="${m[1]}" target="_blank" rel="noopener">${m[1]}</a>${m[2]}`; });
let F = 0, S = 0, V = 0, mode = "walk", showHot = false;
const store = "wiomPlainQA:" + D.apk + ":" + D.title;
let Q = {r: {}, tested: ""};
try { Q = Object.assign(Q, JSON.parse(localStorage.getItem(store) || "{}")); } catch (e) {}
function save() { try { localStorage.setItem(store, JSON.stringify(Q)); } catch (e) {} }
try { mode = localStorage.getItem("wiomPlainMode") === "qa" ? "qa" : "walk"; } catch (e) {}
const Qp = new URLSearchParams(location.search); if (Qp.has("qa")) mode = "qa"; showHot = Qp.has("hot");
document.documentElement.style.setProperty("--ar", (D.device[0] / D.device[1]).toFixed(5));
document.documentElement.style.setProperty("--maxh", Math.round(D.dp[1]) + "px");
$("#title").textContent = D.title; $("#intro").textContent = D.intro || D.app; document.title = D.title;
const buildLine = "Screens from APK " + (D.apk || "unknown") + (D.apkOthers.length ? " (some from " + D.apkOthers.join(", ") + ")" : "");
$("#build").innerHTML = "Screens from APK <code>" + esc(D.apk || "unknown") + "</code>"; $("#build").title = buildLine + (D.captured ? ", captured " + D.captured : "");
const all = [...new Set(D.flows.flatMap(f => f.steps.flat()))];
const cur = () => D.flows[F].steps[S][V];
const out = id => D.links.filter(l => l.f === id);
const taps = id => out(id).length;
function where(id) {
  const f = D.flows[F];
  for (let s = 0; s < f.steps.length; s++) { const v = f.steps[s].indexOf(id); if (v >= 0) return [F, s, v]; }
  for (let i = 0; i < D.flows.length; i++) for (let s = 0; s < D.flows[i].steps.length; s++) { const v = D.flows[i].steps[s].indexOf(id); if (v >= 0) return [i, s, v]; }
  return null;
}
function go(f, s, v) { const h = `j${f + 1}/${s + 1}/${(v || 0) + 1}`; if (location.hash.slice(1) !== h) location.hash = h; else { [F, S, V] = [f, s, v || 0]; render(); } }
function goId(id) { const w = where(id); if (w) go(...w); }
function step(d) {
  const f = D.flows[F], s = S + d;
  if (s >= 0 && s < f.steps.length) return go(F, s, 0);
  if (d > 0 && F + 1 < D.flows.length) return go(F + 1, 0, 0);
  if (d < 0 && F > 0) return go(F - 1, D.flows[F - 1].steps.length - 1, 0);
}
function parse() {
  const m = location.hash.slice(1).match(/^j(\d+)\/(\d+)\/(\d+)$/);
  if (m) { const f = +m[1] - 1, s = +m[2] - 1, v = +m[3] - 1;
    if (D.flows[f] && D.flows[f].steps[s] && D.flows[f].steps[s][v]) { [F, S, V] = [f, s, v]; return; } }
  const w = D.screens[location.hash.slice(1)] && where(location.hash.slice(1)); if (w) { [F, S, V] = w; return; }
  [F, S, V] = [0, 0, 0];
}
const capImg = $("#cap"), edgeCache = {};
function edge(id) {
  if (!edgeCache[id]) { try { const c = document.createElement("canvas"), w = capImg.naturalWidth, h = capImg.naturalHeight; c.width = 1; c.height = 20;
    const x = c.getContext("2d"); x.drawImage(capImg, 0, h * .3, 1, h * .4, 0, 0, 1, 20); const p = x.getImageData(0, 0, 1, 20).data, n = {};
    for (let i = 0; i < p.length; i += 4) { const k = `rgb(${p[i]},${p[i+1]},${p[i+2]})`; n[k] = (n[k] || 0) + 1; }
    edgeCache[id] = Object.entries(n).sort((a, b) => b[1] - a[1])[0][0]; } catch (e) { edgeCache[id] = "#000"; } }
  document.documentElement.style.setProperty("--edge", edgeCache[id]);
}
function stat(list) { let p = 0, f = 0; for (const id of list) { const r = Q.r[id]; if (r && r.s === "pass") p++; else if (r && r.s === "fail") f++; } return {p, f, n: list.length}; }
function render() {
  const id = cur(), s = D.screens[id], scr = $("#scr"), fl = D.flows[F];
  const pre = new Image(); pre.src = s.img;
  (pre.decode ? pre.decode() : Promise.resolve()).catch(() => {}).then(() => { capImg.src = s.img; capImg.alt = s.t;
    capImg.decode ? capImg.decode().then(() => edge(id)).catch(() => {}) : 0; });
  scr.querySelectorAll(".hot").forEach(h => h.remove());
  out(id).forEach(l => { const h = document.createElement("button"); h.type = "button"; h.className = "hot"; h.dataset.to = l.t;
    h.style.cssText = `left:${l.b[0]}%;top:${l.b[1]}%;width:${l.b[2]}%;height:${l.b[3]}%`; h.setAttribute("aria-label", "Tap: " + D.screens[l.t].t);
    h.addEventListener("click", e => { e.stopPropagation(); goId(l.t); }); scr.appendChild(h); });
  scr.classList.toggle("show", showHot);
  const views = fl.steps[S], tabs = views.length > 1 ? views.map((v, i) => `<button class="tab" type="button" role="tab" data-view="${i}" aria-selected="${i === V}"><i></i>${esc(D.screens[v].ch)}</button>`).join("")
    : `<span class="only">Seen in: <b>${esc(s.ch)}</b></span>`;
  $$(".tabs").forEach(t => t.innerHTML = tabs);
  $("#count").textContent = `Step ${S + 1} of ${fl.steps.length}`;
  $("#more").textContent = `${S + 1}/${fl.steps.length} · ${s.t}`;
  const last = F === D.flows.length - 1 && S === fl.steps.length - 1, first = F === 0 && S === 0;
  $$('[data-act="next"]').forEach(b => { b.disabled = last; b.textContent = S === fl.steps.length - 1 && !last ? (D.flows[F + 1].kind === "journey" ? "Next journey" : "Next situation") : "Next"; });
  $$('[data-act="prev"]').forEach(b => b.disabled = first);
  draw();
}
function draw() {
  document.body.classList.toggle("qamode", mode === "qa");
  $$("[data-mode]").forEach(b => b.setAttribute("aria-pressed", b.dataset.mode === mode));
  const p = pickHTML(), i = infoHTML();
  $("#pick").innerHTML = p; $("#sPick").innerHTML = p; $("#info").innerHTML = i; $("#sInfo").innerHTML = i;
}
function badge(f) { if (mode !== "qa") return ""; const t = stat([...new Set(f.steps.flat())]);
  return `<span class="qd ${t.f ? "bad" : t.p === t.n ? "ok" : ""}">${t.f ? t.f + " fail" : t.p + "/" + t.n}</span>`; }
function pickHTML() {
  let h = "<h2>Main journeys</h2>";
  D.flows.forEach((f, i) => { if (f.kind === "journey") h += flowBtn(f, i, true); });
  for (const g of D.groups) {
    const fs = D.flows.map((f, i) => [f, i]).filter(([f]) => f.kind === "situation" && f.group === g.id);
    if (!fs.length) continue;
    h += `<h2>${esc(g.title)}</h2>` + fs.map(([f, i]) => flowBtn(f, i, false)).join("");
  }
  return h;
}
function flowBtn(f, i, num) {
  const n = num ? D.flows.slice(0, i + 1).filter(x => x.kind === "journey").length : 0;
  return `<button class="flow${i === F ? " on" : ""}" type="button" data-flow="${i}">${badge(f)}${num ? `<span class="n">${n}</span>` : ""}<b>${esc(f.title)}</b><small>${esc(f.when)} · ${f.steps.length} step${f.steps.length > 1 ? "s" : ""}</small></button>`;
}
function infoHTML() {
  const fl = D.flows[F], id = cur(), s = D.screens[id], r = Q.r[id] || {}, t = stat(all);
  let h = `<div class="sum"><div class="k">${fl.kind === "journey" ? "Main journey" : "If this happens"}</div><div class="ft">${esc(fl.title)}</div>
   <dl><dt>Who</dt><dd>${esc(fl.who)}</dd><dt>When</dt><dd>${esc(fl.when)}</dd><dt>Ends with</dt><dd>${esc(fl.ends)}</dd></dl></div>
   <div class="k">Step ${S + 1} of ${fl.steps.length} · seen in ${esc(s.ch)}</div><div class="ttl">${esc(s.t)}</div><div class="cap-t">${linkify(s.c)}</div>
   <div class="exp qaonly"><b>Expected result</b>${linkify(s.e)}</div>
   <div class="dots" aria-label="Steps">${fl.steps.map((st, i) => { const q = mode === "qa" ? (st.some(v => (Q.r[v] || {}).s === "fail") ? " fail" : st.every(v => (Q.r[v] || {}).s === "pass") ? " pass" : "") : "";
     return `<button class="dot${i === S ? " on" : ""}${q}" type="button" data-step="${i}" aria-label="Step ${i + 1}">${i + 1}</button>`; }).join("")}</div>`;
  h += `<div class="qabox qaonly"><div class="row"><button class="btn p" type="button" data-qa="pass" aria-pressed="${r.s === "pass"}">Pass</button><button class="btn f" type="button" data-qa="fail" aria-pressed="${r.s === "fail"}">Fail</button></div>
   <textarea rows="2" data-note placeholder="Note: what you saw on the APK">${esc(r.n || "")}</textarea></div>
   <div class="qaonly"><h2>Test progress</h2><div class="k">${t.p + t.f} of ${t.n} screens checked · ${t.p} pass · ${t.f} fail</div>
   <div class="prog"><i style="width:${t.n ? Math.round((t.p + t.f) / t.n * 100) : 0}%"></i></div>
   <input type="text" data-tested placeholder="APK you are testing (its sha or version)" value="${esc(Q.tested)}">
   <div class="row" style="display:flex;gap:8px;margin-top:8px"><button class="btn pri" type="button" data-act="report">Copy test report</button><button class="btn" type="button" data-act="clear">Clear results</button></div>
   <div class="msg" data-msg></div><div class="hint2">The screens come from APK ${esc(D.apk || "unknown")}${D.apkOthers.length ? " (some from " + esc(D.apkOthers.join(", ")) + ")" : ""}${D.captured ? ", captured " + esc(D.captured) : ""}. Match each screen on the APK engineering hands over; results stay in this browser.</div></div>
   <label class="tog walkonly"><input type="checkbox" data-act="hot" ${showHot ? "checked" : ""}> Show where you can tap</label>
   <div class="hint2 walkonly">Tap the screen where the customer would tap, or use Next and Back. Keys: arrows step, T shows tap areas.</div>`;
  return h;
}
function report() {
  const t = stat(all), lines = [`Test report: ${D.title}`, `Screens in the prototype come from APK: ${D.apk || "unknown"}${D.apkOthers.length ? " (some from " + D.apkOthers.join(", ") + ")" : ""}`,
    `APK tested: ${Q.tested || "(not filled in)"}`, `Date: ${new Date().toLocaleString()}`, `Checked: ${t.p + t.f} of ${t.n} screens · ${t.p} pass · ${t.f} fail · ${t.n - t.p - t.f} not checked`, ""];
  const fails = [], notes = [];
  D.flows.forEach(f => f.steps.forEach((st, si) => st.forEach(v => { const r = Q.r[v]; if (!r) return; const s = D.screens[v];
    const head = `${f.title} · step ${si + 1} · ${s.t} (${s.ch})`;
    if (r.s === "fail" && !fails.some(x => x.v === v)) fails.push({v, txt: `${head}\n   Expected: ${s.e}\n   Note: ${r.n || "(no note)"}`});
    else if (r.s !== "fail" && r.n && !notes.some(x => x.v === v)) notes.push({v, txt: `${head}\n   Note: ${r.n}`}); })));
  lines.push(fails.length ? "FAILED" : "No fails.");
  fails.forEach((x, i) => lines.push(`${i + 1}. ${x.txt}`));
  if (notes.length) { lines.push("", "NOTES"); notes.forEach((x, i) => lines.push(`${i + 1}. ${x.txt}`)); }
  return lines.join("\n");
}
function say(t) { $$("[data-msg]").forEach(m => m.textContent = t); }
function copyReport() {
  const txt = report();
  const fallback = () => { const a = document.createElement("textarea"); a.value = txt; document.body.appendChild(a); a.select();
    let ok = false; try { ok = document.execCommand("copy"); } catch (e) {} a.remove();
    say(ok ? "Copied. Paste it in the ticket or chat." : "Could not copy here: select the text below and copy it.");
    if (!ok) $$("[data-msg]").forEach(m => { m.innerHTML = ""; const b = document.createElement("textarea"); b.rows = 8; b.value = txt; m.appendChild(b); }); };
  try { navigator.clipboard.writeText(txt).then(() => say("Copied. Paste it in the ticket or chat."), fallback); } catch (e) { fallback(); }
}
document.addEventListener("click", e => {
  const a = e.target.closest("[data-act]"), m = e.target.closest("[data-mode]"), fb = e.target.closest("[data-flow]"),
    sb = e.target.closest("[data-step]"), vb = e.target.closest("[data-view]"), qb = e.target.closest("[data-qa]");
  if (a && a.tagName !== "INPUT") { const k = a.dataset.act;
    if (k === "next") step(1); else if (k === "prev") step(-1); else if (k === "report") copyReport();
    else if (k === "clear" && confirm("Clear every Pass, Fail and Note on this page?")) { Q.r = {}; save(); draw(); } }
  else if (m) { mode = m.dataset.mode; try { localStorage.setItem("wiomPlainMode", mode); } catch (e) {} draw(); }
  else if (fb) { go(+fb.dataset.flow, 0, 0); sheet(false); }
  else if (sb) go(F, +sb.dataset.step, 0);
  else if (vb) go(F, S, +vb.dataset.view);
  else if (qb) { const id = cur(), r = Q.r[id] || {}; r.s = r.s === qb.dataset.qa ? "" : qb.dataset.qa; Q.r[id] = r; if (!r.s && !r.n) delete Q.r[id]; save(); draw(); }
});
document.addEventListener("input", e => {
  if (e.target.matches("[data-note]")) { const id = cur(), r = Q.r[id] || {}; r.n = e.target.value; Q.r[id] = r; if (!r.s && !r.n) delete Q.r[id]; save(); }
  else if (e.target.matches("[data-tested]")) { Q.tested = e.target.value; save(); }
});
document.addEventListener("change", e => { if (e.target.dataset.act === "hot") { showHot = e.target.checked; $("#scr").classList.toggle("show", showHot); draw(); }
  else if (e.target.matches("[data-note],[data-tested]")) draw(); });
$("#scr").addEventListener("click", () => { const s = $("#scr"); s.classList.add("hint"); setTimeout(() => s.classList.remove("hint"), 650); });
addEventListener("keydown", e => {
  if (e.target.closest && e.target.closest("input,textarea")) return;
  if (e.key === "ArrowRight") step(1); else if (e.key === "ArrowLeft") step(-1);
  else if (e.key === "Escape") sheet(false);
  else if (e.key === "t" || e.key === "T") { showHot = !showHot; $("#scr").classList.toggle("show", showHot); draw(); }
});
function sheet(on) { $("#sheet").classList.toggle("on", on); $("#veil").classList.toggle("on", on); $("#more").setAttribute("aria-expanded", on); }
$("#more").addEventListener("click", () => sheet(!$("#sheet").classList.contains("on")));
$("#veil").addEventListener("click", () => sheet(false));
addEventListener("hashchange", () => { parse(); render(); });
window.PROTO = {cur, taps, go: goId, report};
parse(); render();
if (Qp.has("sheet")) sheet(true);
</script>
</body></html>
"""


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
.theme{font-size:12px;font-weight:600;color:var(--ink3);margin:10px 0 4px}
.also{display:flex;gap:6px;align-items:center;font-size:12px;flex:none}.also[hidden]{display:none}.also span{color:var(--ink3)}
.also a{border:1px solid var(--line);border-radius:999px;padding:4px 10px;color:var(--ink);text-decoration:none;white-space:nowrap}.also a:hover{border-color:var(--acc)}
.note a{color:var(--acc);overflow-wrap:anywhere}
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
<header class="top"><b id="brand"></b><span class="t" id="title"></span><span class="s" id="sub"></span><nav class="also" id="also" aria-label="Other pages" hidden></nav></header>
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
const KIND = {start: "Start", happy: "Main journeys (HF = Happy Flow)", unusual: "Unusual situations (CC = Corner Case)"};
const linkify = s => esc(s).replace(/\bhttps?:\/\/[^\s<>"]+/g, u => { const m = u.match(/^(.*?)([.,;:!?)\]]*)$/); return `<a href="${m[1]}" target="_blank" rel="noopener">${m[1]}</a>${m[2]}`; });
let cur = null, via = null, showHot = false, hist = [];
document.documentElement.style.setProperty("--ar", (D.device[0] / D.device[1]).toFixed(5));
document.documentElement.style.setProperty("--maxh", Math.round(D.dp[1]) + "px");
$("#brand").textContent = D.brand; $("#title").textContent = D.title; $("#sub").textContent = D.sub; document.title = D.title;
if ((D.also || []).length) { $("#also").hidden = false; $("#also").innerHTML = "<span>Also see:</span>" + D.also.map(l => `<a href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.label)} ↗</a>`).join(""); }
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
  let h = "", last = "", lastTheme = "";
  for (const g of D.groups) {
    if (g.kind !== last) { h += `<h2>${KIND[g.kind]}</h2>`; last = g.kind; lastTheme = ""; }
    if (g.kind === "unusual" && (g.theme || "") !== lastTheme) { h += `<h3 class="theme">${esc(g.theme || "Other situations")}</h3>`; lastTheme = g.theme || ""; }
    if (!g.screens.length) { h += `<button class="flow" type="button" disabled title="${esc(g.blocked.map(b => b.why).join(' · '))}"><b>${esc(g.id)}</b>${g.name ? " · " + esc(g.name) : ""}<small>blocked: no screen captured</small></button>`; continue; }
    const on = g.screens.includes(cur), label = g.kind === "start" ? "Start screens" : g.id;
    h += `<button class="flow${on ? " on" : ""}" type="button" data-go="${esc(g.screens[0])}"><b>${esc(label)}</b>${g.name ? " · " + esc(g.name) : ""}<small>${g.screens.length} screen${g.screens.length === 1 ? "" : "s"}${g.blocked.length ? ` · ${g.blocked.length} blocked` : ""}</small></button>`;
    if (on) h += `<ul class="steps">${g.screens.map(id => `<li><button class="step" type="button" data-go="${esc(id)}" aria-current="${id === cur}">${esc(D.screens[id].t)}</button></li>`).join("")}${g.blocked.map(b => `<li><span class="step blk" title="${esc(b.why)}">Blocked: ${esc(b.t)}</span></li>`).join("")}</ul>`;
  }
  return h;
}
function ctlHTML() {
  return `<div class="ctrls"><button class="btn" type="button" data-act="prev">◀ Prev</button><button class="btn" type="button" data-act="back">Back</button><button class="btn" type="button" data-act="next">Next ▶</button><button class="btn" type="button" data-act="restart">Restart</button></div>
  <label class="tog"><input type="checkbox" data-act="hot" ${showHot ? "checked" : ""}> Show where you can tap</label>`;
}
let scrolled = null;
function drawPick() { $("#pick").innerHTML = pickHTML(); $("#sheetPick").innerHTML = pickHTML(); $("#sheetCtl").innerHTML = ctlHTML();
  if (scrolled !== cur) { scrolled = cur; const on = $("#pick .flow.on"); if (on) $("#pick").scrollTop = Math.max(0, on.offsetTop - $("#pick").offsetTop - 40); } }
function drawInfo() {
  const s = D.screens[cur], g = grpOf(cur), n = g.screens.indexOf(cur) + 1, o = out(cur), b = o.find(l => l.back);
  $("#info").innerHTML = `<div class="k">${esc(g.kind === "start" ? "Start" : g.id + (g.name ? " · " + g.name : ""))} · screen ${n} of ${g.screens.length}</div>
  <div class="ttl">${esc(s.t)}</div>${s.file ? `<div class="k">${esc(s.file)}</div>` : ""}${s.note ? `<div class="note">${linkify(s.note)}</div>` : ""}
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
    b.add_argument("--plain", metavar="PLAIN_MAP.json", help="the prototype for everyone: plain names, channels, QA mode")
    b.add_argument("--apk", help="with --plain: the APK sha to name on the page (default: the captures' own)")
    b.add_argument("--partial", action="store_true", help="with --plain: allow situations the map leaves out")
    c = sub.add_parser("plaincheck"); c.add_argument("src"); c.add_argument("map"); c.add_argument("--partial", action="store_true")
    s = sub.add_parser("shots"); s.add_argument("page"); s.add_argument("outdir"); s.add_argument("--screen"); s.add_argument("--query", default="", help="hot (tap areas shown), sheet (phone flow sheet open)"); s.add_argument("--tag", default="prototype")
    r = sub.add_parser("responsive"); r.add_argument("src"); r.add_argument("out"); r.add_argument("--proto")
    a = ap.parse_args()
    if a.cmd == "build":
        build(a.src, a.out, a.embed, a.scale, a.quality, a.png, a.plain, a.apk, a.partial)
    elif a.cmd == "plaincheck":
        errs, notes = plain_check(load(a.src)[2], json.loads(Path(a.map).read_text(encoding="utf-8")), a.partial)
        print("\n".join([f"FAIL: {e}" for e in errs] + notes + [f"plaincheck: {'FAIL' if errs else 'PASS'}"]))
        sys.exit(1 if errs else 0)
    elif a.cmd == "shots":
        sys.exit(0 if shots(a.page, a.outdir, a.screen, a.query, a.tag) else 1)
    else:
        responsive(a.src, a.out, a.proto)


if __name__ == "__main__":
    main()
