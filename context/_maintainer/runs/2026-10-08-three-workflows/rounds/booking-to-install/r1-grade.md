# Booking to Install · round 1 grade

Grader: Opus. Folder: `context/02-workflow-context/booking-to-install/` (core, actions, lifecycles, terminology,
`steps/`). Ground truth: code and config under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (paths
below are relative to it). Lead format: `question | file | section | what the folder says or lacks | what the code
shows | code location | what I searched | severity | why it does or doesn't change the design`.

---

## P1 · Customer: "choose another day" fixed a day I never agreed to

### Facts checked

| Solver's fact (folder source) | Code | Verdict |
|---|---|---|
| Chat card with confirm and "choose another date" exists only on the legacy CSP-proposed path (actions §Customer; step 1 §3) | Chat buttons are server-driven (`CustomerApp-KOTLIN/.../chat/viewmodel/ChatViewModel.kt:1814`); `selectOtherSlot` opens the slot-selection page (`:1985-1988`) | Right |
| "Choose another date" is the same accept with the customer's date; TAS stores it and anchors the deadline without asking the CSP (actions §Customer; step 4 §2) | The page needs a tile tap, then `PUT Booking/{mobile}/slots/accept` with the picked date (`feature/installation/.../SlotSelectionViewModel.kt:90-97`); booking service forwards the date to TAS (`booking-service-java/.../SlotConfirmationHandler.java:384`); TAS checks only for null and stores it (`csp-tas-service/.../InboundEventProcessingServiceImpl.java:692,709`; `CandidateWorkflowServiceImpl.java:1182,1194`) | Right as far as it goes, but see lead P1-1: the dates the page offers are not a free choice |
| Confirm sends the date stored on the phone (actions §Customer) | `ChatViewModel.kt:2215-2220` reads `getSavedBookingData()?.slotDetails?.slotStartTime` from local storage | Right |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED has no status guard (lifecycles, Booking status) | `SlotConfirmationHandler.java:60-235` checks no status; groups G/J2–J5 (and I/I1) go to 28 instead (`:127`) | Right |
| Breach at end of proposed day moves the booking's stored date one day and sends a breach message; TAS's date not moved (lifecycles; step 4 §3) | `PartnerDelayedService.java:124,128-131,139-143` (status 23, `PROPOSED_INSTALLATION_DATE` = next day, `DELAY_SLOT_BREACHED_PARTNER_CONFIRMED_CUSTOMER_NOT`); nothing to TAS; 21:00 IST (`handshake-config.yml:10`) | Right |
| Automatic re-dates at most 2, 16:00 cutoff; CSP one change within 3 days (step 4 §2, §4; actions §CSP owner) | `csp-tas-service/src/main/resources/application.yml:354,360,378`; window tomorrow..current slot date + 3 (`CandidateWorkflowServiceImpl.java:966-967`) | Right (see lead P1-3 on who is told) |
| CSP proposes only today or tomorrow, fixed noon (actions §CSP owner; step 4 §4) | `wiom-csp-app/.../SlotProposalSheet.kt:126-139`; `HomeViewModel.kt:1804` sends `"12:00"` | Right |
| Customer-reschedule transition has no caller; auto-confirm a no-op (lifecycles, Install task; step 4 §3) | `customerReschedule` called only from a test; no customer-app reschedule call; booking `PUT /slots/change` exists but the app never calls it (`SlotController.java:58-65`) | Right |
| "Unavailable date" cancel reason opens a dialog that only closes (actions §Customer) | `CancelBookingReasonScreen.kt:106,138-145` | Partly wrong, lead P1-2 |
| Nobody works callback or cancel-call requests; Wiom Hub cannot change a date (lifecycles; actions §Wiom Ops) | `wiom-hub` route and menu commented out (`ExternalModuleRoutes.tsx:58,302-303`; `Menus.tsx:891`); `ChangeSlotDialog.tsx` unreachable | Right |
| Refunds: customer cancel at a serviceable location full; Wiom-side cancel keeps ₹15; app warns "₹X will not be refunded" (step 8; actions §Customer) | `CancelBookingService.java:186-262` full refund; `BookingService.java:1623,1631-1633` ₹15 unless 3 days past; warning `ChatStrings.kt:349` "If you cancel this booking, ₹%d won't be refunded…" | Right |
| 14-day cap from first booking payment cancels even an install under way (step 8; lifecycles, Measures and clocks) | `BookingLifecycleService.java:716-745`: skipped at NETBOX_CONFIGURED or later; deferral only for `WORK_UNDER_WAY`, which nothing writes (`BookingLifecycleState.java:74-76`) | Right, as the folder words it ("below NETBOX_CONFIGURED") |
| Install deadline 72 h from end of slot day (lifecycles, Measures and clocks) | `application.yml:436`; `CandidateWorkflowServiceImpl.java:2852-2853` | Right |

