# Interfaces — address-to-install — CSP app (`wiom-csp-app`, development snapshot), reader 1

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/csp-app.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: CSP app — CSP Home — task feed
- **Reached from:** app launch / bottom of nav stack; no role gate observed (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:106-109`).
- **Shows, and what decides it:** one `TaskCard` per install task in `state.tasks` (install cards keyed by `taskFamily=="INSTALL"`). Card identity line = type label + customer name or `#<id>` (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt:352-362`); status line is either a P41 slot-propose countdown, a P74 removal countdown, or the server's `reason_display_template` resolved through `WiomLabels` (`TaskCard.kt:411-586`). Accent border colour is server-sent (`accent` field), not derived locally (`TaskCard.kt:238-252`). Attention mark: a count badge while `unseenCount>0`, else a dot while `isCspActionable`, else none (`TaskCard.kt:174-187`).
- **Actions: button → handler → call:** tap card body → `onCardBodyClick(card)` → `HomeViewModel.onCardBodyClick` → navigates to Task Drilldown (`HomeScreen.kt:593-599`, `AppRoutes.taskDrilldown`, `HomeViewModel.kt:4462`). For `INSTALL` tasks in `AWAITING_SLOT_PROPOSAL`/`NEEDS_RESCHEDULING` or `SLOT_CONFIRMED`/`AWAITING_TECHNICIAN_ASSIGNMENT`, the server's `ACTION_SHEET` CTA mode opens the Slot Proposal Sheet or Executor Assignment Sheet directly from Home, bypassing the drilldown (`HomeScreen.kt:1114-1131`, `ActionSheetRouter` at `HomeScreen.kt:1219-1266`). A customer-scheduled booking that hasn't been accepted is dismissed back to the card tap instead of opening the executor sheet (`HomeScreen.kt:1242-1245`, WI-1 §1898).
- **Defaults and ranges:** none specific to install on this screen; task ordering is server-sent (`sort_index`, `HomeScreen.kt:571-584`).
- **Messages:** card type label via `WiomLabels.get(card.typeLabelKey)`; CONNECTION_ACTIVE/RATING_PENDING reason-line correction falls back to `task.install.completed` / `task.install.<state>` when the server sends a stale `executor.*` template (`TaskCard.kt:492-531`).
- **Failure and status screens; polling:** `HomeUiState.Error` shows `EmptyError(onRetry = viewModel::onRetry)` (`HomeScreen.kt:311-315`); `HomeUiState.Loading` shows a shimmer (`HomeScreen.kt:301-310`). No polling observed on this screen; feed refresh is pull-to-refresh (`viewModel::onPullToRefresh`, `HomeScreen.kt:474-477`).
- **Ends as:** action: CSP app: read the home-feed card

### Interface: CSP app — Install Drilldown (full screen)
- **Reached from:** Home task-card tap → `TaskDrilldownScreen` (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:122-242`) renders `InstallDrilldownContent` for `taskFamily=="INSTALL"` once outside the booking-flow latch (`TaskDrilldownScreen.kt:873-995`). Header title = type label + `#<last4ofId>` (`TaskDrilldownScreen.kt:243-264`).
- **Shows, and what decides it:** `InstallStateBanner` (one of ~24 variants keyed by `InstallState`, `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt:216-484`) — colour/icon/title/subtitle per state, overridden when `task.verificationStatus=="PENDING"` (proof banner, `InstallStateBanner.kt:229-230,489-555`) or `rechargeProof.state==CONFIRMED` (`InstallStateBanner.kt:233-245`). Below it: a Timeline card (`StatusTimelineCard`, paginated 5-at-a-time via `task.timelineTotalElements`, `InstallDrilldownContent.kt:697-810`); a Briefing card (`#<id4> · taskFamily`, plus a DOMINANCE commission line, `InstallDrilldownContent.kt:399-440`); a Location card with address, landmark pill, recorded voice note player, and a "लोकेशन" row opening Google Maps by lat/lng or query (`InstallDrilldownContent.kt:459-470,916-1177`) — hidden entirely for a cancelled install (`InstallDrilldownContent.kt:451-470`); a Contact card (masked IVR call, enabled only once `SLOT_CONFIRMED`+, `InstallDrilldownContent.kt:486-512`); a Schedule card (slot date, P74/P41/confirmed-slot deadline precedence at `InstallDrilldownContent.kt:544-572`); an Executor card ("बदलें" always available once assigned, "call team member" hidden once closure states are reached, `InstallDrilldownContent.kt:574-622`).
- **Actions: button → handler → call:** Primary CTA — label and target state-driven (`InstallDrilldownContent.kt:278-349`); dispatch lives in `TaskDrilldownScreen.kt:877-929`: - `AWAITING_SLOT_PROPOSAL`/`NEEDS_RESCHEDULING` → opens Slot Proposal Sheet. - `AWAITING_TECHNICIAN_ASSIGNMENT`/`SLOT_CONFIRMED`/`DELEGATED_OVERDUE` → opens Executor Assignment Sheet (blocked with a toast if an unaccepted customer-scheduled booking, `TaskDrilldownScreen.kt:896-899`). - `SCHEDULED`,`TECHNICIAN_ASSIGNED`,`ARRIVED_AT_SITE`,`IN_PROGRESS`,`INSTALLATION_IN_PROGRESS_PRE_FEE`,`FEE_COLLECTION_PENDING`,`INSTALLATION_IN_PROGRESS_POST_FEE`,`AWAITING_CUSTOMER_OTP`,`RATING_PENDING` → `onStartInstallation(...)` enters/resumes the on-site wizard at `task.completedStep`. - unknown state with `completedStep>0` → same wizard entry (rescue path). Secondary: "बदलें" → re-opens Executor Assignment Sheet; "Call" (customer) → `onIvrCallClick` (masked IVR call, `/ivr-calling/csp/{cspId}/calls`); "Call executor" → `ACTION_DIAL` to `task.executorPhone`, falling back to a toast if blank/unavailable (`TaskDrilldownScreen.kt:951-964`); Exit ("नहीं कर पाएँगे", tertiary below primary, or a kebab item for delegated states) → opens the cancellation reason sheet (see below). Kebab (⋮, always present) carries, for a rollout-cohort customer booking: Help → Support, "दिन बदलें" → `BookingViewModel.requestDateChange()`, "यह काम नहीं करना" (critical) → Booking cancel confirm sheet (`TaskDrilldownScreen.kt:610-676`); for a legacy booking: "दिन बदलें"-cancel menu routed straight to the exit sheet. Proof CTA (Ticket 3A, when `verificationStatus=="PENDING"`): "Claim ₹X" → proof education sheet; REJECTED → photo picker sheet directly; CONFIRMED → "कमाई देखें" → `onViewWallet()` (`TaskDrilldownScreen.kt:977-987`).
- **Defaults and ranges:** none on this screen itself (dates/ranges live in the Slot sheet below).
- **Messages:** `banner.awaiting_csp_acceptance.title`/`.subtitle` (`booking_labels_hi_en.json:174`); `banner.slot_countdown.title` (`install_labels_v1.4_hi_en.json:834`); `banner.install.cancelled_by_upstream` (`install_labels_v1.4_hi_en.json:1298`, states the outcome — "cancelled by the system"); `cta.assign_executor` (`install_labels_v1.4_hi_en.json:278`); `cta.start_installation`/`cta.resume_installation` (`install_labels_v1.4_hi_en.json:310,314`); `booking.cancel_hint` (`booking_labels_hi_en.json:294`); `booking.accept_first` (`booking_labels_hi_en.json:322`, toast — blocks assignment on an unaccepted booking); `toast.installation_completed` (`home_labels_hi_en.json:1046`, states "installation completed" on entering `CONNECTION_ACTIVE`); `exit.link` (`install_labels_v1.4_hi_en.json:334` / `home_labels_hi_en.json:1150`); `overflow.support` (`home_labels_hi_en.json:2`); `proof.cta.claim`/`proof.cta.resubmit` (`home_labels_hi_en.json:2018,2026`).
- **Failure and status screens; polling:** a CTA tap while a post-wizard refresh is in flight is swallowed with a `drilldown.refreshing` toast, not dispatched (`TaskDrilldownScreen.kt:883-890`). `drilldownLoadState is DrilldownLoadState.Loading` gates this; no visible polling loop in this file beyond that flag. Terminal states (`CANCELLED_BY_UPSTREAM`, `CANCELLED_BY_CUSTOMER`, `INSTALLATION_CANCELLED_ONSITE`, `INSTALLATION_EXPIRED`, `DECLINED`, `INSTALLATION_REPORTED_FAILED`, `PLATFORM_TAKEOVER`) render a banner only, no CTA (`InstallDrilldownContent.kt:142-204`, `InstallStateBanner.kt:393-459`); `DECLINED`/`INSTALLATION_REPORTED_FAILED` show the CSP's own stated close reason via `failure_reason` then `reason_code` fallback (`InstallStateBanner.kt:135-145,393-408`).
- **Ends as:** action: CSP app: open an install already assigned

### Interface: CSP app — Slot Proposal Sheet
- **Reached from:** Install drilldown primary CTA in `AWAITING_SLOT_PROPOSAL`/`NEEDS_RESCHEDULING`, or the Home `ACTION_SHEET` shortcut for the same states (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SlotProposalSheet.kt:1-169`).
- **Shows, and what decides it:** a date-only picker restricted to Today or Tomorrow (`SlotProposalSheet.kt:130-143`, comment notes "BE will drive this in future"). No time field — product dropped the time dimension; time is "arranged offline with the customer" (`SlotProposalSheet.kt:42-45`).
- **Actions: button → handler → call:** "समय चुनें" trigger (`maestroId=INSTALL_SLOT_DATE_TRIGGER`) opens a `DatePickerDialog` (`SlotProposalSheet.kt:91-96,126-168`); "जमा करें" submit (`maestroId=INSTALL_SLOT_SUBMIT_BTN`, enabled only once a date is picked) → `onSubmit(slotDate)` → `HomeViewModel.onSlotSubmitted` → `TaskRepository.proposeSlot` → `POST install/candidates/{id}/actions/propose-slot` (`core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:205-209`). Sheet can be dismissed (`onDismissRequest=onDismiss`, drag handle, no explicit confirm-to-close).
- **Defaults and ranges:** date range = today or tomorrow only (`SlotProposalSheet.kt:137-143`); time sent to the legacy backend schema is hardcoded `"12:00"`/`"12:00"` regardless of UI (`feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1800-1804`).
- **Messages:** `slots.title` (`install_labels_v1.4_hi_en.json:658`); `slots.date_placeholder` (`home_labels_hi_en.json:478`); `cta.submit_slots` (`install_labels_v1.4_hi_en.json:274`); on success, `toast.slot_submitted` (`home_labels_hi_en.json:1006`, states "slot submitted"); on failure, `install.toast.slot_failed` (`install_labels_v1.4_hi_en.json:1014`).
- **Failure and status screens; polling:** on `proposeSlot` failure the optimistic card morph is rolled back to the original task and a failure toast shown (`HomeViewModel.kt:1823-1827`); no retry button on the sheet itself (sheet already closed by then — see `onSubmit` closes it before the API call, `SlotProposalSheet.kt:100-107` composes before the result is known). No polling.
- **Ends as:** action: CSP app: propose a date

### Interface: CSP app — Executor Assignment Sheet
- **Reached from:** Install drilldown primary CTA / "बदलें" in `SLOT_CONFIRMED`/`AWAITING_TECHNICIAN_ASSIGNMENT`/`DELEGATED_OVERDUE`, Home `ACTION_SHEET` shortcut for the same states, and the booking-flow Date screen's "टीम चुनें" (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt:1-207`).
- **Shows, and what decides it:** radio list of `installExecutors` (self + roster), 48dp rows; self pre-selected by default unless `preSelectedExecutorId` names another row (just-added teammate) (`ExecutorAssignmentSheet.kt:79-102`). "No technicians" case is not handled here (doc comment at line 50 says it should auto-assign self and skip the sheet, but no such skip logic is in this file — caller always renders the sheet).
- **Actions: button → handler → call:** row tap selects (`ExecutorAssignmentSheet.kt:144-176`); "+ नया मेंबर जोड़ें" (shown only if `onAddTechnicianClick` passed) dismisses this sheet and asks the parent to open the Add-Technician sheet (`ExecutorAssignmentSheet.kt:181-188`, `TaskDrilldownScreen.kt:1289-1292`); primary CTA (`cta.assign` default, `maestroId=INSTALL_EXECUTOR_ASSIGN_BTN`, always enabled) → `onAssign(selected)` → `HomeViewModel.onExecutorAssigned` → optimistic morph + (not shown calling an endpoint directly in this file — morph only, see note) tracked as `Events.TECHNICIAN_ASSIGNED` (`HomeViewModel.kt:1864-1930`). Booking flow re-labels title/CTA to `booking.team_selection.title` / `booking.assign_team_cta` (`TaskDrilldownScreen.kt:1286-1288`) and on assign shows the Executor Assigned screen next (`TaskDrilldownScreen.kt:1280-1284`).
- **Defaults and ranges:** self pre-selected unless `preferSelf=false` (NBREC caller) or a `preSelectedExecutorId` wins (`ExecutorAssignmentSheet.kt:79-102`).
- **Messages:** `executor.install.title` (`install_labels_v1.4_hi_en.json:730`); `booking.team_selection.title` (`booking_labels_hi_en.json:238`); `executor.self` (`install_labels_v1.4_hi_en.json:738`); `booking.assign_team_cta` (`booking_labels_hi_en.json:58`); `executor.add_new` (not located in the 2 scanned files — likely another labels file).
- **Failure and status screens; polling:** none on the sheet itself; no loading/disabled state on the Assign button during submission (always `enabled` in the code, `ExecutorAssignmentSheet.kt:197-202`).
- **Ends as:** action: CSP app: assign or change the Technician

### Interface: CSP app — Executor Assigned (acknowledgement, full screen)
- **Reached from:** booking flow only, after assigning an executor from the Executor Assignment Sheet while `isBookingFlow==true` (`TaskDrilldownScreen.kt:1280-1284`, `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignedScreen.kt:1-125`).
- **Shows, and what decides it:** a centred green paper-plane icon plus one of two states — `isSelf` → "self" title; else → "{name}" interpolated title — decided purely by the `isSelf` flag the caller passed through (`ExecutorAssignedScreen.kt:46-50,83-90`).
- **Actions: button → handler → call:** "ठीक है" text link (`maestroId=INSTALL_EXECUTOR_ASSIGNED_OK`) → `onConfirm` → clears `bookingAckAssigneeName`, returning to the regular install drilldown (`TaskDrilldownScreen.kt:1281-1284` wiring via `BookingFlowContent.kt:148-153`).
- **Defaults and ranges:** none.
- **Messages:** `executor.assigned.self.title` (`install_labels_v1.4_hi_en.json:122`); `executor.assigned.other.title` (`install_labels_v1.4_hi_en.json:126`, states "sent to {name}"); `executor.assigned.cta` (`install_labels_v1.4_hi_en.json:130`).
- **Failure and status screens; polling:** none — pure acknowledgement screen, no network call from here.
- **Ends as:** action: CSP app: assign or change the Technician

### Interface: CSP app — Booking acceptance overlay (FPN) — accept / decline
- **Reached from:** `TaskDrilldownScreen` enters the booking flow latch when `currentState=="AWAITING_CSP_ACCEPTANCE"` or the task is customer-scheduled with no executor yet (`TaskDrilldownScreen.kt:507-518`); `BookingFlowContent` then renders `BookingFpnOverlay` (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/BookingFlowContent.kt:89-127`, the `BookingFpnOverlay` composable itself lives outside the candidate set and was not opened).
- **Shows, and what decides it:** distance to the job, landmark, address, Dominance opt-in banner (consent URL/payout) — all built from `displayTask` fields into `FpnOverlayData` at the call site (`BookingFlowContent.kt:90-113`); nearby-connections count from `BookingViewModel.loadNearbyConnections()`.
- **Actions: button → handler → call:** Accept → `bookingVm.acceptBooking()`; Decline → `onRequestExitSheet()` (opens the cancellation reason sheet); "आस-पास के कनेक्शन" → `bookingVm.openNearbySheet()`; Dominance banner tap → opens `DominanceConsentWebView` in-app (`BookingFlowContent.kt:122-127,343-381`); "समझ नहीं आया" → Address-unclear sheet (dials via IVR if a pin exists, else `ACTION_DIAL` to `customerMobile`, `BookingFlowContent.kt:296-325`); close (X) → `onSetBookingDismissSheet(true)` → Booking dismiss sheet.
- **Defaults and ranges:** none observed here.
- **Messages:** not resolved in this file (all copy is built inside `BookingFpnOverlay`, not opened).
- **Failure and status screens; polling:** none visible in `BookingFlowContent.kt` itself.
- **Ends as:** action: CSP app: open a new booking; action: CSP app: accept the booking

### Interface: CSP app — Booking Date screen (assign team / reschedule)
- **Reached from:** booking flow, once `acceptanceReceived==true` and no executor yet (`BookingFlowContent.kt:128-147`).
- **Shows, and what decides it:** the confirmed/customer-picked install date (component `BookingDateScreen`, not itself a candidate — only its call-site props were read here).
- **Actions: button → handler → call:** Call customer → `onIvrCallClick`; "दिन बदलें" → `bookingVm.requestDateChange()`; "टीम चुनें"/assign → opens the Executor Assignment Sheet (`onRequestInstallExecutors()` then `onShowExecutorSheet()`); Exit → `bookingVm.requestExit()`; close → dismiss sheet for rollout cohort, else back (`BookingFlowContent.kt:129-147`).
- **Defaults and ranges:** reschedule allowance = `dateChangesMax - dateChangesUsed` (`BookingFlowContent.kt:242,251`); passed into the Date Picker sheet and the Free-Date-Change-Reminder sheet.
- **Messages:** not resolved (body lives in `BookingDateScreen`, not opened).
- **Failure and status screens; polling:** none observed at this call site.
- **Ends as:** action: CSP app: accept the booking; action: CSP app: change the date

### Interface: CSP app — Booking dismiss / decline sheets (Can't install / Not going to do this job)
- **Reached from:** booking flow close (X) tap, or "टीम चुनें" flow's exit paths (`BookingFlowContent.kt:172-222`).
- **Shows, and what decides it:** three variants by cohort/stage — post-accept ROLLOUT has no subtitle and a critical-red "यह काम नहीं करना" option (`RolloutDismissSheet`); pre-accept ROLLOUT and LEGACY both show a subtitle plus a brand-coloured "यहाँ नहीं लगा सकता" option (`BookingDismissSheet`) — selection logic at `BookingFlowContent.kt:172-222`.
- **Actions: button → handler → call:** "बाद में देखेंगे"/look-later → `bookingVm.trackDismissed("look_later", 0)` then back; "यहाँ नहीं लगा सकता"/"यह काम नहीं करना" → `bookingVm.trackDismissed("cant_do_it", 0)` then, for ROLLOUT, `bookingVm.requestExit()` (routes through a nudge → quality-warning chain before the decline-reason sheet); for LEGACY, straight to `onRequestExitSheet()`.
- **Defaults and ranges:** none.
- **Messages:** not resolved here (sheet bodies are in files outside the candidate set).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Booking reschedule sub-sheets (Change-date reason, Date picker, Free-change reminder, Quality warning, Nearby connections, Reschedule nudge)
- **Reached from:** booking flow's "दिन बदलें" path and the drilldown's §5 "बदलें" on a customer-scheduled task (`BookingFlowContent.kt:223-294`, also wired a second time for the post-acceptance drilldown at `TaskDrilldownScreen.kt:834-871`).
- **Shows, and what decides it:** `ChangeDateReasonSheet` (reason list + free-text bounds from `dateChangeReasons`), `DatePickerSheet` (`currentSlotDate`, `changesRemaining`), `FreeDateChangeReminderSheet` (`changesRemaining`), `QualityWarningSheet`, `NearbyConnectionsSheet` (booking lat/lng + `nearbyConnections`), `RescheduleNudgeSheet` — each gated on its own `BookingViewModel` boolean flow (`BookingFlowContent.kt:46-60,223-294`).
- **Actions: button → handler → call:** reason picked → `bookingVm.onDateChangeReasonSelected`; new date confirmed → `bookingVm.confirmDateChange(newDate)` → on success shows `DateChangedConfirmScreen`; "आगे बढ़ें" past the free-change reminder → `bookingVm.proceedToQualityWarning()`; quality-warning confirm → dismiss then `onRequestExitSheet()`; nudge "दिन बदलें" → `bookingVm.onNudgeChangeDate()`; nudge "आगे बढ़ें" (decline) → dismiss then `onRequestExitSheet()` (`BookingFlowContent.kt:248-285`).
- **Defaults and ranges:** `changesRemaining = dateChangesMax - dateChangesUsed` everywhere this flow appears.
- **Messages:** not resolved (component bodies outside the candidate set).
- **Failure and status screens; polling:** `isChangingDate` drives a submitting indicator passed into `DatePickerSheet` (`BookingFlowContent.kt:51,245`); no explicit failure UI seen in this file.
- **Ends as:** action: CSP app: change the date; action: CSP app: decline or report it cannot be done

### Interface: CSP app — Date Changed Confirm (overlay)
- **Reached from:** successful date change from either the booking-flow Date screen or the post-acceptance drilldown reschedule (`BookingFlowContent.kt:156-166`, `TaskDrilldownScreen.kt:862-870`).
- **Shows, and what decides it:** the newly confirmed date (`changedToDate`).
- **Actions: button → handler → call:** "ठीक है" → `bvm.dismissDateChangedConfirm()`; from the drilldown path it also calls `onBack()` afterward (`TaskDrilldownScreen.kt:865-867`), while the booking-flow path stays on screen so the recomposed date shows inline (`BookingFlowContent.kt:160-165`).
- **Defaults and ranges:** none.
- **Messages:** not resolved (component body outside candidate set).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: change the date

### Interface: CSP app — Install wizard — S26 Provisioning Loading
- **Reached from:** auto-advance after the device-photo step in the on-site install wizard; route `s26` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationScreen.kt:29`), composable `ProvisioningLoadingScreen` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt:114-296`).
- **Shows, and what decides it:** three phases off `vm.configPhase`/`vm.isInternetReady` — spinner "नेट बॉक्स तैयार किया जा रहा है..." while provisioning, green tick "इंटरनेट वेरीफाई हो गया" once `internetReady`, or a red-X "कॉन्फ़िगरेशन विफल" on `ConfigPhase.FAILED` (`FinalStepScreens.kt:195-293`). Two alternate full-screen takeovers: `WebViewConfiguringContent` while `vm.webViewActive`, or `TwoMinFallbackContent` while `vm.twoMinPhase` is non-Idle (`FinalStepScreens.kt:164-172`, neither composable opened — outside candidate set). A blocking `LocationPermissionReprompt` dialog appears if `ACCESS_FINE_LOCATION` was revoked mid-flow (`FinalStepScreens.kt:139-146,1378-1457`); it is non-dismissible (`dismissOnBackPress/ClickOutside=false`) and swaps its CTA to "Open app settings" once the OS reports the permission permanently denied.
- **Actions: button → handler → call:** on `FAILED`, "ब्राउज़र पर ISP डिटेल्स भरें" → `vm.enterWebViewFallback()` (`FinalStepScreens.kt:223-233`); no action on the success/loading branches (auto-advances).
- **Defaults and ranges:** auto-advance 1s after `internetReady` flips true (`FinalStepScreens.kt:150-155`); design-preview-only mock path auto-advances after a flat 3s (`FinalStepScreens.kt:129-133`, never reached with a real `vm`).
- **Messages:** inline Hindi/English pairs via `WiomLabels.pick(...)` literals, not label-file keys — e.g. "कॉन्फ़िगरेशन विफल"/"Configuration failed" (`FinalStepScreens.kt:208`), "इंटरनेट वेरीफाई हो गया"/"Internet verified" (`FinalStepScreens.kt:247`).
- **Failure and status screens; polling:** `FAILED` phase is the failure screen (routes to manual WebView entry, not a retry of the same flow); countdown text (`vm.configCountdown`) shown while waiting, implying a timed/polled underlying orchestrator not inspected here.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S27 Provisioning Success
- **Reached from:** auto-advance from S26 once provisioning succeeds; route `s27` (`InstallationScreen.kt:30`), composable `ProvisioningSuccessScreen` (`FinalStepScreens.kt:300-350`).
- **Shows, and what decides it:** static success state — green tick + "नेट बॉक्स चालू हो गया है" ("Net Box is on").
- **Actions: button → handler → call:** "ऑप्टिकल पॉवर चेक करें" primary CTA (`maestroId=INSTALL_WIZARD_CTA`) → `onNext` into S28.
- **Defaults and ranges:** none.
- **Messages:** inline literal, no label key (`FinalStepScreens.kt:335,344`).
- **Failure and status screens; polling:** none — this screen is itself the success state.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S28 Optical Power
- **Reached from:** S27 CTA; route `s28` (`InstallationScreen.kt:31`), composable `OpticalPowerScreen` (`FinalStepScreens.kt:357-651`).
- **Shows, and what decides it:** three phases from an SSH-based reading (`vm.opticalPowerReading`/`vm.isReadingOpticalPower`): CHECKING (spinner + live dBm), IN_RANGE (green tick, "ऑप्टिकल पॉवर सही है"), OUT_OF_RANGE (red dBm reading + a remediation checklist — 2 items if power is too high (>-8 dBm), 6 items if too low; `FinalStepScreens.kt:361-393,494-539`).
- **Actions: button → handler → call:** retry (phase CHECKING → re-runs `vm.startOpticalPowerRead()`, `FinalStepScreens.kt:384-389`); in OUT_OF_RANGE, "ऑप्टिकल पॉवर दोबारा चेक करें" only renders once every checklist item is ticked (`retryEnabled = checklistChecked.all { it }`, `FinalStepScreens.kt:539,642-648`) — hidden, not merely disabled, to stop pre-checklist mashing; a repeat-failure state additionally shows "ऑफिस कॉल करके मदद लें" which dials the Wiom Trustline (`FinalStepScreens.kt:624-634`); IN_RANGE → "अब नेट स्पीड चेक करें" → `onNext` into S29.
- **Defaults and ranges:** in-range band = -8 dBm to -25 dBm (`FinalStepScreens.kt:582-583`); checklist resets per branch flip (`FinalStepScreens.kt:534-538`).
- **Messages:** "ऑप्टिकल पॉवर चेक की जा रही है"/"Checking optical power" (`FinalStepScreens.kt:420`); "अरे नहीं ! ऑप्टिकल पॉवर सही नहीं आ रही है!"/"Oh no! Optical power is out of range!" (`FinalStepScreens.kt:556-559`); checklist items `optical.high.checklist.1-2` / `optical.low.checklist.1-6` (label-file keys, not located in the two files scanned — `FinalStepScreens.kt:517-528`).
- **Failure and status screens; polling:** OUT_OF_RANGE is the terminal failure state for this step; "you can't complete setup with optical power out of range" is shown while it persists (`FinalStepScreens.kt:611-619`); CSP cannot bypass it, only retry or call support.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S29 Speed Test
- **Reached from:** S28 IN_RANGE CTA; route `s29` (`InstallationScreen.kt:32`), composable `SpeedTestScreen` (`FinalStepScreens.kt:702-984`).
- **Shows, and what decides it:** an animated Mbps counter driven by `vm.speedTestPhase` (`SpeedTestPhase.TESTING_DOWNLOAD` ramps to a capped 60 Mbps visual warm-up, then animates to the router-reported `vm.downloadSpeedMbps`/`uploadSpeedMbps` on `COMPLETE`, `FinalStepScreens.kt:746-778`). A non-dismissible result bottom sheet (`SpeedTestResultSheet`) appears on first `COMPLETE`/`FAILED` and stays mounted across retries (`FinalStepScreens.kt:780-786,883-984`).
- **Actions: button → handler → call:** sheet "हाँ"/"आगे बढ़ें" (Submit anyway, if FAILED) → `vm.submitSpeedTest(onNext)` (debounced by `isSubmitting`, `FinalStepScreens.kt:861-869`); sheet "नहीं"/"दोबारा करें" (Retry) → `vm.retrySpeedTest()`, dismisses the sheet while the animation re-runs, sticky-latch re-shows it on the next result (`FinalStepScreens.kt:870-879,780-786`).
- **Defaults and ranges:** warm-up caps the visual counter at 60 Mbps before the real reading lands (`FinalStepScreens.kt:752-754`).
- **Messages:** "क्या स्पीड सही आ रही है?"/"Are you getting correct speed?" vs "स्पीड टेस्ट विफल"/"Speed test failed" (`FinalStepScreens.kt:908-911`); "स्पीड सही है"/"Speed looks good" (`FinalStepScreens.kt:845`).
- **Failure and status screens; polling:** the result sheet cannot be dismissed by back-press, swipe, or scrim-tap — only its two buttons (`FinalStepScreens.kt:891-903,930-936`); FAILED keeps the sheet up with Retry/Submit-anyway, never auto-recovers.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S30 Recharge Info Audio
- **Reached from:** S29 CTA (disabled in the current build — `nextAfter` skips `s30` per `InstallationScreen.kt:39-47`, commented out of `flowOrder`); composable `RechargeInfoScreen` still present (`FinalStepScreens.kt:989-1054`).
- **Shows, and what decides it:** a fixed message that the connection gets `freeInternetForDays` (default 2) days of free use before self-serve recharge begins.
- **Actions: button → handler → call:** system back also advances (`BackHandler { onNext() }`, `FinalStepScreens.kt:996`); "समझ गया" tertiary CTA → `onNext`.
- **Defaults and ranges:** `freeInternetForDays` defaults to 2 if not supplied (`FinalStepScreens.kt:994`).
- **Messages:** inline literal interpolating `$days` (`FinalStepScreens.kt:1017-1034`).
- **Failure and status screens; polling:** none. Screen is currently unreachable in the live flow order.
- **Ends as:** not design-level: removed in code from the CSP app's step order (2026-08-18); the Technician app's copy is the action row "Technician's app: show the recharge information"

### Interface: CSP app — Install wizard — S31 Happy Code Prompt
- **Reached from:** S29 CTA (since S30 is skipped); route `s31` (`InstallationScreen.kt:34`), composable `HappyCodeRatingScreen` (`FinalStepScreens.kt:1059-1105`).
- **Shows, and what decides it:** static hand-off illustration + "कस्टमर से उनके नेट बॉक्स सेटअप के अनुभव को रेट करने के लिए कहें" (ask the connection to rate the setup experience).
- **Actions: button → handler → call:** "अब हैप्पी कोड डालें" → `onNext` into S32.
- **Defaults and ranges:** none.
- **Messages:** inline literal (`FinalStepScreens.kt:1087-1094,1099`); sheet-opened analytics event `SheetNames.FINAL_STEP_RATING` fires on entry (`FinalStepScreens.kt:1061`).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S32 Happy Code OTP
- **Reached from:** S31 CTA; route `s32` (`InstallationScreen.kt:35`), composable `OtpEntryScreen` (`FinalStepScreens.kt:1109-1261`).
- **Shows, and what decides it:** 4 OTP boxes fed by a hidden, invisible `BasicTextField` that drives the system numeric keypad (`FinalStepScreens.kt:1165-1218`); a hint pill asking the CSP to get the code from the customer's app.
- **Actions: button → handler → call:** auto-submits once 4 digits are entered, after a 500ms debounce → `vm.submitHappyCode(happyCode, onCodeComplete)` (`FinalStepScreens.kt:1129-1138`); keystrokes are swallowed while a submit is in flight (`isSubmitting`, `FinalStepScreens.kt:1171`).
- **Defaults and ranges:** code length fixed at 4 digits, numeric-only (`FinalStepScreens.kt:1172,1190`).
- **Messages:** "लॉटरी पाने के लिए हैप्पी कोड डालें"/"Enter the Happy Code to get the lottery" (title, `FinalStepScreens.kt:1148-1151`); "कस्टमर से उनकी ऐप में आए हैप्पी कोड को मांगे" hint (`FinalStepScreens.kt:1251-1254`); sheet-opened analytics `SheetNames.FINAL_STEP_OTP` (`FinalStepScreens.kt:1112`).
- **Failure and status screens; polling:** a wrong/rejected code clears the field and shows `vm.toastMessage` as inline red text under the boxes — generic copy because "a transient 3rd-party blip and a truly wrong code look the same on the wire" (`FinalStepScreens.kt:1220-1233`); no distinct retry-count limit visible in this file.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S33 Rate Customer (final step)
- **Reached from:** S32 success; route `s33` (`InstallationScreen.kt:36`), composable `RateCustomerScreen` (`FinalStepScreens.kt:1271-1336`). Flutter-parity note names it the last screen before exiting to CSP Home.
- **Shows, and what decides it:** 1–5 tappable stars, "5 यानी अच्छा, 1 यानी बुरा" helper copy.
- **Actions: button → handler → call:** star tap sets `rating`; "होम पेज पर जाएँ" CTA (`maestroId=INSTALL_RATING_CTA`, only visible once `rating>0`) → `vm.updateRating(rating)` then `vm.submitRating(onComplete)`, which closes the RATING sub-step and exits the wizard to CSP Home.
- **Defaults and ranges:** rating scale 1–5, no rating pre-selected.
- **Messages:** inline literal (`FinalStepScreens.kt:1283-1304`).
- **Failure and status screens; polling:** none visible; no failure path shown for `submitRating`.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S05 Selfie Camera
- **Reached from:** early in the on-site wizard (after arrival confirm, S4b); route `s5` (`InstallationScreen.kt:7`), composable `SelfieCameraScreen` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/SelfieCameraScreen.kt:63-239`).
- **Shows, and what decides it:** live mirrored front-camera preview behind a gated `CameraPermissionGate`; prompt "व्योम एक्सपर्ट टी-शर्ट पहने हुए एक अच्छी सी सेल्फी लीजिए" (take a clear selfie wearing the Wiom Expert t-shirt).
- **Actions: button → handler → call:** close (X, top-left) → `onClose`; flash toggle (top-right) writes `ImageCapture.flashMode`; shutter (`maestroId=INSTALL_SHUTTER_BTN`) captures, decodes+mirrors the file, sets `vm.selfieData`, calls `vm.uploadSelfie(context, bitmap)`, then `onCapture` into S06 review (`SelfieCameraScreen.kt:180-234`). Every capture-failure path (no `ImageCapture` bound, decode returns null, `ImageCaptureException`) calls `vm.showCaptureError(...)` and stays on the camera rather than silently advancing (`SelfieCameraScreen.kt:185-231`, explicit fix note: "previously every failure path still called onCapture()").
- **Defaults and ranges:** flash off by default.
- **Messages:** "कैमरा तैयार नहीं है — दोबारा कोशिश करें"/"Camera is not ready" (`SelfieCameraScreen.kt:187-191`); "फोटो सेव नहीं हुई — दोबारा लें"/"Photo could not be saved" (`SelfieCameraScreen.kt:209-213`); "फोटो नहीं ली जा सकी — दोबारा कोशिश करें"/"Could not take the photo" (`SelfieCameraScreen.kt:225-230`) — all inline literals via `vm.showCaptureError`, not label-file keys.
- **Failure and status screens; polling:** camera-permission denial is gated by `CameraPermissionGate` (not opened — outside candidate set) wrapping the whole screen, not just the preview, so the permission panel is never buried under the dark chrome (`SelfieCameraScreen.kt:78-84,238`).
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S08 Aadhaar Capture (camera + review combined)
- **Reached from:** mid-wizard (after S06 selfie review, before S8c PayG system info / S12 payment); route `s8` (`InstallationScreen.kt:10`), composable `AadhaarCaptureScreen` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/AadhaarCaptureScreen.kt:88-295`).
- **Shows, and what decides it:** a two-side capture flow: `FRONT_PROMPT` → capture front → `FRONT_CAPTURED` (shows front thumbnail + back prompt) → capture back → `BOTH_CAPTURED` (both thumbnails + CTA), each side its own full-screen camera cutout (dashed rounded-rect guide) (`AadhaarCaptureScreen.kt:78-295,297-394`).
- **Actions: button → handler → call:** tap a prompt card → opens that side's camera; shutter (`maestroId=INSTALL_AADHAAR_SHUTTER_BTN`) captures → decodes → stores on `vm.aadhaarState` (front/back booleans + bitmaps) → returns to FLOW (`AadhaarCaptureScreen.kt:116-180`); "✕ फिर से लें" on a captured thumbnail clears both the local bitmap and `vm.aadhaarState` for that side and reverts the flow state (`AadhaarCaptureScreen.kt:217-229,241-266`); "डिटेल्स चेक करें" CTA (`maestroId=INSTALL_WIZARD_CTA`) is gated on `vm.aadhaarState.frontData!=null && backData!=null` — not on local `flowState` alone, so the CTA cannot claim a capture the ViewModel doesn't hold (`AadhaarCaptureScreen.kt:272-291`, explicit "defence in depth" comment) — disabled/shows a spinner while `vm.isSubmitting`.
- **Defaults and ranges:** none.
- **Messages:** "आधार कार्ड की आगे/पीछे की साइड इस क्षेत्र में रखें" camera hints (`AadhaarCaptureScreen.kt:104-112`); capture-failure literals mirror the selfie screen's three messages (`AadhaarCaptureScreen.kt:124-129,144-151,170-176`).
- **Failure and status screens; polling:** a missing `ImageCapture` (camera never bound) is explicitly caught and surfaced — the file's own comment flags the earlier bug where this silently marked a side captured with a null bitmap, stranding the CSP at this step until the null-bitmap submit guard caught it (`AadhaarCaptureScreen.kt:120-131`).
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — shared rear-camera capture (S18 NetBox / S21 3-Pin / S24 Wiring)
- **Reached from:** later wizard steps after the ISP form; routes `s18`,`s21`,`s24` (`InstallationScreen.kt:21,24,27`), composable `PhotoCaptureScreen` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PhotoCaptureScreen.kt:74-255`), parameterised by `title`/`filePrefix` per caller.
- **Shows, and what decides it:** live rear-camera preview with the same gradient-chrome pattern as the selfie screen; caller-supplied title text (e.g. device/3-pin/wiring prompt).
- **Actions: button → handler → call:** close / flash toggle / shutter — identical contract to the selfie screen but reports every failure through a caller-supplied `onCaptureError` callback instead of a hard-coded `vm.showCaptureError` (`PhotoCaptureScreen.kt:84,200-240`).
- **Defaults and ranges:** flash off by default.
- **Messages:** same three capture-failure literals as Selfie/Aadhaar screens (`PhotoCaptureScreen.kt:202-206,221-225,233-238`).
- **Failure and status screens; polling:** `CameraPermissionGate` wraps the whole screen (`PhotoCaptureScreen.kt:100,254`).
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — shared photo review (S19 NetBox / S22 3-Pin / S25 Wiring)
- **Reached from:** immediately after the matching `PhotoCaptureScreen` capture; composable `PhotoReviewScreen` in the same file (`PhotoCaptureScreen.kt:267-340`).
- **Shows, and what decides it:** the just-captured bitmap full-bleed, no inline title (Figma spec explicitly omits it here).
- **Actions: button → handler → call:** small circular "✕ फिर से लें" on the image → `onRetake`; primary CTA (`maestroId=INSTALL_WIZARD_CTA`, caller-supplied label, default "आगे बढ़ें"/"Continue") → `onContinue`.
- **Defaults and ranges:** none.
- **Messages:** default CTA literal "आगे बढ़ें"/"Continue" (`PhotoCaptureScreen.kt:273-274`), overridable per caller.
- **Failure and status screens; polling:** none — review is purely local state, no network call shown in this file.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Install wizard — S16 ISP Form
- **Reached from:** after the power-up/switch-on steps; route `s16` (`InstallationScreen.kt:19`), composable `IspFormScreen` (`feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspFormScreen.kt:116-339`; read to line 500 of 1005 — `PppoeForm`'s full field list, `StaticIpForm`, `DhcpBody`, and the WiFi-connect/no-signal dialog bodies past that point were not opened).
- **Shows, and what decides it:** a progressively-revealed form — Net Box ID (serial) with a 3-state inline validator, then, once device-verified: VLAN (UNTAG/TAG + VLAN ID 1–4094 when TAG), Connection Type (Fiber/Copper, router devices only), ISP Type (PPPoE default / Static IP / DHCP), then the matching ISP-type body (`IspFormScreen.kt:181-267`). Each section is gated behind `AnimatedVisibility` keyed on the previous section's validity (`IspFormScreen.kt:212-236`).
- **Actions: button → handler → call:** Net Box ID inline submit-arrow → `vm.onVerifyDevice`; verified field exposes "बदलें"/edit → `vm.onEditDevice` which wipes the whole downstream branch so stale validation can't carry to a different netbox (`IspFormScreen.kt:356-385`); "नेट बॉक्स तैयार करें"/"Ready the device" CTA (`maestroId=INSTALL_WIZARD_CTA`, only visible once `state.ctaEnabled`) → `ispVm.onSubmitCta { showWifiDialog = true }` → WiFi-connect confirm dialog → on confirm, `vm.setConnectionCredentials(...)` then `vm.readyTheDevice(inv, ispType)`, gated to advance only once `ValidateMacPhase.SUCCESS` **and** `vm.isRouterWifiConnected` (`IspFormScreen.kt:150-165,277-301`).
- **Defaults and ranges:** VLAN mode defaults to UNTAG; VLAN ID range 1–4094 when TAG is picked (`IspFormScreen.kt:430`); ISP Type defaults to PPPoE (comment at `IspFormScreen.kt:96`).
- **Messages:** `isp_form.device.edit` (not located in the two scanned files); inline Hindi/English field labels throughout (e.g. "Net Box ID", "कनेक्शन टाइप", `IspFormScreen.kt:348,397`).
- **Failure and status screens; polling:** a no-signal dialog (`showNoSignalDialog`) appears on `ValidateMacPhase.FAILED_EXHAUSTED` (after 3 attempts, `ValidateMacOverlay(..., maxAttempts=3)`), offering Retry (re-runs the same `readyTheDevice` call) or dismiss (resets the attempt) (`IspFormScreen.kt:159-165,303-338`); a preflight dialog blocks `validateMac` outright when WiFi radio is off / phone is on a non-Wiom SSID / scan is empty, with a CTA that opens the OS WiFi picker (`IspFormScreen.kt:167-179`).
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Full-page overlay for a new install, legacy screens (`FpnOverlay`) — added 2026-10-09
- **Reached from:** the in-app full-page overlay host for a new-booking push, for any state but AWAITING_CSP_ACCEPTANCE (`app/src/main/java/com/wiom/csp/MainActivity.kt:790-816`).
- **Shows, and what decides it:** title `fpn.overlay.title` "Another earning opportunity", the distance to a nearby installed connection (`fpn.overlay.distance_prefix`, `fpn.overlay.subtitle`), a nearby row (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpnOverlay.kt:119-280`; labels `app/src/main/assets/home_labels_hi_en.json:1318-1340`).
- **Actions: button → handler → call:** one button, "Schedule time" for AWAITING_SLOT_PROPOSAL, else "Assign technician" → `onFpnScheduleClick` → navigates to the install detail; no server call (`FpnOverlay.kt:383-398`; `MainActivity.kt:802-812`). Close (×) and back → dismiss.
- **Defaults and ranges:** none.
- **Messages:** as above.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: open a new booking

## Not this workflow

- `core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt`, `core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt`, `.../ExitFeatureFlagModule.kt`, `core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt`, `.../featureflags/SwapFeatureFlag.kt`, `.../SwapFeatureFlagModule.kt` — Remote Config gates for call-log permission, Exit OS, IVR, and NetBox swap; none gate anything in booking→install.
- `wiom-csp-app/docs/features/install-flow/install_labels_v1.4_hi_en.json` — a 197-line stale documentation copy of the 1350-line real asset; `WiomLabels.init` (`core/common/.../labels/WiomLabels.kt:49-61`) only globs `app/src/main/assets/*_hi_en.json`, so this copy is never loaded at runtime.
- `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` — NetBox device custody/loss drilldown; unrelated to the booking→install path (device custody workflow).
- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt`, `.../debug/RestoreDebugScreen.kt` — DEBUG-build-only scenario pickers for the assurance strip and restore/service module; no install content.
- `feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/debug/NetboxWizardControlPanelScreen.kt` — DEBUG-only developer screen-jump panel (lists all 31 wizard screens to jump into for design iteration); not a CSP-facing production screen and shows no task data of its own.
- `core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` — an enum + doc table of push `page_name` values (one entry, `INSTALL_TASK_DRILLDOWN`, routes into the Install Drilldown row above); it is a routing reference, not an interface.
- `core/data/src/main/java/com/wiom/csp/core/data/analytics/RouteScreenMapper.kt` — analytics route→screen-name lookup for event tracking; not a UI surface.

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

- `install_labels_v1.4_hi_en.json`, `home_labels_hi_en.json`, `assurance_strip_labels_v1.0_hi_en.json`, `netbox_labels_v1.2_hi_en.json` — candidates were label **files**, not screens; cited by key:line only where a screen's code named the key (grepped on demand), not scanned key-by-key end to end.
- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` — opened only its first ~70 lines. It is DEBUG-build-only and mostly scenario pickers for unrelated modules (exit, NBREC, assurance), but it does carry an `installationWizardState` mock-state selector and a jump into the NetBox Wizard Control Panel (`HomeDebugScreen.kt:68-70`); the rest of its install-specific controls were not read.
- `feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspFormScreen.kt` — read lines 1–500 of 1005; `PppoeForm`'s remaining fields (password, service name), `StaticIpForm`, `DhcpBody`, `WifiConnectDialog`, `NoSignalDialog`, `ValidateMacOverlay` bodies past line 500 not opened.
- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/BookingFlowContent.kt` composes several components defined in sibling files that were not themselves candidates and were not opened: `BookingFpnOverlay`, `BookingDateScreen`, `BookingAcknowledgementScreen`, `RolloutDismissSheet`, `BookingDismissSheet`, `ChangeDateReasonSheet`, `DatePickerSheet`, `FreeDateChangeReminderSheet`, `QualityWarningSheet`, `NearbyConnectionsSheet`, `RescheduleNudgeSheet`, `AddressUnclearSheet`, `DateChangedConfirmScreen`. Rows above describe only what is visible at the `BookingFlowContent.kt` call sites (props passed in, handlers wired).
- `TaskDrilldownScreen.kt` composes `ExitReasonSheet` / `RolloutDeclineReasonSheet` (cancellation reason sheets) and `CoverageAssistSheet` / `RolloutCoverageAssistSheet` (the S1 coverage-decline-assist second confirmation) for INSTALL exits — neither sheet's own file was a candidate or was opened; only the call-site wiring (`TaskDrilldownScreen.kt:1318-1370`) is reflected above, folded into the Install Drilldown row's Actions column rather than given its own row.


**Author follow-up (2026-10-09):** the sheets composed by `BookingFlowContent.kt` are rowed in `csp-app-2.md`; `IspFormScreen.kt` lines 500-1005 are rowed there too. The exit sheets' promises were checked against `HomeViewModel.kt:2093-2147, 2251-2296` (analytics only, no server call).

## Experiment arms and remote config

- `SwapFeatureFlag` / `netbox_swap_enabled` (Remote Config key, default `false`) — gates the "NetBox बदलना है" kebab item on the install drilldown (`TaskDrilldownScreen.kt:231,750`); does not otherwise change this workflow. `core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt:30`.
- `bookingDecisionEnabled` (constructor parameter into `TaskDrilldownScreen`, source not traced beyond this file) — gates whether a customer-scheduled booking's post-accept screens (Date screen, reschedule) are shown at all; its flag source/default was not located within the candidates read (`TaskDrilldownScreen.kt:233,507-511`).
- `task.isRolloutDeclineCohort` — a server-sent per-task flag, not a client experiment arm, that switches between the ROLLOUT and LEGACY variants of the dismiss/decline/coverage-assist sheets throughout the Install Drilldown and Booking rows above (`TaskDrilldownScreen.kt:611-676,1319-1369`).
