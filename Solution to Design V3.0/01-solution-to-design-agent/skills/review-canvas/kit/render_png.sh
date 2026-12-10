#!/bin/bash
# render_png.sh FLAT_DIR OUT_DIR [--changed]: each flat board (or, with --changed, only those in FLAT_DIR/changed.txt)
# to OUT_DIR/<board>.png at its own size (headless Chrome).
# For the values check (F10) and the operator's own look before publishing. Not app captures.
set -u
FLAT="$1"; OUT="$2"; ONLY="${3:-}"; mkdir -p "$OUT"
CH="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -x "$CH" ] || CH="$(command -v chromium || command -v google-chrome || true)"
[ -n "$CH" ] || { echo "render_png: no Chrome or Chromium found"; exit 1; }
python3 - "$FLAT/project/canvas.json" "$ONLY" "$FLAT/changed.txt" <<'EOF' | while read f w h; do
import json,sys,os
keep=None
if sys.argv[2]=='--changed' and os.path.exists(sys.argv[3]):
    keep={l.strip().split('/')[-1] for l in open(sys.argv[3]) if l.strip()}
for k,v in json.load(open(sys.argv[1]))['boards'].items():
    if keep is None or k in keep: print(k, v['w'], v['h'])
EOF
  timeout 60 "$CH" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=4000 --window-size=$w,$h \
    --screenshot="$OUT/${f%.dc.html}.png" "file://$(cd "$FLAT/project" && pwd)/$f" >/dev/null 2>&1
  echo "$f $(stat -f %z "$OUT/${f%.dc.html}.png" 2>/dev/null || stat -c %s "$OUT/${f%.dc.html}.png" 2>/dev/null)"
done