### Leads

**P1-1** · Q2 (also Q1, Q10) | `01-actions.md`; `steps/04-slot.md` | actions §Customer row "Customer app: choose another date"; step 4 §2 business branch "The customer picks a different date"; step 4 §4 levers; core §7.5 | The folder presents "choose another date" as a real choice ("the same accept with the customer's date"; "The customer can pick another day, which becomes the task's date"). It does not say which dates the legacy date page offers, and step 4 §4 has no lever for it | The legacy page's date list runs from the CSP's proposed date to today + partner-planning days + buffer days. Config is 0 + 1, so the last date offered is tomorrow. When the proposed date is past that limit, only the proposed date is offered. The CSP can propose only today or tomorrow, so a "tomorrow" proposal yields a single tile, the proposed date, and a "today" proposal yields today and tomorrow. The button reads "Choose {day} {month}". The customer cannot pick a later day. No deployment artifact overrides the config | `booking-service-java/src/main/java/com/wiom/service/impl/SlotService.java:700-704`; `.../util/SlotUtil.java:41-58`; `src/main/resources/booking-configuration.yml:51,54`; `CustomerApp-KOTLIN/feature/installation/.../SlotSelectionScreen.kt:116,141`; `.../strings/InstallationStrings.kt:309,489` | Searched actions (Customer, CSP owner), step 4 (all sections), step 2 §3, lifecycles (Booking status, Install task, Measures and clocks) and the terminology file for "available", "dates offered", "planning", "buffer", "another date" | **critical** | This is the most direct cause of the reported behaviour: "choose another day" can only confirm the day the CSP proposed, or tomorrow. None of the solver's four Q2 mechanisms is this one, and its recommended option B ("to a date the server offers") would reuse the same two-day window unchanged. The real lever is a config value, so a cheap intervention point is missing from the folder |

**P1-2** · Q1 | `01-actions.md` | §Customer row "Customer app: cancel the booking" | "An unavailable date to a dialog that only closes" | The `not_available_on_date` dialog has two buttons. "Choose new date/time" only closes it. "Cancel booking" cancels **without** the "₹X won't be refunded" warning that other reasons show. When `hideCancelPopup` is set, tapping the reason does nothing | `CustomerApp-KOTLIN/feature/chat/.../ui/CancelBookingReasonScreen.kt:106,138-145,166` | Searched actions §Customer and step 8 §2–3 for "unavailable", "dialog", "warn" | minor | The design survives: there is still no customer re-pick. The refund warning is shown less often than the folder implies |

**P1-3** · Q4 (also Q2) | `steps/04-slot.md`; `01-actions.md` | step 4 §2 main-path diagram (CSP changes the date); actions §CSP owner "change the date"; step 4 §2 branch "A past date…" | Says only that the booking service gets the new date, and that a past date is moved on automatically. It does not say whether the customer is told | A CSP date change, and an auto re-date on a new task created off an earlier one, send the customer an `INSTALLATION_DATE_CHANGED` chat message with the new date (kill switch, default on). The auto re-date that runs when the customer's own confirmation lands (a same-day date after the 16:00 cutoff, or a past one) moves TAS's date to tomorrow **silently**. The customer's confirmation still states the date they accepted | `csp-tas-service/.../CandidateWorkflowServiceImpl.java:1014-1025,3244-3280`; `booking-service-java/.../SlotService.java:464-488`; `booking-configuration.yml:60` | Searched step 4 §2–3, actions §CSP owner and §Customer, lifecycles Install task, for "told", "message", "re-date", "auto" | minor | It sharpens the solver's mechanism 3 and partly pre-exists its option C (a "date changed" message already exists). The one-date-owner design still stands |

