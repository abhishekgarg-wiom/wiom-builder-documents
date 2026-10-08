# Booking to Install · round 2 · grade

Grader, 2026-10-08. Judged: what the folder `context/02-workflow-context/booking-to-install/` (core, actions,
lifecycles, steps; not `_maintainer/`) contributed to Q1, Q2, Q4 and Q10 in `r2-answers.md`. Ground truth: code and
config under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (read only). Code paths below are relative to
that `src/` folder. Lead format: `question | file | section | what the folder says or lacks | what the code shows |
code location | what I searched | severity | why it does or doesn't change the design`.

---

## P1 · Customer: partial refund, app says "processing", Netbox worry

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 2 | 3 |

- **Q1 (2).** Step 8, the customer cancel, Booking payment status and the per-leg refund sends are right
  (`booking-service-java/.../CancelBookingService.java` `handleServiceableReason`: BOOKING_CANCELLED, COMPLETED_REFUND
  written at once, separate REFUND_TRANSACTION messages for the booking-fee, deposit and installation transactions).
  Small gap: the folder says every path shares one cancel routine; the customer cancel has its own (P1-L3).
- **Q2 (1).** Most mechanisms check out (₹15 rule and the 3-days-past test, `BookingService.java:1605-1700`; no deposit
  on an unserviceable customer cancel; the "₹X is not refunded" popup, `CustomerApp-KOTLIN/new_language_data.json`
  `CANCEL_BOOKING_cancel_popup_title`; "failed, 4-7 days" retry copy). But the folder's flat statement that the
  customer is never shown a refund status is wrong: the chat answers "Check refund status" from Booking payment status,
  and that field regresses from COMPLETED_REFUND to INITIATED_REFUND after a customer cancel. That is the most direct
  explanation of the reporter's "processing", and the solver discarded the claim because of the folder (P1-L1, P1-L2).
- **Q4 (2).** Systems and hand-offs right; the shared-routine claim overstates what one change touches (P1-L3).
- **Q10 (3).** Upstream origin (step 5 breach that repeats the old date, nobody re-dates) checks out
  (`BookingService`/lifecycle breach handlers; see P3), and the "fee commits before a CSP is asked" reason holds.

Facts checked and found right (not leads): ten paths and no already-cancelled guard on the shared routine
(`BookingService.cancelBooking`, callers in `RefundService`, `QueueConsumerService:814,830`,
`ConnectionDeactivatedService:98`, `LifecycleCancellationHandler`, `BookingController:364`); customer cancel refunds
booking fee + installation payment + deposit (`CancelBookingService.java` `handleServiceableReason`); unserviceable
customer cancel skips the deposit (`handleUnserviceableReason`); Wiom-side cancel keeps ₹15 unless 3+ days past the
preferred date, deposit only on a full refund (`BookingService.java:1620-1770`); the app ignores the cancel reply body
and only reloads the chat (`ChatViewModel.kt:3098-3116`); Wiom Hub's "Initiate refund" is a plan refund by
transaction through the customer backend (`wiom-hub/src/api/refund.ts`, `RefundByTransactionModal.tsx`); no live group
pays a deposit before the visit (step 1 table, consistent with the cancel code reading `sdTxnId`).

### Leads

**P1-L1** | Q2 | `00-core.md`; `01-actions.md`; `steps/08-cancellation-and-refund.md` | core §7.10; actions, Customer:
"cancel the booking" and "read the chat banner"; s8 §3 "What the customer is told" | Says the customer app never shows a
refund status, "No screen shows a refund status", and after a cancel a chat message arrives only when the payment system
reports the booking-fee refund completed | The chat answers a refund-status question on demand. The booking service
derives a chat workflow state from Booking payment status (−1 → CANCEL_REFUND_INITIATED, −2 →
CANCELLED_REFUND_COMPLETED) and maps the intents `checkRefundStatus` / `checkStatus` to refund-status replies
(`cancel_refund_initiation_checkstatus`, `cancel_refund_completed_checkRefundStatus`); the completed reply quotes
`bookingRefundAmount` (else the deposit amount). The chat offers "Check refund status" as a suggestion chip, and the
intent classifier lists it for CANCELLED_REFUND_COMPLETED. So the customer *is* shown a refund status, read from the
field the folder says does not mean money returned | `booking-service-java/src/main/java/com/wiom/service/impl/BookingWorkflowStateService.java:46-49,244-254`; `.../config/workflow/BookingStateIntentWorkflowMapping.java:106-128`; `.../service/workflow/impl/CancelRefundVariableBuilder.java:30-45`; `message-orchestrator-service/utterance_intent_mapping_v2.csv:34-35`; `msg-intent-classifier/app/prompts/system_prompt.txt:150,383` | Folder grep for "refund status", "CANCEL_REFUND", "checkRefund", "workflow state", "chat state", "banner"; only the three "never shows / no screen / no banner" statements found | major | The solver ruled the reporter's "processing" a non-Wiom word ("Conflicts with the folder") and rejected Option B as if no customer-facing refund status existed. In fact one exists, already reads the early COMPLETED_REFUND write and the later regress (P1-L2), and any refund-truth design must replace or reconcile it.

