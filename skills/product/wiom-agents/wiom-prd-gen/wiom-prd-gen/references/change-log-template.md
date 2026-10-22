# Change log template

One change-log file per feature: `<Feature_Name>_Change_Log.md`. It records **what changed** in the PRD and why. It does not hold the PRD's open items (those are the PRD's appendices) or facts about existing systems (those are the engineering note).

Guidance:
- Update it in the same step as every change to the PRD. Never keep separate notes or log files.
- Part A starts at the first presented draft. The duplicate pass on a fresh Generate's first draft is not logged.
- Measure sizes with Python `len()`. The script prints the current size table: `python3 -I <this skill's folder>/scripts/check_prd.py <PRD.md> --sizes`.
- Entries are never deleted, only added.
- Part B only when phased. Part C once Step C has run.
- A part C row for a product decision cites its tradeoff number (TR-n); the tradeoff row cites the PRD IDs it changed. One home each.
- The tradeoff log starts with the first decided tradeoff, even before the first draft. At finalise the tradeoffs register (`<Feature_Name>_Tradeoffs.md`) is written from it.
- Plain words, short sentences, no markers.

Copy this shape:

```
# <Feature Name> — Change log
PRD: <file> · current version <vX.Y · date> · source version (if restructured) <…>
One file per feature. Update it in the same step as every change to the PRD. No other notes or log files.

## A. Cuts and merges
### Size
| File / section | Before (chars) | After (chars) | ACs before | ACs after |
|---|---|---|---|---|
### What changed
| # | Version | Item (section or AC id) | Action (cut · merged into · pointed to · moved) | Into / now covered by | Reason |
|---|---|---|---|---|---|

## B. Phase split (only when phased)
Decision: TR-n (tradeoff log). Release switch: <product terms>.
### Sections
| Section | Where it went (P1 / Pk / engineering note / dropped) | Why |
|---|---|---|
### Rule letters
| Rule letter | Phase | Note (for example "safety guard, moved to P1") |
|---|---|---|
### AC to phase (every AC)
| AC | Phase | Placed by (latest of: …) |
|---|---|---|

## C. Product gaps
### Runs
| Run | Date | Document and version | Reviewer (subagent / inline) | Findings (raw) |
|---|---|---|---|---|
### Findings
| # | Run | Document(s) | Title | Kind | Outcome (fix made · PM decision TR-n · cited id · dropped: reason) | Where written |
|---|---|---|---|---|---|---|

## Tradeoff log (working)  — source of the tradeoffs register at finalise
| TR | Decision point | Chosen | Rejected options | Why (PM's stated reason) | Date | PRD ids changed |
|---|---|---|---|---|---|---|
```

Keep the heading and table shapes as written: the script reads part A's Size table and part B's AC-to-phase table (`--changelog`). In the AC-to-phase table, write the phase as `P1`, `P2` ….
