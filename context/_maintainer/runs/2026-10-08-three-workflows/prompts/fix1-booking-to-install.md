
Pass 1: an independent checker's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/booking-to-install-checker.md`.
Summary of the critical and major leads:
1. CRITICAL (lead 4): the main path is wrong for new bookings. The current customer app assigns only I3, J3, the J4 family (J4N/J4R) and the J5 family (J5N/J5R); retired I, I1 and J2 fold into live arms; ungrouped, E, F, G and H bookings survive only on older bookings and older app builds. Orchestrator confirmed: CustomerApp-KOTLIN `core/data/.../ab/Experiments.kt:370-410` (allowedVariantKeys; fold in canonicalBookingFlowKey) and `config/RemoteConfigManager.kt:125` (`BOOKING_FLOW_SPLIT_I3J4J5`, code default {"I3":0,"J4":0,"J5":100}; prod weights are remote config, UNKNOWN). Every new booking picks its date after paying. Rebuild the main path, journey, steps and router around today's groups; keep legacy groups as a clearly marked branch for older bookings and app builds.
2. MAJOR (lead 1): group G does pay the customer security deposit on install day (the folder shows "—").
3. MAJOR (lead 3): for G and every J group except J1, the booking payment always writes CUSTOMER_SLOT_CONFIRMED, even with no date; the connection request checks payment and address, not the date.
4. MAJOR (lead 5): for J4 and J5 the booking payment is a booking fee and the first plan is paid on install day; the terminology file and the BOOKING_AMOUNT_VERIFIED meaning disagree with step 01.
5. MAJOR (lead 6): "the first recharge opens Customer access" is not supported: the first plan is confirmed at the speed test, before the access record exists; that confirmation is dropped, so the record starts BLOCKED with no entitlement end. Decide from code whether this is a Critical issue (the recharge folder records the same timing as inferred; keep your wording consistent with what code shows).
6. MAJOR (lead 7): settle the UNKNOWN: TAS stores the customer's chosen date as the confirmed date and anchors the deadline on it; it never compares it with the CSP's proposal.
7. MAJOR (lead 8): neither app calls the Handshake-code resend; after the third wrong code TAS locks and the install is stuck.
8. MAJOR (lead 9): ISS-10's refund half is wrong (the 7-day request-expiry refund is skipped once the Handshake code is verified); the connection is still deactivated, so it stays Critical.
9. MAJOR (lead 10): ISS-17 and ISS-19 should be High, not Critical. Also: ISS-13 and ISS-15 only partly right; re-check ISS-12 and ISS-23 yourself.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 15 minor leads. This pass may restructure the main path: keep one home per fact, update every diagram, and re-run the lint. Never run a git command that changes anything. Reply briefly (under 300 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.