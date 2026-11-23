#!/usr/bin/env python3
"""Drive a built APK on an Android emulator and capture every screen it shows.

The handoff page's prototype is made from these captures, so whatever the APK
draws is what the page shows. Nothing here is drawn by hand.

    python3 capture.py nodes                       list the current screen's nodes
    python3 capture.py run FLOW.json OUT_DIR       run a flow, write OUT_DIR/flow.json
    python3 capture.py run FLOW.json OUT_DIR --from STEP_ID   resume part-way

FLOW.json:
    {
      "package": "com.wiom.csp.mock",
      "density": 2.625,                    # px per dp (420 dpi = 2.625); read from the device if omitted
      "steps": [
        {"id": "fpn", "title": "FPN overlay", "file": "FpnOverlay.kt",
         "before": [{"wait": 2}]},                      # actions, then capture
        {"id": "browser", "title": "Offer page in Chrome", "from": "fpn",
         "tap": {"text": "₹200 एक्स्ट्रा"},             # the element tapped on screen "from"
         "after_wait": 6, "code": "ACTION_VIEW → Chrome"},
        {"id": "fpn_again", "from": "browser", "key": "BACK", "same_as": "fpn"}
      ]
    }

A step is: optional "before" actions → optional "tap" (on the "from" screen) or
"key" → wait → capture as "id". "same_as" records the transition without saving
a new capture (the target is an existing screen). Tap selectors: "text",
"text_contains", "desc", "desc_contains", "resource_id", "xy" ([x, y] in px),
"index" (which match, default 0). Actions: {"wait": s}, {"tap": selector},
{"key": "BACK"|"HOME"|<keycode>}, {"swipe": [x1, y1, x2, y2, ms]}, {"shell": "..."}.

Every captured screen keeps its PNG, its UI dump (XML) and the resumed activity,
and every transition keeps the tapped node's bounds, converted to dp, so the page
can place a tap target exactly where the APK has one.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ADB = os.environ.get("ADB") or str(Path.home() / "Library/Android/sdk/platform-tools/adb")


def adb(*args, binary=False, check=False):
    r = subprocess.run([ADB, *args], capture_output=True)
    if check and r.returncode:
        sys.exit(f"adb {' '.join(args)} failed: {r.stderr.decode(errors='replace')}")
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def dump():
    """Return the current UI dump as a list of node dicts, plus the raw XML."""
    xml = ""
    for _ in range(3):
        # A failed dump leaves the previous file behind, so delete it first.
        # Screens that never go idle (endless animations) cannot be dumped at all.
        adb("shell", "rm", "-f", "/sdcard/ui.xml")
        said = adb("shell", "uiautomator", "dump", "/sdcard/ui.xml")
        if "dumped" in said:
            xml = adb("exec-out", "cat", "/sdcard/ui.xml")
            break
        time.sleep(1)
    nodes = []
    for m in re.finditer(r"<node [^>]*?/?>", xml):
        n = m.group(0)
        get = lambda k: (re.search(rf' {k}="([^"]*)"', n) or [None, ""])[1]
        b = [int(v) for v in re.findall(r"\d+", get("bounds"))]
        if len(b) != 4:
            continue
        nodes.append({
            "text": unescape(get("text")), "desc": unescape(get("content-desc")),
            "rid": get("resource-id"), "cls": get("class"),
            "clickable": get("clickable") == "true", "bounds": b,
        })
    return nodes, xml


def unescape(s):
    s = re.sub(r"&#(\d+);", lambda m: chr(int(m.group(1))), s)
    return s.replace("&quot;", '"').replace("&apos;", "'").replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def top_activity():
    out = adb("shell", "dumpsys", "activity", "activities")
    m = re.search(r"topResumedActivity=ActivityRecord\{\S+ \S+ (\S+)", out)
    return m.group(1) if m else ""


def find(nodes, sel):
    if "bounds" in sel:  # for screens that cannot be dumped: bounds read from an earlier dump
        return {"bounds": list(sel["bounds"]), "text": sel.get("label", ""), "desc": ""}
    if "xy" in sel:
        x, y = sel["xy"]
        return {"bounds": [x - 1, y - 1, x + 1, y + 1], "text": "", "desc": "", "xy": True}
    def ok(n):
        if "text" in sel and n["text"] != sel["text"]: return False
        if "text_contains" in sel and sel["text_contains"] not in n["text"]: return False
        if "desc" in sel and n["desc"] != sel["desc"]: return False
        if "desc_contains" in sel and sel["desc_contains"] not in n["desc"]: return False
        if "resource_id" in sel and n["rid"] != sel["resource_id"]: return False
        return True
    hits = [n for n in nodes if ok(n)]
    if not hits:
        return None
    hit = hits[min(sel.get("index", 0), len(hits) - 1)]
    # Prefer the smallest clickable ancestor: that is the real tap target.
    x1, y1, x2, y2 = hit["bounds"]
    parents = [n for n in nodes if n["clickable"] and n["bounds"][0] <= x1 and n["bounds"][1] <= y1
               and n["bounds"][2] >= x2 and n["bounds"][3] >= y2]
    if not hit["clickable"] and parents:
        hit = dict(min(parents, key=lambda n: (n["bounds"][2] - n["bounds"][0]) * (n["bounds"][3] - n["bounds"][1])),
                   matched=hit["text"] or hit["desc"])
    return hit


def tap(sel):
    nodes, _ = dump()
    hit = find(nodes, sel)
    if not hit:
        sys.exit(f"no node matches {sel} on the current screen. Run `capture.py nodes` to see what is there.")
    x1, y1, x2, y2 = hit["bounds"]
    adb("shell", "input", "tap", str((x1 + x2) // 2), str((y1 + y2) // 2))
    return hit


def key(k):
    code = {"BACK": "4", "HOME": "3", "ENTER": "66"}.get(str(k), str(k))
    adb("shell", "input", "keyevent", code)


def answer_permissions(rules, rounds=6):
    """Answer system permission prompts until none is left.

    rules maps a phrase in the prompt to the button to press, for example
    {"notifications": "Allow", "location": "While using the app", "phone calls": "Don’t allow"}.
    Prefer the narrowest answer the flow can live with.
    """
    waited = 0
    while "permissioncontroller" not in top_activity() and waited < 8:  # prompts can lag the launch
        time.sleep(1); waited += 1
    for _ in range(rounds):
        if "permissioncontroller" not in top_activity():
            time.sleep(2)  # the next prompt may follow the first
            if "permissioncontroller" not in top_activity():
                return
        nodes, _ = dump()
        prompt = " ".join(n["text"] for n in nodes)
        for phrase, button in rules.items():
            if phrase in prompt:
                tap({"text": button}); time.sleep(2.5)
                break
        else:
            sys.exit(f"no rule answers this prompt: {prompt[:120]}")


def act(a):
    if "permissions" in a: answer_permissions(a["permissions"])
    if "wait" in a: time.sleep(a["wait"])
    if "tap" in a: tap(a["tap"]); time.sleep(a.get("then_wait", 1.5))
    if "key" in a: key(a["key"]); time.sleep(a.get("then_wait", 1.5))
    if "swipe" in a: adb("shell", "input", "swipe", *map(str, a["swipe"])); time.sleep(1)
    if "shell" in a: adb("shell", *a["shell"].split())


def density():
    m = re.search(r"(\d+)", adb("shell", "wm", "density").split("Override")[0])
    return int(m.group(1)) / 160 if m else 2.625


def capture(out, sid):
    png = adb("exec-out", "screencap", "-p", binary=True)
    (out / f"{sid}.png").write_bytes(png)
    nodes, xml = dump()
    (out / f"{sid}.xml").write_text(xml, encoding="utf-8")
    return nodes


def cmd_nodes():
    nodes, _ = dump()
    print("activity:", top_activity())
    for n in nodes:
        if n["text"] or n["desc"] or n["clickable"]:
            print(("C " if n["clickable"] else "  ") + str(n["bounds"]), repr(n["text"])[:70], repr(n["desc"])[:40])


def cmd_run(flow_path, out_dir, start=None):
    flow = json.loads(Path(flow_path).read_text(encoding="utf-8"))
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    rec_path = out / "flow.json"
    rec = json.loads(rec_path.read_text(encoding="utf-8")) if (start and rec_path.exists()) else {
        "package": flow.get("package"), "screens": {}, "links": []}
    dens = flow.get("density") or density()
    rec["density"] = dens
    w, h = re.findall(r"(\d+)x(\d+)", adb("shell", "wm", "size"))[0]
    rec["device_px"] = [int(w), int(h)]
    if flow.get("package"):
        info = adb("shell", "dumpsys", "package", flow["package"])
        vn = re.search(r"versionName=(\S+)", info); vc = re.search(r"versionCode=(\d+)", info)
        rec["installed"] = {"versionName": vn and vn.group(1), "versionCode": vc and vc.group(1)}
    started = start is None
    for st in flow["steps"]:
        if not started:
            started = st["id"] == start
            if not started:
                continue
        for a in st.get("before", []):
            act(a)
        hit = None
        if "tap" in st:
            hit = tap(st["tap"])
        elif "key" in st:
            key(st["key"])
        time.sleep(st.get("after_wait", 2.5))
        for a in st.get("after", []):
            act(a)
        if st.get("capture") is False:  # a setup step: act, record nothing
            print(f"· {st['id']}")
            continue
        target = st.get("same_as") or st["id"]
        if not st.get("same_as"):
            capture(out, st["id"])
            rec["screens"][st["id"]] = {
                "title": st.get("title", st["id"]), "file": st.get("file", ""),
                "activity": top_activity(), "png": f"{st['id']}.png", "xml": f"{st['id']}.xml",
                "note": st.get("note", ""), "captured": time.strftime("%Y-%m-%d %H:%M"),
            }
        if st.get("from"):
            link = {"from": st["from"], "to": target, "code": st.get("code", ""), "prd": st.get("prd", ""),
                    "label": st.get("label", "")}
            if hit:
                link["bounds_px"] = hit["bounds"]
                link["bounds_dp"] = [round(v / dens, 1) for v in hit["bounds"]]
                link["matched"] = hit.get("matched") or hit.get("text") or hit.get("desc") or ""
            else:
                link["key"] = st.get("key", "")
            rec["links"].append(link)
        rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"✓ {st['id']}" + (f"  (link {st['from']} → {target})" if st.get("from") else ""))
    print(f"wrote {rec_path}: {len(rec['screens'])} screens, {len(rec['links'])} links")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "nodes":
        cmd_nodes()
    elif len(sys.argv) >= 4 and sys.argv[1] == "run":
        start = sys.argv[sys.argv.index("--from") + 1] if "--from" in sys.argv else None
        cmd_run(sys.argv[2], sys.argv[3], start)
    else:
        sys.exit(__doc__)
