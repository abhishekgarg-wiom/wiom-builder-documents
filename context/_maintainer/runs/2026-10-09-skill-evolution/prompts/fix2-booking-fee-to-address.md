# Fix pass 2: booking-fee-to-address (2026-10-10)


Pass 2 (round 1 leads and the owner's answers): test round 1's grader's and the owner's leads on the folder. 

Same rules and write scope as in `author.md` (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-FEE-TO-ADDRESS-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`, `_maintainer/builder-notes.md`,
`_maintainer/sources.md`, the **Ends as** column and added rows in `_maintainer/interfaces/*.md`, and
`_maintainer/notes/*.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-fee-to-address`; nothing else anywhere). A lead about the inventory (a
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

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/booking-fee-to-address/r1-grade.md`.
Summary of the critical and major leads:
- Round 1 grade (0 critical / 0 major / 2 minor), `rounds/booking-fee-to-address/r1-grade.md`:
  - L1 (minor, precedent missed): every cancel also stores a reason code (`cancelReason`, one per system path) and a time (`cancellationBookingDate`, shown in Wiom Hub's Booking Detail), and sends a CANCELLED analytics event; the folder lists what a cancel clears but not this.
  - L2 (minor): step 4's refused-request branch says nothing moves until the 48-hour message and the 14-day cap; the lead says on the chosen date a refused booking gets "technician pending" check-ins, a date-breach message, and moves to CX_CONFIRMED_BUT_SLOT_BREACHED, and the chat's re-pick then hits the request latch.
- Owner answers (`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/owner-questions.md`), to apply:
  - R4: the code governs: the plan-at-booking group's payment is its first plan (booking fee 0). Replace the ruling-vs-code conflict note with the code's account (no conflict remains).
  - R3: J2 (the July 2026 journey, folded into J3 in August 2026, no longer assigned) is treated like G: its booking payment is the first recharge. Describe it as an older group only July–August 2026 bookings carry.
  - R5: the Wiom CX team uses Booking Fee Config and Booking Refund Config (and Booking Detail Search).

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.


Owner answers are rulings: apply them; don't re-litigate them. No helper agents. Don't edit any other folder.
