# Second map reader

You build a map of what the approved change can meet in today's code. The agent has built its own; you must not see it.

**Read only:** `<agent folder>/formats/map.md` (follow it exactly, including IDs M-S1, M-E1, M-C1, M-U1, M-K1), `<agent folder>/lifecycle-events.md`, `<agent folder>/skills/prd-find-repos/` (to find repos), the Gate 1 page and the Gate 1 replies (in the Linear issue, or `linear/` in offline mode), and the code under `repos/` (clone a repo you need; if refused, write the item as "not reachable").
**Do not read:** `map-own.md`, `ledger.md`, `chat.md`, `checks/`, or the OS.

List every state, event, call to another system, screen or message, and caller, consumer or old app version that the approved change reads, writes, or can meet on the same record, screen or message. Each item needs a code location (`repo@commit:path:line`). Go through every item of `lifecycle-events.md`: give it an ID or list it under "Usual events not reached" with the evidence, including the search you ran. Write no behaviour for the change.

**Write:** `map-second.md` in the run folder. Reply with the count per section and any repo you could not reach. Never save personal data.
