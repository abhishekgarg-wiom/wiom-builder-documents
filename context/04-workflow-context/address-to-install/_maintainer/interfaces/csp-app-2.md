# Interfaces — address-to-install — CSP app (`wiom-csp-app`, development snapshot), reader 2

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/csp-app-2.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: CSP app — Booking — terminal / closed view
- **Reached from:** inside `BookingFlowContent`, whenever `bookingVm.bookingTerminal` is true (an accept that lost a race, e.g. the P41 window already expired) or `displayTask.isTerminal` — checked before any of the booking screens below (`BookingFlowContent.kt:76-88`).
- **Shows, and what decides it:** the ordinary `InstallDrilldownContent` (see `csp-app.md`'s Install Drilldown row), rendered with `showExit = false`.
- **Actions: button → handler → call:** every handler passed in is a no-op lambda commented `/* T16 closed */` — CTA, change executor, call, call executor, exit all do nothing (`BookingFlowContent.kt:82-86`). Only back and "load more timeline" still work.
- **Defaults and ranges:** none.
- **Messages:** none of its own — inherits whatever `InstallDrilldownContent` shows for the task's terminal state.
- **Failure and status screens; polling:** none — this branch exists so a booking that closed mid-flow can't still show live accept/decline or reschedule actions.
- **Ends as:** action: CSP app: open an install already assigned

### Interface: CSP app — Booking decision — accept/decline overlay (`BookingFpnOverlay`)
- **Reached from:** `BookingFlowContent` when `displayTask.currentState == "AWAITING_CSP_ACCEPTANCE"` (`BookingFlowContent.kt:89-127`); also covered from the server side in `presenters.md`'s matching row.
- **Shows, and what decides it:** a real Google Map (not a static illustration) at 320dp height with a booking-pin marker, gradient fade at the bottom, and a circular × close button top-right (`BookingFpnOverlay.kt:107-154`). The overlay's own `BookingMapView` call passes `nearbyMarkers = emptyList()` (`BookingFpnOverlay.kt:116`) — the map here never plots nearby connection pins even though the "Nearby" row below it shows a live count from a separately loaded list. A white card overlaps the map with a `-40dp` offset (`BookingFpnOverlay.kt:158-330`): optional Dominance ₹750 banner (only when `data.dominanceOptedIn != null`, `:173-180`), "Nearby" hint label, landmark row + directions icon, address lines, an optional recorded address voice note (`AddressVoiceNote`, not opened, shown only when `addressAudioUrl` is non-blank, `:278-285`), "Didn't understand the address?" link, and the nearby-count row.
- **Actions: button → handler → call:** Accept → `onAcceptClick` (`bookingVm.acceptBooking()`); Decline → `onDeclineClick` (`onRequestExitSheet()`); × close → `onClose` (`onSetBookingDismissSheet(true)`), same target as system back (`BackHandler(onBack = onBackPressed)`, `:89`); directions icon → opens Google Maps app via `ACTION_VIEW`/`google.navigation:q=`, falling back to a browser Maps URL if the Maps app isn't installed (`:224-243`); "Didn't understand?" → `onAddressUnclearClick` (opens the Address-unclear sheet, below); Nearby row → `onNearbyClick`; Dominance banner tap (not-opted-in only) → `onDominanceBannerClick`.
- **Defaults and ranges:** Dominance payout defaults to 75000 paise (₹750) when `payoutPaise` is null (`BookingFpnOverlay.kt:404`).
- **Messages:** `fpn.overlay.nearby`; `booking.address_unclear`; `booking.fpn.nearby_connections` ({count}); `booking.directions`; `booking.close`; `action.install.accept` / `action.install.decline`; `booking.fpn.dominance.opted_in` / `…not_opted_in` ({amount}) — states what the CSP will earn, not what already happened.
- **Failure and status screens; polling:** none in this file — accept-failure handling (terminal race vs. toast) is in `BookingViewModel`, already cited in `presenters.md`'s matching row.
- **Ends as:** action: CSP app: open a new booking; action: CSP app: accept the booking

### Interface: CSP app — Address-unclear call sheet (`AddressUnclearSheet`)
- **Reached from:** "Didn't understand the address?" link on the accept/decline overlay, via `bookingVm.openAddressUnclearSheet()` (`BookingFlowContent.kt:298-325`).
- **Shows, and what decides it:** a phone icon, a title, and a reassurance card with a check-circle line plus, when an IVR pin is available, a pill showing it (`AddressUnclearSheet.kt:67-141`).
- **Actions: button → handler → call:** primary "Connect with the customer" → `onCallClick`, which in `BookingFlowContent` dials via IVR if a pin exists, else `ACTION_DIAL`s `customerMobile` directly, else shows a toast (`BookingFlowContent.kt:300-321`); tertiary "Go back" → `onDismiss`. The sheet can also be swiped/back dismissed (`onDismissRequest = onDismiss`).
- **Defaults and ranges:** none.
- **Messages:** `booking.address_unclear.sheet_title`; `booking.address_unclear.reassurance_body`; `contact.ivr_code_hint` ({code}); `booking.address_unclear.cta_connect`; `…cta_go_back`; `contact.not_available` (toast, dial fails or no mobile on file).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: call the customer

### Interface: CSP app — Booking dismiss sheet — pre-accept and LEGACY post-accept (`BookingDismissSheet`)
- **Reached from:** × on the accept/decline overlay, pre-acceptance (`BookingFlowContent.kt:190-205`, ROLLOUT) or (`:206-221`, LEGACY). Already covered from the server side in `presenters.md`.
- **Shows, and what decides it:** fixed title/body, no server-driven content (`BookingDismissSheet.kt:60-75`).
- **Actions: button → handler → call:** primary "बाद में देखूँगा" (look later) → tracks dismissed, closes, goes back (`BookingFlowContent.kt:195-199`); tertiary "यहाँ नहीं लगा सकता" (can't install) → tracks dismissed, then for the ROLLOUT pre-accept case goes to `bookingVm.requestExit()` (the nudge → quality-warning → decline chain), for LEGACY goes straight to `onRequestExitSheet()` (`:200-219`).
- **Defaults and ranges:** none.
- **Messages:** `booking.dismiss.title`, `booking.dismiss.body`, `booking.dismiss.look_later`, `booking.dismiss.cant_install` (`BookingDismissSheet.kt:61-90`).
- **Failure and status screens; polling:** none — confirm/choice sheet only.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Booking dismiss sheet — ROLLOUT post-accept (`RolloutDismissSheet`)
- **Reached from:** × on the drilldown for an accepted ROLLOUT booking (`BookingFlowContent.kt:174-189`). Distinct composable and copy from the sheet above, not previously detailed in either sibling file.
- **Shows, and what decides it:** title only, no subtitle (`decline.dismiss.title`) — unlike the pre-accept sheet, which has a body line.
- **Actions: button → handler → call:** primary "बाद में देखूँगा" → tracks dismissed, closes, goes back; critical (red) tertiary "यह काम नहीं करना" → tracks dismissed, then `bookingVm.requestExit()` (`RolloutDismissSheet.kt:69-88`, `BookingFlowContent.kt:178-188`).
- **Defaults and ranges:** none.
- **Messages:** `decline.dismiss.title`, `decline.dismiss.look_later`, `decline.dismiss.dont_want` (`RolloutDismissSheet.kt:60-80`).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Booking decision — date screen (`BookingDateScreen`)
- **Reached from:** `BookingFlowContent` once `acceptanceReceived == true` and no executor assigned yet (`BookingFlowContent.kt:128-147`). `presenters.md` has a server-side row for this screen; the detail below is the composable itself (full file read).
- **Shows, and what decides it:** a date card (calendar icon, "किस दिन लगाना है?", the confirmed date formatted by a local `formatBookingDate` helper as "18 जुलाई (शनिवार)" — Hindi or English month/day names chosen from `WiomLabels.currentLang`, `BookingDateScreen.kt:298-310`) and a green confirmed pill. "दिन बदलें" link is shown only while `task.dateChangesUsed < task.dateChangesMax` (`:172-190`). A customer card shows the name and a call icon, shown only if `task.maskedCallAvailable || task.customerMobile.isNotBlank() || !task.connectionId.isNullOrBlank()` (`:222-230`); an IVR pin hint line below it renders only when both `maskedCallAvailable` and a pin are present (`:233-243`).
- **Actions: button → handler → call:** call icon → `onCallClick` (toast "connecting" then `onIvrCallClick`, `BookingFlowContent.kt:136-139`); "दिन बदलें" → `onChangeDateClick` (`bookingVm.requestDateChange()`); primary "टीम को भेजें" → `onAssignTeamClick` (`onRequestInstallExecutors()` then `onShowExecutorSheet()`); secondary "छोड़ना है" (exit) — rendered only when `!task.isRolloutDeclineCohort` (`:280-292`, ROLLOUT hides it entirely, exit goes only through the × dismiss sheet) → `onExitClick` (`bookingVm.requestExit()`); back/close differ: × opens the dismiss sheet only for the ROLLOUT cohort, otherwise behaves like back (`BookingFlowContent.kt:132-135`).
- **Defaults and ranges:** none on this screen (ranges live in the Date Picker sheet).
- **Messages:** `booking.date_screen.subtitle`, `booking.date_screen.confirmed_pill`, `booking.change_date`, `contact.ivr_code_hint` ({code}), `booking.assign_team_cta`, `booking.exit_cta` (`BookingDateScreen.kt:134,165,185,236,273,283`).
- **Failure and status screens; polling:** none in this file.
- **Ends as:** action: CSP app: accept the booking; action: CSP app: change the date

### Interface: CSP app — Booking decision — acknowledgement screen (`BookingAcknowledgementScreen`)
- **Reached from:** `BookingFlowContent` once `acceptanceReceived && executor != null && bookingAckAssigneeName != null` (`BookingFlowContent.kt:148-154`). `presenters.md` has a server-side row; adding the composable detail here.
- **Shows, and what decides it:** a green check circle, "{name} को भेज दिया गया है", and an earning-scheme banner shown only `if (!earningAmount.isNullOrBlank())` (`BookingAcknowledgementScreen.kt:92-156`). The one live call site always passes `earningAmount = null` (`BookingFlowContent.kt:151`), so the banner is dead code at this call site today — confirmed by reading both files together.
- **Actions: button → handler → call:** tertiary "डिटेल देखें" → `onSeeDetailsClick` (clears the assignee-name flag, back to the normal drilldown); earning banner tap → `onEarningBannerClick`, a no-op default, unused at the live call site.
- **Defaults and ranges:** none.
- **Messages:** `booking.ack.sent_to` ({name}), `booking.ack.earning` ({amount}, unreachable today), `booking.ack.see_details`.
- **Failure and status screens; polling:** none — pure confirmation screen, no network call from here.
- **Ends as:** action: CSP app: assign or change the Technician

### Interface: CSP app — Change-date reason sheet (`ChangeDateReasonSheet`)
- **Reached from:** `bookingVm.requestDateChange()` → `showChangeDateReasonSheet` (`BookingFlowContent.kt:223-237`). Grouped with four sibling sheets under one row in `csp-app.md`; given its own row here now that the file is fully read.
- **Shows, and what decides it:** a reason list collapsed to the first 2 entries plus a "कोई और वजह" expand row, shown only while `reasons.size > 2 && !expanded` (`ChangeDateReasonSheet.kt:67-131`). A selected row gets a tinted background and bold brand-coloured text.
- **Actions: button → handler → call:** row tap selects a reason; "कोई और वजह" expands the full list; submit (enabled only once a reason is picked) → `onConfirm(reason, null)` — the sheet always passes a null free-text value regardless of reason (`ChangeDateReasonSheet.kt:135-144`), which `BookingFlowContent` routes to `bookingVm.onDateChangeReasonSelected(reason)` discarding the free-text parameter entirely (`BookingFlowContent.kt:232-234`).
- **Defaults and ranges:** `freeTextMinLength`/`freeTextMaxLength` parameters exist but are unused — this sheet has no free-text field in its UI despite accepting the bounds.
- **Messages:** `booking.change_date_reason.title`, `booking.change_date_reason.other`, `booking.change_date_reason.submit`.
- **Failure and status screens; polling:** `submitting` disables and spinners the submit button; no explicit failure UI in this file.
- **Ends as:** action: CSP app: change the date

### Interface: CSP app — Date picker sheet — reschedule (`DatePickerSheet`)
- **Reached from:** after a reason is picked, `showDatePickerSheet` (`BookingFlowContent.kt:238-247`).
- **Shows, and what decides it:** a note banner stating how many free changes remain (`task.dateChangesMax - task.dateChangesUsed`) and exactly 3 selectable day rows — the next 3 days after the current slot date, computed locally with `maxDaysAhead = 3` (`DatePickerSheet.kt:56-72`). No time selection (consistent with the CSP-app Slot Proposal Sheet noted in `csp-app.md`).
- **Actions: button → handler → call:** row tap selects a date; primary "दिन बदलें" (enabled only once a date is picked) → `onConfirm(newDate)` → `bookingVm.confirmDateChange(newDate)`.
- **Defaults and ranges:** date range = current slot date + 1, +2, +3 days only; no earlier date and no date beyond day 3 is offerable.
- **Messages:** `booking.pick_date.title`, `booking.pick_date.changes_note` ({n}), `booking.pick_date.confirm`.
- **Failure and status screens; polling:** `submitting` disables and spinners the CTA; no failure copy in this file (failure toasts are in `BookingViewModel`, cited in `presenters.md`).
- **Ends as:** action: CSP app: change the date

### Interface: CSP app — Free date-change reminder sheet (`FreeDateChangeReminderSheet`)
- **Reached from:** `bookingVm.proceedToQualityWarning()`'s precursor — shown when the CSP taps exit while free date changes remain, `showFreeDateChangeReminder` (`BookingFlowContent.kt:248-259`).
- **Shows, and what decides it:** an info icon, a title, and a body line interpolating the remaining free-change count (`FreeDateChangeReminderSheet.kt:60-89`).
- **Actions: button → handler → call:** secondary "change date instead" → `onChangeDateInstead` (dismiss, then `bookingVm.requestDateChange()`); primary destructive "proceed to exit" → `onProceedToExit` (`bookingVm.proceedToQualityWarning()`).
- **Defaults and ranges:** none.
- **Messages:** `booking.exit_reminder.title`, `booking.exit_reminder.body` ({count}), `booking.exit_reminder.change_date_cta`, `booking.exit_reminder.proceed_cta`.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done; action: CSP app: change the date

### Interface: CSP app — Reschedule nudge sheet (`RescheduleNudgeSheet`)
- **Reached from:** booking-flow "टीम चुनें" exit path and the post-acceptance drilldown's reschedule entry (`BookingFlowContent.kt:260-271`, entry source tracked as `"date_screen"`).
- **Shows, and what decides it:** identical layout and label keys (`decline.nudge.*`) to the Quality Warning and Booking Cancel Confirm sheets below — calendar icon, "दिन बदलना मुफ़्त है" reassurance box, title/body (`RescheduleNudgeSheet.kt:65-113`). Three sheets in this candidate set share this exact visual template under different handler names and trigger points.
- **Actions: button → handler → call:** primary "दिन बदल लेता हूँ" → `onChangeDate` (`bookingVm.onNudgeChangeDate()`); critical tertiary "फिर भी छोड़ना है" → `onProceedToDecline` (dismiss, then `onRequestExitSheet()` directly — no Quality Warning sheet in this path, unlike the pre-acceptance decline chain).
- **Defaults and ranges:** none.
- **Messages:** `decline.nudge.title`, `decline.nudge.free_label`, `decline.nudge.subtitle`, `decline.nudge.change_date`, `decline.nudge.proceed_decline`.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done; action: CSP app: change the date

### Interface: CSP app — Quality warning / "leaving this job?" sheet (`QualityWarningSheet`)
- **Reached from:** `bookingVm.proceedToQualityWarning()`, the pre-acceptance decline chain's second interstitial, `showQualityWarning` (`BookingFlowContent.kt:272-285`).
- **Shows, and what decides it:** the same `decline.nudge.*` template as the Reschedule Nudge sheet above — no sheet-specific copy of its own (`QualityWarningSheet.kt:66-114`).
- **Actions: button → handler → call:** primary "दिन बदल लेता हूँ" → `onChangeDate` (dismiss, then `bookingVm.requestDateChange()`); critical tertiary "फिर भी छोड़ना है" → `onConfirm` (dismiss, then `onRequestExitSheet()`).
- **Defaults and ranges:** none.
- **Messages:** same four `decline.nudge.*` keys as above.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Nearby connections sheet (`NearbyConnectionsSheet`)
- **Reached from:** "Nearby" row on the accept/decline overlay, `bookingVm.openNearbySheet()`, shown only when the task has coordinates (`BookingFlowContent.kt:286-294`).
- **Shows, and what decides it:** a `BookingMapView` preview (180dp, not a separate interface — the same reusable map composable used by the accept/decline overlay) showing the booking pin always, plus a polyline and the tapped connection once a row is selected, with auto-zoom to frame both (`NearbyConnectionsSheet.kt:85-101`). Below it a scrollable list of connections with locality and distance. The list key is `"$index-${conn.connectionId}"`, not the bare connection identifier, because — per an inline comment — coverage-assist points can arrive without a label and two blank identifiers would otherwise collide into a duplicate list key (`:110-121`).
- **Actions: button → handler → call:** row tap toggles that row's selection (second tap deselects, clearing the map back to just the booking pin); dismiss CTA at the bottom (no drag handle; swipe-to-dismiss is disabled via `confirmValueChange = { false }` so dragging the map doesn't close the sheet, `:57-68`).
- **Defaults and ranges:** none.
- **Messages:** `booking.nearby_sheet.title`, `booking.nearby_sheet.dismiss_cta`, `booking.map.loading`, `booking.map.booking_pin`.
- **Failure and status screens; polling:** a missing latitude/longitude shows a grey placeholder with a location-pin icon and `booking.map.loading` instead of the map (`BookingMapView.kt:71-95`).
- **Ends as:** action: CSP app: open a new booking

### Interface: CSP app — Booking cancel confirm sheet — overflow menu path (`BookingCancelConfirmSheet`, `feature/home/.../install/booking/` package)
- **Reached from:** the ROLLOUT booking's overflow (⋮) menu "यह काम नहीं करना" item (`TaskDrilldownScreen.kt:641-657`, sets `showBookingCancelConfirm = true`), rendered at `TaskDrilldownScreen.kt:1299-1317`. A second, same-named composable exists in a sibling package (`.../drilldowns/install/BookingCancelConfirmSheet.kt`, no `booking` sub-package) which repo comments (`maestro/flows/installation/install_ui_decline_booking_cancel.yaml:6-28`) call dead code with no call site; this row covers only the one that is actually wired, confirmed by its fully-qualified call at `TaskDrilldownScreen.kt:1304`.
- **Shows, and what decides it:** the same `decline.nudge.*` visual template as the Quality Warning and Reschedule Nudge sheets (`BookingCancelConfirmSheet.kt:67-114`).
- **Actions: button → handler → call:** primary "दिन बदल लेता हूँ" → sets a Hilt-scoped `BookingViewModel`'s date-change entry source to `"exit_nudge"`, then `requestDateChange()` (`TaskDrilldownScreen.kt:1306-1310`); critical tertiary "फिर भी छोड़ना है" → tracks the exit sheet as `"rollout"`, then `onRequestExitSheet()` (`:1311-1315`).
- **Defaults and ranges:** none.
- **Messages:** same `decline.nudge.*` keys as the Quality Warning sheet.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Decline reason sheet — LEGACY (`ExitReasonSheet`)
- **Reached from:** `exitSheetVisible && !task.isRolloutDeclineCohort`, via the drilldown's exit CTA or kebab "exit" item (`TaskDrilldownScreen.kt:1335-1347`). `csp-app.md`'s Install Drilldown row referenced this sheet only at its call site; full detail added here.
- **Shows, and what decides it:** the job-scoped reason list from the decline-reasons endpoint (`GET install/candidates/{id}/decline-reasons`, per the file's own doc comment), rendered in server order with "Other" always last. A reason with `requiresFreeText = true` reveals an inline text box directly under it when selected (`ExitReasonSheet.kt:159-197`).
- **Actions: button → handler → call:** row tap selects a reason (and clears any typed free text if the new reason doesn't need it); submit (enabled only once a reason is chosen and, if required, free text meets the minimum length) → `onConfirm(reason, text)` → `onExitConfirmed(...)`, then `onBack()` is called **only if** `!reason.triggersCoverageAssist` (`TaskDrilldownScreen.kt:1341-1344`) — a reason that triggers the coverage assist keeps the drilldown in place so the Coverage Decline Assist sheet (below) can open on top of it.
- **Defaults and ranges:** free-text length bounds come from the server (`freeTextMinLength`/`Max`); a "remaining characters" hint shows while typed text is non-empty but under the minimum.
- **Messages:** `decline.title`, `decline.subtitle`, `decline.placeholder`, `decline.min_chars` ({n}), `decline.submit`.
- **Failure and status screens; polling:** `submitting` is true only while a reason carrying an assist descriptor fetches its interstitial (up to ~2.5s per the file's own comment); the sheet stays open with a spinner on Submit rather than closing onto a blank screen (`ExitReasonSheet.kt:201-220`).
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Decline reason sheet — ROLLOUT (`RolloutDeclineReasonSheet`)
- **Reached from:** `exitSheetVisible && task.isRolloutDeclineCohort` (`TaskDrilldownScreen.kt:1319-1334`).
- **Shows, and what decides it:** identical free-text behaviour to the LEGACY sheet above, but the reason list starts collapsed to the first `collapsedCount` (default 2) entries plus an "और वजहें" expander; expanding reveals the rest and hides the expander for good — a reason picked before expanding stays picked after (`RolloutDeclineReasonSheet.kt:80-222`, "AC-EXP-2 / Precedence rule").
- **Actions: button → handler → call:** same row-select / free-text / submit pattern as `ExitReasonSheet`; on confirm → `onExitConfirmed(...)` — a code comment states the ROLLOUT path must **never** call `onBack()` here: a separate `DeclineConfirmedScreen` (not a candidate, not opened) owns navigation for every reason, interstitial or not (`TaskDrilldownScreen.kt:1325-1332`).
- **Defaults and ranges:** `collapsedCount = 2`.
- **Messages:** `decline.rollout.title`, `decline.rollout.subtitle`, `decline.rollout.more_reasons`, `decline.placeholder`, `decline.min_chars` ({n}), `decline.submit`.
- **Failure and status screens; polling:** same submitting-spinner pattern as `ExitReasonSheet`.
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Coverage decline assist sheet — LEGACY (`CoverageAssistSheet`)
- **Reached from:** after confirming a decline reason whose `triggersCoverageAssist` is true, on the LEGACY (`!isRolloutDeclineCohort`) path, whenever `coverageAssist` is non-null (`TaskDrilldownScreen.kt:1354,1362-1368`). A ROLLOUT variant, `RolloutCoverageAssistSheet`, exists at the same call site (`:1356-1361`) but was not a candidate and was not opened.
- **Shows, and what decides it:** every nearby connection/splitter point the CSP already runs near the booking, each row showing a name (a splitter with no name falls back to `coverage.splitter_fallback`) and, when present, a distance; the count shown is `assist.points.size` — the rows actually rendered — never a separate server-sent `nearby_count` (`CoverageAssistSheet.kt:80-153,201-269`). A consequence notice states the booking stops being sent to this CSP if confirmed.
- **Actions: button → handler → call:** primary "कनेक्शन नहीं कर पाऊँगा" → `onConfirm` (submits the exit, echoing every listed point back as one the CSP rejects); tertiary "ठीक है, मैं कनेक्शन करूँगा" → `onReconsider` (submits nothing, the booking stays with the CSP); swipe/back-press is treated exactly like Reconsider, per the file's own "PRD R2d" comment (`CoverageAssistSheet.kt:55-67,170-187`).
- **Defaults and ranges:** sheet height capped at 80% of screen height; list scrolls inside whatever space is left.
- **Messages:** `coverage.title`/`coverage.title_one`, `coverage.subtitle`/`coverage.subtitle_one` ({distance}), `coverage.splitter_fallback`, `coverage.notice`, `coverage.confirm_cta`, `coverage.reconsider_cta`, `coverage.distance_km`/`coverage.distance_m` ({n}).
- **Failure and status screens; polling:** none — a Reconsider is explicitly called out in the file's own comment as *not* the success case: "a confirmed 'too far' is a good outcome — this sheet exists only to keep the recorded reason accurate."
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Dominance consent WebView
- **Reached from:** tapping the not-opted-in Dominance banner on the accept/decline overlay (`BookingFlowContent.kt:123-125,328-338`).
- **Shows, and what decides it:** a full-screen in-app `WebView` loading the consent URL fetched by `bookingVm.loadDominanceConsent()`; blank title bar.
- **Actions: button → handler → call:** back/close → re-fetches dominance consent (so the banner updates to its opted-in variant) then closes; the hosted page can also call a `CleverTap.dismissInAppNotification()` JavaScript bridge to trigger the same close (`BookingFlowContent.kt:343-381`).
- **Defaults and ranges:** JavaScript and DOM storage are enabled for this WebView.
- **Messages:** none client-side — all copy is server-hosted page content.
- **Failure and status screens; polling:** none observed (no load-error handling in this file).
- **Ends as:** not design-level: an opt-in page for the dominance payout scheme, whose record (Dominance choice) belongs to recharge-to-isp-renewal; it moves no state in this workflow

### Interface: CSP app — Install wizard — S16 ISP Form (remainder: password/service-name, Static IP, DHCP, WiFi-connect & no-signal dialogs)
- **Reached from:** same screen as `csp-app.md`'s "Install wizard — S16 ISP Form" row, which read only lines 1–500 of 1005; this row covers the rest of the same file now read in full.
- **Shows, and what decides it:** the PPPoE body's Password field (masked, with an eye-icon show/hide toggle, `IspFormScreen.kt:517-552`) and optional Service Name field (blank allowed, `:554-567`); the Static IP body's three fields — IP Address, Subnet Mask, Gateway, all decimal-keyboard text fields with no client-side format validation visible in this file (`:572-617`); the DHCP body, which renders no fields at all, only an informational strip (`:619-642`).
- **Actions: button → handler → call:** the PPPoE Username field has its own inline verify-then-"बदलें"(edit) affordance, mirroring the Net Box identifier field but wiping only the username/password/service-name branch on edit, not the whole form (`vm.onEditPppoeUsername`, `:483-510`). Submitting "नेट बॉक्स तैयार करें" opens a system `AlertDialog` ("Connect to WiFi" / Connect / Cancel, `:890-936`); Connect pushes every typed credential field into the wizard view model and calls `vm.readyTheDevice(inv, ispType)` (`:277-301`).
- **Defaults and ranges:** none beyond what `csp-app.md` already records (VLAN default UNTAG, ISP type default PPPoE).
- **Messages:** no label-file keys for this part of the form — every string, including the WiFi-connect dialog and both overlays below, is an inline `WiomLabels.pick(hi, en)` literal pair, not a `*_hi_en.json` key (`:890-936,939-973,976-1005`).
- **Failure and status screens; polling:** a non-dismissible `ValidateMacOverlay` spinner ("डिवाइस वेरिफाई हो रहा है…", with an attempt counter once `attempt > 1`) covers the screen while the device-connect check is in flight or has succeeded but the phone hasn't yet joined the Net Box's WiFi (`:303-308,939-973`). After 3 failed attempts (`ValidateMacPhase.FAILED_EXHAUSTED`) a dismissible `NoSignalDialog` appears; its Retry button resubmits the exact same credentials and re-enters the awaiting state, its dismiss resets the attempt counter without retrying (`:310-338,976-1005`).
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — NetBox decline-assist sheet (`NetBoxDeclineAssistSheet`) — unreachable in the shipped app
- **Reached from:** no call site anywhere in the app's Kotlin sources — a repo-wide search for `NetBoxDeclineAssistSheet(` finds only its own `fun` declaration. It is referenced solely in design-status markdown (`docs/features/booking-decision/*.md`), one of which marks the UI item still unchecked while another marks the file itself built. Not wired into any decline flow in this run of the code.
- **Shows, and what decides it:** a NetBox icon, a title interpolating `netBoxCount`, and fixed body copy (`NetBoxDeclineAssistSheet.kt:60-88`).
- **Actions: button → handler → call:** secondary "decline and order" → `onOrderNetBox`; primary "still decline" → `onStillDecline`.
- **Defaults and ranges:** none.
- **Messages:** `booking.netbox_assist.title` ({count}), `booking.netbox_assist.body`, `booking.netbox_assist.order_cta`, `booking.netbox_assist.decline_cta`.
- **Failure and status screens; polling:** none.
- **Ends as:** not design-level: no caller in the app (re-checked 2026-10-09); unreachable

### Interface: CSP app — Rollout coverage assist sheet (`RolloutCoverageAssistSheet`) — added 2026-10-09
- **Reached from:** The rollout cohort's exit flow when the chosen reason triggers the coverage assist (`feature/home/.../ui/TaskDrilldownScreen.kt:1354-1361`).
- **Shows, and what decides it:** Title "You already have N connection(s) near this place", "only {distance} away", the list of nearby points (address and distance), a yellow notice (`feature/home/.../ui/drilldowns/install/RolloutCoverageAssistSheet.kt:55-179`).
- **Actions: button → handler → call:** Primary "Can't install here" → `onCoverageAssistConfirm` → submits the exit with the points marked rejected (`feature/home/.../viewmodel/HomeViewModel.kt:2477-2510`); tertiary "OK, I will do the connection" → `onCoverageAssistReconsider` only closes and tracks (`HomeViewModel.kt:2512-2541`).
- **Defaults and ranges:** none
- **Messages:** `coverage.notice`: "If you still cancel, you will not get connections near this place, so your time is not wasted" (`app/src/main/assets/install_labels_v1.4_hi_en.json:522-525`) — states what the system will do; Demand Allocation OS records the refusal for one connection only.
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Decline confirmed screen (`DeclineConfirmedScreen`) — added 2026-10-09
- **Reached from:** Any rollout-cohort exit after the server accepts it (`feature/home/.../viewmodel/HomeViewModel.kt:2276-2288`); route `AppRoutes.DECLINE_CONFIRMED` (`app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:570-589`). Legacy-cohort exits get a toast "Exit confirmed" instead (`HomeViewModel.kt:2290-2296`; `home_labels_hi_en.json:1034-1037`).
- **Shows, and what decides it:** Title "The connection has been removed" (before acceptance) or "This connection has been taken back" (after), the CSP's reason, and a note (`feature/home/.../ui/drilldowns/install/DeclineConfirmedScreen.kt:62`).
- **Actions: button → handler → call:** "Okay" closes the screen; no call.
- **Defaults and ranges:** none
- **Messages:** `decline.confirmed.note.pre_accept`: "Now connections near this place will not be sent to you"; `decline.confirmed.note.post_accept`: "We will talk to the customer. If the reason is right, your service status will not be affected" (`install_labels_v1.4_hi_en.json:574-596`) — both state what the system will do; neither is done by any server.
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Address voice note player (`AddressVoiceNote`) — added 2026-10-09
- **Reached from:** The booking overlay and the install detail's location card when the booking carries a voice note (`feature/home/.../ui/drilldowns/install/InstallDrilldownContent.kt:993`; `BookingFpnOverlay.kt:278-285`).
- **Shows, and what decides it:** A play control for the customer's recorded directions; the recording URL comes from TAS's live read of the booking.
- **Actions: button → handler → call:** Play/pause; tracks a play event.
- **Defaults and ranges:** none
- **Messages:** none
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: open a new booking

### Interface: CSP app — "Customer said no?" sheet (`CustomerCancelledConfirmSheet`) — added 2026-10-10 (fix pass 1)
- **Reached from:** a rollout CSP's exit after acceptance with reason `CUSTOMER_CANCELLED` (`feature/home/.../viewmodel/HomeViewModel.kt:2183-2199`; rendered at `app/.../navigation/AppNavGraph.kt:529-535`).
- **Shows, and what decides it:** "Customer said no?", "We'll talk to the customer", "If the reason is right, your service status will not be affected" (labels `decline.customer_cancelled.*`, `app/src/main/assets/*.json`).
- **Actions: button → handler → call:** "Cancel" → `onCustomerCancelledConfirm` → `submitExit` (`HomeViewModel.kt:2088-2098`); "Back" → closes (`:2100-2102`).
- **Defaults and ranges:** none
- **Messages:** as above; nothing in code talks to the customer.
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — customer-unreachable sheet (`CustomerUnreachableConfirmSheet`) — added 2026-10-10 (fix pass 1)
- **Reached from:** a rollout CSP's exit after acceptance with reason `CUSTOMER_UNREACHABLE` (`HomeViewModel.kt:2200-2204`; `AppNavGraph.kt:536-546`).
- **Shows, and what decides it:** "We will talk to the customer and connect you to them", "The connection will stay with you until then", "Your quality won't be affected" (labels `decline.customer_unreachable.*`).
- **Actions: button → handler → call:** "OK, I will wait" → `onCustomerUnreachableWait` logs an analytics event and closes (`HomeViewModel.kt:2108-2126`); "Not installing this connection" → opens the quality warning (`:2129-2132`).
- **Defaults and ranges:** none
- **Messages:** as above.
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — quality warning after "customer unreachable" (`UnreachableQualityWarningSheet`) — added 2026-10-10 (fix pass 1)
- **Reached from:** "Not installing this connection" on the sheet above (`AppNavGraph.kt:547-557`).
- **Shows, and what decides it:** "Your quality will drop. Still not going to install this connection?" (label `decline.quality_warning.title`).
- **Actions: button → handler → call:** "Yes, not installing" → `onUnreachableQualityWarningConfirm` → `submitExit` (`HomeViewModel.kt:2139-2145`); "Let Wiom talk to the customer" → dismiss and the wait handler (`AppNavGraph.kt:550-556`).
- **Defaults and ranges:** none
- **Messages:** the warning states a quality effect; Quality OS's seeded counted reasons hold only "No one free to install it" (`V41__ref_install_attributable_reasons.sql:20-33`).
- **Failure and status screens; polling:** none
- **Ends as:** action: CSP app: decline or report it cannot be done

### Interface: CSP app — Install wizard — S12 payment page (`PaymentChecklistScreen`) — added 2026-10-10 (fix pass 1)
- **Reached from:** the CSP app's own on-site steps after the identity step (`feature/installation/.../navigation/InstallationNavGraph.kt:319-336`).
- **Shows, and what decides it:** an animated payment stepper; copy variant by booking group: deposit (I, I1, I3), recharge (J4R, J4N), already paid (J1, J2, J3), generic otherwise (J5N, J5R fall here) (`PaymentChecklistScreen.kt:95-117`). The amount card is commented out (`:360-368`).
- **Actions: button → handler → call:** none; it advances after the payment is seen and the Wi-Fi ready flag reads true, re-reading the detail every 4 seconds while it reads false (`:180-250`).
- **Defaults and ranges:** none
- **Messages:** variant copy only.
- **Failure and status screens; polling:** polls as above.
- **Ends as:** action: CSP app: do the install itself

### Interface: CSP app — Bell inbox (`BellInboxScreen`) — added 2026-10-10 (fix pass 1)
- **Reached from:** the bell on the home screen (`feature/bell/.../navigation/BellNavGraph.kt`).
- **Shows, and what decides it:** attention-framework items from `GET /bell`, newest first, up to 50, each with title, line, a grouped count and a read mark (`feature/bell/.../ui/BellInboxScreen.kt:100-200`; `core/network/.../BellApiService.kt:14-31`).
- **Actions: button → handler → call:** tap → `markRead(id)` → `POST /bell/{id}/read`, then opens the item's link (`BellInboxScreen.kt:114-117`); retry on error.
- **Defaults and ranges:** none
- **Messages:** empty and error states only.
- **Failure and status screens; polling:** error with retry.
- **Ends as:** action: CSP app: read a notification

### Interface: CSP app — push-provider notifications (new task, payout credit, other install events) — added 2026-10-10 (fix pass 1)
- **Reached from:** a push from the push provider (`app/src/main/java/com/wiom/csp/WiomFirebaseMessagingService.kt:152-170`).
- **Shows, and what decides it:** a new-task push (`pn_type` of the new-task event) becomes the full-page push; a payout push (`COMP_CONNECTION_CREDIT_ISSUED`) becomes a notification with the credited amount that opens the wallet (`:717-781`; the in-app dialog is commented out); every other push-provider push is a plain notification.
- **Actions: button → handler → call:** tap opens the push's page.
- **Defaults and ranges:** none
- **Messages:** the push provider's campaign words (outside the code).
- **Failure and status screens; polling:** a logged-out CSP's pushes are dropped (`:131-147`).
- **Ends as:** action: CSP app: read a notification; action: CSP app: see the install payout; action: CSP app: open a new booking

## Not this workflow

- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/BookingMapView.kt`
  — not itself a screen; a reusable Google Maps composable. Its behaviour is folded into the Booking
  decision overlay and Nearby connections rows above, the two places it is actually used.

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/RolloutCoverageAssistSheet.kt`
  — the ROLLOUT counterpart to `CoverageAssistSheet`, called at the same site
  (`TaskDrilldownScreen.kt:1356-1361`); not a candidate, not opened.
- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/BookingCancelConfirmSheet.kt`
  (no `booking` sub-package) — a second, same-named composable repo comments call dead code with no call
  site; not a candidate, not opened, and not the one confirmed wired (see that row above).
- `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/DeclineConfirmedScreen.kt`
  (path inferred from the comment at `TaskDrilldownScreen.kt:1328`, not independently located) — owns
  post-decline navigation for the ROLLOUT path; not a candidate, not opened.
- `AddressVoiceNote` composable (referenced from `BookingFpnOverlay.kt:281`) — not a candidate, not opened.
- `docs/features/booking-decision/FEATURE_STATUS.md`, `PENDING_TODO.md`, `BLOCKER_QUESTIONS.md` — design
  docs, not code; read only to confirm `NetBoxDeclineAssistSheet` has no call site, per this folder's
  code-and-config-only rule.


**Author follow-up (2026-10-09):** `RolloutCoverageAssistSheet`, `DeclineConfirmedScreen` (located at `feature/home/.../ui/drilldowns/install/DeclineConfirmedScreen.kt:62`) and `AddressVoiceNote` were opened and given rows above. The second, same-named `BookingCancelConfirmSheet` (no `booking` sub-package) has no caller and stays unread. `NetBoxDeclineAssistSheet` has no caller (re-checked).

## Experiment arms and remote config

- `task.isRolloutDeclineCohort` continues to be the switch for almost every row above (which dismiss,
  decline-reason and coverage-assist variant renders; whether the date screen's secondary exit CTA shows
  at all). No new source or default for this per-task flag was located beyond what `csp-app.md` and
  `presenters.md` already record.
- `task.isCustomerScheduled && task.isRolloutDeclineCohort` additionally gates a three-item overflow menu
  (Help / Change day / Can't install) on the drilldown that doesn't exist for non-ROLLOUT bookings
  (`TaskDrilldownScreen.kt:609-658`) — not previously listed in either sibling file.
