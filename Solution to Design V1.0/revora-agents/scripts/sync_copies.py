#!/usr/bin/env python3
"""Copy the shared check script and format files into every skill folder, or verify the copies.

Usage (from anywhere):
  python3 sync_copies.py          verify: every skill's copies match the masters (exit 1 on a difference)
  python3 sync_copies.py --build  write the copies

A Revora skill must carry every file it uses (Dhruv's guide §3.3), so each skill holds
its own check_output.py and formats/. The masters are scripts/check_output.py and
shared/formats/. Edit the masters, then run --build; never edit a copy.
"""
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # revora-agents/
MASTER_SCRIPT = ROOT / "scripts" / "check_output.py"
MASTER_FORMATS = ROOT / "shared" / "formats"

# Which format files each agent's skills carry. Only the Guide writes the run state.
FORMATS = {
    "guide": ["handoff-note.md", "run-state.md"],
    "critic": ["handoff-note.md"],
    "builder": ["handoff-note.md"],
}


def copies():
    for agent, fmts in FORMATS.items():
        for skill in sorted((ROOT / agent / "skills").iterdir()):
            if not (skill / "SKILL.md").is_file():
                continue
            yield MASTER_SCRIPT, skill / "check_output.py"
            for f in fmts:
                yield MASTER_FORMATS / f, skill / "formats" / f


def main(argv):
    build = "--build" in argv
    bad = 0
    n = 0
    for src, dst in copies():
        n += 1
        if build:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        elif not dst.is_file() or not filecmp.cmp(src, dst, shallow=False):
            print(f"DIFFERS {dst.relative_to(ROOT)} (master {src.relative_to(ROOT)})")
            bad += 1
    if build:
        print(f"wrote {n} copies")
        return 0
    print(f"{'FAIL' if bad else 'PASS'} {n - bad}/{n} copies match their masters")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
