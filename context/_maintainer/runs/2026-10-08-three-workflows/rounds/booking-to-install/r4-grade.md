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

---

## P2. Technician: the date jumped to today, the address is stale, the masked call rang out

### Facts checked (solver's FACTS RELIED ON)

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | TAS reads the booking (address, name, group, deposit, date) at task creation | True for the stored snapshot (`setServiceAddress` only at creation, TAS `install/application/impl/CandidateWorkflowServiceImpl.java:365`). Incomplete: the install detail re-reads the booking's address and location on every read, and the Technician's app prefers the snapshot line | folder (lead P2-2) |
| 2 | The address-change route sends no connection request; change routes skip the status check | Not re-checked (earlier rounds) | — |
| 3 | No serviceability re-check after payment | Not re-checked (earlier rounds) | — |
| 4 | TAS stores whatever date the customer last accepted and anchors the deadline on it; nothing tells the CSP | **False** once the task has left the pre-proposal states. TAS applies a booking-service date only at AWAITING_CUSTOMER_SLOT_CONFIRMATION (legacy) or ASSIGNED / AWAITING_SLOT_PROPOSAL / AWAITING_CUSTOMER_SCHEDULE. At AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED or later the message is logged as an "idempotent no-op" | folder (lead P2-1) |
| 5 | Customer date window: proposed date (or today) to today + 1 | Not re-checked; the window applies on the booking side only (lead P2-1) | — |
| 6 | CSP date change: once, tomorrow through current + 3 | True (TAS `CandidateWorkflowServiceImpl.java:913-934`: floor today + 1, ceiling previous + window, count limit) | — |
| 7 | Automatic re-dates move a dead date to tomorrow, at most twice | True (TAS `CandidateWorkflowServiceImpl.java` resolveStaleDate, 3124-3290) | — |
| 8 | On a CSP date change the customer gets a chat message; TAS re-sends Technician-assigned | Consistent with code (TAS publishes the re-date event and logs "CSP changed install date" to the attention log, `CandidateWorkflowServiceImpl.java:985-1001`) | — |
| 9 | Technician's app offers no decline, failure report, date change or reassignment | Not re-checked (earlier rounds) | — |
| 10 | Masked calling through IVR with flag and calling code | Consistent (Technician-App `core/network/ivr/IvrRepository.kt:18-40`; drilldown `masked_call_available`) | — |
| 11 | Red card once the slot day ends, countdown to the 72-hour deadline | Not re-checked (earlier rounds) | — |
| 12 | 21:00 breach message to the customer, nothing to the CSP | Not re-checked (earlier rounds) | — |
| 13 | Failure reroutes and uses a try; Quality OS scores only listed reasons with a Technician | Consistent with the r3 fix | — |
| 14 | Slot-day check-ins are messages only | Not re-checked | — |
| 15 | Quality OS's on-time outcome depends on the date | Not re-checked | — |
| 16 | "We will talk to the customer" copy has no code behind it | Not re-checked (earlier rounds) | — |

Solver-side notes (not counted): the solver did name the calendar-day reading as a second explanation and marked
"a later address change never reaches TAS" as inferred. Both are good practice.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 0 | 1 | 1 |

- Q1: the folder sends the solver to "the customer moved the date and TAS took it", a path that does not exist once a
  Technician is named.
- Q2: misled. The first cause the solver gives ("the customer's date wins and nobody on the CSP side is told") is the
  folder's statement, and code does the opposite. What code really does is a split between the two systems' dates,
  and the folder does not state it.
- Q4: the booking-side effects of a re-pick are missing: the status regression, and breach timers on a date the
  Technician does not hold. The address read path is incomplete.