No other folder faults found for P1. The solver's "nobody home → CSP failure → reroute" chain, the refund facts and the hazards it cited match code.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 0 | 2 | 1 |

Q2 is 0 because the folder's account of "choose another date" points away from the actual cause (P1-1). Q10 is 1
because the cheapest place to intervene, the date window config, is not in the folder's levers.

---

## P2 · Admin: red card, task handed to a teammate, no safe next move

### Facts checked

| Solver's fact (folder source) | Code | Verdict |
|---|---|---|
| Admin has every owner action; no record names the Admin (actions §Admin) | TAS records the CSP id as actor, not the user (`csp-tas-service/.../CandidateWorkflowServiceImpl.java:1617-1618`; `CandidateCommandController.java:126`) | Right |
| Opening a booking moves nothing; card shows area, address, date (actions §CSP owner "open a new booking") | Opening calls the detail, the team list, the task's Updates list and an attention ack that moves only a seen-counter (`wiom-csp-app/core/data/.../CachingTaskRepository.kt:659-672`) | No state moves: right. What the actor sees: incomplete for an assigned task, lead P2-2 |
| Change allowed from TECHNICIAN_ASSIGNED on, even mid-install, state kept; list = all active members; card updates before the server answers (actions §CSP owner; lifecycles, Install task; step 5) | `CandidateWorkflowServiceImpl.java:1588-1616` (`enforceNotTerminal`, same-state move logged TECHNICIAN_CHANGED); `csp-gateway-service/.../HomeFacadeService.java:219-223`; optimistic card `HomeViewModel.kt:1900-1928` | Right, but the sheet's default selection is missing, lead P2-3 |
| On-site steps only for the person named; self-assignment makes the owner the doer (actions §CSP owner "do the install itself"; step 5) | App hides start or resume for a non-assignee (`InstallDrilldownContent.kt:307-316`). TAS limits on-site steps to the assignee only for Technician-role callers (`CorrelationFilter.java:75-81`) | Right for the app |
| Install badge: four timers, never reset, OVERDUE never written (lifecycles, Install badge; Measures and clocks) | Timers 1h/1h/2h/4h (`csp-tas-service/src/main/resources/application.yml:393-397`); the fourth is the Handshake-code timer at AWAITING_CUSTOMER_OTP; only setter `AttentionServiceImpl.java:111` | Right at TAS, but not what the card shows, lead P2-1 |
| Breach at 21:00 with no arrival; customer gets a breach message **with a new promised date**; CSP told nothing (step 5 §2; lifecycles, Customer booking state) | `PartnerDelayedService.java:227-256`: status 29, message `DELAY_SLOT_BREACHED_ROHIT_ASSIGNED_NOT_ARRIVED` with customer name, Technician name and number and the **original** confirmed date; cancel popup hidden; nothing to the CSP | Partly wrong, lead P2-4 |
| Install deadline 72h, only before the connection-info step; cancels, reports failure, reroutes; **a cancelled install leaves the CSP's list** (lifecycles; step 8 §3) | Deadline right (`CandidateWorkflowServiceImpl.java:2921-2940`; `application.yml:436`). Final installs stay on Home as a greyed card for 30 days, reading "सिस्टम द्वारा बुकिंग कैंसल कर दी गई" (`TasParameters.java:75`; `TaskCard.kt:492-496`) | Partly wrong, lead P2-5 |
| Handshake lockout after 3 wrong codes, no app resend; RATING_PENDING no timer, shown as complete (step 7) | `InstallationParameters.java:160`; `OtpServiceImpl.java:103-104,270-279`; `otp/resend` declared, never called; card "Installation done", banner "Installation Completed" with no button (`InstallDrilldownContent.kt:179-182`) | Right |
| Moves with reason and actor visible in Wiom Hub's Installation Journey via an unauthenticated route (actions §Wiom Ops) | `wiom-hub/src/api/csp-gateway-service.ts:586-650` → `/public/installation/by-mobile` (`CustomerLookupController.java:13-30`; `public-endpoints.yml:128`) | Right; but "only there" was the solver's inference from a folder omission, lead P2-2 |
| Reassignment sends the booking service a Technician-assigned message; customer told the name (lifecycles; step 5 §2) | `BookingInstallationEventBridge.java:87-96`; `BookingLifecycleService.java:449-466` sends TECHNICIAN_ASSIGNED or TECHNICIAN_CHANGED with name and number | Right |
| Delay messages from the 48-hour window cannot see a Technician (core §7.9) | Not re-checked this round | Unchecked |

