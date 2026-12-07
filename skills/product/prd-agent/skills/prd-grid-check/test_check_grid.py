#!/usr/bin/env python3
"""Self-test for check_grid.py. Usage: python3 test_check_grid.py"""
import pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
MAP = """# Map
## Events
| ID | Event | Started by | Code |
|---|---|---|---|
| M-E1 | a | b | c |
| M-E2 | a | b | c |
| M-C1 | a | b | c |
"""
HEAD = "| G | N | Meets | Situation | System does | Customer sees | Others see | End state | Kind | Core | Test |\n|---|---|---|---|---|---|---|---|---|---|---|\n"

def prd(grid_rows, unchanged="", dnm=""):
    return ("# PRD\n## New behaviours\n| N | Behaviour | Traces to |\n|---|---|---|\n| N1 | hold | D1 |\n\n"
            "## Behaviour grid\n" + HEAD + grid_rows + "\n## Unchanged\n| N | Map IDs | Today |\n|---|---|---|\n" + unchanged +
            "\n## Does not meet\n| N | Map IDs | Why |\n|---|---|---|\n" + dnm)

def run(prd_text):
    with tempfile.TemporaryDirectory() as d:
        (pathlib.Path(d) / 'map.md').write_text(MAP)
        (pathlib.Path(d) / 'prd.md').write_text(prd_text)
        r = subprocess.run([sys.executable, str(HERE / 'check_grid.py'), d], capture_output=True, text=True)
        return r.returncode, r.stdout

ROW = "| G1 | N1 | M-E1 | s | d | c | o | e | new | yes | shows 5 days left |\n"
cases = [
    ("complete grid passes", prd(ROW, "| N1 | M-E2 | renewal stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 0),
    ("missing map item fails", prd(ROW, "", "| N1 | M-C1 | never called on this path, see code x |\n"), 1),
    ("core row with no test fails", prd("| G1 | N1 | M-E1 | s | d | c | o | e | new | yes | |\n", "| N1 | M-E2 | renewal stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 1),
    ("bad kind fails", prd(ROW.replace('| new |', '| maybe |'), "| N1 | M-E2 | renewal stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 1),
    ("unknown map id fails", prd(ROW.replace('M-E1', 'M-E9'), "| N1 | M-E1 to M-E2 | stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 1),
    ("unknown id in a line fails", prd(ROW, "| N1 | M-E2 | renewal stays as today, same date |\n| N7 | M-E9 | stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 1),
    ("open decision is a note, not a failure", prd(ROW.replace('| new |', '| decision: open: owner |'), "| N1 | M-E2 | renewal stays as today, same date |\n", "| N1 | M-C1 | never called on this path, see code x |\n"), 0),
]
bad = 0
for name, text, want in cases:
    code, out = run(text)
    ok = code == want
    bad += not ok
    print(('ok   ' if ok else 'FAIL ') + name + ('' if ok else '\n' + out))
print('all passed' if not bad else f'{bad} failed')
sys.exit(1 if bad else 0)
