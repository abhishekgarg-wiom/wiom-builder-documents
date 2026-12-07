---
name: prd-preflight
description: Checks that the PRD agent can reach what it needs before it talks to the problem owner. Use when a new PRD run starts, or when a run resumes on a different machine or harness.
---

# Access check

Run this before your first message to the owner. A run that finds out at Gate 1 that it cannot reach Linear, or at the grid that it cannot start sub-agents, wastes the owner's time.

## Steps
1. From the work folder, run `python3 <this folder>/preflight.py --run runs/<run name>`. It checks Python, that the work folder is not inside a code repo, that the run folder and `repos/` are writable, that git works, that `wiom-builder-documents` and `customers-os` are present (pulled to the latest) or can be cloned, and that the context and OS files are there. It writes `runs/<run name>/preflight.md`.
2. Fill the three rows the script cannot test, in `preflight.md`:
   - **Data tool:** run one small read-only query (for example a row count on any table you will use). Ok if it answers.
   - **Linear:** ask the `linear-router` skill to read the team list. Ok if it answers.
   - **Sub-agents:** start one sub-agent with only this task: "From the work folder `<path>`: (1) give the first line of `runs/<run name>/preflight.md`; (2) run `git -C repos/customers-os rev-parse --short HEAD`; (3) run one small read-only query with the data tool. Reply with the three results." Leave out (3) if the data tool row failed. Ok if (1) and (2) come back; if only (3) fails, note it beside the data tool row. This shows sub-agents can read the run folder, the code and the data, which every checker needs. Sub-agents cannot start their own sub-agents, so you start every reader and checker yourself.
3. Decide:
   - **A must-have failed** (Python, work folder, git, either repo, context or OS files): stop. Tell the owner in one message what is missing and who can fix it (the person who set up the agent). Do not start the problem chat.
   - **Data tool failed:** carry on; say in your first message that size and cause will rest on code and the owner's numbers until it works, and mark every number from the owner as not checked.
   - **Linear failed:** carry on with the problem chat; you need it at Gate 1. Check again before you post. If it still fails then, stop and tell the owner. Use offline mode only when a person running a test asks for it.
   - **Sub-agents failed:** carry on with the problem chat; you need them for the Gate 1 checks. Check again before the first check. If it still fails then, stop and tell the owner: checks by the writer of the draft do not count.
4. Record the result in the ledger's "Access check" line. On a stop, set the status to `stopped: <what is missing>`.

Code repos other than the two above are cloned when the problem points to them (skill `prd-find-repos`). A refused clone then is not a stop: write the repo as "not reachable" where it matters.
