# Interfaces — address-to-install — Server-side presenters that decide what a screen shows

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/presenters.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: CSP app — Home feed, install task card
- **Reached from:** Home tab, always visible list; role gate: `TECHNICIAN` role sees only cards where `card.executorId == cspUserId` (`HomeFeedService.java:326-331`)
- **Shows, and what decides it:** Card fields come from `TaskCardResponse` built in `HomeFeedService.toTaskCard` (`HomeFeedService.java:471-653`): `current_state` passthrough from TAS except NETBOX_PICKUP (synthesised) and INSTALL+`verification_status=PENDING`→`VERIFICATION_PENDING` (line 540); `reason_timer_display` overridden to `executor.assigned.other.title` when an INSTALL card is assigned to another technician and not yet done (lines 493-522); `timer_state` derived in `deriveTimerState` (line 681: passthrough, promoted to `overdue` at query time if deadline passed and upstream still says normal); `accent` lowercased `accentType`; `drilldown_available` true when any action is `DRILLDOWN_REQUIRED`, multiple actions exist, or card is passive (`isPassive`, lines 477-485)
- **Actions: button → handler → call:** Primary CTA from `pickPrimaryAction` (`HomeFeedService.java:837-853`): picks the action matching `primaryActionId`, else the first allowed action; label/exec mode passthrough from TAS, display text from `TaskFamilyLabels.ctaDisplay`. Tapping the card itself (not the CTA) opens the drilldown: `HomeViewModel.onCardBodyClick` (`HomeViewModel.kt:4462-4527`) fires an analytics "candidate opened" event, sets `_selectedTask`, and — for `INSTALL` — fetches drilldown detail and refreshes the Technician roster (`refreshInstallExecutors`, line 4524-4525)
- **Defaults and ranges:** `inlineWindow` default 7 days (`gateway.feed.inline-window`, code default; mirrors a previously hardcoded value, `HomeFeedService.java:239-241`)
- **Messages:** `reason_timer_display` keys are label keys, not text (`type_label_key`/icon via `TaskFamilyLabels`, not opened — out of candidate scope); no literal English/Hindi string lives in this file
- **Failure and status screens; polling:** `is_terminal` greys the card but keeps it visible until the archive age cutoff (`belongsInArchive`, lines 276-285); VERIFICATION_PENDING is explicitly never terminal (line 620-623); v1 clients never see terminal or wrapper-batch cards (lines 368-376)
- **Ends as:** action: CSP app: read the home-feed card

### Interface: CSP app — Booking decision: accept/decline (`BookingFpnOverlay`)
- **Reached from:** Opened when the tapped INSTALL card's `current_state == "AWAITING_CSP_ACCEPTANCE"` (`BookingFlowContent.kt:89`, routed from `HomeViewModel`/`BookingViewModel.task`)
- **Shows, and what decides it:** Map with booking pin (`BookingMapView`, not opened), landmark/address/locality text, nearby-connections count, optional recorded address voice note (`addressAudioUrl`), optional ₹750 "Dominance" banner when `dominanceOptedIn != null` (`BookingFpnOverlay.kt:172-180`, `DominanceBanner` lines 397-467)
- **Actions: button → handler → call:** "Accept" (`action.install.accept`) → `BookingViewModel.acceptBooking()` → `repository.acceptBooking(...)`; on success sets `acceptanceReceived=true`, `currentState="AWAITING_TECHNICIAN_ASSIGNMENT"` and re-fetches detail (`BookingViewModel.kt:150-191`). "Decline" (`action.install.decline`) → `onRequestExitSheet()` (opens the exit/decline sheet, not opened). Close (×) → dismiss sheet (`onSetBookingDismissSheet(true)`); `onDismissRequest` on the overlay is a system back-press handled by `BackHandler(onBack = onBackPressed)` (`BookingFpnOverlay.kt:89`), same target as ×. "Didn't understand the address?" → `openAddressUnclearSheet()`, fetches an IVR pin and offers a call. "Nearby" row → opens nearby-connections sheet (map markers, not opened in full)
- **Defaults and ranges:** None found in this file — no config-driven range
- **Messages:** `booking.fpn.nearby_connections` (`{count}` connections nearby); `booking.address_unclear`; `fpn.overlay.nearby`; `booking.fpn.dominance.opted_in` / `…not_opted_in` (states what the CSP will earn, not what the system already did)
- **Failure and status screens; polling:** On accept failure: `BookingApiError.TerminalStateWrite` (another process — e.g. the P41 acceptance-window timeout — won the race) sets `_bookingTerminal=true`, swapping the whole flow to a read-only closed view (`BookingFlowContent.kt:76-88`); other failures show a toast `booking.error.accept_failed` and the overlay stays interactive (`BookingViewModel.kt:180-189`)
- **Ends as:** action: CSP app: open a new booking; action: CSP app: accept the booking

