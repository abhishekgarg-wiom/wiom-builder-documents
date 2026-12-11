#!/usr/bin/env python3
"""flatten.py: copy the built canvas to a flat project folder for publishing (Solution to Design V3.0, F9).

    python3 flatten.py SRC_DIR FLAT_DIR     SRC_DIR/project/<page>/<board>.dc.html -> FLAT_DIR/project/<page>-<board>.dc.html

Why: on the Design canvas type, an artboard in a subfolder may not load ./support.js, so every board is published
at the project root. canvas.json keys and order are renamed in step; links between boards are renamed too;
"../" is dropped. createdOnFiles is kept from an earlier flat copy, so a republish is a patch, not a new canvas.
Only files whose content changed are rewritten; their served paths go to FLAT_DIR/changed.txt for the publish.
"""
import json, os, sys


def flatten(src, dst):
    R, F = os.path.join(src, "project"), os.path.join(dst, "project")
    os.makedirs(F, exist_ok=True)
    c = json.load(open(os.path.join(R, "canvas.json"), encoding="utf-8"))
    ren = {k: k.replace("/", "-") for k in c["boards"]}
    changed = []

    def put(name, text):
        p = os.path.join(F, name)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != text:
            open(p, "w", encoding="utf-8").write(text)
            changed.append(name)

    for k, v in ren.items():
        t = open(os.path.join(R, k), encoding="utf-8").read().replace("../", "")
        for a, b in ren.items():
            if "/" in a:
                t = t.replace(a, b)
        put(v, t)
    c["boards"] = {ren[k]: v for k, v in c["boards"].items()}
    c["order"] = [ren[k] for k in c["order"]]
    old = os.path.join(F, "canvas.json")
    if os.path.exists(old):
        c["createdOnFiles"] = json.load(open(old, encoding="utf-8"))["createdOnFiles"]
    put("canvas.json", json.dumps(c, ensure_ascii=False, indent=1))
    open(os.path.join(dst, "changed.txt"), "w").write("".join(f"project/{n}\n" for n in changed))
    print(f"{len(ren)} boards; changed (publish only these, mode patch): {', '.join(changed) if changed else 'none'}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    flatten(sys.argv[1], sys.argv[2])
