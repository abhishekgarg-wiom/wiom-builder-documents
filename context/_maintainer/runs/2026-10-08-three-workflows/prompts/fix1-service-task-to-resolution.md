
Pass 1: an independent checker's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/service-task-to-resolution-checker.md`.
Summary of the critical and major leads:
1. CRITICAL: missing from the register: a swap that fails after PROVISIONAL (e.g. deactivation started) doesn't reverse the remote router mapping or move custody; the pickup is raised for the old Netbox the CSP already holds while the new Netbox serves the home but stays CUSTODIED/IDLE — a corrupted custody record (today only inside ISS-21's cause, High).
2. MAJOR: platform takeover by hand-off can't happen with code defaults (each hand-off timer fires at most once per tier; only tiers 0 and 1 armed; reassignment count reaches 3 only on the last hand-off, which sets ASSIGNED instead). Journey and lifecycle draw it as reachable.
3. MAJOR: no server-side swap lock on the live Resolve; the only lock is on a route nothing calls; the real lock is client-side (apps swap Resolve for "continue swap" until Asset Custody OS has no live swap). The "refusal locks the CSP out" branch is wrong; a mid-swap Resolve makes ISS-SERVICE-04 easier to reach.
4. MAJOR: service tasks feed three of four quality metrics, not two: rating a legacy record forwards to Quality OS's rating metric (M4), part of the bonus-eligibility verdict. Core §7.7, measures and terminology file say two.
Also: ISS-SERVICE-05 overstates one point (a second confirm after commit can't start a second swap); ISS-07 borderline. And the Connection transition triggers differ from netbox-recovery's folder (deactivation complete, custody reconfirm): check yours against code and say which is right; don't edit netbox-recovery.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 8 minor leads. Never run a git command that changes anything. Reply briefly (under 300 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.