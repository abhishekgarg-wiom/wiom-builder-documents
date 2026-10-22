
Pass 4: test round 3's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r3-grade.md`.
Summary of the critical and major leads:
Round 3 PASSED (0 critical, 1 major, 3 minor). Fix the leads anyway.
1. MAJOR (P1-1): the helpline half-record: the IVR service raises it as a Kapture ticket (Kapture title, folder and queue fields from config; the partner version is named a "Kapture half ticket"); the legacy system's Kapture webhook turns any Kapture ticket, API-created included, into a legacy record (only Partner dispositions and sub-tickets ignored); it reaches the CSP only in the PARTNER queue; the chat misses it when its title or subtype isn't one of the two internet ones. The only remaining unknown is the newer record service (not in the snapshot).
Minor: the swapped-in Netbox's carry-fee state cannot charge while deployed (carry fee runs only on idle and custodied Netboxes) but makes it skip a fresh grace period the next time it goes idle; the "diagnose" action takes only four Netbox fault codes, is reachable from no live app, and nothing reads it; no Kapture title reaches the installation-defect class (an "Improper installation" title is redirected or ignored).

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Never run a git command that changes anything. Reply briefly (under 150 words): per lead fixed / rejected (why); register changes; the final lint line.