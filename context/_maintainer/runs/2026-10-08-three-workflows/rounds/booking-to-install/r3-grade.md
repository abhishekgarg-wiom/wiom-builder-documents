# Booking to Install · round 3 · grade

Grader: Opus. Folder graded: `context/02-workflow-context/booking-to-install/` (`00-core.md`, `01-actions.md`,
`02-lifecycles.md`, terminology, `steps/`). Truth: the code snapshots under
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (code locations below are relative to that root).
Abbreviations: TAS = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas`; DAS =
`csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation`; GW =
`csp-os-yaml/services/csp-gateway-service`; BS = `booking-service-java/src/main/java/com/wiom`; CWS =
`TAS/install/application/impl/CandidateWorkflowServiceImpl.java`.

Lead format: `question | file | section | what the folder says or lacks | what the code shows | code location | what I
searched | severity | why it does or doesn't change the design`.

---

## P1. CSP: a new install task vanished from my home feed

### Facts checked (solver's FACTS RELIED ON)

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | Main path starts AWAITING_TECHNICIAN_ASSIGNMENT, Allocation stays ASSIGNED | True (CWS:284-292, 633-641; DAS AllocationServiceImpl.java:371-381) | — |
| 2 | Naming a Technician is the acceptance on the main path | True: DAS accepts only on slot-proposal, explicit accept or Technician-assigned (DAS AllocationServiceImpl.java:68-84) | — |
| 3 | Window 2 h code default, gating off | True as code default; yml `${P41_ACCEPTANCE_WINDOW_HOURS}` has no fallback, so prod is not visible; the folder marks prod UNKNOWN | not a gap |
| 4 | Push "stays with you for 4 hours"; push button does not accept | True for the `BookingFpnOverlay`, but that overlay shows only at AWAITING_CSP_ACCEPTANCE (enrolled CSPs); main-path CSPs get the old overlay | folder (lead P1-5) |
| 5 | Timeout → CANCELLED_BY_UPSTREAM, ASSIGNED → UNASSIGNED, cooldown 4 h, limit 1, reroute | True (DAS SchedulingServiceImpl.java:70-119; AllocationServiceImpl.java:203-245) | — |
| 6 | Final task stays greyed on the feed 30 days, "Booking cancelled by the system" | Partly: 7 days on the feed, then the archive up to 30 | folder (lead P1-4) |
| 7 | Amber/red rules | True (GW HomeFeedService.java:681-686) | — |
| 8 | Decline bars one connection; after-decline copy says otherwise | True (DAS AllocationCspExitRepository.java:22-24; app `decline.confirmed.note.pre_accept`) | — |
| 9 | Customer told nothing when a CSP drops out | True: the timeout's task-cancelled message normally carries furtherAttemptsExpected=true and the booking service only logs it (BS service/impl/QueueConsumerService.java:1341-1352) | — |
| 10 | Any Hub user can deactivate CSP feed items; a card can disappear while the task lives | First half true; second half false: the install card is not built from attention-framework items | folder (lead P1-2) |
| 11 | Explicit accept path exists, rollout default off | True (TAS application.yml:370; InstallationParameters.java:46) | — |
| 12 | Every CANCELLED_BY_UPSTREAM sends task-cancelled; a final one refunds | Partly: only the P41 timeout and P74 deadline send it; the flag the timeout carries is settled in code but not stated | folder (lead P1-3) |
| 13 | After acceptance every failure reason counts in Quality OS; 4th failure ends the booking | First half false; second half true | folder (lead P1-1) |
| 14 | Install deadline 72 h | True (CWS:2815-2818, 2884) | — |
| 15 | Assign sheet pre-selects the tapper | True (wiom-csp-app ExecutorAssignmentSheet.kt:58-102) | — |

