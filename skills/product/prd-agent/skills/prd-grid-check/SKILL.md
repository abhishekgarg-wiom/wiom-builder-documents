---
name: prd-grid-check
description: Checks a PRD's behaviour grid against its code map, so no new behaviour skips a state, event or call the change can meet. Use before any grid check by a checker, and after every change to the grid.
---

# Grid check

Run from the work folder: `python3 <this folder>/check_grid.py <run folder>`. It reads `map.md` and `prd.md` in the run folder.

It fails when:
- a new behaviour (N) has no grid row, "Unchanged" line or "Does not meet" line for some map state (M-S), event (M-E) or call (M-C);
- a grid row has an empty cell, a Kind other than new, today, never or decision, or Core other than yes or no;
- a core-path row has no Test;
- an ID repeats, or a row or line names an ID that does not exist;
- an "Unchanged" or "Does not meet" line has no reason.

It notes (does not fail): rows open for a person, and a grid over about 40 rows for three or fewer new behaviours.

A pass means the grid is complete in form. It does not mean the rows are right: that is the checkers' job.

Self-test: `python3 <this folder>/test_check_grid.py`.
