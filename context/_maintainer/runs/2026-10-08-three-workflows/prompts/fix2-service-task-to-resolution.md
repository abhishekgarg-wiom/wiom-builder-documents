
Pass 2: test round 1's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r1-grade.md`.
Summary of the critical and major leads:
Round 1 failed: 0 critical, 3 major, 5 minor.
1. MAJOR (P1-L1; step 7 §3, lifecycles measures and clocks): the folder says a reopen adds a ledger row with a reopen flag; Quality OS never writes or reads reopen, lineage or first-intake minutes and scores a reopen only against its own deadline.
2. MAJOR (P1-L2; lifecycles PENDING_VERIFICATION, step 4 §2): the dormant verification path is not a working loop lacking a caller: its telemetry step is a stub always returning inconclusive; the customer prompt is a log line only; silence times out to resolved; its timers run on the task scheduler that also drives the tier-0 ladder that cancels CSP cards.
3. MAJOR (P3-L1; 01-actions "Kapture: move to the CSP queue"): the legacy system's duplicate-partner-ticket (DPT) check can divert a fresh record to the DPT queue with no service-task intake when the customer has another open record of the same kind with a live legacy partner task. Whether a CSP-resolved record still has a live legacy task: mark UNKNOWN if the snapshot can't settle it.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 5 minor leads. Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.