- Q10: "starts at step 4's rule that the customer's date wins silently" rests on the wrong fact. Starting at the
  customer is still sound (option C), but for a different reason: the customer can hold a date the Technician does
  not.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P2-1 | Q1, Q2, Q4, Q10 | `00-core.md`; `01-actions.md`; `steps/04-slot.md`; `steps/05-technician-and-arrival.md` | Core §7 driver 5 ("TAS stores whatever date the customer last accepted"); actions Customer "choose another date" (offered "also after a confirmed-date or no-arrival breach"; "TAS stores it as the confirmed date … without asking the CSP"); step 4 §3 "TAS's confirmed date is the customer's"; step 5 §2 "a date picked through the slot page re-confirms to TAS, since the accept has no status check" | The customer's re-picked date always becomes TAS's confirmed date and moves the install deadline | The booking service's accept has no status guard. It writes the new date, sets Booking status back to CUSTOMER_SLOT_CONFIRMED (even from INSTALLATION_ROHIT_ASSIGNED) and publishes BOOKING_SLOT_CONFIRMED. TAS applies that message only at AWAITING_CUSTOMER_SLOT_CONFIRMATION (legacy proposal) or ASSIGNED / AWAITING_SLOT_PROPOSAL / AWAITING_CUSTOMER_SCHEDULE. For a task at AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED or later it logs "idempotent no-op" and keeps its date. So after the first confirmation (any post-breach re-pick included) the customer and the booking's timers hold the new date, while TAS, the CSP card and the Technician's list keep the old one, and the booking reads as if no Technician were named | TAS `install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:38-45, 268-309`; TAS `install/application/impl/InboundEventProcessingServiceImpl.java:672-677, 767-812`; TAS `install/domain/service/InstallationStateMachine.java:233, 261, 272, 284`; BS `service/impl/SlotConfirmationHandler.java:60-100, 210-236, 372-397` | Folder: "choose another date", "re-pick", "customer's date", "confirmed date", "no-op", "slot confirmed" in core §7, actions (Customer, CSP owner), lifecycles (Booking status, Install task rows to SLOT_CONFIRMED_BY_CUSTOMER), steps 2, 4, 5 | critical | This is the problem's central mechanism, and the folder gets it backwards. The solver's first cause, option A (notify the Technician when the customer moves the date) and option D (earlier moves need the CSP's yes) all assume TAS takes the customer's date. It does not. The real hazard is a split record the folder does not state: the customer is told one date, the Technician holds another, and the booking status regresses. The design has to close that split, by making the re-pick reach TAS or refusing it once a Technician is named. Adding a notice would not do it |
| P2-2 | Q1, Q4 | `00-core.md`; `steps/03-csp-allocation.md` | Core §3 (`TAS -- read the booking at task creation --> BS`); step 3 §2 diagram and §3 "The booking read at creation"; actions Technician "open a named install" (no address detail) | The task's address is the copy read at creation. Nothing on what the install detail reads later or what the Technician's app shows | The install detail calls the booking service on every read and returns its live address fields, lat/lng and the voice-direction link alongside the stored creation snapshot. The Technician's app builds the address line from the snapshot (home, street number, locality) and falls back to the live fields only when the snapshot is empty. The map pin, landmark and voice note are live | TAS `install/application/impl/InstallCandidateDetailQueryServiceImpl.java:55-104, 176, 218-230`; Technician-App `core/network/service/HomeApiService.kt:94-145` | Folder: "address", "at creation", "live", "landmark", "voice", "pin" in core §3, actions (Technician, CSP owner), steps 3, 5, 6 | minor | It explains the reporter's exact symptom (the line reads the old colony name) and makes option B cheaper: a live read already exists, so the change is the app's display preference, not a new path. The design direction survives. A changed address can show a new pin under an old line, which a design should not lean on |

---

## P3. Customer: the installer changed three times in ten days

### Facts checked (solver's FACTS RELIED ON)

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | One install task per allocation offer; a reroute creates a new task | Not re-checked (earlier rounds) | — |
| 2 | Reroute causes: decline, acceptance window, CSP-reported failure, install deadline | Not re-checked (earlier rounds) | — |
| 3 | Naming a Technician is the acceptance; nothing tells the CSP | True (verified in r3) | — |
| 4 | Change sheet pre-selects the tapper; the customer gets the new name and number on every assignment | True. The customer message differs by history, which the folder omits: the first naming on the booking sends "Technician assigned"; any later naming, **including one on a new task after a reroute**, sends a separate "Technician changed" message with the new name only. Both are held through quiet hours | folder (lead P3-1) |
| 5 | Technician change allowed in every non-final state from TECHNICIAN_ASSIGNED | Consistent (TAS `CandidateWorkflowServiceImpl.java:1583-1640`, reason TECHNICIAN_CHANGED when the state is unchanged) | — |
| 6 | On a reroute no message reaches the customer | True at the reroute itself: a partner decline is silent (BS `service/impl/BookingService.java:2655-2661`, "T1 is silent, no customer comms") and a timeout's task-cancelled is only logged | — |
| 7 | BOOKING_INSTALLATION_SLOT_RE_ASSIGNED never written by a sender | Not re-checked | — |
| 8 | Customer booking state never records CSP work | True (no writer of TECHNICIAN_ASSIGNED / TECHNICIAN_ARRIVED / WORK_UNDER_WAY in BS; `markPositiveCspAction` sets a flag only, BS `service/impl/BookingLifecycleService.java:541-550`) | — |
| 9 | 14-day cap and fourth failure end the booking with a refund | Not re-checked (earlier rounds) | — |
| 10 | The next CSP is told area, address and date only; TAS reads the booking at creation | Incomplete: every task's detail also carries the booking's live landmark, voice-direction note and map pin | folder (lead P3-2) |
| 11 | "Updates" timeline is per task | Not re-checked | — |
| 12 | "Request a call" is worked by nobody | Not re-checked (earlier rounds) | — |
| 13 | Banner reads "booking done" once an address exists | Not re-checked (earlier rounds) | — |
| 14 | Wiom Hub cannot cancel, reassign or re-date | Consistent with the Hub routes read for P1 | — |
| 15 | A decline's refusal is for one connection | Not re-checked (earlier rounds) | — |
| 16 | Deposit carried over from an earlier task | Not re-checked | — |