### Leads

**P2-1** · Q2 (also Q1, Q10) | `02-lifecycles.md`; `steps/05-technician-and-arrival.md` | lifecycles §Install badge ("OVERDUE: Nothing writes it for installs"; "nothing resets it to NORMAL"); step 5 §3 "Badges"; actions §CSP owner "open a new booking" | The folder explains card urgency only through TAS's badge: URGENT from four timers, OVERDUE never written. It does not say which colour the CSP sees, or that anything else decides it | **Red is OVERDUE, and the CSP gateway writes it at read time.** The gateway passes TAS's value through, but turns NORMAL into `overdue` once the task's deadline (end of the slot day, 23:59:59 IST) has passed. URGENT stays amber for good. So a red card means the slot day ended and no badge timer had fired. On a red card whose 72-hour deadline is still ahead, the status line is a red countdown: "{n} दिन में टिकट हटा दिया जाएगा" / "Ticket will be removed in {n} days" (or hours or minutes). Otherwise it shows the state's reason line in red. For a task assigned to a teammate, the line is `task.install.<state>`, e.g. "Wait for installation day" at TECHNICIAN_ASSIGNED even after that day has passed. At ARRIVED_AT_SITE a literal "{name} इंस्टॉलेशन शुरू कर रहे" shows, because the name is never substituted | `csp-gateway-service/.../feed/service/HomeFeedService.java:670-686,513-521`; `csp-tas-service/.../CandidateWorkflowServiceImpl.java:139-141,812`; `wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:246-252,425-460,513-530`; `app/src/main/assets/home_labels_hi_en.json:1794-1809` | Searched lifecycles (Install badge, Install task, Measures and clocks), actions §CSP owner, steps 3, 5 and 6, and core §7 for "red", "overdue", "colour", "countdown", "removed", "gateway" | **critical** | The solver's Q2 ("the red colour carries no current fact… can be red from an assignment reminder that fired before the hand-over") and its first recommendation, A ("retire the latched badge"), rest on the folder's account. In code, red is a specific current fact (the slot day passed with no arrival) and usually comes with a countdown to the task being taken away. The Admin's real risk is the 72-hour removal, which the card already states and the folder never connects to the colour |

**P2-2** · Q1 (also Q2, Q10) | `01-actions.md` | §CSP owner: rows "open a new booking", "assign or change the Technician"; §Admin | The only "open" row covers a **new** booking ("Area, address and the customer's date"). Nothing describes what an owner or Admin sees on opening an install already assigned to someone else. The folder names the Installation Journey (Wiom Hub) as where a task's moves can be seen, and says nothing of a CSP-side history | The CSP app's install detail shows: a state banner (TECHNICIAN_ASSIGNED: "टेक्निशियन तय हो गया / स्लॉट वाले दिन का इंतज़ार"; ARRIVED_AT_SITE: "Team arrived"; FEE_COLLECTION_PENDING and AWAITING_CUSTOMER_OTP: "Installation in progress / {name} is working on it"); an "अपडेट" / "Updates" timeline from TAS (`install/candidates/{id}/timeline`, e.g. "{0} is working on this", "Technician reached site", "Fee Pending — Waiting for security fee payment"); and the assignee's name with "बदलें" / "Change" and a call-the-Technician button. A non-assignee gets **no start or resume button**. Gaps: the timeline is built from the attention log, fills the Technician name with the **current** assignee even on older rows, ignores the actor field, and has no entry for the overdue colour | `wiom-csp-app/feature/home/.../drilldowns/install/InstallDrilldownContent.kt:82,307-316,575-621,693-800`; `InstallStateBanner.kt:281-345`; `feature/home/.../viewmodel/HomeViewModel.kt:4991,5098-5124`; `csp-gateway-service/src/main/resources/application.yml:34-36`; `csp-tas-service/.../api/CandidateTimelineController.java`; `CandidateTimelineQueryServiceImpl.java:121`; `src/main/resources/i18n/install-timeline-messages.properties` | Searched actions (all actors), core §2 and §7.10, step 5 and the terminology file for "history", "timeline", "updates", "detail", "drilldown", "who", "call the Technician" | major | The solver's two highest-ranked options (A: show the current step, who moved it and when; B: make open read-only and show the assignee) largely exist already, and the Admin can call the teammate from the detail. The design needs to target the real gaps instead: actor attribution, the stale name, no customer-side view, no on-site step |

