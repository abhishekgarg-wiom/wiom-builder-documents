
Pass 3: test round 2's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-grade.md`.
Summary of the critical and major leads:
Round 2 failed: 1 critical, 1 major, 4 minor.
1. CRITICAL (P3): after a failed swap both apps show "The swap could not be completed. It has been escalated to the Wiom ops team." Nothing is escalated: Support Resolution OS only logs "flagged for ops" and counts a metric; the task stays with the CSP. The folder calls the failure silent. Orchestrator confirmed: wiom-csp-app `app/src/main/assets/netbox_swap_labels_hi_en.json:260`, Technician-App `.../netbox_swap_labels_hi_en.json:212`; SRS `DeviceSwapServiceImpl.java:320` (log only).
2. MAJOR (P1): both apps stop polling the swap status after the first missed liveness check; a verification at 15 minutes or the automatic override at 20 minutes never reaches the Technician, who still sees "Swap not verified"; a retry or self-attest is then refused because the swap already committed. The folder says the app keeps checking every 5 seconds.
Minor: self-attest success screen says "The new NetBox is live"; when self-attest is offered is slightly off; the ten unresolved-close reasons aren't named (they include "customer unreachable"); long-open runs on Quality OS's own 48-hour clock, separate from Support Resolution OS's deadline.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


**Sweep for the same kind of miss (both failed rounds so far were about what an app tells its user):** for every action
row in `01-actions.md`, open the app's screen code and its label files (`app/src/main/assets/*labels*.json` and string
resources) in both the CSP app and the Technician's app, and check each message that promises something ("escalated",
"verified", "live", "will be credited", "resolved"): does the server do it? Record each promise that isn't kept in the
row's "Where that differs from the truth" column, and in the register if it misleads an actor into a costly action.
Also check each screen's polling or refresh: when does it stop, and what does the actor then see?

Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) /
partly; what the sweep found; register changes; the final lint line.