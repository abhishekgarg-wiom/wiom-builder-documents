# Booking to Install · round 4 · grade

Grader: Opus. Folder graded: `context/02-workflow-context/booking-to-install/` (`00-core.md`, `01-actions.md`,
`02-lifecycles.md`, terminology, `steps/`). Truth: the code snapshots under
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (code locations below are relative to that root).
Abbreviations: BS = `booking-service-java/src/main/java/com/wiom`; CJ = `customer-java/src/main/java/com/wiom`;
HUB = `wiom-hub/src`; TAS = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas`.

Lead format: `question | file | section | what the folder says or lacks | what the code shows | code location | what I
searched | severity | why it does or doesn't change the design`.

---

## P1. Wiom Ops user: two refund entries for one cancelled booking

### Facts checked (solver's FACTS RELIED ON)

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | Attention Centre manages attention-framework items; no bookings or money | True: the shell's six tabs are Event Type Registry, Event Dashboard, System Config, Manual Send, Stats, Audit Log (HUB `containers/csp/attention-centre/AttentionCentre.tsx:21-28, 50-55`) | — |
| 2 | No Hub screen cancels a booking or refunds a booking fee | True for the booking fee before install; but Hub does have a staff refund-approval queue searchable by mobile (Refund Requests) that the folder does not describe | folder (lead P1-1) |
| 3 | One booking record per mobile | True (BS `service/impl/CancelBookingService.java:64`, `mBookingDao.getById(mobile)`) | — |
| 4 | Booking Detail Search never shows the refund amount | True; it reads `bookingRefundAmount` only to print "Refund not eligible" at COMPLETED_REFUND with amount 0 (HUB `containers/user-search/booking-search/BookingSearch.tsx:150-153`) | — (detail, no design effect) |
| 5 | Customer cancel refunds in full and writes COMPLETED_REFUND at once | True (BS `CancelBookingService.java:174-212, 231-236`) | — |
| 6 | Ten cancel paths, no already-cancelled guard | Not re-checked this round (checked in earlier rounds) | — |
| 7 | Refund-started flips COMPLETED_REFUND back to INITIATED_REFUND | True: no guard on the current value (BS `service/impl/BookingService.java:2673-2687`) | — |
| 8 | Chat refund-status reads Booking payment status | Not re-checked (earlier rounds) | — |
| 9 | Cancel popup warns the fee won't be refunded | True ("If you cancel this booking, ₹%d won't be refunded…", CustomerApp-KOTLIN `feature/chat/.../strings/ChatStrings.kt:349`) | — |
| 10 | Fee per location: per-region, category base, ₹10 | Not re-checked (earlier rounds) | — |
| 11 | Plan-at-booking booking payment includes the first plan | Not re-checked (earlier rounds) | — |
| 12 | CX plan refund can refund the booking-fee transaction for grouped bookings | Partly: only once a plan record exists for that transaction (first-plan activation at install); Plan and Billing hides the refund button on the first bill; one active request per transaction | folder (lead P1-2) |
| 13 | Same-number overwrite; double pay on retry | Not re-checked (earlier rounds) | — |
| 14 | Payment system's duplicate-refund behaviour UNKNOWN | Correctly marked UNKNOWN (payment system not in the snapshot) | not a gap |
| 15 | Any Hub user can clear or push CSP feed items | Not re-checked (earlier rounds) | — |
| 16 | Booking payment status and Booking status can disagree | True | — |

Solver-side notes (not counted): the solver took the reporter's "Attention Centre" literally, which the folder
allowed it to rule out correctly. Its recommendation keys refunds by transaction and removes staff approval; both are
sound against the code.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 2 | 2 | 2 |

- Q1: the folder lets the solver rule out the Attention Centre but gives it no screen that matches the symptom (a
  list searched by mobile, one row per refund with its own amount, an approve button). One exists. The solver had to
  call the two entries UNKNOWN.
- Q2: the refund mechanisms (status written before money, no ledger, contradictory customer messages) are right.
- Q4: the plan-refund cross-effect is stated more broadly than code allows (minor).
- Q10: "remove the manual step" holds. But the folder omits that a manual, per-transaction-guarded refund approval
  queue already exists, which is the precedent for the solver's own design.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P1-1 | Q1, Q10 | `01-actions.md` | Wiom CX user, "Wiom Hub: raise or approve a plan refund" (and core §2 interfaces "Refund Requests") | Names Refund Requests and says only "Request and payout status" are seen. Nothing on how the list is searched, what each row shows, how the amount is set, or the duplicate guard. The CX row says "No Wiom Hub tool … refunds a booking fee" | Refund Requests is a staff refund-approval queue. It is **filtered by mobile**, one row per request, each with its own **Refund Amount**, plan, requested-by and status. The amount is set by staff: the transaction's paid amount ÷ plan days × eligible days in a date range staff choose. The approver can change the range at approval, which recomputes the amount. Approve sends a full or partial refund to the payment system. Only one PENDING or APPROVED request may exist per base transaction. A request needs a plan record for the transaction | HUB `containers/cx-module/refund-requests/RefundRequests.tsx:53-62, 196-200`, `RefundRequestsTable.tsx:35-77`, `RefundRequestsFilters.tsx:73`; CJ `service/impl/PlanRefundService.java:146-151, 286-306, 339-388, 605-617, 908-932`; CJ `repository/postgres/PlanRefundRequestRepository.java` `findActiveByTransactionId` | Folder: "Refund Requests", "refund", "approve", "mobile" in core §2, actions (CX, Ops), lifecycles (Booking payment status), steps 1 and 8. Only the CX row and the core interface list mention it | major | It is the one Hub screen that matches the reporter's symptom: search by phone, several entries with different amounts, approve. Without it the solver called the entries UNKNOWN. It rejected "a refund approval queue in Wiom Hub" as a new step, not knowing one exists, with staff-set amounts and a per-transaction guard. That guard is the precedent for its own "one refund per transaction" rule. With the fact, the design has to decide whether to extend that record to booking-fee transactions or build a second one in the booking service. It also has to remove staff discretion over amounts in the existing queue. Both are different designs |
| P1-2 | Q4 | `01-actions.md`; `steps/08-cancellation-and-refund.md` | CX "raise or approve a plan refund", truth column; step 8 §6 ISS-BOOKING-22 | "For grouped bookings the first plan carries the booking-fee transaction, so this can refund money the booking cancel also refunds", with no condition | A plan refund needs a plan record on the device for that transaction ("No plan found for transaction" otherwise). The first plan is created only at the speed test, so a booking cancelled before install cannot be refunded again this way. Plan and Billing hides "Initiate refund" on the first bill, the booking transaction, though only in the browser. The raise-by-device path uses the active plan's transaction. One active request per transaction | CJ `PlanRefundService.java:255-268, 553-563, 605-610`; HUB `containers/user-search/customer/customer-detail/PlanAndBilling.tsx:207-232, 800-826` | Folder: "plan refund", "ISS-BOOKING-22", "first bill", "transaction" in actions, step 8, lifecycles | minor | The double-refund hazard is real only for a booking cancelled after first-plan activation. The solver applied it to a pre-install cancel and added a guard on CX plan refunds. The guard is harmless, so the design survives, but its Q4 and Q8 rows overstate the reach |

