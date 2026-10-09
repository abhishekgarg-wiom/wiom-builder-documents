# Round 1 grade: address-to-install (grader, 2026-10-10)

Rubric: `skills/product/workflow-context/RUBRIC.md` (current). Folder read: `00-core.md`, `01-actions.md`,
`02-lifecycles.md`, `steps/01`–`07` (the solver's view; `_maintainer/` read only for the extra duties). Code: the run
snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. Path abbreviations below: `DA/` =
`csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/`; `TAS/` =
`csp-os-yaml/services/csp-tas-service/src/main/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `GW/` =
`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`; `QO/` = `csp-os-yaml/services/csp-quality-service/src/main/`;
`NS/` = `csp-os-yaml/services/csp-notification-service/src/main/`; `BS/` = `booking-service-java/src/main/java/com/wiom/`;
`CSPAPP/` = `wiom-csp-app/`; `TAPP/` = `Technician-App/`.

"Right" means the code says what the folder says and the solver used it as the folder meant. Facts the solver took from
the sibling `booking-fee-to-address` are marked "sibling" and not graded against this folder.

---

## P1. CSP Admin: loud new-install alert, countdown, fear that looking is claiming

Premise: partly true. The main-path card does count down (the acceptance window), but on the main path the customer
already picked the day; the countdown is not a time to "pick a day". On a legacy no-date booking the detail banner does
say "Time slot selection pending" under the same countdown (`CSPAPP/feature/home/.../drilldowns/install/InstallStateBanner.kt:256-270`).

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| New-task event → notification service → push provider for OWNER, MANAGER_PLUS, MANAGER; CSP app shows full-page push; campaign UNKNOWN | Right | `NS/resources/application.yml:50-52, 204`; `CSPAPP/app/.../MainActivity.kt:773-818` | actions "open a new booking"; step 2 §2 action 3 |
| Push copy "stays with you for 4 hours"; real window 2 h code default | Partly: the 4-hour line is on the dismiss sheet of the **rollout** booking full-page push only (shown when the task reads AWAITING_CSP_ACCEPTANCE); the legacy push the main path gets has no such line. Window default 2 h is right | `CSPAPP/app/.../MainActivity.kt:789-801, 896-918`; `CSPAPP/app/src/main/assets/booking_labels_hi_en.json:302-305`; `DA/infrastructure/config/DemandAllocationParameters.java` (`p41AcceptanceWindowHours = 2`) | actions "open a new booking", "Where that differs" (not scoped to rollout) → lead P1-4 |
| Countdown only on the card | Right for the main path: card shows `SlotCountdownBanner` for AWAITING_TECHNICIAN_ASSIGNMENT while P41 live; the main-path detail banner has no countdown | `CSPAPP/feature/home/.../feed/TaskCard.kt:405-441`; `TAS/java/io/wiom/csp/tas/install/application/impl/TasCandidateQueryServiceImpl.java:135-153`; `InstallStateBanner.kt:271-275` | actions "open a new booking" |
| Window runs at any hour (gating off) | Right | `DemandAllocationParameters.java` (`p41WorkingHoursGatingEnabled = false`) | step 2 §3, §4 |
| Opening a booking, card or detail changes no state | Right (no command on open) | `MainActivity.kt:857-870` (CTA only navigates) | actions CSP owner rows |
| Push buttons "I can install"/"Can't install" only open the detail | Right, but only on the rollout push (both call `onFpnScheduleClick` then navigate) | `MainActivity.kt:857-868` | actions "open a new booking" |
| Naming a Technician is the acceptance; nothing tells the CSP | Right (both sides: TAS emits Technician-assigned; DA accepts on it while ASSIGNED) | `DA/application/impl/AllocationServiceImpl.java:69-124, 157-181` | core §7.1, §7.10; actions "assign" |
| Sheet pre-selects the tapper; "Send to team" assigns them | Right (`preferSelf = true` default) | `CSPAPP/feature/home/.../drilldowns/install/ExecutorAssignmentSheet.kt:58, 80-86` | actions "assign or change the Technician" |
| Main-path date is the customer's | Right | `TAS/.../CandidateWorkflowServiceImpl.java:450-460` (customer slot parked at creation) | step 3 intro; step 2 §1 |
| Legacy: CSP proposes; proposing accepts | Right | `AllocationServiceImpl.java:69-124` (SLOT_PROPOSAL anchor) | actions "propose a date" |
| Date change once, tomorrow to +3 days | Right | `TAS/resources/application.yml:372-379`; `InstallationParameters.java:54, 60` | actions "change the date" |
| After acceptance "cannot do it" = failure report, permanent refusal, a customer try; Quality OS counts seeded reason only | Right | `QO/resources/db/migration/V41__ref_install_attributable_reasons.sql:19-33`; DA retry intake (suppressing only when the CSP reported) | actions "decline" row; lifecycles Connection |
| Timeout: CANCELLED_BY_UPSTREAM, Allocation → UNASSIGNED, cooldown 4 h, same-connection count (limit 1), decline-pattern signal, reroute | Right as listed; but the folder does not say that with the limit at 1 the count bars the CSP from that connection exactly as a decline does | `AllocationServiceImpl.java:202-246`; `DemandAllocationParameters.java:124-129`; `RoutingEngineServiceImpl.java:659-680` | lifecycles Allocation ASSIGNED → UNASSIGNED → lead P1-1 |
| Quality OS records nothing for a decline or timeout | Right: the handler logs and marks the event processed | `QO/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:323-336` | step 2 §3 |
| Decline-pattern signal goes to Quality OS **and Enforcement OS** (solver: "not settled") | False in part: Enforcement OS has no subscriber; Quality OS only logs. The folder states it two ways | `DA/.../AllocationServiceImpl.java:239-243, 294-303`; `DA/resources/application.yml:176`; grep of `csp-enforcement-service` for DECLINE_PATTERN: none | lifecycles Allocation row vs step 2 §3 → lead P1-2 |
| Card turns grey "cancelled by the system"; upstream-cancel event to owner and Admins | Right | `NS/resources/application.yml:71-73, 209` | step 7 §3; step 2 §2 |
| Rollout screens: map, landmark, voice note, nearby, masked call, payout line | Right | `MainActivity.kt:826-950` | actions "open a new booking" |
| Decline copy promises area; refusal is per connection | Right | `AllocationServiceImpl.java:268-312`; `AllocationCspExitRepository` (suppressed set per connection) | actions "decline" row |
| Two switches must move together | Right (TAS fork, app branch on AWAITING_CSP_ACCEPTANCE) | `MainActivity.kt:789-801`; `TasCandidateQueryServiceImpl.java:135-170` | actions CSP owner intro; step 2 §3 |
| Rollout task drops a later customer date | Not re-opened (TAS listener cited in sources) | — | step 3 §2 |
| Customer not told of reroutes; request expiry 7 days; routing limit 5 | Right | `BS/service/impl/BookingLifecycleService.java:342-349` (`onSilentDecline`); `CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:53-80`; `DemandAllocationParameters.java` P50 | actions "read the chat banner"; lifecycles |
| Distance ranking off; ranked list only filters | Right | `DA/application/impl/RoutingEngineServiceImpl.java:88-104, 231-262` | lifecycles Allocation |
| "Nothing on the push or card states" what a timeout does | Partly: the card's countdown reads "Ticket will be removed in {t} hours" (and the rollout dismiss sheet says the system takes it back); nothing states the cooldown or exclusion | `CSPAPP/app/src/main/assets/home_labels_hi_en.json:1786-1793` | core §7.10; actions "open a new booking" → lead P1-5 |
| Option A adds a pass reason "cannot reach this lane" stored as a reach fact | The reason already exists and is first in the decline sheet: COVERAGE_NOT_FEASIBLE, "The cable can't reach this place"; every exit (decline, timeout, failure) is already recorded per connection with zone, candidate, customer and the app's metadata for Snowflake | `TAS/resources/db/migration/V091__install_reason_catalog.sql:48-49`; `V100__install_reason_capture_point_v2.sql:20-22`; `DA/domain/model/ExitContext.java`; `DA/application/impl/CspExitRecorder.java:45-81`; `AllocationServiceImpl.java:224-235` | actions "decline" row says "reasons from the server" only → lead P1-3 |

### Leads

**P1-1** · Q2 | `02-lifecycles.md` | Allocation, ASSIGNED → UNASSIGNED row; `steps/02` §3 "A decline is permanent" | Says a
decline is a permanent refusal for the connection and a timeout is not (both add "the same-connection count"); never
says the count with limit 1 already excludes the timed-out CSP from that connection | Timeout increments the per-CSP
count "identical to the explicit-decline path"; with P195 = 1 the router excludes that CSP from that connection for
good; only the `suppressing` flag differs | `DA/.../AllocationServiceImpl.java:216-223`; `DemandAllocationParameters.java:124-129` (comment: "a CSP that fails/declines/times out a connection is permanently excluded from THAT connection"); `RoutingEngineServiceImpl.java:343-395, 659-680` | grep "same-connection", "permanent" across the folder | minor | Recommendation A unchanged; its "what happens at the deadline" line would say the CSP loses this booking for good either way.

**P1-2** · Q4 | `02-lifecycles.md` | Allocation, ASSIGNED → UNASSIGNED "a decline-pattern signal to Quality OS and Enforcement OS" vs `steps/02` §3 "Quality OS records nothing" | The two lines read as a conflict; the solver listed it as unsettled | Quality OS's handler only logs and marks the event processed; Enforcement OS has no subscription or handler for DECLINE_PATTERN | Sender `DA/.../AllocationServiceImpl.java:239-243, 294-303`, `DA/resources/application.yml:176`; receiver `QO/.../InboundEventProcessingServiceImpl.java:323-336`; `QO/resources/application.yml:112`; `csp-enforcement-service` (grep, no match) | grep "decline-pattern", "Enforcement" in folder | minor | Same recommendation; removes one "confirm in code" item.

**P1-3** · Q4/Q10 | `01-actions.md` | CSP owner, "decline or report it cannot be done" | "Reasons from the server; some reasons first show the CSP its nearby connections"; no list of reasons and no mention that exits are recorded | A "The cable can't reach this place" reason (COVERAGE_NOT_FEASIBLE) is the first DECLINE reason; every exit (decline, P41 timeout, failure) is written to an exit record with zone, candidate, customer and the app's free-form metadata, read out of Snowflake | `TAS/resources/db/migration/V091__install_reason_catalog.sql:48-49`; `V100__install_reason_capture_point_v2.sql:20-22`; `DA/domain/model/ExitContext.java`; `DA/application/impl/CspExitRecorder.java:45-81` | grep "metadata", "Snowflake", "exit record", "reason" in folder | minor, precedent missed | Same option A, cheaper: the reach pass and its record exist; it also weakens "why not C now: reach data does not exist".

**P1-4** · Q2 | `01-actions.md` | CSP owner, "open a new booking", "Where that differs" | States the two push buttons and the "4 hours" close line without saying they belong to the rollout push only | The main path (task at AWAITING_TECHNICIAN_ASSIGNMENT) gets the legacy push: one button, close dismisses, no 4-hour line; the dismiss sheet with "4 hours" and the two buttons are the AWAITING_CSP_ACCEPTANCE push | `CSPAPP/app/.../MainActivity.kt:789-818, 857-918`; `booking_labels_hi_en.json:298-313` | read the row and step 2 | minor | Design survives (A rewrites the copy anyway); the solver's Q2 point 2 overstates the mismatch on the main path.

**P1-5** · Q2 | `00-core.md` §7.10; `01-actions.md` "open a new booking" | Gives the window as "a countdown" on the card; core says nothing tells the CSP the consequences | The card line reads "Ticket will be removed in {t} hours" | `CSPAPP/feature/home/.../feed/TaskCard.kt:405-441, 651-670`; `home_labels_hi_en.json:1786-1793` | grep "removed", "countdown" | minor | Same A; the information gap is narrower (removal is told, the exclusion is not).

---

## P2. Technician: red "time has run out" at the gate, no arrival button

Premise: true, and code pins it down. In the Technician's app the only red "time has run out" ("समय निकल गया",
English label "Overdue") is the install-detail banner for INSTALLATION_REPORTED_FAILED, and that state gets **no
button at all**. So the reporter's screen is a task the CSP has already reported as failed: closed, a permanent refusal,
one of the customer's tries spent, the connection already rerouted.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| Red card when badge NORMAL and end of date passed; line counts to install deadline | Right for the **CSP app** (it upper-cases the gateway's `timer_state`); False for the Technician's app, which compares `"OVERDUE"` against the gateway's lower-case `"overdue"` and so never colours a card red; its card accent comes from TAS's stored badge, never OVERDUE for installs | `GW/feed/service/HomeFeedService.java:487, 680-686`; `CSPAPP/core/data/.../CachingTaskRepository.kt:1540-1544`; `TAPP/core/network/.../HomeApiService.kt:54`; `TAPP/feature/home/.../TaskFeedRepository.kt:57, 77-81`; `TAPP/.../TaskCard.kt:55-61, 149-153`; `TAS/java/io/wiom/csp/tas/aggregation/service/AggregationEngine.java:387-393` | actions CSP owner "read the home-feed card" ("a Technician only their own") → lead P2-1 |
| Owner and Admins see every card, a Technician only their own | Right for the CSP app; the solver read it as the Technician's app too | as above | same row |
| Technician's app: unknown states → "New task" with start; INSTALLATION_REPORTED_FAILED → "Overdue" | Right, but incomplete: that banner is red, reads "समय निकल गया" (time has run out), and the state has no CTA | `TAPP/feature/home/.../install/InstallState.kt:23-27`; `InstallDrilldownScreen.kt:348-385`; `TAPP/app/src/main/assets/technician_labels_hi_en.json:36-38` | actions Technician "open a named install" → lead P2-1 |
| One start or resume button | Right for open states; none for INSTALLATION_REPORTED_FAILED (and the closure states) | `InstallDrilldownScreen.kt:370-385` | same row |
| Arrival behind PAYG tick and 3-pin check; app moves on when TAS refused | Right | `TAPP/feature/installation/.../viewmodel/InstallationViewModelNew.kt:827-855`; `ArrivalConfirmScreen.kt:261` | actions "confirm arrival"; step 4 §3 |
| TAS needs the caller to be the named Technician for arrival | Not re-opened (TAS guard cited in sources) | — | lifecycles Install task |
| No decline, failure report, cancel, date change, reassignment in the Technician's app; Help dials Trustline | Right (no such CTA in drilldown; Help → `dialTrustline`) | `InstallDrilldownScreen.kt:370-385` | actions Technician intro |
| Install deadline 72 h after end of date; cancels only before connection-info | Right (72 h default) | `TAS/java/.../install/infrastructure/config/InstallationParameters.java:70-71` | step 4 §2, §4 |
| Change of Technician allowed mid-install; booking refuses a second naming unless a breach came first | Right | `BS/domain/entity/dynamodb/MBooking.java:750-754`; `BS/service/impl/SlotService.java:75-98` | step 4 §2 |
| Breach at 21:00 with Technician name, nothing to CSP | Right | `BS/config/booking/LifecycleConfiguration.java:60`; `SlotService.java:296-319` | step 4 §2 |
| Re-pick after a breach splits the date (ISS-INSTALL-05) | Not re-opened | — | step 3 §2 |
| CSP date change on a passed date: app offers days the server refuses | Not re-opened | — | actions "change the date" |
| Upstream cancels go to owner and Admins only; named Technician gets none; a failure report sends no event | Right (role mapping has no TECHNICIAN; REPORTED_FAILED not subscribed) | `NS/resources/application.yml:49-131, 203-216` | step 7 §3; actions CSP owner "read a notification" |
| Arrival moves Booking status, slot call, plan-at-booking payment status | Not re-opened (BookingService arrival cited in sources) | — | lifecycles Booking status |

### Leads

**P2-1** · Q1/Q2 | `01-actions.md` | Technician, "open a named install"; CSP owner, "read the home-feed card" | Says only "INSTALLATION_REPORTED_FAILED shows 'Overdue'"; does not say it is the red "time has run out" banner, that it has no button, or that the gateway's computed red never reaches the Technician's app; the CSP-card row's "a Technician only their own" lets a reader assume the Technician sees the CSP's red | In the Technician's app the gateway's lower-case `overdue` falls through to NORMAL, and the accent is TAS's stored badge (never OVERDUE for installs), so a late-but-live task is never red; the only red "समय निकल गया" is INSTALLATION_REPORTED_FAILED, which `ctaFor` gives no button. A red, button-less screen therefore means the CSP has reported the install failed: task closed, permanent refusal, a customer try spent, connection rerouted | Gateway sender `GW/feed/service/HomeFeedService.java:487, 680-686`; app receiver `TAPP/core/network/.../HomeApiService.kt:54`, `TAPP/feature/home/.../TaskFeedRepository.kt:57, 77-81`, `TaskCard.kt:55-61, 149-153`; accent `TAS/java/io/wiom/csp/tas/aggregation/service/AggregationEngine.java:387-393`; banner and CTA `TAPP/feature/home/.../install/InstallDrilldownScreen.kt:348-385`, `technician_labels_hi_en.json:36-38` | grep "Overdue", "red", "overdue", "no button", "Technician only" across the folder | **major** | With the fact the recommendation would not be built on "the reporter's task was live and late, go in" (the solver's stated assumption). It would centre on the closed-task case: the CSP reports failure while its own named Technician holds the job and is never told (no event, no reason on the screen), so the design moves to the report-failed act and telling the named Technician (Option A's "closed" branch plus the hand-over/report side the solver ranked as C), and the "I've arrived" first button the recommendation folds in does not arise for this screen.
- Inventory status: **action row** (both `interfaces/technician-app.md` rows exist, "Install task drilldown" and "Home task feed", and end as the action "Technician's app: open a named install"; the feed row says "a timer colour from the gateway").
- Root cause: **U** (read and misread: the feed row reads the timer colour as the gateway's without the case mismatch; the drilldown row cites `bannerFor`/`ctaFor` lines but the action row keeps only the label, not the red, the "time ran out" words or the missing button).

---

## P3. Customer: paid six days ago, told to expect a call, no call, no day

Premise: possible. A slot-first customer did pick a day on the payment flow (sibling); a legacy-group customer gets a day
only from a CSP proposal. The folder's account of the silent paths holds.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| Request sent once; failure or refusal only logged; no marker | Right (both sides: sender swallows; receiver throws on no zone, returns existing id on duplicate) | `BS/service/impl/CspConnectionService.java:36-52`; `CL/application/impl/InboundEventProcessingServiceImpl.java:70-113` | step 1 §2–§3; core §7.2 |
| "Confirmed" card and "finding an engineer" sent whether or not the request went | sibling | — | BFA |
| No coverage check after payment | sibling | — | BFA core §7.4 |
| Live groups pick a date after paying; legacy groups get a CSP proposal and IVR calls | sibling / Right for this folder's legacy part | — | step 3 §2; actions "IVR call" |
| Message wording UNKNOWN | Not a gap (marked UNKNOWN) | — | actions Customer intro; core §9 |
| Banner "Booking done ✓" checks only the address | Not re-opened | — | actions "read the chat banner" |
| Nothing tells the customer of a decline, failure, timeout or reroute | Right: further-attempts true → `onSilentDecline`, log only | Sender `TAS/java/.../install/infrastructure/messaging/BookingInstallationEventBridge.java:328-381`; receiver `BS/service/impl/QueueConsumerService.java:1325-1350`, `BookingLifecycleService.java:342-349`, `LifecycleAuditService.java:66-68` | step 2 §2; step 7 §3 |
| Booking hears nothing on acceptance until a Technician is named | Right: the bridge has no accepted/created message | `BookingInstallationEventBridge.java:69, 120, 255, 328, 384, 414` (all listeners) | step 4 §2; step 2 §3 |
| 48-hour delay message from the booking's own clock, blind to a named Technician | Partly: the message is sent only if the window elapses between 09:00 and 21:00 IST; otherwise it is logged "deferred" and never sent | `BS/service/impl/BookingLifecycleService.java:267-336`; `QuietHoursDispatcher.java:68-76`; `LifecycleConfiguration.java:54-60` | step 2 §2–§3; lifecycles Customer booking state → lead P3-1 |
| Request expiry 7 days at REQUESTED; full refund and closure | Right (both sides) | `CL/application/impl/InboundEventProcessingServiceImpl.java:933-981`; `CL/infrastructure/messaging/rabbit/BookingClosureSignalEmitter.java:60-75`; `BS/service/impl/ConnectionDeactivatedService.java:38-100` | lifecycles Connection; step 7 §2 |
| 14-day cap only backstop for a lost request; day-5 auto-close while PAID_NOT_CONFIRMED | Right as stated in the folder (cap is sibling-owned) | — | step 1 §3; lifecycles |
| CSP exit cancels installs; booking not told | Not re-opened | — | step 7 §1 |
| Routing orders CSPs for one connection; no customer queue | Right | `RoutingEngineServiceImpl.java:62-262` | lifecycles Allocation |
| Chat ask changes no state; some pairs send nothing | Not re-opened | — | actions "Chat: ask" |
| Wiom Hub cannot cancel, reassign or re-date | Not re-opened (inventory-based) | — | actions Wiom CX team |
| Call requests read by nothing; customer cancel dialog copy | sibling | — | BFA |
| Closure paths each refund, no shared record | Right (CL comment and handlers: no dedupe) | `BookingClosureSignalEmitter.java:27-40` | step 7 §3, §6 |

### Leads

**P3-1** · Q2/Q4 | `steps/02-csp-allocation.md` | §2 "The customer waits", §3 "What the customer is told"; `02-lifecycles.md` Customer booking state AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED | "At 48 hours the booking service sends a delay message" | The zero-action handler moves the state but sends the message only inside working hours (09:00–21:00 IST); outside it logs "deferred" and nothing re-schedules it, so a request saved in the evening or at night gets no delay message at all | `BS/service/impl/BookingLifecycleService.java:308-331`; `BS/service/impl/QuietHoursDispatcher.java:68-76` (only the address reminder at `BookingLifecycleService.java:248-256` re-schedules) | grep "working hours", "quiet", "deferred" in the folder (only breach timers and "held through quiet hours" on the assignment message) | minor | Same option A; A's own timed "no installer has confirmed yet" line must not ride the same drop-at-night dispatcher.

---

## Totals (current rubric)

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 1 | P2-1 |
| minor | 6 | P1-1, P1-2, P1-3, P1-4, P1-5, P3-1 |

**Pass rule (lint ignored):** no critical, at most one major → **the round passes**.

## Under the 2026-10-08 rubric (`ee14b87`)

That rubric's definitions: critical = "the folder misled the design on a fact that matters, or left out a design
hazard"; major = "a fact that changes the design was missing or wrong"; minor = "changes no design, or a slip the design
survives"; implementation effort is out of scope.

| Lead | Re-label | Why |
|---|---|---|
| P2-1 | major | A missing fact that changes the design. Not "misled": the solver saw the gap and marked it unknown, then assumed. |
| P1-3 | minor | Partly built already is effort, out of scope there; the design is the same. |
| P1-1, P1-2, P1-4, P1-5, P3-1 | minor | Slips the design survives. |

0 critical, 1 major → **passes under the 2026-10-08 rubric too.**
