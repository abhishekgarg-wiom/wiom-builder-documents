#!/usr/bin/env python3
"""Read what an APK actually contains, so the handoff page states facts, not the spec.

    python3 apk_truth.py APK OUT_DIR [--grep WORD ...] [--baseline OLD.apk] [--no-decompile]

Writes OUT_DIR/APK_TRUTH.json and OUT_DIR/APK_TRUTH.md:
  - identity: package, versionName, versionCode, SDK levels, size, SHA-256
  - manifest: launchable activity, every <activity>, requested permissions
  - labels: every key in assets/*labels*.json; with --baseline, the keys added or changed
  - tokens: WiomColors / WiomSpacing / WiomRadius / WiomTextStyle values, decoded from the
    decompiled core theme (Wiom apps); other apps get an empty block
  - grep: for each --grep word, the decompiled files that mention it, the string constants
    they hold, and the intents they start (ACTION_VIEW, explicit ComponentName)

Decompiling needs jadx on PATH (brew install jadx). The decompile is kept in
OUT_DIR/jadx/ and reused on the next run. Cite decompiled code as
`<ClassName>.java:<line>`, never as the original .kt line: jadx line numbers are not
source line numbers.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path


def aapt2():
    sdk = Path.home() / "Library/Android/sdk/build-tools"
    found = sorted(sdk.glob("*/aapt2")) if sdk.exists() else []
    return str(found[-1]) if found else shutil.which("aapt2")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def identity(apk):
    out = {"file": str(apk), "size_bytes": apk.stat().st_size,
           "sha256": hashlib.sha256(apk.read_bytes()).hexdigest()}
    tool = aapt2()
    if not tool:
        out["warning"] = "aapt2 not found; install Android build-tools for manifest facts"
        return out, [], []
    badging = run(tool, "dump", "badging", str(apk))
    m = re.search(r"package: name='([^']+)' versionCode='([^']+)' versionName='([^']+)'", badging)
    if m:
        out.update(package=m.group(1), versionCode=m.group(2), versionName=m.group(3))
    for k in ("minSdkVersion", "sdkVersion", "targetSdkVersion"):
        mm = re.search(rf"{k}:'(\d+)'", badging)
        if mm: out[k] = mm.group(1)
    mm = re.search(r"launchable-activity: name='([^']+)'", badging)
    if mm: out["launchable"] = mm.group(1)
    perms = sorted(set(re.findall(r"uses-permission: name='([^']+)'", badging)))
    tree = run(tool, "dump", "xmltree", "--file", "AndroidManifest.xml", str(apk))
    acts, cur = [], None
    for line in tree.splitlines():
        s = line.strip()
        if s.startswith("E: activity") or s.startswith("E: activity-alias"):
            cur = True
        elif cur and "android:name" in s:
            mm = re.search(r'"([^"]+)"', s)
            if mm: acts.append(mm.group(1))
            cur = None
        elif s.startswith("E: "):
            cur = None
    return out, sorted(set(acts)), perms


def labels(apk):
    keys = {}
    with zipfile.ZipFile(apk) as z:
        for n in z.namelist():
            if n.startswith("assets/") and n.endswith(".json") and "label" in n:
                try:
                    data = json.loads(z.read(n).decode("utf-8"))
                except Exception:
                    continue
                for k, v in data.items():
                    if isinstance(v, dict) and ("hi" in v or "en" in v):
                        keys[k] = {"file": n.split("/")[-1], "hi": v.get("hi", ""), "en": v.get("en", "")}
    return keys


def decompile(apk, out):
    jd = out / "jadx"
    if (jd / "sources").exists():
        return jd / "sources"
    if not shutil.which("jadx"):
        return None
    print("decompiling with jadx (a few minutes for a large app)…", file=sys.stderr)
    subprocess.run(["jadx", "--no-res", "--show-bad-code", "-j", "8", "-d", str(jd), str(apk)],
                   capture_output=True)
    return jd / "sources" if (jd / "sources").exists() else None


def tokens(src):
    t = {"colors": {}, "spacing": {}, "radius": {}, "type": {}}
    if not src:
        return t
    theme = next((p for p in src.rglob("WiomColors.java")), None)
    if not theme:
        return t
    d = theme.parent
    s = theme.read_text(errors="replace")
    for name, val in re.findall(r"private static final long (\w+) = ColorKt\.Color\((\d+)L\)", s):
        v = int(val)
        t["colors"][name] = f"#{v & 0xFFFFFF:06X}" + ("" if (v >> 24) == 255 else f"@{(v >> 24) / 255:.2f}")
    for fname, key in (("WiomSpacing.java", "spacing"), ("WiomRadius.java", "radius"), ("WiomComponent.java", "spacing")):
        p = d / fname
        if p.exists():
            for name, val in re.findall(r"private static final float (\w+) = Dp\.m\w+\((\d+(?:\.\d+)?)", p.read_text(errors="replace")):
                t[key][name] = f"{val}dp"
    p = d / "WiomTextStyle.java"
    if p.exists():
        for m in re.finditer(r"(\w+) = new TextStyle\((.{0,700}?)\);", p.read_text(errors="replace"), re.S):
            sizes = re.findall(r"getSp\((\d+(?:\.\d+)?)", m.group(2))
            w = re.search(r"FontWeight\.INSTANCE\.get(\w+)\(\)", m.group(2))
            if sizes:
                t["type"][m.group(1)] = {"size": f"{sizes[0]}sp", "line": f"{sizes[-1]}sp" if len(sizes) > 1 else "",
                                         "weight": w.group(1) if w else ""}
    return t


def grep(src, words):
    hits = {}
    if not src:
        return hits
    files = [p for p in src.rglob("*.java") if "/kotlin/" not in str(p) and "/androidx/" not in str(p)]
    for w in words:
        found = []
        for p in files:
            txt = p.read_text(errors="replace")
            if w not in txt:
                continue
            rel = str(p.relative_to(src))
            consts = re.findall(r'public static final (?:String|boolean|int) (\w+) = ([^;]+);', txt)
            intents = []
            for i, line in enumerate(txt.splitlines(), 1):
                if "android.intent.action." in line or "new ComponentName(" in line or "ComponentName(" in line and "Intent" in txt:
                    intents.append({"line": i, "code": line.strip()[:200]})
            lines = [{"line": i, "code": l.strip()[:200]} for i, l in enumerate(txt.splitlines(), 1) if w in l][:12]
            found.append({"file": rel, "constants": [{"name": a, "value": b.strip()[:200]} for a, b in consts],
                          "intents": intents[:8], "lines": lines})
        hits[w] = found
    return hits


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    apk, out = Path(a[0]).expanduser(), Path(a[1]).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    words = a[a.index("--grep") + 1:] if "--grep" in a else []
    words = [w for w in words if not w.startswith("--")]
    base = Path(a[a.index("--baseline") + 1]).expanduser() if "--baseline" in a else None

    ident, acts, perms = identity(apk)
    keys = labels(apk)
    truth = {"identity": ident, "activities": acts, "permissions": perms, "label_keys": len(keys)}
    if base:
        old = labels(base)
        truth["labels_added"] = {k: v for k, v in keys.items() if k not in old}
        truth["labels_changed"] = {k: {"old": old[k], "new": v} for k, v in keys.items() if k in old and old[k] != v}
    else:
        truth["labels"] = keys
    src = None if "--no-decompile" in a else decompile(apk, out)
    truth["tokens"] = tokens(src)
    truth["grep"] = grep(src, words)
    (out / "APK_TRUTH.json").write_text(json.dumps(truth, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# APK truth — {ident.get('package', apk.name)} {ident.get('versionName', '')}", "",
          f"- File: `{apk.name}`, {ident['size_bytes'] / 1e6:.1f} MB, SHA-256 `{ident['sha256'][:16]}…`",
          f"- versionCode {ident.get('versionCode', '?')}, minSdk {ident.get('minSdkVersion') or ident.get('sdkVersion', '?')}, targetSdk {ident.get('targetSdkVersion', '?')}",
          f"- Launchable: `{ident.get('launchable', '?')}`", f"- Activities ({len(acts)}): " + ", ".join(f"`{x}`" for x in acts), ""]
    for w, files in truth["grep"].items():
        md.append(f"## “{w}” — {len(files)} files")
        for f in files:
            md.append(f"- `{f['file']}`")
            for c in f["constants"]:
                md.append(f"  - const `{c['name']}` = `{c['value']}`")
            for it in f["intents"]:
                md.append(f"  - line {it['line']}: `{it['code']}`")
        md.append("")
    (out / "APK_TRUTH.md").write_text("\n".join(md), encoding="utf-8")
    print(f"wrote {out / 'APK_TRUTH.json'} and APK_TRUTH.md")


if __name__ == "__main__":
    main()
