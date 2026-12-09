#!/usr/bin/env python3
"""Render each drafts/*.html of a run to a PNG (720 x 1560), with headless Chrome.

    python3 render_drafts.py <run>
"""
import glob, os, shutil, subprocess, sys

CHROME = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "google-chrome", "chromium", "chromium-browser"]


def chrome():
    for c in CHROME:
        if os.path.exists(c) or shutil.which(c):
            return c
    sys.exit("No Chrome found: install Google Chrome, or render the drafts another way (720 x 1560 PNG).")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    run = os.path.abspath(sys.argv[1])
    files = sorted(glob.glob(os.path.join(run, "drafts", "*.html")))
    if not files:
        sys.exit("no drafts/*.html in " + run)
    c = chrome()
    for f in files:
        out = f[:-5] + ".png"
        subprocess.run([c, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--force-device-scale-factor=2", "--window-size=360,780", "--virtual-time-budget=1500",
                        f"--screenshot={out}", "file://" + f], check=True, capture_output=True)
        print("rendered", os.path.relpath(out, run))