Solver-side notes (not counted): the solver chose the acceptance-timeout cause for a task seen "two mornings ago"
without weighing that a 2-hour window would normally fire within hours of the push, and that a Technician already
assigned in the app would have accepted. The folder gave the other causes (lifecycles Install task →
CANCELLED_BY_UPSTREAM), so this is the solver's weighting, not a folder fault.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 2 | 1 | 2 |

- Q1: the location (step 3, Allocation, Install task) is right; one listed alternative cause (Hub deactivation hiding
  a live card) is false.
- Q2: the core mechanism (naming is acceptance, unstated) is right; two information-flow facts are wrong or missing
  (the push copy belongs to the enrolled path; the card's countdown does say "ticket will be removed").
- Q4: the Quality OS fact the recommendation's incentive analysis rests on is wrong.
- Q10: the "merge acceptance into one tap" reasoning holds, though it leans on a push button main-path CSPs do not
  see today.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P1-1 | Q4 | `01-actions.md` | CSP owner, "CSP app: decline or report it cannot be done", truth column | "After acceptance every reason counts as a CSP install failure in Quality OS, whatever the reason" | A reported failure is COUNTED only when its reason is in the attributable set **and** a Technician was ever assigned; with no Technician assigned it is UNSCORED; a known non-attributable reason is EXCLUDED; a no-show with no Technician is EXCLUDED | `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/domain/service/InstallAttributionService.java:33-58` | Folder: "Quality OS" in actions, lifecycles, steps 3, 5, 8; no other statement of the counting rule | major | The recommended option (accept by one tap, name the Technician later, enforce a missed naming cutoff "as an install failure") relies on that failure counting against the CSP. In code a failure with no Technician assigned is unscored, so the enforcement the design assumes would not bite and accept-and-sit gets cheaper, not dearer |
| P1-2 | Q1, Q2 | `01-actions.md` | Wiom Ops user, "Wiom Hub: manage CSP feed items" | "Deactivates or pushes CSP home-feed items, install items included" | The CSP app's home-feed install cards are built only from the TAS queue through the CSP gateway; Hub deactivation acts on attention-framework items and does not remove or hide a TAS install card | `GW/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:115-122` (feed from `tasClient.getQueueV2`); `wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx:46`; `csp-attention-framework-service/.../admin_routes.py:52-54` | Folder: "feed" across actions, step 3, core §3 (`ATT -- feed, pushes --> CSPAPP`) | minor | Led the solver to list "a Hub user cleared the card while the task lives" as a cause and to add a Q5/Q8 constraint. The recommendation does not rest on it; the permission gap itself (ISS-BOOKING-23) is real |
| P1-3 | Q4 | `02-lifecycles.md` | Install task, row "… → CANCELLED_BY_UPSTREAM", Also moves | "a task-cancelled message to the booking service" for every trigger (window, deadline, newer task, deactivation, enforcement, exit); nothing on which further-attempts flag the timeout carries | TAS sends BOOKING_INSTALL_TASK_CANCELLED only for the P41 timeout (and the P74 deadline, decline, reported failure); a newer-task supersede, reallocation, exit and enforcement send nothing. The flag is Connection Lifecycle's `retryCount < limit`; a timeout does not raise the count, so the flag is normally true and the booking service only logs. On the booking side an absent flag reads as false and closes the booking with a full refund | CWS:2300-2320, 2016, 1840, 2490; `TAS/install/infrastructure/messaging/BookingInstallationEventBridge.java:340-357`; `csp-connection-lifecycle-service/.../InternalConnectionQueryController.java:62`; BS `service/impl/QueueConsumerService.java:1341-1352` | Folder: "task-cancelled", "further attempts" in lifecycles, steps 3 and 8 | minor | The solver correctly raised it as an open question; the design survives. It matters for any design that uses the booking service's reroute signal (the solver's option C), which today only reaches it on timeouts and deadlines |
| P1-4 | Q2 | `01-actions.md` | CSP owner, "CSP app: read the home-feed card" (also step 8 §3 "What the CSP is told") | "A final task stays as a greyed card for 30 days"; the detail "says work had not started by installation day" | The v2 feed keeps terminal cards inline for 7 days (`inline-window: 7d`), then serves them from the archive up to 30 days; the P41 reason subtitle does not render because the closing reason is not populated | `GW/src/main/resources/application.yml:352-360`; `GW/.../feed/service/HomeFeedService.java:354-382`; `TAS/install/infrastructure/persistence/ExecutionCandidateRepository.java:56-64`; `wiom-csp-app/.../InstallStateBanner.kt:419-440` | Folder: "30 days", "greyed" in actions and step 8 | minor | Two days after the event the card should still be inline either way, so the diagnosis survives; a design that promises "you'll see why" needs the true window and the missing reason |
| P1-5 | Q2, Q10 | `01-actions.md` | CSP owner, "CSP app: open a new booking" | Presents "I can install this connection" and "stays with you for 4 hours" as the push's behaviour, with no state condition | Both belong to `BookingFpnOverlay`, which the app shows only for AWAITING_CSP_ACCEPTANCE (enrolled CSPs). A main-path CSP (not enrolled, task at AWAITING_TECHNICIAN_ASSIGNMENT) gets the older `FpnOverlay`, where close only dismisses | `wiom-csp-app/.../MainActivity.kt:799, 860-864`; `booking_labels_hi_en.json:302-305` | Folder: "4 hours", "full-page push" in actions, step 3 | minor | The solver's "the app quotes a different number" and "the push already has a button that does nothing" apply to enrolled CSPs, not this CSP. The recommendation (move everyone to the explicit-accept path) still stands |
| P1-6 | Q2 | `01-actions.md` | CSP owner, "CSP app: open a new booking" / "read the home-feed card" | Says the card shows the acceptance window as a countdown; does not say what the countdown text tells the CSP | The countdown reads "Ticket will be removed in {t} hours / minutes" ("{t} घंटे में टिकट हट जाएगी") | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1786-1792`; `TaskCard.kt:411-415` | Folder: "countdown" in actions, lifecycles, step 3 | minor | The solver concluded nothing tells the CSP what happens at zero. The card does say the ticket will be removed (not that the connection goes to another CSP, nor what stops it); the information option shrinks but remains |
| P1-7 | Q2, Q4 | `00-core.md` | §2 Actors, CSP owner, "What they gain or lose" | "loses the booking, and gains a refusal record, on a decline or timeout" | A timeout writes a non-suppressing exit row (`TIMEOUT_P41(false)`); no permanent refusal, no exposure-band mark; the DECLINE_PATTERN(TIMEOUT) event is only logged by Quality OS; CANCELLED_BY_UPSTREAM is excluded from the install metric | `DAS/domain/model/CspExitType.java:34`; `csp-quality-service/.../InboundEventProcessingServiceImpl.java:325-336`; `csp-quality-service/.../domain/model/InstallTerminalState.java:30-35` | Folder: "refusal record", "timeout" in core, lifecycles Allocation, step 3 | minor | The solver asked whether a timeout counts against the CSP and could only promise "no effect" conditionally; the core's wording suggests it does. Code settles it: it does not |

---

## P2. Customer: the Wi-Fi name and password don't work, and I'm being asked to confirm

### Facts checked

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | Customer names the Wi-Fi and sets the password in the app; live groups asked on install day | True: the name via `Booking/ssid` (BS controller/bookingV2/BookingControllerV2.java:242,262), the password via POST `/v1/installations/signal` (CreateSignalService.java:57); deposit-group chat asks after the deposit (BS BookingService.java:2336-2359) | — |
| 2 | The password reaches the Netbox only once account creation links it (BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL) | Partly false: first-plan activation also pushes the stored name and password; the push is fire-and-forget with no acknowledgement | folder (lead P2-1) |
| 3 | The Technician's setup includes "Wi-Fi password" | False: TAS accepts the field, checks its length and stores or pushes nothing; the Technician's app never fills it and shows no SSID or password | folder (lead P2-1) |
| 4 | Speed test: "Speed is fine" always; failed test submittable; 90 Mbps unread | True in substance ("looks good" on any non-zero result; submit anyway; `speed-test-min-mbps` unbound). The folder omits that the Netbox runs the test, not the Technician's phone | folder (lead P2-3) |
| 5 | "Connect to the Wi-Fi" matches the name only | True (CustomerApp-KOTLIN WifiConnectViewModel.kt:414-442) | — |
| 6 | Rating stored nowhere; releases the code; → PARTNER_RATED | True (BS service/impl/RatingService.java:67-91) | — |
| 7 | Handshake moves Connection, Netbox, access, quality, payout | True (TAS OtpServiceImpl.java:175 and the lifecycle rows) | — |
| 8 | 24-hour auto-verify writes INSTALLED; any later code passes | True (BS BookingService.java:698-728, 856-880); the arming rule is partly wrong | folder (lead P2-2) |
| 9 | Account and first plan created at the speed test | True (TAS BookingInstallationEventBridge.java:422-451; BS CreatePlanService.java:198-216) | — |
| 10 | No setup until Install deposit PAID; early payment dropped | True (TAS InstallationStateMachine.java:186,339,345; SuccessfulPaymentEventListener.java:124-158) | — |
| 11 | Deposit copied to the customer backend; refunded at exit by `netbox-recovery` | Copy true (BS AddHomeRouterService.java:340-342); exit refund is another workflow named in core §8 | out of scope |
| 12 | Customer cancel refunds the deposit; deposit refund recorded but not always sent; chat says completed early | True (BS CancelBookingService.java:189-241, 326-328) | — |
| 13 | Connection Lifecycle refuses a customer cancel once ACTIVE; booking cancel unguarded | True (`csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:1026-1079`; CancelBookingService.java:57-231) | — |
| 14 | ₹20 per task notice; nothing pays it | True in substance (the notice is the post-close "lottery sunset" takeover, Technician-App LotterySunsetScreen.kt:224) | — |
| 15 | Install deadline stops after the connection-info step | True (CWS:2884, 2926) | — |
| 16 | Handshake badge URGENT after 4 hours | True (TAS StepSubmissionServiceImpl.java:513-519; application.yml:395) | — |
| 17 | Hub reads PARTNER_RATED as "installed" | True (`wiom-hub/src/containers/user-search/customer/customerhelper.ts:68,279`) | — |

Solver-side notes (not counted): none material. The solver correctly treated the "two writers" as an unknown, but it
was an unknown the folder created.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 1 | 2 | 2 |

- Q1: the fault sits in the hand-off of the customer's credentials from the booking service to the Netbox. The folder
  puts a second writer (the Technician) where there is none and omits that the push is unacknowledged.
- Q2: the cause the folder offers ("two writers of the credentials, and a delay") is wrong. The real cause (a
  fire-and-forget push to an unmapped remote service, with the "Netbox ready" message sent before and regardless of
  it) is missing. The other causes (no device check, rating as courtesy, auto-verify) are right.
- Q4: right apart from the auto-verify arming detail.
- Q10: placement (merge the rating into a real check; fix credentials upstream) holds. Option B's "one owner" is
  already the code's state, which the folder hid.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P2-1 | Q1, Q2 | `steps/06-on-site-install.md` | §2 action 3 ("ISP account, Netbox and PPPoE ID, Wi-Fi password, optical power") and action 5; `02-lifecycles.md` Booking install marker, BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL | The Technician sets a Wi-Fi password during setup. The customer's password reaches the Netbox only through the marker move once the Netbox is linked. Nothing on how the push travels or whether it is confirmed | Only the customer's credentials are ever pushed. TAS's connection-info step accepts `ssid`/`wifi_password` but only length-checks the password and never stores or pushes it (`pushWifiConfig` is never called). The Technician's app never fills the password and shows no SSID or password; its router-validate call sends the customer's SSID with an empty password. The booking service pushes `UPDATE_SSID_PASSWORDV2 {nasid, ssid, password}` to the REMOTE queue from /signal (Netbox linked) **and again at first-plan activation**, fire-and-forget to the unmapped remote service, with no acknowledgement. The "Netbox ready" chat message is sent before that push and even if it fails. The Technician's phone joins the Netbox as an open network | TAS `install/application/impl/StepSubmissionServiceImpl.java:278-309`; TAS `install/application/port/RouterManagementPort.java:16`; TAS `InstallCandidateDetailQueryServiceImpl.java:230`; `Technician-App/.../data/RealInstallationRepository.kt:480-483`; `Technician-App/.../config/WifiHelper.kt:288-303`; BS `service/impl/CreateSignalService.java:64-149`; BS `AccountService.java:89-127`; BS `CreatePlanService.java:66-83, 246, 307` | Folder: "Wi-Fi password", "SSID", "Wi-Fi name", "credential", "BOOKING_CREATE_SIGNAL" in actions, lifecycles, steps 6 and 7, terminology | major | The solver's Q1/Q2 rest on "two writers of the Wi-Fi credentials" (a fact the folder invented) and lacks the real failure point: an unacknowledged push, with the app announcing "ready" regardless. A design that adds an owner (option B) or a Netbox-side "network up" check (option C) changes shape once it is known that one owner already exists and the gap is the missing delivery confirmation |
| P2-2 | Q2, Q4 | `02-lifecycles.md` | Booking install marker, BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL; Measures and clocks "Handshake auto-verify"; `01-actions.md` Customer "name the Wi-Fi and set the password" | The auto-verify is armed when the password reaches the linked Netbox, including via "the Netbox-side signal that re-sends a password saved earlier"; otherwise at the first plan for slot-first bookings with a date | Armed only by POST /signal when the Netbox is already linked, or at plan creation for slot-first bookings whose slot has a proposer. The queue BOOKING_CREATE_SIGNAL re-send never arms it, and a password set before the Netbox is linked never arms it (the later push at plan creation does not either) | BS `CreateSignalService.java:76-87, 133-141`; BS `QueueConsumerService.java:141` → `BookingService.java:2429`; BS `CreatePlanService.java:340-365` | Folder: "auto-verify" in core, actions, lifecycles, steps 6 and 7 | minor | Some installs never auto-verify, so the solver's "the confirmation isn't needed anyway" holds for fewer bookings than the folder implies. The recommendation (stop auto-verify on a not-working report) survives |
| P2-3 | Q2 | `01-actions.md` | Technician, "Technician's app: run the speed test" | "'Speed is fine', always"; does not say which device runs the test | The Technician's app SSHes into the Netbox and the Netbox downloads from Cloudflare: it measures the Netbox's line, not Wi-Fi to any phone. "Speed looks good" shows on any non-zero result | `Technician-App/.../config/SshSpeedTestRunner.kt:9`; `Technician-App/.../ui/screens/FinalStepScreens.kt:825-900`; TAS `StepSubmissionServiceImpl.java:496-503`; TAS `application.yml:383` | Folder: "speed test" in actions, steps 6 and 7 | minor | The solver's option C proposes Netbox-side proof as new; a Netbox-run test already exists. The recommendation (customer-device check) is unaffected |

---

## P3. Customer: "installed" yesterday, no Wi-Fi visible today, is my paid plan real, and the chat won't help

### Facts checked

| # | Fact | Verdict | Attribution |
|---|---|---|---|
| 1 | "Complete" differs by system | True (lifecycle rows checked in P2 and below) | — |
| 2 | 24-hour auto-verify writes INSTALLED; slot-first with a date armed at the first plan; then any code passes | True, with the arming gaps in lead P2-2 | (P2-2) |
| 3 | Code held until the customer names the Wi-Fi (live groups) | True (BS RatingService.java:85-91) | — |
| 4 | Speed test is the Technician's, always "fine" | True in substance; it runs on the Netbox (lead P2-3) | (P2-3) |
| 5 | First plan activated at the speed test | True; plan validity starts then (customer-java `InternetActivationService.java:255`) | — |
| 6 | Recharge screen states N from a gateway constant (2 for live groups) | True (`Technician-App/.../FinalStepScreens.kt:976-1047`; GW `InstallDetails.java:156-158`) | — |
| 7 | Groups and what they pay | Consistent with code read (BS CreatePlanService.java:62-65) | — |
| 8 | Customer access created BLOCKED with no entitlement end; first plan's confirmation dropped; no consumer | True (`csp-customer-access-service/.../InboundEventProcessingServiceImpl.java:83-109, 456-463`) | — |
| 9 | "Connect to the Wi-Fi" matches the name only | True | — |
| 10 | Chat banner reads "internet on" at VERIFY_HAPPY_CODE | True during the booking rail; after install the app switches to a renewal rail and the banner comes from the customer backend | folder (lead P3-1) |
| 11 | Almost every screen is a booking chat message; replies are booking-stage; call requests reach nobody | Call requests true (BS BookingControllerV2.java:343-346; only an `insert` exists). The rest is false after install | folder (lead P3-1) |
| 12 | Core §8 lists no service or complaint hand-off; welcome nudges at days 3, 7, 25 and an IVR welcome call | The omission is the fault (lead P3-1). The nudges are mostly false (lead P3-2) | folder |
| 13 | Connection Lifecycle refuses a customer cancel once ACTIVE | True | — |
| 14 | Unbound reading → REQUESTED → DEACTIVATED, no refund | Not re-traced this round; consistent with the folder's issue reference | — |
| 15 | Netbox emits a public Wiom Net signal | From a global file, not the folder | out of scope |

Solver-side notes (not counted): none material. The solver honestly marked "which chat intents exist after install"
as an implementation question, but built its recommendation on there being none.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 2 | 2 | 1 |

- Q1: the customer's interface after install (renewal-mode chat, Manage menu, call button, complaint intake) is
  missing, so "no actor or interface handles a post-install fault" is wrong.
- Q2: the completion, auto-verify, plan-start and access-record facts are right. The welcome-nudge cause is wrong.
- Q4: right in the main; the welcome timers are wrong, and the complaint flow's gates (which read the plan's state)
  are missing.
- Q10: the solver chose to build a new post-install fault hand-off (option C) where one exists. It also rejected a
  chat-side fix as needing "a truth the system doesn't hold", though the chat already answers plan status and dates.

### Leads

| # | Question | File | Section | What the folder says or lacks | What the code shows | Code location | What I searched | Severity | Why it does or doesn't change the design |
|---|---|---|---|---|---|---|---|---|---|
| P3-1 | Q1, Q10 (also Q4) | `00-core.md` and `01-actions.md` | Core §8 hand-offs (no service or complaint row); actions Customer intro ("after the booking fee, almost every screen is a chat message … the app reads only the booking's status…") and "read the chat banner" | No hand-off from install to the service or complaint path, and no description of what the customer app becomes after install. The banner is described only from the booking install marker | Once the customer is INSTALLED (or the marker reads VERIFY_HAPPY_CODE), the app stays in the chat but switches it to a renewal rail. That rail loads the active plan, the customer status and the Wi-Fi details. The banner is then read from the customer backend's status: any unknown value or failed load shows "Live", and the banner shows the SSID. A Manage menu offers change net name or password, Help (a phone number) and router return. The chat's `internetIssue` intent ("net nahi chal raha", "wifi connect nahi ho raha") maps to COMPLAINT_INTAKE_START for active and expired customers. That flow runs gates (plan active, open ticket, recent ticket, router ping) and then creates a ticket through tickets-service, which goes to Kapture and on to `csp-support-resolution-service`. `checkStatus` answers plan start, expiry and days left. There is also a silent trap: when the customer-state lookup fails or returns UNKNOWN, the booking rail sees INSTALLATION_COMPLETED and returns success with **no reply** | CustomerApp-KOTLIN `app/.../AppViewModel.kt:335`, `ChatViewModel.kt:272, 516, 621, 705-712, 1143-1178, 2287-2400`, `ManageScreen.kt` ~190-255, `ChatScreen.kt:304, 696-698`; BS `config/workflow/CustomerStateIntentWorkflowMapping.java:55, 76, 98`; BS `service/enhancedchat/WorkflowDispatchService.java:60-135, 255-268`; BS `ComplaintGateOrchestrationService.java`; BS `ComplaintCallbackController.java:24-58`; BS `TicketClient.java:17-42`; `msg-intent-classifier/app/prompts/system_prompt.txt:65`; BS `CustomerWorkflowRoutingService.java:173, 213-256` | Folder: "complaint", "ticket", "support", "help", "after install", "renewal", "banner", "service" in core, actions, lifecycles, steps 7 and 8, terminology. Only the CSP-side "complaint" and service tasks named in step 3 §5 precedent | major | The solver concluded "no post-install channel" and recommended building a new fault path from the customer app to the installing CSP (option C), plus a plan card. Code already has a complaint intake with a router ping and ticket creation, a plan-status answer in chat, and a banner that defaults to "Live". The design question becomes why that path fails this customer (gates, the silent no-reply trap, the "Live" default), not whether to create one. It borders on critical: the folder's silence steered the recommendation into duplicating an existing system |
| P3-2 | Q2, Q4 | `steps/07-handshake-and-completion.md` | §3 "What the customer hears next"; core §8 "Welcome journey" row | "Timed nudges from the customer backend at days 3, 7 and 25, and an IVR welcome call" | The booking service publishes T3/T7/T25 on a verified Handshake and the customer backend schedules them. The T3 and T25 sends are commented out, and T7 only uploads usage data to CleverTap. The IVR "welcome call" is a staff outbound call list built from the installed-stage event, which the booking service publishes even when the code does not match | `customer-java/src/main/java/com/wiom/service/processor/CustomerEventT3Processor.java:81-87`; `CustomerEventT25Processor.java:57`; `CustomerEventT7Processor.java:115`; `ivr-service/.../CustomerInstallationUpdateListener.java:52`; BS `BookingService.java:737-739, 787-803` | Folder: "nudge", "welcome", "IVR" in core, actions, step 7 | minor | The solver cited the nudges as something customers receive and as a timer to re-anchor. They reach no one, so that part of the design is moot. Nothing else rests on it |

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 | Critical | Major | Minor |
|---|---|---|---|---|---|---|---|
| P1 | 2 | 2 | 1 | 2 | 0 | 1 (P1-1) | 6 |
| P2 | 1 | 1 | 2 | 2 | 0 | 1 (P2-1) | 2 |
| P3 | 1 | 2 | 2 | 1 | 0 | 1 (P3-1) | 1 |
| **Total** | | | | | **0** | **3** | **9** |

Critical and major leads:
- **P1-1 (major):** the folder says every failure after acceptance counts against the CSP in Quality OS. Code counts
  only attributable reasons, and only when a Technician was assigned.
- **P2-1 (major):** the folder names the Technician as a second writer of the Wi-Fi password; there is none. It also
  omits that the customer's credentials go to the Netbox by an unacknowledged push, repeated at first-plan activation,
  and that "Netbox ready" is sent regardless.
- **P3-1 (major):** the folder omits the customer's post-install interface: the renewal-mode chat with a
  customer-backend banner that defaults to "Live", plan status in chat, and an `internetIssue` complaint intake that
  creates tickets. It also omits a silent no-reply trap. The solver designed a duplicate fault path.

**Pass rule:** no critical leads, but 3 major leads, more than the 1 allowed. **The round does not pass** (lint not
checked here; the orchestrator checks it).