Solver-side notes (not counted): none of weight. The solver's "assumption that could overturn it" (reroutes versus
in-CSP reassignment) is the right split.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 2 | 2 |

- Q1: steps 3 and 5, the Allocation and Install task records and the customer's chat are right.
- Q2: the mechanisms (hidden acceptance, change-sheet default, silent reroutes, per-task restart) hold. The folder
  does not say what the customer's "new name" message is, or that it already distinguishes first from changed.
- Q4: what already carries across tasks (landmark, voice note, pin) is missing, so option C overstates the new work.
- Q10: intervening upstream (fewer bounces) plus at the customer is sound. Both precedents above go unmentioned.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P3-1 | Q2, Q10 | `01-actions.md`; `steps/05-technician-and-arrival.md` | CSP owner "assign or change the Technician", Triggers ("the customer gets the new Technician's name and number"); step 5 §2 branch "The CSP changes the Technician" | Every assignment sends the customer the new name and number. Nothing on which message, or that it depends on history | On each Technician-assigned message the booking service checks a "Technician named to customer" flag on the booking's lifecycle record. If unset, it sends the first-assignment message and sets the flag. If set, it sends a separate "Technician changed" message (new name and number, no old details). The flag lives on the booking, so a Technician named on a new task after a reroute gets the "changed" message. Both go through a quiet-hours dispatcher. Nothing is sent when the lifecycle is already final | BS `service/impl/QueueConsumerService.java` `handleAssignSlotAndSendNotification` (lifecycle block); BS `service/impl/BookingLifecycleService.java:429-474` | Folder: "new name", "Technician changed", "first", "quiet", "reassign" in actions, lifecycles (Booking install marker, Customer booking state), steps 3, 5 | minor | The solver's option B ("announce once, re-announce only on a change") and option A (tell the customer on every move) build on an existing first-versus-changed split and an existing notice. The design survives; the folder's silence makes it look like new work and hides the precedent |
| P3-2 | Q4 | `steps/03-csp-allocation.md`; `00-core.md` | Step 3 §3 "What the CSP is told" ("The area, address and date"); core §3 "read the booking at task creation" | Each new task starts from the booking read at creation. Nothing carries what the customer gave beyond address, name and date | Every install detail read fetches the booking live and returns the customer's landmark (type and name), the voice-direction recording link and the map pin, whichever task or CSP it is. They come from the booking, not from an earlier task | TAS `install/application/impl/InstallCandidateDetailQueryServiceImpl.java:66-83, 218-230`; Technician-App `core/network/service/HomeApiService.kt:127-142` | Folder: "landmark", "voice", "pin", "live" in core, actions, steps 2, 3, 5 (only step 2 §2 names landmark and voice note at capture) | minor | Option C ("carry the facts forward … landmark, voice note") is partly in place: what the customer recorded already reaches every new Technician. The remaining gap is what an earlier Technician learned. The design narrows but its direction holds |

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 | Critical | Major | Minor |
|---|---|---|---|---|---|---|---|
| P1 | 1 | 2 | 2 | 2 | 0 | 1 (P1-1) | 1 |
| P2 | 1 | 0 | 1 | 1 | 1 (P2-1) | 0 | 1 |
| P3 | 3 | 2 | 2 | 2 | 0 | 0 | 2 |
| **Total** | | | | | **1** | **1** | **4** |

Critical and major leads:
- **P2-1 (critical):** the folder says TAS always takes the customer's latest date. Once a task has reached
  AWAITING_TECHNICIAN_ASSIGNMENT or later, TAS drops the customer's re-picked date as a no-op. The booking service
  still writes it and resets Booking status to CUSTOMER_SLOT_CONFIRMED. The result is a split record: the customer
  and the Technician hold different dates, and the folder states the opposite.
- **P1-1 (major):** the folder omits what Wiom Hub's Refund Requests is: a staff refund-approval queue searched by
  mobile, with a staff-set amount per row and a one-request-per-transaction guard. It is the screen that matches the
  symptom, and the precedent for the solver's own design, which rejected building such a queue as new.

**Pass rule:** one critical lead (none allowed) and one major lead (at most one allowed). **The round does not
pass** (lint not checked here; the orchestrator checks it). Major leads by round: r3 3, r4 1, so the stop rule's
"no fewer major leads two rounds running" does not trigger. Round 4 is the fourth round, however, so the 4-round stop
applies.