### Interface: CSP app — Booking dismiss sheet (`BookingDismissSheet`)
- **Reached from:** × on the accept/decline overlay (`BookingFlowContent.kt:117, 193-221`)
- **Shows, and what decides it:** Fixed title/body copy; no server-driven content
- **Actions: button → handler → call:** "बाद में देखूँगा" (look later) → tracks `install_dismissed`, closes sheet, navigates back (stays bookable later). "यहाँ नहीं लगा सकता" (can't install) → tracks dismissed, then either opens the exit/decline sheet directly (LEGACY cohort) or re-enters the exit flow via `requestExit()` (ROLLOUT cohort, pre-accept) (`BookingFlowContent.kt:190-221`). `onDismissRequest` (swipe/back) just closes the sheet with no tracked choice
- **Defaults and ranges:** `skipPartiallyExpanded = true` — sheet always opens fully expanded, no partial state
- **Messages:** `booking.dismiss.title`, `booking.dismiss.body`, `booking.dismiss.look_later`, `booking.dismiss.cant_install` (`BookingDismissSheet.kt:61-90`)
- **Failure and status screens; polling:** No failure path — this is a confirm/choice sheet only
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Booking decision: date screen (`BookingDateScreen`)
- **Reached from:** Shown once `acceptanceReceived == true` and no executor assigned yet (`BookingFlowContent.kt:128-147`)
- **Shows, and what decides it:** Confirmed slot date (`customerSlotDate` or `slot1.date`, formatted via `formatBookingDate`), a green "confirmed" pill, customer name, call icon (shown if masked-call available, mobile present, or a connection id exists), and an IVR pin hint when masked calling is on (`BookingDateScreen.kt:143-243`)
- **Actions: button → handler → call:** "दिन बदलें" (change date) link — hidden once `dateChangesUsed >= dateChangesMax` (line 172) — → `requestDateChange()`, opens a reason sheet then a date picker (not opened). "टीम को भेजें" (assign team) primary CTA → requests + shows the executor-assignment sheet (not opened). "छोड़ना है" (exit) secondary CTA — hidden for the ROLLOUT cohort (line 280) → `requestExit()`. Back (←) and close (×) differ: × opens the dismiss sheet only for the ROLLOUT cohort, else behaves like back (`BookingFlowContent.kt:132-135`)
- **Defaults and ranges:** Date-change reasons are **hardcoded** in `BookingViewModel` (`NO_INSTALLER_AVAILABLE`, `DEVICE_UNAVAILABLE`, `CUSTOMER_ASKED_OTHER_DAY`, `CUSTOMER_UNREACHABLE` — "no endpoint serves these yet", `BookingViewModel.kt:276-327`); free-text 10-300 chars
- **Messages:** `booking.date_screen.subtitle`, `…confirmed_pill`, `booking.change_date`, `booking.assign_team_cta`, `booking.exit_cta`, `contact.ivr_code_hint`
- **Failure and status screens; polling:** Date-change failures: `TerminalStateWrite` → terminal view; `ReschedulesExhausted` / `RescheduleDateOutOfRange` / `NotInPilot` each show a distinct toast (`BookingViewModel.kt:371-383`)
- **Ends as:** action: CSP app: accept the booking; action: CSP app: change the date

### Interface: CSP app — Booking decision: acknowledgement screen (`BookingAcknowledgementScreen`)
- **Reached from:** Shown once `acceptanceReceived == true` and an executor is assigned and `bookingAckAssigneeName != null` (`BookingFlowContent.kt:148-153`)
- **Shows, and what decides it:** Assignee name in "{name} को भेज दिया गया है"; an optional earning-scheme banner shown only when `earningAmount` is non-null — caller passes `earningAmount = null` at this call site (`BookingFlowContent.kt:151`), so the banner never renders from this entry point today
- **Actions: button → handler → call:** "डिटेल देखें" (see details) tertiary CTA → clears the assignee-name flag, returning to the normal drilldown. Earning banner tap → `onEarningBannerClick` (no-op lambda default, unused here)
- **Defaults and ranges:** None
- **Messages:** `booking.ack.sent_to` (`{name}`), `booking.ack.earning` (`{amount}`, dead code at this call site), `booking.ack.see_details`
- **Failure and status screens; polling:** No failure state — purely a confirmation screen
- **Ends as:** action: CSP app: assign or change the Technician

### Interface: Customer — booking-status chat (in-app, post-payment)
- **Reached from:** Customer app's support/chat screen; message sent while a booking exists (`ChatService.processChatMessage`, `ChatService.java:64-109`)
- **Shows, and what decides it:** AWS Lex recognises intent from the typed message against session attributes carrying the live `BookingWorkflowState` (`ChatService.java:337-352`); `BookingWorkflowRoutingService.triggerWorkflow` resolves a workflow name via `GlobalIntentWorkflowResolver` then `BookingStateIntentWorkflowMapping`'s state→intent table (`BookingStateIntentWorkflowMapping.java`, e.g. `ADDRESS_SUBMISSION_PENDING`, `SLOT_PROPOSED_CUSTOMER_CONFIRM_PENDING`, `CX_CONFIRMED_BUT_SLOT_BREACHED`, `ROHIT_ASSIGNED_BUT_SLOT_BREACHED` — `ROHIT_` names a technician-assignment state, not a literal person), then calls `messageOrchestratorService.sendMessage(workflowName, mobile, vars, …)` (`BookingWorkflowRoutingService.java:104-143`). Suggestion chips above the input are fetched separately by `getChatSuggestions` keyed on the same state (`ChatService.java:177-188`), populated from `SuggestionIntent` values (`SuggestionIntent.java`)
- **Actions: button → handler → call:** Typed free text → Lex intent → `WorkflowIntent` (`WorkflowIntent.java`) → routed workflow; a tapped suggestion chip presumably sends its `SuggestionIntent` value as the message (chip-tap handler itself lives in the customer app UI — not opened, see "Not read")
- **Defaults and ranges:** `DEFAULT_STATE = ADDRESS_SUBMISSION_PENDING` when no booking state is resolvable (`BookingStateIntentWorkflowMapping.java:24`)
- **Messages:** Actual message text is **not in these files** — `sendMessage` passes only a `workflowName` key (e.g. `support_chat_welcome_message`, `total_cost_explainer_answered`) plus `vars`; the literal English/Hindi copy lives in message-orchestrator-service's own templates, outside this candidate set
- **Failure and status screens; polling:** `DO_NOT_RESPOND_WORKFLOW` silently sends nothing for intents the state doesn't expect (e.g. `confirmSlot` at `ALL_DECLINE_CYCLE_2`) — the customer's message gets no reply (`BookingWorkflowRoutingService.java:106-110`); cancel-pop-up context vars are attached for a fixed set of states/workflows (`CANCEL_CONTEXT_VARS_ALLOWED_MAPPING`, lines 56-72)
- **Ends as:** action: Chat: ask about the booking

### Interface: Customer phone — IVR call: slot-confirmation handshake
- **Reached from:** An outbound/automated IVR call already placed to the customer about a proposed slot (the call script itself is not in this candidate set)
- **Shows, and what decides it:** `IvrQueueMessageHandler.handleMessage` reacts to the DTMF/decision result (`CUSTOMER_HANDSHAKE_COMPLETED` event only; any other `IvrEventKey` is logged and dropped, `IvrQueueMessageHandler.java:65-72`)
- **Actions: button → handler → call:** Customer presses YES → `handleYesResponse`: loads the booking's stored `SlotDetails`, then `slotService.slotAccepted(...)` with `SlotResponseSource.IVR` (lines 117-157). Presses RESCHEDULE → `handleReschedule`: schedules a booking callback and cancels other pending IVR calls for that mobile (lines 160-204). Any other answer (NO) → `ivrCallSchedulerService.updateIvrSchedule(message)` (lines 108-111)
- **Defaults and ranges:** None found
- **Messages:** The call's spoken prompts are **not in this file** — only the post-answer branching logic is; labelled "Not read" below for the prompt content
- **Failure and status screens; polling:** Every branch is guarded by `booking.isProcessingIvrEligible()`; when false, the handler silently returns and does nothing (lines 125-127, 175-177) — no visible failure to the customer
- **Ends as:** action: IVR call: answer the date call

## Not this workflow

- `BookingEntityMapper.java` — a DynamoDB↔Postgres field-by-field entity mapper for the booking dual-write migration. It presents nothing to any actor; it only copies ~65 storage fields (`BookingEntityMapper.java:32-224`).
- `PreLoginPageIntentWorkflowMapping.java` — routes the same kind of chat/support-widget workflow, but every `PreLoginPage` it maps (`BOOKING_HOME_LANDING_PAGE`, `CHECKOUT_PAGE`, `QR_PAGE`, `J2_*`…) is pre-payment: the landing, cost-explainer and booking-fee checkout/QR pages that precede "the customer's booking fee payment succeeding" — the stated start of this workflow.
- `CustomerStateIntentWorkflowMapping.java` — maps `CustomerWorkflowState` values (`ACTIVE_PRE_EXPIRY`, `INACTIVE_POST_EXPIRY`, `INACTIVE_PICKUP_CREATED`, `REMOVED`…), all of which describe an already-installed connection, active or churning — the recharge and Netbox recovery workflows, after this workflow's stated end ("the install completing").
- `WorkflowIntent.java` — a shared intent enum consumed by both the in-scope booking-state chat and the out-of-scope pre-login chat above. Not itself a presenter of any screen.
- `SuggestionIntent.java` (message-orchestrator-service) — likewise a shared enum of chat-suggestion-chip intents, spanning both the out-of-scope pre-login chat and the in-scope booking-status chat (row above). Not itself a screen; referenced there.

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

- CSP app client-side composables referenced only for context and not opened in full: `BookingMapView.kt`, `BookingAddressScreen.kt` (defined but — confirmed by repo-wide grep — never called from anywhere; dead code), the executor-assignment sheet, the decline/exit reason sheets (`RolloutDismissSheet`, `ChangeDateReasonSheet`, `DatePickerSheet`, `FreeDateChangeReminderSheet`, `RescheduleNudgeSheet`, `QualityWarningSheet`), `NearbyConnectionsSheet.kt`, `AddressUnclearSheet`, `DateChangedConfirmScreen`. `HomeViewModel.kt` (6,605 lines) was read only around the card-tap/drilldown-open handlers (lines ~4400-4620), not in full.
- Customer app chat screens that actually render the booking-status chat row above: `feature/chat/.../ChatScreen.kt` (1,249 lines) + `ChatViewModel.kt` (3,550 lines), and `feature/support_chat/.../SupportChatScreen.kt` (578 lines) + `SupportChatViewModel.kt` (471 lines) in `CustomerApp-KOTLIN`. Located via `CustomerUserChatApiService.kt` but not opened — combined size (~5,850 lines) exceeded what this run could read in full; the literal message text and chip-tap handling are unverified.
- The IVR call's spoken prompt/script content (what the customer actually hears before pressing YES/RESCHEDULE/NO) — not present in `IvrQueueMessageHandler.java` and not located elsewhere in this candidate set.
- `TaskFamilyLabels` (icon/label-key resolver referenced throughout `HomeFeedService.java`) — not opened; label keys are reported as keys, not resolved text.


**Author follow-up (2026-10-09):** the customer chat screens were read through a helper's pointers (`ChatScreen.kt:303-315, 766-800`; `ChatViewModel.kt:1273-1333`) and the chat row is in `customer-app-1.md`. The chat's message text lives in the message orchestrator's templates, which are stored in its database and edited in Wiom Hub; no seed is in the snapshot (`message-orchestrator-service/src/main/resources/db/migration/` holds only table definitions), so the words are UNKNOWN. The IVR call's spoken prompts live in the IVR provider's flow, outside the code; UNKNOWN.

## Experiment arms and remote config

- `gateway.feed.inline-window` — csp-gateway-service config key controlling the v2 home-feed/archive split point for the install task card; code default 7 days, mirroring the previously hardcoded value (`HomeFeedService.java:233-241`).
- `tas.parameters.wrapper-batch-families` / `tas.parameters.terminal-retention` — named as the deciding switches for which task families group into a batch card and how long closed cards are retained, but both live in `csp-tas-service` (outside this candidate set); referenced, not found, at `HomeFeedService.java:89, 228-237`.
- Install-booking decline cohort (`task.isRolloutDeclineCohort` / `isCustomerScheduled`) — a per-booking flag read off `TaskDetail` that switches the dismiss-sheet copy, the exit-flow order (reschedule nudge vs. free-date-change reminder), and whether the date screen shows a secondary exit CTA at all (`BookingFlowContent.kt:128-285`, `BookingDateScreen.kt:278-292`). The flag's own source/default was not located in this candidate set.
