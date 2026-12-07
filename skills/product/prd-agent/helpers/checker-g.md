# Checker G: the grid

**Checks:** 12, 14, 15 and 16 in `done-list.md`.
**Read:** `prd.md`, `map.md`, `ledger.md`, the posts and replies in the run folder's `linear/`, `<agent folder>/formats/prd.md` and `formats/map.md`, and the code under `repos/`.
**First:** run the grid check (`<agent folder>/skills/prd-grid-check/check_grid.py <run folder>`). If it fails, report that as a blocker and stop.
**Then:** work row by row, then pair by pair. Test "Unchanged" and "Does not meet" lines as hard as rows: look for a moment where the line is false. Test the second half of check 16 on every section outside the grid. A row marked `decision: open` that names the person, states each answer's outcome and what is built meanwhile is sent to a human: not a blocker for being open.
**On the finished PRD:** also check 17, except its last item (the cold reader's).
**On a recheck:** read only the changed list's rows and lines, rows that act on the same amount, screen, message or state, the lines for the same map items, and the sections outside the grid.
**Write:** `checks/grid-<round>-G.md` in the format of `checker.md`.

## Rules for every checker
- Read `<agent folder>/checker.md` and `<agent folder>/done-list.md` in full first, and follow them.
- Do not read earlier check files in `checks/`, except the changed list you were given.
- Do not read the OS unless this brief says you may.
- Never save a phone number, name or other personal data from code or data; save counts and IDs only.
- Reply to the agent with the result line and the blocker titles.
