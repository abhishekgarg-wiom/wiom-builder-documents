
Pass 4: test round 3's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r3-grade.md`.
Summary of the critical and major leads:
Round 3 failed: 0 critical, 3 major, 9 minor (majors 3 → 2 → 3). Round 4 is the last allowed.
1. MAJOR (P1-1; 01-actions CSP owner decline row): code counts a failure after acceptance against the CSP in Quality OS only when the reason is attributable and a Technician was assigned; otherwise unscored or excluded. The folder says every failure counts.
2. MAJOR (P2-1; step 6, lifecycles): the Technician does not set the Wi-Fi password (TAS never stores or pushes it). The customer's credentials reach the Netbox by a push with no acknowledgement, sent again when the first plan is activated; "Netbox ready" is sent before that push and even if it fails. Add the real path; remove the invented second writer.
3. MAJOR (P3-1): after install the customer app's chat switches to a renewal mode whose banner comes from the customer backend and shows "Live" by default; the chat already answers plan status, and an "internet not working" message starts a complaint flow that creates a ticket; when the customer-status lookup fails the chat sends no reply. Describe what the customer can do after install in one row, and name the complaint flow as a hand-off to `service-task-to-resolution` (read-only; don't duplicate its facts) and plan status to `recharge-to-isp-renewal`.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 9 minor leads. Then one last check before round 4: for each actor, list what their app shows them at the end of this workflow (after install, after a cancel, after a failure) and make sure each has a row. Never edit another folder; never run a git command that changes anything; no helper agents left running. Reply briefly (under 200 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.