**P1-L2** | Q2 | `02-lifecycles.md` | Booking payment status, row "BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED,
INSTALLATION_PAYMENT_VERIFIED → INITIATED_REFUND" | Lists only those from-states; nothing says the refund-started message
can move the field backwards | `bookingRefundInitiated` writes INITIATED_REFUND with no check on the current value, so a
customer cancel's COMPLETED_REFUND goes back to INITIATED_REFUND when the payment system starts the booking-fee refund,
then forward again on completion | `booking-service-java/src/main/java/com/wiom/service/impl/BookingService.java:2673-2687`; `QueueConsumerService.java:111-113,851-862` | Lifecycle rows for INITIATED_REFUND and COMPLETED_REFUND; s8 §3 "Refund records" | minor | Alone it is a missing transition; its design weight is carried by P1-L1 (the chat reply flips from "completed" to "initiated" for the same cancel).

**P1-L3** | Q1, Q4 | `steps/08-cancellation-and-refund.md` | §1 Entry ("Ten paths … share one cancel routine in the
booking service"); §3 "Full or partial" | Says all ten paths share one routine | The customer's in-app cancel runs a
separate service with its own status writes, refund sends and messages; only Wiom-side and system paths call
`BookingService.cancelBooking` | `booking-service-java/.../controller/bookingV2/BookingControllerV2.java:311`; `.../service/impl/CancelBookingService.java` (whole); `BookingService.java:1605` | s8 §1-3, lc Booking status cancel rows | minor | The solver's Option A ("the shared cancel routine is the only place a refund is decided") assumes one place already exists; the design survives because it merges the senders anyway, but the "what else moves" list understates that two routines must change.

**P1-L4** | Q2, Q4 | `02-lifecycles.md` | Customer booking state, row "… → CANCELLED_REFUND_INITIATED" (cap); Booking
status, row "… → UNSERVICEABLE_V2" ("The cap needs status below NETBOX_CONFIGURED; the others have no status guard") |
Gives the cap's only status condition as below NETBOX_CONFIGURED | The cap also no-ops when the lifecycle state is
already terminal or Booking status is negative (already cancelled), so it cannot fire after a customer cancel |
`booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java:700-711` | lc cap rows; s8 §2 path table; core §7.9 | minor | The solver flagged "the cap can still fire after a customer cancel" as an inference and used it only in Q8; the guard it proposed is still needed for the other unguarded paths.

**P1-L5** | Q2 | `steps/08-cancellation-and-refund.md`; `02-lifecycles.md` | s8 §3 "Refund records"; lc
→ INITIATED_REFUND row | Says deposit and installation refunds are never confirmed on the booking (lc's own
COMPLETED_REFUND row says a deposit refund's result overwrites the stored amount, so the folder disagrees with itself) |
The started key the booking service asks for on deposit and installation legs (`REFUND_STARTED`) has no handler, but
the started and completed handlers accept any message whose transaction matches the booking, re-booking **or deposit**
transaction; only the installation-payment leg can never match | `booking-service-java/.../QueueConsumerService.java:862-880` (`shouldProcessRefundMessage`); `BookingQueueKey.java`; `CancelBookingService.java:330-352` | s8 §3, lc Booking payment status | minor | Changes which legs a per-leg record could already observe; no design choice turns on it (no deposit is paid before the visit in live groups).

**P1-L6** | Q2 | `01-actions.md` | Customer: "cancel the booking" ("Price, delay and an unclear process lead to a call
request") | Implies those reasons cannot cancel | The call-request screen also has a cancel button that cancels with the
same reason | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt:105`; `CallRequestScreen.kt:136-167`; `navigation/ChatNavGraph.kt:1233-1241` | actions Customer rows; lc Cancel call request | minor | The solver's side hypothesis ("a customer who wanted to cancel because of delay may have been routed elsewhere") is weaker than the folder suggests; no design rests on it.

---

## P2 · CSP: install done nine days ago, no payout, a deduction on another connection

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 2 | 0 |

- **Q1 (2).** Step 7's payout chain, Install verification and the CSP owner's actions are the right place: TAS writes
  PENDING at the Handshake and defers the Renewal Validator seed when verification is on
  (`csp-os-yaml/services/csp-tas-service/.../install/application/impl/OtpServiceImpl.java:219-242`); the verification,
  review and seed live in Recharge automation (`csp-recharge-automation-service/.../verification/`). Gap: the action the
  payout waits on is described as an "install proof" upload (P2-L1).
- **Q2 (1).** The shape is right (the payout waits for a CSP upload and a human review), but the folder misstates
  what is reviewed (P2-L1), says a review window releases it on timeout when no timeout exists, omits that most CSPs
  are skipped, and omits the reject-and-resubmit loop (P2-L2). The solver's "window length UNKNOWN" and "no rejected
  state" both come from the folder.
- **Q4 (2).** Chain and hand-offs are right (Compensation OS credits on RECHARGE_CONFIRMED and books the same base-payout
  handler for ISP renewals, `csp-compensation-service/.../CompensationEventProcessingServiceImpl.java:80-190`; the
  correction debt is computed but the ledger entry keeps the full amount, ISS-BOOKING-16, lines 104-124). Missing: the
  verification is tied to the CSP's ISP renewal and the dominance consent the Renewal Validator holds, so changing it
  moves `recharge-to-isp-renewal` too (P2-L1).
- **Q10 (0).** Misled. The recommended Option A ("merge the proof upload into the on-site steps": Netbox photos, bind,
  optical power, speed test) replaces evidence of an ISP plan purchase with evidence of a Netbox install; it rests on
  the folder calling the upload "install proof" (P2-L1).

Facts checked and found right (not leads): unbound reading at installation confirmed sends Connection PENDING_INSTALL →
REQUESTED as a counted failure (`csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:341-372`);
correction debt cleared without reducing the credited amount (ISS-BOOKING-16, above); Compensation's rate is the event's
`ratePaise` or the base rate; the CSP app shows "Installation complete" and "Wiom is checking"
(`wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json:944-996`). The deduction on another connection is
correctly left to `earnings` (core §8): out of scope.

### Leads

**P2-L1** | Q2, Q10 (also Q1) | `01-actions.md`; `02-lifecycles.md`; `steps/07-handshake-and-completion.md`;
`BOOKING-TO-INSTALL-TERMINOLOGY.md` | actions, CSP owner: "do the install itself" and "upload install proof"; lc,
Install verification ("the post-install check that releases the install payout"); s7 §2 second diagram, §3 "Install
payout"; terminology row "install verification, install seed, install payout" | Calls the upload "install proof" and
the review a post-install check; never says what the proof is or what the review checks | The proof is a photo of the
CSP's **ISP plan renewal** for that connection. The CSP app asks "Send photo proof of ISP renewal to claim ₹{amount}"
and rejects with "Photo proof belongs to a different connection", "One ISP renewal can only be used for one claim".
The review reads the photo (OCR/AI advisory) and checks that its identifier (PPPoE user or static IP) matches the
connection and that the plan's expiry reaches the install's plan expiry date (activation + 89 days on the dominance
track, + 29 on BAU), plus speed; the payout amount is fixed per track when the verification is created (dominance amount
from the Renewal Validator, BAU ₹300) | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1916-2064`; `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/installation/RechargeProof.kt`; `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/application/VerdictInterpreterService.java:27-70`; `.../api/dto/verdict/IdentifierCheckDto.java`, `DurationCheckDto.java`; `.../application/VerificationOrchestratorService.java:30-40,129-160`; `.../application/VerificationPayoutService.java` | Folder grep for "proof", "dominance", "ISP plan", "recharge proof", "screenshot", "receipt", "verification" across core, actions, lifecycles, steps and terminology: only "install proof" and "post-install check" | critical | The solver's recommendation (Option A) merges the upload into the Technician's on-site photos and speed test, which cannot show that the CSP bought a long-enough ISP plan; the design is built on the folder's naming. It also hides that the payout is coupled to the CSP's ISP renewal (`recharge-to-isp-renewal`), which changes Q4 and who the "nine-day silence" depends on.

**P2-L2** | Q2, Q4 | `02-lifecycles.md`; `steps/07-handshake-and-completion.md`; `00-core.md` | lc, Install verification
(rows "(new) → PENDING: Verification on (code default true in configuration)", "(new) → SKIPPED: when the service skips
review", "PENDING → RELEASED_UNVERIFIED: Review window passed"); s7 §4 lever "Install verification: on"; s7 §7 and core §9
unknowns ("how long reviews take", "whether install verification is on in prod") | Implies verification is a global on/off,
that a review window releases an unreviewed install on timeout, and that a review can only pass | Recharge automation
decides per CSP: PENDING only for a CSP on the verification-enabled list (or a non-enrolled CSP when the
verify-all-opt-out flag is on); every other CSP is SKIPPED and the Renewal Validator is seeded at once. There is **no
timeout**: auto-release is disabled ("every verification requires explicit human approval"), the timeout endpoint is
commented out and nothing schedules one, so RELEASED_UNVERIFIED is unreachable and a PENDING install waits on a person
indefinitely. A reviewer's fault or an admin reject keeps the verification PENDING with a fault reason, and TAS raises
"Proof rejected — resubmit" on the CSP's card | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/application/VerificationOrchestratorService.java:48-170`; `.../api/VerificationTimeoutController.java:25-56`; `.../application/VerificationReviewService.java:856-980`; `.../config/VerificationProperties.java`; `src/main/resources/application.yml:106-117` | lc Install verification; s7 §2-§7; core §9; actions CSP owner rows | major | The solver ranked "waits for proof until a reviewer acts or the window passes" first and built Option D on a "release window"; in code only listed CSPs are reviewed, a rejected proof loops back to the CSP, and nothing ever releases a PENDING install. That changes who the problem can affect and what a reconciliation loop must key on.

---

## P3 · Wiom Ops user: paid bookings with a passed date that nobody moves

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 3 | 2 |

- **Q1 (3).** The S0–S5 split rests on folder facts that check out: the proposed-date breach moves only the booking's
  stored date one day and messages that date (`booking-service-java/.../PartnerDelayedService.java:101-147`); the
  confirmed-date breach repeats the original date with the cancel popup hidden (lines 150-205); Wiom Hub has no
  cancel, reassign or re-date tool and the callback/change-slot screen is out of the menu
  (`wiom-hub/src/containers/callback-requests/ChangeSlotDialog.tsx` reachable only from the hidden callback screen).
- **Q2 (2).** Right: TAS arms the customer-confirm timeout and nudge but its dispatcher has no case for them
  (`csp-tas-service/.../install/api/InternalTaskController.java:118-133`, `CandidateWorkflowServiceImpl.java:1128-1131`);
  the install deadline is 72 h from creation, re-anchored on a confirmed slot date, and on a miss closes the task and
  reports an install failure that drives the reroute (`CandidateWorkflowServiceImpl.java:2830-2960`;
  `src/main/resources/application.yml:425-440`). Gaps: the customer's "choose another slot" route in the breach states
  is absent (P3-L1); the silent drop of a CSP proposal on live bookings is only implied (P3-L2).
- **Q4 (3).** TAS date/deadline, booking-service timers, Connection Lifecycle tries, CSP card, Hub labels and the shared
  inventory workflows all check out.
- **Q10 (2).** The upstream argument (step 3 creates a dateless task; live groups already let the customer pick)
  holds. Option A is framed as new, while a customer re-pick channel already exists in two breach states (P3-L1);
  the design survives, its cost and precedent change.

Facts checked and found right (not leads): the booking service refuses a CSP proposal for a slot-first booking already
at CUSTOMER_SLOT_CONFIRMED or SLOT_CONFIRMED_RECHARGE_PENDING (`SlotService.java:798-865`), so the solver's S2 inference
is correct; the cap and day-5 close use the booking service's own fields; customer slot confirmation has no status
guard (`SlotConfirmationHandler.java:59-140`).

### Leads

**P3-L1** | Q2, Q10 | `steps/05-technician-and-arrival.md`; `02-lifecycles.md`; `01-actions.md` | s5 §2 branch "The date
passes with no Technician … Nobody sets a new date"; lc Booking status rows → CX_CONFIRMED_BUT_SLOT_BREACHED and →
ROHIT_ASSIGNED_BUT_SLOT_BREACHED ("no new date"); actions, Customer (no row for picking a new date after a breach) |
Lacks any customer path to a new date once a confirmed date has passed | In CX_CONFIRMED_BUT_SLOT_BREACHED and
ROHIT_ASSIGNED_BUT_SLOT_BREACHED the chat maps the "Choose another slot" suggestion (`chooseOtherSlot`) to the
`breach_chooseOtherSlot` workflow; the app's chat CTA `selectOtherSlot` opens the slot page, and the slot accept/change
routes have no status guard, so a re-pick re-confirms a date to TAS. Whether the breach workflow's message carries that
CTA is template content outside the code. Not mapped for SLOT_PROPOSED_DATE_BREACHED | `booking-service-java/src/main/java/com/wiom/config/workflow/BookingStateIntentWorkflowMapping.java:216-239,262`; `message-orchestrator-service/utterance_intent_mapping_v2.csv:20-21`; `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1984-1988`; `booking-service-java/.../controller/SlotController.java:58-90`; `.../service/impl/SlotConfirmationHandler.java:59-100` | Folder grep for "re-pick", "already set", "another slot", "choose another", "Nobody sets", "new date" | minor | The solver's Option A ("the customer re-picks when a date lapses") is partly built as an on-request chat path for S4; the design still stands (the gap is that nothing prompts the customer and S3 has no such path), but its cost and precedent are misjudged.

**P3-L2** | Q1, Q2 | `01-actions.md`; `steps/03-csp-allocation.md`; `02-lifecycles.md` | actions, CSP owner: "propose a date"
("Legacy: Install task: AWAITING_SLOT_PROPOSAL"); s3 §2 branch "No date on file" (live booking: "the customer's date
moves Install task … when they pick it"); lc Booking status row → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED (condition "Not a
customer-picked slot-first booking") | Presents CSP proposals as legacy-only and the booking-service condition as a
narrow exception | A live plan-at-booking or pay-at-install booking whose address came first sits at CUSTOMER_SLOT_CONFIRMED
with no date, its task at AWAITING_SLOT_PROPOSAL; if the CSP proposes, TAS moves to AWAITING_CUSTOMER_SLOT_CONFIRMATION but
the booking service ignores the proposal for any slot-first booking at status 27 or 28: no chat card, no IVR, no breach
timer. The task waits for the 72-hour deadline unless the customer picks a date on their own | `booking-service-java/src/main/java/com/wiom/service/impl/SlotService.java:798-865` | actions CSP owner; s2 §2, s3 §2, s4 §2; lc Booking status and Install task rows | minor | The solver inferred this correctly and sent it to data and implementation; no design choice changes, but the folder should not have left it to inference.

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 2 | 1 | 2 | 3 |
| P2 | 2 | 1 | 2 | 0 |
| P3 | 3 | 2 | 3 | 2 |

Leads by severity: **critical 1** (P2-L1), **major 2** (P1-L1, P2-L2), **minor 7** (P1-L2 to P1-L6, P3-L1, P3-L2).

- **P2-L1 (critical):** the folder calls the payout upload "install proof"; in code it is a photo of the CSP's ISP plan
  renewal checked against the connection's identifier and plan expiry. The recommended design replaced it with on-site
  Netbox evidence.
- **P2-L2 (major):** install verification is per CSP (only an enabled list is reviewed, the rest are SKIPPED), has no
  timeout (RELEASED_UNVERIFIED is unreachable), and a rejected proof loops back to the CSP while it stays PENDING. The
  folder says the opposite on all three counts.
- **P1-L1 (major):** the folder says the customer is never shown a refund status; the chat answers "Check refund
  status" from Booking payment status, the most likely source of the reporter's "processing".

**Pass rule (ignoring lint):** fails. One critical lead and two major leads, against a limit of no critical and at
most one major.