**P2-3** · Q1 (also Q2) | `01-actions.md`; `steps/05-technician-and-arrival.md` | actions §CSP owner "assign or change the Technician"; step 5 §2 business branch "The CSP changes the Technician" | The folder lists the members offered and the optimistic card. It does not say which row is selected when the sheet opens | The Change sheet ("इंस्टॉलेशन कौन करेगा?" / "Who will do the installation?") opens with **self pre-selected** (`preferSelf` defaults true, and Change passes no current-assignee pre-selection). Its single button is "टीम को भेजें" / "Send to team". Tapping Change and then the button without choosing a row assigns the Admin themself, and the card at once reads "आज लगाना है" (scheduled today), whatever the slot | `wiom-csp-app/feature/home/.../ui/TaskDrilldownScreen.kt:931-939,1271-1285`; `.../drilldowns/install/ExecutorAssignmentSheet.kt:54-89`; `app/src/main/assets/install_labels_v1.4_hi_en.json:302-305,730-733`; `HomeViewModel.kt:1900-1928` | Searched actions §CSP owner, §Admin and step 5 for "default", "pre-selected", "self", "sheet" | major | This is exactly the Admin's fear, and the folder lets the solver answer "False for opening… true only if the Admin picks themself". In code, the default path through the sheet makes the Admin the doer. It changes option B (the sheet's default, not just its wording, is the fix point) |

**P2-4** · Q4 (also Q2) | `steps/05-technician-and-arrival.md`; `02-lifecycles.md` | step 5 §2 business branch "The date passes… with no arrival… the customer gets a breach message and a new promised date"; lifecycles §Customer booking state, row → BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED ("As above" = "A breach message with a new promised date") | Says the customer is told a new promised date when the Technician did not arrive | At 21:00 the no-arrival breach sends `DELAY_SLOT_BREACHED_ROHIT_ASSIGNED_NOT_ARRIVED` with the customer's name, the Technician's name and number, and the **original** confirmed date, with the cancel popup hidden. No new date is computed or sent, and the lifecycle breach handler itself sends no message. (The proposed-date breach in P1 does move the date one day.) | `booking-service-java/src/main/java/com/wiom/service/impl/PartnerDelayedService.java:227-256`; `BookingLifecycleService.java` `onPromisedDateBreached` | Searched step 5 §2–3, step 4 §2–3, lifecycles (Booking status, Customer booking state) for "promised", "new date", "breach message" | major | The solver's option C ("the booking service's breach and delay messages carry TAS's date… the new promised date it invents") and its shared root with P1 rest on this. For the no-arrival case there is no second date. The customer holds the Technician's number instead, which changes what "the customer believes" and what the Admin needs to know |

**P2-5** · Q1 | `steps/08-cancellation-and-refund.md` | §3 "What the CSP is told" ("A cancelled install leaves the CSP app's list") | Says a cancelled install disappears from the CSP app | A final install stays on Home as a greyed card for 30 days, reading "सिस्टम द्वारा बुकिंग कैंसल कर दी गई" (cancelled by the system). The detail subtitle says work "had not started by installation day", although the trigger is the connection-info step not done by slot day + 72h | `csp-tas-service/.../TasParameters.java:75`; `wiom-csp-app/.../ui/feed/TaskCard.kt:492-496` | Searched step 8 §3, step 5 and actions §CSP owner for "leaves", "list", "cancelled" | minor | It corrects the solver's inference "if the card is still there the deadline may not have passed", and part of option A's "say so rather than vanish" already exists. The overall design survives |

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 0 | 2 | 1 |

Q2 is 0: the folder's badge account misled the explanation of the red card (P2-1). Q1 is 1: the screen the Admin
is actually on, and the sheet's default, are missing (P2-2, P2-3). Q10 is 1: the intervention points named by the
folder (the badge) are not the ones in play.

---

## P3 · Technician: the customer says they paid, the screen still waits

