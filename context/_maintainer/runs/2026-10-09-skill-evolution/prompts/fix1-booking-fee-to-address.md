# Fix pass 1: booking-fee-to-address (2026-10-10)


Pass 1 (after the split): an independent checker's leads on the folder. 

Same rules and write scope as in `author.md` (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-FEE-TO-ADDRESS-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`, `_maintainer/builder-notes.md`,
`_maintainer/sources.md`, the **Ends as** column and added rows in `_maintainer/interfaces/*.md`, and
`_maintainer/notes/*.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-fee-to-address`, and reading the old folder booking-to-install (never editing it); nothing else anywhere). A lead about the inventory (a
missing interface, a row wrongly ended) is fixed there and in `01-actions.md`. Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead:
1. **State the claim** the folder makes that the lead disputes.
2. **Re-derive it from code yourself.** A lead is a lead, never a fact, whoever wrote it. Read the cited code and
   the code around it, and **both sides of any boundary** the claim crosses: the sender and the receiver, and the
   receiver's handling in every state of the record it receives. Graders and checkers have been wrong when they
   read one side.
3. **Fix every sentence carrying the claim:** grep the whole folder (core, actions, lifecycles, steps, terminology,
   diagrams) for it, and fix each, in the fact's one home with links elsewhere. An absolute ("only", "no screen",
   "never") is rewritten scoped, with the evidence the wiring and state-space rules ask for, not patched with the
   one exception the lead named; one such sentence came back in three rounds.
4. Put a defect in the register. Reject a lead the code doesn't support, and say why. Never cut a design fact.

Run the lint until it reports 0 errors. If a helper spawn is refused or fails, say so; don't cover its slice with
a quick pass.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/leads/booking-fee-to-address-checker.md`.
Summary of the critical and major leads:
- Critical, lead 1 (orchestrator confirmed `BookingLifecycleService.java:77-101, 937-947`: the lifecycle record is fetched per account, `firstPaymentTime` is set only when null, and both timers schedule from it): the lead claims the timer record carries over from one booking to the next on the same account, so a re-booking's day-5 close and 14-day cap count from an old payment. Re-derive: where (if anywhere) the record or its time is reset, what the scheduler does with a past time (say UNKNOWN where the code doesn't show it), and whether the same mobile number maps to the same account.
- Major, lead 2: the lead claims a payment recorded after the address writes PAID_NOT_CONFIRMED over AWAITING_CSP_ACTION and re-arms the day-5 close after the connection request has gone (cancelling even with a Technician assigned); and that for the deposit group (I3) a date picked before the payment is recorded parks at SLOT_CONFIRMED_RECHARGE_PENDING on a live path; and that this case does have the 14-day cap. Re-derive each.
- Twelve minor leads in the file. Lead 3 (the booking detail's Refund section) is a seam: describe this folder's side and name `address-to-install` for the rest.

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.
