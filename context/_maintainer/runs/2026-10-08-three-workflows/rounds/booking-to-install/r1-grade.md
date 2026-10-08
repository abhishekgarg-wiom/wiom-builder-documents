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

_(in progress)_

---

## P3 · Technician: the customer says they paid, the screen still waits

_(pending)_