### Facts checked

| Solver's fact (folder source) | Code | Verdict |
|---|---|---|
| Technician's app polls every 10 s with no limit until Install deposit: PAID (actions §Technician) | `Technician-App/feature/installation/.../viewmodel/InstallationViewModelNew.kt:757-780` ("No cap on total duration"; fetch errors swallowed) | Right |
| "₹300 security fee" card is app copy; ₹300 before arrival fixed; server amount (₹300 fallback) after Aadhaar (actions §Technician; step 6 §3) | `PaymentChecklistScreen.kt:298-321`; `PaygAcceptanceScreen.kt:139-175`; `PaygSystemInfoScreen.kt:66` | Right |
| Technician's app has no decline, failure report, cancel or reassignment (actions §Technician intro) | No install decline, report or cancel API; the only "report-unable" is for netbox recovery (`NbrecApiService.kt:30`) | Right, but the screen's own affordances are missing, lead P3-1 |
| Customer app takes success from the payment system's check and never re-reads the booking; shows failed when unknown; amount is the phone's copy, 0 when missing (actions §Customer) | Polls `checkPaymentStatus` every 5 s, 30 s, then pending or failed (`InstallationViewModel.kt:263-291`; `SecurityDepositProcessingScreen.kt:56-75`); amount `getSavedBookingData()?.sdAmount ?: 0` (`ChatViewModel.kt:1991-1992`) | Mostly right; lead P3-2 |
| Fee-paid message matched only to a PENDING_INSTALL connection; a payment before the CSP's first action never reaches TAS (actions §Technician; lifecycles, Install deposit) | `csp-tas-service/.../SuccessfulPaymentEventListener.java:150-159` drops it when no PENDING_INSTALL connection is found; a payment after acceptance but before Aadhaar is kept (`InboundEventProcessingServiceImpl.java:883-908`; `StepSubmissionServiceImpl.java:208-221`) | Right |
| One-way messages sent once, failures only logged (core §7.2) | `booking-service-java/.../SdPaymentService.java:157-165` publishes once; `QueueConsumerService.java:206-208` swallows failures; no booking→TAS reconciliation | Right |
| Setup refused until PAID; failure reports refused once paid (step 6 §3) | Setup: `InstallationGuards.java:134-138`. Failure report: blocked by task state from INSTALLATION_IN_PROGRESS_POST_FEE on (`CandidateState.java:99-103`; `InstallationGuards.java:118-130`), allowed at FEE_COLLECTION_PENDING | Right for this case; lead P3-3 |
| Groups and the code default (step 1 §3; terminology) | App default `J5N` (`CustomerApp-KOTLIN/core/data/.../ab/Experiments.kt:363`); J3 (and J2) stamped PAID by TAS (`CustomerScheduledGroups.java:38`); J-group deposits refused (`SdPaymentService.java:89-94`); J4/J5 deposit-key payments rerouted to the installation payment (`QueueConsumerService.java:281-302`) | Right |
| Account creation needs INSTALLATION_PAYMENT_RECEIVED exactly (lifecycles, Booking status) | Not re-checked; consistent with `SdPaymentService.java:98` writing that value | Not contradicted |
| Unpaid: CSP can report failure, else the 72 h deadline cancels (step 6 §2) | `CandidateWorkflowServiceImpl.java:2926-2955`: skips only once connection info is done; no deposit check, so a paid-but-unheard task is cancelled and rerouted | Right |
| Badge URGENT 2 h after arrival with fee unpaid (step 6 §3) | `CandidateWorkflowServiceImpl.java:1702-1705,2709-2722`; `application.yml:397` | Right |
| Wiom Hub cannot move a booking or task (actions §Wiom Ops) | Consistent with P1 and P2 checks | Right |

### Leads

