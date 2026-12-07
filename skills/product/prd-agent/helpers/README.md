# Sub-agent briefs

You (the PRD agent) start every reader and checker as a fresh sub-agent. Sub-agents cannot start sub-agents, so this is always your job. Give each one only this message, filled in:

> Read `<agent folder>/helpers/<brief>.md` and follow it. Agent folder: `<path>`. Work folder: `<path>`. Run folder: `<path>`. Round: `<n>`. Changed list: `<file or none>`.

Never add your reasoning, your view of the draft, or what you expect it to find. That is what makes the check fresh. Record each sub-agent you start in the ledger's "Sub-agents out" line. Wait for every sub-agent of a round to finish before you read their files. Posts and replies on the Linear issue are in the run folder's `linear/`; sub-agents read them there.

| Brief | When | Writes |
| --- | --- | --- |
| `checker-a.md` | Gate 1 page drafted (with B) | `checks/gate-1-<n>-A.md` |
| `checker-b.md` | Gate 1 page drafted (with A); grid ready (with G) | `checks/gate-1-<n>-B.md`, `checks/grid-<n>-B.md` |
| `map-reader.md` | After Gate 1, once your own map is saved | `map-second.md` |
| `map-checker.md` | Merged map saved | `checks/map-<n>-M.md` |
| `checker-g.md` | Grid ready (with B); finished PRD (check 17) | `checks/grid-<n>-G.md` |
| `cold-reader.md` | PRD finished and G has checked 17 | `checks/cold-read-C.md` |

Rounds and recheck rules are in `done-list.md` ("Readers and checkers"). For a recheck, write `checks/<gate>-<n>-changed.md` first (one line per changed row, line or section: ID, what changed, which finding) and pass it as the changed list.
