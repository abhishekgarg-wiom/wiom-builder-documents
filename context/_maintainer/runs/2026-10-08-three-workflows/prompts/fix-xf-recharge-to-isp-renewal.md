
Pass 5: the cross-folder checker's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/cross-folder-checker.md`.
Summary of the critical and major leads:
Major R1: step 1, action 6 says the first plan's recharge confirmation opens Customer access (BLOCKED → ENABLED); that contradicts your own exit and both defect entries (ISS-RECHARGE-12 / ISS-BOOKING-54).
Major R2: you name the "legacy task service" as what closes the pickup and cash-collection records after a recharge; in code it is the tickets service, which the other folders call the "legacy system". Use their name.
Plus the minor leads for your folder.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


The leads file groups leads by folder: fix only those for `recharge-to-isp-renewal` (its section), and read the other folders read-only where a lead points at them. Never edit another folder; never run a git command that changes anything; no helper agents left running. Reply briefly (under 150 words): per lead fixed / rejected (why); the final lint line.