**P3-1** · Q1 (also Q2) | `01-actions.md` | §Technician intro and row "Technician's app: wait for the customer's payment" ("What the actor sees next: Waiting…") | The folder says only "Waiting" and that the app has no escape. It omits what the wait screen actually offers | The wait screen's title is "Ask {name} ji to pay through the Wiom app", with a stepper spinning on "Make payment". It has a "मदद / Help" button that dials the partner Trustline (7836811111), and an X that asks "Setup is still in progress! Do you still want to stop it?" "Yes, stop setup" only leaves the wizard on the phone (resumable) and logs an analytics "failure" event; nothing reaches the server. The CSP app's copy has the same Help and X, with a group-specific title (e.g. J4: "…to recharge in the Wiom app"; J3: "The customer has already paid") | `Technician-App/feature/installation/.../ui/screens/PaymentChecklistScreen.kt:106-164`; `.../ui/components/LightTopBar.kt:60-93`; `core/common/.../WiomConstants.kt:3`; `InstallationNavGraph.kt:669-687`; `InstallationViewModelNew.kt:88-96`; `wiom-csp-app/.../PaymentChecklistScreen.kt` | Searched actions §Technician and §CSP owner "do the install itself", step 6 §2–3 and core §2 for "help", "support", "Trustline", "call", "stop", "exit" | minor | The solver's "there is nobody the Technician can usefully call" overstates the folder. A human channel exists today, though nothing in code shows it can release the task. The recommended design (a system check with definite outcomes and an end) survives, but its Q7 burden should count the Trustline calls it removes |

**P3-2** · Q2 | `01-actions.md` | §Customer rows "pay the booking fee" and "pay the deposit or install-day payment" ("Success comes from the payment system's check") | Success is always the payment system's check | When the Juspay SDK on the phone returns "charged", the app shows "Payment successful!" / "भुगतान सफल हुआ!" with "Amount: ₹{amount}" after 3 s, with **no server check**. Separately, the server sends a chat message (`SECURITY_DEPOSIT_PAYMENT_COMPLETED[_I/_H]`) only once the booking service records the payment | `CustomerApp-KOTLIN/.../InstallationViewModel.kt:263-291`; `SecurityDepositSuccessScreen`; `booking-service-java/.../SdPaymentService.java:174-189` | Searched actions §Customer and step 6 §2 for "success", "SDK", "charged" | minor | It strengthens the solver's mechanism 1 and option C (show "paid" only once the booking records it). It also gives the design a sharper signal: a server chat message exists that the customer could be pointed to as the real "paid" |

**P3-3** · Q2 | `steps/06-on-site-install.md` | §3 "No payment, no setup… decline and failure reports are refused from then on" | Ties the failure-report block to the deposit reading PAID | The block depends on task state, not on the deposit: refused from INSTALLATION_IN_PROGRESS_POST_FEE on, allowed at FEE_COLLECTION_PENDING and earlier, even when the deposit already reads PAID (pre-paid before Aadhaar) | `csp-tas-service/.../CandidateState.java:99-103`; `InstallationGuards.java:118-130` | Searched step 6 §3, step 8 and lifecycles Install task for "refused", "once the deposit" | minor | Same answer for this case (the CSP can still report failure at FEE_COLLECTION_PENDING). The design's "exit from the wait" is unaffected |

**Out of scope, noted for the author:** TAS writes its "already handled" record before it looks up the connection,
and treats a failed Connection Lifecycle lookup as "no connection". A transient failure therefore drops a real
payment, and a redelivery is dropped too (`SuccessfulPaymentEventListener.java:119`;
`RabbitMessageIdempotencyService.java:36`; `ConnectionLifecycleClient.java:104-110`). This is failure handling, so out
of scope under the rubric. It is one more source of "paid but waiting" behind the solver's assumption. TAS also
exposes `POST /events/install/customer-security-fee-paid`, which no code calls: an existing re-send point for a
design like option B.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 2 | 3 | 3 |

---

## Summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 2 | 0 | 2 | 1 |
| P2 | 1 | 0 | 2 | 1 |
| P3 | 2 | 2 | 3 | 3 |

**Leads by severity:** critical 2 (P1-1, P2-1) · major 3 (P2-2, P2-3, P2-4) · minor 6 (P1-2, P1-3, P2-5, P3-1, P3-2,
P3-3).

**Pass rule:** fails. There are 2 critical leads and 3 major leads (the rule allows 0 critical and at most 1 major).
The lint condition is left to the orchestrator.

**Pattern for the author:** every critical and major lead is a fact about what an app **shows or offers** that the
folder states from the server side, or does not state at all: the dates the legacy date page offers, what makes
a CSP card red, the install detail screen, the sheet's default selection, and what the breach message carries. The
server-side lifecycles held up well under checking.
