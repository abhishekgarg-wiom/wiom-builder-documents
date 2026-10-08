
Pass 1: an independent checker's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/recharge-to-isp-renewal-checker.md`.
Summary of the critical and major leads:
1. CRITICAL: correction balance is never deducted. The folder says Compensation OS pays each ISP renewal payout (and the install payout) less a negative correction balance; code credits the full base amount and moves the debt toward zero, i.e. forgives it (`CompensationEventProcessingServiceImpl.java:100-121,177`; orchestrator confirmed). Money paid wrongly; missing from the register and step 8's hazards. The booking-to-install folder records the same defect as ISS-BOOKING-16.
2. MAJOR: exit and enforcement never suppress ISP renewal tasks: TAS's allocation cache and suppression flag are fed only by subscriptions in an unregistered registry block. Step 6 and core §8 state the guard works.
3. MAJOR: customer expiry never dissolves a reactive obligation (the expiry handler acts only on CAEO_STATE_ENABLED); reactive tasks for lapsed customers stay open and the CSP is still paid on claim.
4. MAJOR: the first recharge is probably dropped by default: the plan request goes at the speed-test step, before the Handshake creates the access record; step 1 presents ENABLED as the normal exit. Mark the timing as needing logs.
5. MAJOR: the claim window is fixed at task creation (reactive: from creation time); a late claim writes a past window, so the connection re-pauses at the next sweep and a second task and payout follow.
6. MAJOR: the CSP gateway exposes the sweep and expiry-poll triggers with no auth; the folder misses both.
7. MAJOR: core §7 states the ₹300 install payout as fact; Compensation's base rate has no code default and steps 1 and 8 mark prod UNKNOWN.
Also: one missing Connection copy transition (align with netbox-recovery).

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 18 minor leads. Never run a git command that changes anything. Reply briefly (under 300 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.