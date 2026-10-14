# Netbox Recovery (NBREC) · Builder notes

> **Production configuration is out of scope (owner, 2026-10-14; `TEMPLATE.md` rule (4)).** Older sections of this file quoted production and QA profile files, production task definitions and Parameter Store values. On 2026-10-14 those passages were cut or restated as the code and its code default. Quote the code and its code default. ISS-NBREC-01 and ISS-NBREC-127 are withdrawn on this ruling.

Defects that change no decision (copy, screens, links, routing, analytics), kept for the next stage. Same fields as `issues.md`. Grouped by stage.

## 04-photo-review · Photo review

Moved out of the stage card on 2026-10-02 (v3 rewrite). Copy, screen, link, routing and analytics detail only;
the decision-level facts stay in `stages/04-photo-review.md`. Old ids are kept where an item used to be an issue.

### CSP app hides tries left and the post-final follow-up line · Medium · confirmed · 04-photo-review
- **Symptom:** after a rejection the CSP sees the reason but not "Attempt n of max"; after the final rejection, no "No attempts left — Wiom will follow up" line.
- **Cause:** the CSP app's rejection footnote is commented out (wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:124; composable at :555-571; labels app/src/main/assets/netbox_recovery_labels_hi_en.json:38-41, :142-145).
- **Effect:** the CSP can't plan the last try. (The removed line also promised a follow-up that nothing performs: csp-tas-service/.../VerificationCallbackServiceImpl.java:255-258.)
- **Risk to a solution:** restoring the line restores a false promise unless a follow-up exists.

### Timeout rejection shows a raw code as the reason · Medium · confirmed · 04-photo-review (part of ISS-NBREC-04)
- **Symptom:** the CSP reads "Reason: VERIFICATION_SERVICE_TIMEOUT".
- **Cause:** TAS files the timeout with that literal as the rejection reason (csp-tas-service/.../application/impl/ThresholdTimerServiceImpl.java:82-84); the app prints any stored reason verbatim (PickupDrilldownContent.kt:542-545).
- **Effect:** the CSP thinks a person judged the photos.
- **Risk to a solution:** a reason text change alone leaves the source field reading OPS.

### "Verified" copy on a task that is not complete · Medium · confirmed · 04-photo-review (was ISS-NBREC-103, see ISS-NBREC-02)
- **Symptom:** CSP app banner "Device verified / Team has completed verification" (netbox_recovery_labels_hi_en.json:526-532; PickupDrilldownContent.kt:478-482); the Technician App opens its resolved surface with the reward popup (Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:118, :804); the CSP home feed still counts it as being verified.
- **Cause:** the CSP gateway maps under review + approved to a VERIFIED display state (csp-gateway-service/.../home/service/NbrecStateSynthesizer.java:57-59).
- **Effect:** CSPs and Technicians stop acting on a task that is stuck.
- **Risk to a solution:** copy must follow whatever completion rule a fix chooses.

### Home card says "resend photos" after the final rejection · Medium · carried from v2, not re-read at this ref · 04-photo-review (was ISS-NBREC-91)
- **Symptom / Cause / Effect:** see ISS-NBREC-91 in `issues-register.md` (its v2 wording was in `_maintainer/v2/`, (removed 2026-10-14, git history)); the home line keys on the retry template, not the final one.
- **Risk to a solution:** check against wiom-csp-app development@8b27cdebe before relying on it.

### Rejection reason hidden behind the overdue banner · Low · confirmed · 04-photo-review
- **Symptom:** a self-owned rejected task past the overdue threshold shows the overdue banner, not the rejection and its reason.
- **Cause:** the CSP gateway maps under way + OVERDUE to PICKUP_OVERDUE before the app checks for a rejection (NbrecStateSynthesizer.java:50; PickupDrilldownContent.kt:435-441 matches only IN_PROGRESS).
- **Effect:** the CSP loses the reason. Reach depends on threshold timers, which need the TAS scheduler (off by code default).
- **Risk to a solution:** none beyond the display.

### Wiom Hub reject dialog checks only that a reason exists · Low · confirmed · 04-photo-review (was ISS-NBREC-169)
- **Symptom:** a reason under 10 characters passes the dialog, then fails as an error toast after it closes.
- **Cause:** the dialog disables Reject only for a blank reason (wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:446); TAS needs 10–500 (csp-tas-service/src/main/resources/application.yml:464-465); toast at NetboxPickupTickets.tsx:138-145.
- **Effect:** the Wiom Ops user retypes.
- **Risk to a solution:** keep the two rules in step.

### Wiom Hub reject example equals the system's generic reason · Low · confirmed · 04-photo-review (was ISS-NBREC-205)
- **Symptom:** the reject field's example text is "e.g. Photos unclear — please resubmit" (NetboxPickupTicketDetail.tsx:428), the same text TAS substitutes for a blank verifier reason (VerificationCallbackServiceImpl.java:53).
- **Cause:** copy choice.
- **Effect:** a staff rejection can read like a system one; only the source field separates them.
- **Risk to a solution:** analysis must use the source field, not the text.

### Wiom Hub approve prompt doesn't say what approval does · Low · confirmed · 04-photo-review
- **Symptom:** "Are you sure you want to approve this router pickup ticket?" (NetboxPickupTicketDetail.tsx:375).
- **Cause:** copy.
- **Effect:** the reviewer isn't told approval completes the task and leads to the CSP's recovery payout.
- **Risk to a solution:** none.

### Wiom Hub hides the review states and the wait · Medium · confirmed · 04-photo-review (part of ISS-NBREC-234)
- **Symptom:** the state filter and labels know only In Progress, Completed, Failed, Cancelled (wiom-hub/.../netbox-pickup-tickets/helper.ts:52-57), so under-review rows show the raw `VERIFICATION_PENDING`. The list shows only the creation date (NetboxPickupTicketsTable.tsx:63) and sorts newest-created first, fixed in TAS (csp-tas-service/.../api/InternalNbrecQueryController.java:89).
- **Cause:** screen built on task state, not review state. TAS already filters by any state, review included (InternalNbrecQueryController.java:79-91).
- **Effect:** the Wiom Ops user finds work by photo-check status, which also lists tasks closed elsewhere, and can't see who has waited longest.
- **Risk to a solution:** a queue fix needs the send time in the list response.

### Wiom Hub photo links expire while Approve stays live · Low · inferred · 04-photo-review
- **Symptom:** after 15 minutes on a loaded list, the detail shows a placeholder image.
- **Cause:** the CSP gateway signs photo links at list load for 900 s (code default; csp-gateway-service/.../infra/controller/InternalNbrecController.java:51, :174-183); the detail swaps in an external placeholder on load error (NetboxPickupTicketDetail.tsx:26, :258-262) and still shows Approve.
- **Effect:** a reviewer can approve without seeing the photos.
- **Risk to a solution:** none beyond the screen.

### Analytics count photo submissions as recoveries · Medium · confirmed · 04-photo-review
- **Symptom:** on a successful photo submission the CSP app tracks `DEVICE_RECOVERY_CONFIRMED` (wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:230-236); the older pickup flow tracks `PICKUP_COMPLETED` (wiom-csp-app/feature/pickup/.../PickupFlowViewModel.kt:104).
- **Cause:** analytics fired at submit, before any verdict.
- **Effect:** app-analytics recovery funnels overstate recoveries by every photo submission, including later rejections and stuck approvals.
- **Risk to a solution:** measure outcomes from TAS and Asset Custody OS states, not app events.

### Timeline omits approval and closing · moved to issues.md · 04-photo-review (ISS-NBREC-98)
- Re-read at the deployed refs on 2026-10-02 and moved to issues.md (Low) as ISS-NBREC-98. It changes a decision: the final rejection's entry asks for a photo TAS refuses, and the fix is TAS-only.

## 08-after-recovery · Netbox back to Wiom

Moved out of the stage card on 2026-10-02 (v3 rewrite). Copy, screen, link, routing and analytics detail only;
the decision-level facts stay in `stages/08-after-recovery.md`.

### The agent-visit sheet shows no days left per Netbox · Low · confirmed · 08-after-recovery
- **Symptom:** the CSP app's agent-visit sheet lists each Netbox awaiting hand-back with its id only. [[src: wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/AgentVisitSheet.kt:267-295]]
- **Cause:** the days-left line is commented out in the sheet's row. [[src: wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/AgentVisitSheet.kt:287-295]]
- **Effect:** the CSP must open each Netbox to see its deadline.
- **Risk to a solution:** a deadline nudge built on this sheet needs the line restored and fed by the custody window, not the gateway's 7-day date.

### The home strip counts every Netbox awaiting hand-back under one loss warning · Low · confirmed · 08-after-recovery
- **Symptom:** the Netbox home's agent-visit strip counts recalls, self-drop accepts and exit hand-backs with CSP-raised returns. [[src: wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt:223-232, :504-512]]
- **Cause:** the count is the whole awaiting hand-back bucket; the strip carries no reason.
- **Effect:** copy reads as if the CSP chose every return.
- **Risk to a solution:** split by who started the return if the copy changes.

### Recall copy keys on a reason only some returns carry · Low · confirmed · 08-after-recovery
- **Symptom:** the detail screen picks plain, max-fee or max-hold guidance from the gateway's auto-return reason. [[src: wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt:1657-1665]]
- **Cause:** the gateway maps only the two cap-recall reasons and the retired `CUSTODIED_TIMEOUT` (to `MAX_HOLD`). Exit hand-backs and self-drop accepts carry no reason, so they get the plain CSP-return copy and days-left line. [[src: csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:875-881; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:346-349]]
- **Effect:** an exiting CSP reads "return you raised" copy for a return it never raised.
- **Risk to a solution:** a reason field for exit and self-drop returns would let the copy differ.

### The recall date shown is the gateway's 7 days, formatted as a date · Low · confirmed · 08-after-recovery
- **Symptom:** a recall shows a collection date of start plus 7 days. [[src: csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1170-1174; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/config/NetboxProperties.java:45]]
- **Cause:** the gateway formats its own constant, not the custody days-remaining it already receives. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:2336-2342]]
- **Effect:** copy only; the decision-level mismatch is in the stage card.
- **Risk to a solution:** use one clock for display and loss.

### The warehouse-return event always says the Netbox is functional · Low · confirmed · 08-after-recovery
- **Symptom:** custody's returned event carries condition `FUNCTIONAL` on every warehouse return. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:416-419]]
- **Cause:** a literal in the emit call; no condition comes from the warehouse.
- **Effect:** analytics on returned condition read 100% functional.
- **Risk to a solution:** don't use this field as a condition signal.

### A log line claims a customer follow-up that nothing raises · Low · confirmed · 08-after-recovery
- **Symptom:** Connection Lifecycle OS logs "customer-confirm follow-up raised" on each warehouse-return deactivation. [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1484-1488]]
- **Cause:** a log statement with no follow-up call.
- **Effect:** log-based monitoring overstates follow-ups.
- **Risk to a solution:** don't count follow-ups from logs.

### Inventory publishes the return for every requested Netbox, known or not · Medium · confirmed · 08-after-recovery
- **Symptom:** the inventory system's return message lists every Netbox in the request, including ones it skipped as unknown. [[src: inventory-service/src/main/java/com/wiom/inventory/application/services/impl/InventoryServiceImpl.java:440-444, :457, :486-490, :512]]
- **Cause:** it publishes the input list, not the updated list.
- **Effect:** custody can mark a Netbox returned that the inventory system never logged.
- **Risk to a solution:** a reconciliation must treat the message list as a request, not proof.

### Two exit hand-back routes stamp different reasons · Low · confirmed · 08-after-recovery
- **Symptom:** custody events read `EXIT_STAGE_CHANGED` from the S5 fan-out and `EXIT_TRIGGERED_RETRIEVAL` from the per-Netbox route. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:316-321, :357-362]]
- **Cause:** separate handlers, separate literals.
- **Effect:** analytics must group both as exit hand-backs.
- **Risk to a solution:** count exit hand-backs by both reasons.

## 06-csp-money · CSP payout and charges

Moved out of the stage card on 2026-10-02 (v3 rewrite). Copy, screen, link, routing, push and analytics detail
only; the decision-level facts stay in `stages/06-csp-money.md`. Old ids are kept where an item used to be an issue.

### Every recovery payout is filed as a customer return in the wallet ledger · Medium · confirmed · 06-csp-money (was ISS-NBREC-116)
- **Symptom:** wallet ledger rows for CSP pickups carry type `RECOVERY_RETURN`, never `RECOVERY_PICKUP`.
- **Cause:** Payment Settlement OS compares the payout's recovery type to `CSP_PICKUP` (csp-payment-settlement-service/.../application/impl/InboundEventProcessingServiceImpl.java:825-826), but Compensation OS sends `RECOVERY_PICKUP` or `RECOVERY_RETURN` (csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:1059-1060, :1081-1092).
- **Effect:** data cannot split pickup payouts from warehouse-return payouts by ledger type; the CSP app label hides it.
- **Risk to a solution:** moved to issues.md as ISS-NBREC-116. Compensation OS's entitlement record stores no credit sub-type, so measure payouts by joining to Asset Custody OS's recovery method.

### "₹50 added to your wallet" is a hard-coded fallback · Medium · confirmed · 06-csp-money (copy part of ISS-NBREC-118)
- **Symptom:** the scan-success sheet and the photo-approval popup say "{amount} has been added to your wallet" (wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:554-556, :566-568).
- **Cause:** the gateway sends an empty commission for every pickup (csp-gateway-service/.../feed/service/HomeFeedService.java:573), so the app falls back to "₹50" (wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3241; TaskDrilldownScreen.kt:1422-1429; feature/pickup/.../PickupFlow.kt:340; NbrecOcrViewModel.kt:48).
- **Effect:** the amount and the timing can both be wrong; the decision-level mismatch is in the card.
- **Risk to a solution:** a payout change must also change this copy and its source.

### Technician App passes an amount its reward copy never prints · Low · confirmed · 06-csp-money
- **Symptom:** none today: the Technician's reward and resolved texts have no amount slot (Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json:470-489).
- **Cause:** the screen still passes the commission, with a "₹50" fallback (Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:293, :817).
- **Effect:** if copy gains an amount slot, the Technician sees a hard-coded ₹50 for money that goes to the CSP.
- **Risk to a solution:** keep the Technician's copy amount-free unless a Technician payout exists.

### Report-unable sheet says Wiom will handle it · Medium · confirmed · 06-csp-money (copy part of ISS-NBREC-05)
- **Symptom:** the sheet shows the ₹200 line and "Pickup ticket will be removed from you and Wiom will handle it" (wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:190-193, :218-221; ReportUnableSheet.kt:145-156, :246).
- **Cause:** copy.
- **Effect:** the CSP may read the ₹200 as a later risk, not an immediate loss.
- **Risk to a solution:** copy must match whatever report unable does after a fix.

### Wiom Hub promises a manual review for an unpriceable Netbox · Medium · confirmed · 06-csp-money
- **Symptom:** the mark-lost dialog pairs a missing type or commissioning date with a manual-review notice (wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:91-100).
- **Cause:** copy predates the band-1 rule; Compensation OS prices an undated Netbox at band 1 and drops an untyped one (CompensationEventProcessingServiceImpl.java:1167-1181).
- **Effect:** the Wiom Ops user expects a review that no queue holds.
- **Risk to a solution:** align the copy with the pricing rule.

### Wallet "pickup confirmed" time is payout time · Low · carried from v2, not re-read at this ref · 06-csp-money (was ISS-NBREC-219)
- **Symptom / Cause / Effect:** the wallet row's time is when Compensation OS issued the payout (csp-payment-settlement-service/.../InboundEventProcessingServiceImpl.java:842), not when the scan happened.
- **Risk to a solution:** don't match payouts to scans by this time.

### Pushes: only pickup payouts notify; the tap stays on Home · Low · confirmed / carried · 06-csp-money (was ISS-NBREC-117, -192)
- **Symptom:** warehouse-return payouts send no push (csp-notification-service/.../translate/EventTranslator.java:288-290); the payout push opens Home (v2, not re-read).
- **Effect:** the CSP learns of some payouts only from the wallet.
- **Risk to a solution:** none beyond the display.

### Reward line falls back and drifts between screens · Low · carried from v2, not re-read at this ref · 06-csp-money (was ISS-NBREC-198, -199, -119)
- **Symptom:** a hard-coded figure when Compensation OS is unreachable; the Netbox detail and the pickup use different windows; the recovery-complete banner never shows the amount.
- **Risk to a solution:** check against wiom-csp-app development@8b27cdebe and the gateway before relying on any of it.

### Refund pushes: empty credit date and a misleading field name · Low · carried from v2, not re-read at this ref · 06-csp-money (was ISS-NBREC-131, -132)
- **Symptom / Cause:** the scheduled-refund credit date is always empty; two refund pushes store the refund under a "deducted" field name (EventTranslator.java:654-693).
- **Risk to a solution:** copy built on the field name could describe a refund as a charge.

### Debug-only screens show fixed payout outcomes · Low · carried from v2 · 06-csp-money (was ISS-NBREC-168)
- **Symptom:** two debug-build CSP app screens show static payout-and-charge outcomes (wiom-csp-app/feature/netbox/.../NetBoxDebugScreen.kt).
- **Risk to a solution:** ignore them as evidence of live behaviour.

## 05-pickup-called-off · Pickup called off

Moved out of the stage card on 2026-10-02 (v3 rewrite of `_maintainer/v2/stages/05-reversal.md`, (removed 2026-10-14, git history)). Copy, screen, link,
routing and analytics detail only; the decision-level facts stay in `stages/05-pickup-called-off.md`.

### Moved detail (no defect)
- **Customer app cancel entry points.** Manage row "नेट-बॉक्स वापसी कैंसिल करें" (cancel Netbox return), shown only while the customer SD order is `CREATED` (CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:80-95), then a confirm dialog that says nothing about the plan state. Chat CTA `CancelPUT` (feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2268-2283), behind app version gate `version-gates.cancel-netbox-pickup-flow` = 3094 (code default; older apps get a fallback chat intent — carried from v2, not re-read).
- **Customer app on success** clears the cached order status before re-reading customer status, so the row disappears and the app returns to chat (core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:539-555).
- **Recharge offer in chat** (carried from v2, not re-read): deeplinks allow recharge throughout a raised return; the chat banner turns to "नेट रुका हुआ है" with "रिचार्ज करें" only once the plan has expired or the Netbox is detached; with the Netbox attached and the plan live, a raised return shows the "चालू है" banner, no recharge button and no warning. A detached Netbox awaiting a UPI ID counts as detached.
- **Cancel messages.** The customer backend sends message-orchestrator workflows `CancelNetboxPickupPlanActive` / `CancelNetboxPickupPlanInactive` with no variables (customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:276-283). Their copy is UNKNOWN (workflow rows not readable).
- **CSP app display of a called-off task.** TAS stores display template `task.nbrec.cancelled_rescued` for rescue, bind and supersede (csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:378, :406); the CSP app shows one `nbrec.banner.cancelled.*` banner for every cancelled state (wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:500-505). v2 recorded that the gateway renders only the report-unable and completed templates and passes others through; not re-read here.
- **CSP scan after a rescue.** A failed OCR confirm drops the CSP into the manual photo step (wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt:75-79). v2 said the app "returns Home silently"; the code at this ref shows the photo fallback instead.
- **Technician App.** A cancelled pickup resolves to the drilldown's UNKNOWN surface (no CTA) (Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:108-121). `NetboxState.fromTask` maps every unknown state, cancelled included, to pending pickup (netbox/NetboxState.kt:14-23), but nothing calls it.

### Cancel analytics count server failures as success · Medium · confirmed · 05-pickup-called-off
- **Symptom:** `CANCEL_RETURN_NETBOX_SUCCESS` fires for cancels the server refused.
- **Cause:** the app treats any HTTP success as success and ignores the reply body (RenewalRepository.kt:539-545; ManageViewModel.kt:142-147; ChatViewModel.kt:2271-2275); the server answers failures inside a 200 body (customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:143-149).
- **Effect:** cancel success rates overstate; failures are invisible in analytics.
- **Risk to a solution:** a dashboard on this event cannot measure ISS-NBREC-74.

### Rescue reversals are labelled as install-gate reinstalls · Low · confirmed · 05-pickup-called-off
- **Symptom:** a due reversed by a recharge or cancel rescue carries dispute reason `DEVICE_REINSTALLED_VIA_INSTALL_GATE`.
- **Cause:** Asset Custody OS sends the reversal request with no reason from the restore step (csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:897-901); Payment Settlement OS defaults a missing reason to the install-gate label (csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1221-1224).
- **Effect:** reports cannot split rescue reversals from Technician reinstalls.
- **Risk to a solution:** count rescues from custody or connection events, not from due reasons.

### CAEO puts the customer ID in the rescue intent's CSP field · Low · confirmed · 05-pickup-called-off
- **Symptom:** the rescue intent's `cspId` holds a customer ID.
- **Cause:** CAEO builds the intent positionally with `entity.getCustomerId()` in the `cspId` slot (csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:1072-1080; outbound/CaeoRescueIntent.java:9-15).
- **Effect:** none on behaviour today: Connection Lifecycle OS uses the connection's own CSP (csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:1333). Event logs and any future consumer read the wrong value.
- **Risk to a solution:** do not use this field for a CSP check.

### Staff cancel writes a synthetic prior state into history · Low · confirmed · 05-pickup-called-off
- **Symptom:** a customer cancel shows prior CAEO state `ADMIN_RESCUE` and no recharge reference in connection history.
- **Cause:** the cancel route builds its own rescue intent (csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/ConnectionRescueServiceImpl.java:66-73).
- **Effect:** history reads as a staff action though the customer app started it.
- **Risk to a solution:** tell customer cancels from staff cancels by the caller, not this label.

### Legacy recharge-close may stop after the first record · Medium · suspected · 05-pickup-called-off
- **Symptom:** with more than one open legacy record for a Netbox (pickup plus cash collection), later ones may stay open.
- **Cause:** inside the close loop, the legacy ticket service calls the cash-collection message trigger with the queue message's own record, not the loop's record (tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:283); that record is built from a payload of only Netbox ID and comment (:35; customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:523-525), so its type is likely empty and `ticket_type.Equals` may throw (:512).
- **Effect:** the "renewal cash auto-resolved" message may never send; a second record may stay open.
- **Risk to a solution:** confirm with logs before relying on the legacy close for more than one record.

## 02-pickup-assignment · Pickup on the CSP's list

Moved from the v2 card (`_maintainer/v2/stages/02-pickup-assignment.md`, §3, §4, §6, §7, (removed 2026-10-14, git history)) on 2026-10-02. Copy, screen,
link, routing and analytics detail only; none changes a decision. Fields: symptom · cause · effect · risk to a solution.

| ID | Symptom | Cause | Effect | Risk to a solution |
|---|---|---|---|---|
| ISS-NBREC-192, ISS-NBREC-222 | The "pickup created" push, and any pickup link, opens Home, not the pickup. Link analytics log it as opened in app. | The CSP app routes the pickup page key to Home; analytics count the raw link before routing. | The CSP hunts for the pickup in the group card; open-rate numbers overstate reach. | Any push-based reminder inherits the Home landing; do not use link-open counts as proof a pickup was seen. |
| ISS-NBREC-193 | The created push is dated to the recovery start, not task creation. [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:166]] | The translator stamps `recovery_pending_since`. | CleverTap may order or drop a backdated event; the push carries no customer, deadline or count. | A reminder built on this event needs its own timestamp. |
| (feed layout) | On the CSP app home feed pickups show only inside one group card, "{n} नेट बॉक्स पिकअप"; its line is the first non-empty of nine buckets, photo rejected first; members sort by newest attention, closed among open. A new pickup lifts the card to the top. | CSP gateway grouping; a product comment calls it a standing obligation that never archives. | One line speaks for every pickup. | A per-pickup prompt has no card of its own today. |
| ISS-NBREC-90 | The group line asks the CSP to assign pickups it already holds. | The bucket test catches every self-held task. | Misleading prompt. | Do not reuse the bucket test for routing logic. |
| ISS-NBREC-91 | The group line says "resend photos" after a final rejection. | The bucket test ignores resubmit eligibility. | Misleading prompt (stage 4). | Same. |
| ISS-NBREC-100, ISS-NBREC-101, ISS-NBREC-226 | Four surfaces judge overdue four ways; a delegated row never shows overdue; the detail's deadline pill uses the phone clock with install wording. | Each surface derives overdue itself from TAS's threshold, the deadline or the device clock. | The CSP sees different urgency in different places. | A reminder must name one overdue rule. |
| ISS-NBREC-227 | Group rows never name the member a pickup went to. | v2 rows carry raw TAS fields without the member name. | The CSP cannot see who holds what without opening each pickup. | None beyond display. |
| ISS-NBREC-185, ISS-NBREC-217 | The place is often blank; with no address the CSP app shows the zone id or "UNKNOWN" as the address and map-searches it; the Technician App shows none. | Zone resolution handles one id format; the detail falls back to locality. | The CSP calls the customer to find the place. | A routing aid cannot rely on the stored place. |
| ISS-NBREC-233 (display side) | A pickup named to an Admin or the Owner gives that person no start button; only the overflow "Ticket resolve करें" runs the start flow. | The CSP app's "self" means held by the CSP, not "named to me". | A discoverability trap, not a dead end. | Kept in the card as the decision-level mismatch. |
| ISS-NBREC-235 | After a failed naming, the open detail keeps naming the teammate beside an "assign failed" toast. | The app rolls back only from the Home feed's copy, which the v2 feed lacks for pickups. [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1989-2008]] | The CSP believes the member has it until the detail reloads. | None beyond display. |
| ISS-NBREC-89 (display side) | The reward line turns into a hyphen at the deadline. | The CSP gateway blanks the payout display past the deadline. | Kept in the card as the money mismatch. | None beyond display. |
| ISS-NBREC-160 | A finished pickup "will close automatically in {hours} hours"; nothing closes it. | Copy reads `auto-close-hours` (48 shown if missing); no job uses it. [[src: csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:467]] | False promise. | None beyond copy. |
| ISS-NBREC-162, ISS-NBREC-202 | A pickup-specific detail screen with an acknowledge step and attempts counter is commented out, with a restore note; it covers fewer states than the live screen. | Removed in code; no flag. | Restoring it needs an app release and loses states. | Do not plan on it as-is. |
| ISS-NBREC-178 | The Technician App has no screen for a delegated, overdue, never-started pickup. | Unreachable today, since naming acknowledges first. | None today. | Becomes live if naming stops acknowledging. |
| ISS-NBREC-220 | Each timeline entry names the current member, not who acted. | A code comment: avoids a lookup per entry. | Timeline misattributes after re-naming. | Do not use it as an audit trail. |
| ISS-NBREC-231 | The Connections "closing" group lists every connection pending deactivation, captioned as needing a Netbox pickup; never-installed ones sit there for good; a failed TAS read blanks every pickup button. | The group joins by connection id against open pickup tasks. [[src: wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/NbrecApiService.kt:97]] | Rows promise pickups that never come. | None beyond display. |
| (Wiom Hub columns) | The Wiom Hub list shows no deadline, overdue mark, member, customer or place; cancelled rows carry no reason. Seeing pending pickups means editing the request by hand. [[src: wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts:52-57]] | Hub column and filter choices. | Kept in the card as ISS-NBREC-94. | None beyond display. |
| (reward fallback) | The CSP app shows ₹50 on the scan-success sheet when no payout display arrives. [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241]] | Hard-coded placeholder. | Can promise the wrong amount. | Card keeps the money fact; display only here. |
| (failure analytics) | A failed pickup command leaves one CSP gateway error line (path, CSP, task, message; no device or app version) and, in the CSP app, two Crashlytics non-fatals per failed tap with device model, OS and app version (the Technician App logs one). | Logging choices. | Per-device failure counts exist in Crashlytics today. | Use Crashlytics, not gateway logs, for device-level failure rates. |

## 03-field-recovery · Visit and scan

Moved out of the stage card on 2026-10-02 (v3 rewrite of `_maintainer/v2/stages/03-field-recovery.md`, (removed 2026-10-14, git history)). Copy, screen,
link, routing and analytics detail only; the decision-level facts stay in `stages/03-field-recovery.md`. The ₹50
wallet fallback and the report-unable sheet copy are under 06 above; the address fallback and Crashlytics lines under 02.

### Which entry opens which pickup flow · Low · carried from v2, not re-read at this ref · 03-field-recovery (display side of ISS-NBREC-44, which absorbed ISS-NBREC-212)
- **Symptom:** the home group card, the Netbox tab's accept-return list and the Netbox detail's pickup link open the main flow; the Connections "closing" row opens the older flow on its own scanner; a home `NETBOX_RETURN` card and the notification overlay are dead, since TAS never sends that family.
- **Cause:** the CSP app picks the flow by a family label it sets itself, not by the task.
- **Effect:** the same task finishes with a blank-image proof or a real frame depending on the door.
- **Risk to a solution:** a proof change must cover both flows (wiom-csp-app/feature/pickup/.../PickupFlowViewModel.kt:141-185 vs feature/home/.../NbrecOcrScanScreen.kt:184-185).

### Possession question asked from one button only · Low · confirmed · 03-field-recovery (screen side of ISS-NBREC-104)
- **Symptom:** "क्या आप नेट बॉक्स वापस ले आए?" (did you bring back the Netbox?) shows before start from the primary button (wiom-csp-app/feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:364; label in app/src/main/assets/pickup_labels_v1.0_hi_en.json:490-493); overflow resolve, self-assign and naming acknowledge without asking (v2, not re-read).
- **Cause:** screen choice; the label key still sits under `pickup.legacy`.
- **Effect:** "under way" means "in hand" on one door only.
- **Risk to a solution:** don't read the acknowledgement as possession.

### Maps link searches address text · Low · carried from v2, not re-read at this ref · 03-field-recovery (was ISS-NBREC-216)
- **Symptom / Cause:** the pickup's map link searches the copied address text, not a stored location.
- **Effect:** a vague address sends the CSP to the wrong place.
- **Risk to a solution:** a navigation aid needs coordinates the task does not carry.

### Failed pickup opens as "status unknown"; resolve offered where refused · Low · carried from v2, not re-read at this ref · 03-field-recovery (was ISS-NBREC-92, ISS-NBREC-99)
- **Symptom / Cause / Effect:** the v2 issues were in `_maintainer/v2/` (removed 2026-10-14, git history); ISS-NBREC-92 is in `issues-register.md`. Every button on a failed pickup fails, and the overflow resolve shows in states TAS refuses.
- **Risk to a solution:** none beyond the screen.

### "Closed" toast before TAS answers · Low · confirmed · 03-field-recovery (screen side of ISS-NBREC-97)
- **Symptom:** the CSP app shows the reported-unable toast, then an error toast if TAS refuses (wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3260-3272).
- **Cause:** the toast fires before the call.
- **Effect:** two contradicting messages on a failure.
- **Risk to a solution:** none beyond the screen.

### Report-unable analytics fire before the call · Medium · confirmed (Technician) / carried (CSP app) · 03-field-recovery (analytics side of ISS-NBREC-39)
- **Symptom:** the Technician App tracks `RECOVERY_UNABLE_REPORTED` with the reason before calling TAS, and ignores the result (Technician-App/feature/home/.../netbox/NetboxDrilldownViewModel.kt:119-135). v2 recorded the same order in the CSP app.
- **Cause:** analytics placed before the command.
- **Effect:** CleverTap counts refused reports; it is also the only place the reason code survives.
- **Risk to a solution:** don't size report-unable reasons from CleverTap without matching TAS cancellations.

### Scan-attempt event double-counted in the CSP app, match-only in the Technician App · Medium · confirmed · 03-field-recovery (was ISS-NBREC-230)
- **Symptom:** the CSP app fires `NBREC_OCR_SCAN_ATTEMPTED` once per outcome and again per logged attempt (wiom-csp-app/feature/home/.../viewmodel/NbrecOcrViewModel.kt:58, :115, :163-172); the Technician App fires it only on a match (Technician-App/feature/home/.../netbox/NbrecOcrViewModel.kt:69-72).
- **Cause:** two emit points in one app, one in the other.
- **Effect:** scan accuracy from CleverTap reads wrong in both apps.
- **Risk to a solution:** measure scan accuracy from TAS scan-attempt log lines.

### Call analytics count number fetches, not calls · Low · confirmed · 03-field-recovery
- **Symptom:** `CALL_INITIATED` fires when the app gets a number, before any dial or connection (HomeViewModel.kt:1174-1186).
- **Cause:** event placed on the lookup's success.
- **Effect:** "calls made" overstates contact attempts; nothing records a connected call per pickup (ISS-NBREC-179).
- **Risk to a solution:** use calling-service records for contact proof.

### A pickup under family "NBREC" would skip the call · Low · inferred · 03-field-recovery
- **Symptom:** the CSP app maps family `NBREC` to an analytics module but to no call context, so a call tap would log a warning and do nothing (HomeViewModel.kt:1144-1166).
- **Cause:** the two `when` blocks list different families.
- **Effect:** none if pickups always arrive as `NETBOX_PICKUP` (the calling service's own mapping: ivr-service/.../domain/model/CandidateType.java:6).
- **Risk to a solution:** keep the family lists in step.

### Technician scan falls back to the task id as the Netbox id · Low · confirmed · 03-field-recovery (part of ISS-NBREC-186)
- **Symptom:** with no Netbox id on the detail, the Technician App confirms with the task id (Technician-App/feature/home/.../netbox/NbrecOcrViewModel.kt:93); TAS rejects the mismatch (csp-tas-service/.../application/impl/CandidateCommandServiceImpl.java:195-198), and the app shows success.
- **Cause:** fallback value plus the unchecked result.
- **Effect:** a false success on a task that cannot complete.
- **Risk to a solution:** fix with the false-success handling.

### Older flow's report-unable client sends a field TAS rejects · Low · confirmed · 03-field-recovery
- **Symptom:** none today: no screen calls it.
- **Cause:** the older client sends `reason` (wiom-csp-app/core/network/.../service/PickupApiService.kt:48-53, :79-82); TAS needs `reason_code` (csp-tas-service/.../api/dto/ReportUnableRequest.java:15-17).
- **Effect:** wiring a report-unable action into the older flow would fail every time.
- **Risk to a solution:** use the main flow's client.

### Older flow sends the front photo twice as photo proof · Low · confirmed · 03-field-recovery
- **Symptom:** with no separate back photo, the older flow submits the front photo URL as both photos (wiom-csp-app/feature/pickup/.../PickupFlowViewModel.kt:86-90).
- **Cause:** fallback in the upload step.
- **Effect:** the reviewer in card 4 sees one image twice.
- **Risk to a solution:** a photo-proof rule must check for duplicates.

### State-machine comment allows proof from pending; code does not · Low · confirmed · 03-field-recovery
- **Symptom:** TAS's class comment lists pending or under way to proof submitted (csp-tas-service/.../domain/service/CandidateStateMachine.java:19); the map and guard allow only under way (:73; CandidateGuards.java:56-58).
- **Cause:** stale comment.
- **Effect:** none on behaviour; misleads a reader.
- **Risk to a solution:** trust the guard, not the comment.

## 01-pickup-raised · Pickup raised

Moved out of the stage card on 2026-10-02 (v3 rewrite). Copy, screen, link, routing and analytics detail only;
the decision-level facts stay in `stages/01-pickup-raised.md`. Old ids are kept where an item used to be part of an issue.

### Moved detail (no defect)
- The customer app's Manage screen labels the return row "Return Net-Box" and the self-drop option "Full security refund"; the pickup option says "Refund as soon as Net-Box is returned". [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.kt:749,915-927]]
- The return row and the "cancel return" row are mutually exclusive: the cancel row shows while the order is created (`CREATED`), neither shows for processing, paid or waiting-for-UPI orders. [[src: CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:265-288]]
- The CSP app's closing group shows a pickup prompt only on rows with a task id; a row with no task is shown but not tappable. [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt:412-424]]

### Self-drop copy names a "Wiom Care Center" that is the CSP's address · Medium · confirmed · 01-pickup-raised (copy part of ISS-NBREC-80)
- **Symptom:** the customer is told to drop the Netbox "at a nearby Wiom Care Center". [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.kt:919-923]] [[src: CustomerApp-KOTLIN/new_language_data.json:953,963-964]]
- **Cause:** the customer profile service stores the CSP's address and mobile on the order as the drop point. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:188-197,241-244]]
- **Effect:** the customer looks for a Wiom site; the CSP gets no notice that a self-drop is coming (the decision-level gap is ISS-NBREC-80).
- **Risk to a solution:** fixing the copy alone leaves self-drop invisible to the CSP platform.

### "Full security refund" on self-drop ignores the late fee · Low · confirmed · 01-pickup-raised
- **Symptom:** the self-drop option promises a full refund ("Full ₹X is refunded"). [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.kt:921,927]]
- **Cause:** switching to self-drop removes the pickup charge only; the profile service keeps any late fee in the charges. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:96-104]]
- **Effect:** a late customer is paid less than the screen said.
- **Risk to a solution:** copy must follow the late-fee rule in stage 7.

### Home-pickup copy promises a "Wiom expert" · Low · confirmed · 01-pickup-raised
- **Symptom:** "Wiom expert will come to your home for net-box pickup". [[src: CustomerApp-KOTLIN/new_language_data.json:955]]
- **Cause:** copy; the pickup task goes to the connection's CSP, who may delegate to a Technician (stage 2).
- **Effect:** the customer expects a Wiom employee and may refuse the CSP.
- **Risk to a solution:** none beyond copy.

### Every save failure reads "This UPI ID is invalid" · Medium · confirmed · 01-pickup-raised (copy part of ISS-NBREC-67)
- **Symptom:** the customer sees "This UPI ID is invalid" when the UPI check fails, when the network call fails, and when the save fails for any reason. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:106-126]] [[src: CustomerApp-KOTLIN/new_language_data.json:971]]
- **Cause:** the app maps every failure to one invalid flag. It also sends a blank name when the session holds none, which the profile service refuses. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:86-91]] [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/validation/ValidationUtils.java:37]]
- **Effect:** the customer retries with other UPI IDs, while the profile service may already have raised the pickup (stage card §3).
- **Risk to a solution:** a retry loop can raise a second pickup; the error copy should not invite one.

### Wiom Hub customer-exit warning is text only · Medium · confirmed · 01-pickup-raised (copy part of ISS-NBREC-33)
- **Symptom:** the Hub asks the Wiom Hub user to "ensure that the Netbox has been collected" before raising an exit. [[src: wiom-hub/src/containers/customer-exit/RaiseExitRequest.tsx:168]]
- **Cause:** no field or check backs the sentence; approval archives the customer and frees the Netbox in the Netbox remote service. [[src: customer-java/src/main/java/com/wiom/service/impl/CustomerExitService.java:131-158]]
- **Effect:** approvers read the warning as a control.
- **Risk to a solution:** the decision-level gap (no recovery starts) is ISS-NBREC-33.

### Chat routes open the return flow past its checks · Medium · confirmed · 01-pickup-raised (routing part of ISS-NBREC-149, ISS-NBREC-72)
- **Symptom:** chat actions open the return-method and UPI screens without the deposit, status and open-order checks the Manage row applies. [[src: CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2169-2185]] [[src: CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:506-507,534-535]]
- **Cause:** the action handlers navigate directly. The add-UPI deeplink sets self-drop from "can recharge", which can switch a pickup order to self-drop. [[src: CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:238-246]]
- **Effect:** zero-deposit customers can raise a pickup; a pickup charge can drop silently.
- **Risk to a solution:** gate on the server, not only in each route.

### Return row shows when the recovery-info fetch fails · Low · confirmed · 01-pickup-raised
- **Symptom:** the return row appears even when an order may already be in flight. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:85-95]]
- **Cause:** a code comment records the choice not to withhold the row on a failed fetch. `deliberate`
- **Effect:** a second submit goes to the profile service, which updates the open order rather than raising another pickup. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/controller/SecurityDepositController.java:37-46]]
- **Risk to a solution:** a server-side duplicate guard is what stops a double pickup, not the row.

### Return-flow analytics overstate verification and refund · Medium · confirmed · 01-pickup-raised
- **Symptom:** the submit event fires before the UPI check; the "verified" event reports the gross deposit as `refund_amount` and hard-codes `security_deposit_paid` to true. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:77,97-103]]
- **Cause:** the app reads the deposit amount, not the order's net refund, and sets the flag as a literal.
- **Effect:** dashboards show refunds larger than any customer receives.
- **Risk to a solution:** use the order's final amount from the profile service for any refund observable.

### Order-created message repeats the current late-fee date as the next one · Low · confirmed · 01-pickup-raised
- **Symptom:** the pickup-created message (lapse path, no UPI ID) carries the same date for the current and next late-fee slab.
- **Cause:** the profile service fills both variables from the current slab. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:292-293]]
- **Effect:** the customer cannot tell when the fee rises again.
- **Risk to a solution:** none beyond the message variables.

## 07-customer-refund · Deposit refund

Moved out of the stage card on 2026-10-02 (v3 rewrite). Copy, screen, link, routing and analytics detail only;
the decision-level facts stay in `stages/07-customer-refund.md`. Old ids are kept where an item used to be an issue.

### Self-drop copy promises a full, immediate refund at a place that doesn't exist · Medium · confirmed · 07-customer-refund (copy behind ISS-NBREC-85, ISS-NBREC-80)
- **Symptom:** the self-drop card reads "Full security refund", the pickup note "Refund as soon as Net-Box is returned", and the drop point is "a nearby Wiom Care Center".
- **Cause:** fixed strings (CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.kt:919-926). The order still deducts any late fee on self-drop (customer-profile-service/.../service/impl/SecurityDepositServiceImpl.java:216-223, 539-547); the stored drop point is the CSP's address (SecurityDepositServiceImpl.java:241-244).
- **Effect:** the customer expects more money, sooner, from a place no record models.
- **Risk to a solution:** copy must follow whatever amount and drop-point rule a fix chooses.

### Pickup summary shows an invented late charge · Medium · confirmed · 07-customer-refund (was ISS-NBREC-86)
- **Symptom:** the pickup summary shows a "late return charge" the order doesn't hold.
- **Cause:** the app computes it as totalPickUpCharge − pickUpCharge (CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt:53), but the server's totalPickUpCharge is already deposit − pickup charge (SecurityDepositServiceImpl.java:656), so the line shows deposit − 2 × pickup charge.
- **Effect:** the customer sees a wrong deduction before choosing.
- **Risk to a solution:** fix the field meaning, not only the label.

### A failed refund shows the internet as active in chat · Medium · confirmed · 07-customer-refund (display behind ISS-NBREC-66)
- **Symptom:** after a failed payout the chat header shows the net-active state.
- **Cause:** the app declares the failed status (CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:14) but the chat header has no branch for it and falls to the active default (feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712).
- **Effect:** the customer has no sign that money is owed.
- **Risk to a solution:** a new state needs a header branch and an action.

### Wiom Hub labels hide what is owed · Medium · confirmed · 07-customer-refund (detail of ISS-NBREC-95, ISS-NBREC-170)
- **Symptom:** waiting for UPI reads "Not started", like created; a closed order reads "NA" and replaces the tab with "Status closed — Customer has already recharged", whatever closed it; the refund block, waiver included, hides when the total refund is ≤ 0.
- **Cause:** wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:75-80, :290-294, :350.
- **Effect:** a Wiom Hub user can't tell an owed refund from an unstarted one, and can't waive a fee that drives the refund to ₹0.
- **Risk to a solution:** relabel together with any new Hub action.

### UPI reminder cooldown lives in the browser · Low · confirmed · 07-customer-refund (was ISS-NBREC-137)
- **Symptom:** a second Wiom Hub user, browser or cleared storage can resend a reminder at once.
- **Cause:** the 12-hour cooldown is kept in localStorage (NetBoxReturnRequests.tsx:209-263, :425); the backend has none (customer-profile-service/.../controller/SecurityDepositController.java:181-195).
- **Effect:** duplicate messages to the customer.
- **Risk to a solution:** a server-side cooldown belongs with the message, not the screen.

### Step-up messages repeat the current deadline as the next one · Low · confirmed · 07-customer-refund (was ISS-NBREC-145)
- **Symptom:** "next slab" dates in three messages equal the current one.
- **Cause:** nextSlabExpiryDate is filled from currentSlabExpiryDate (SecurityDepositServiceImpl.java:293, :846, :1200), though the next date is computed (:1073-1083).
- **Effect:** the customer misreads when the fee rises.
- **Risk to a solution:** none beyond the message.

### Late-fee message at order creation · Low · confirmed · 07-customer-refund (was ISS-NBREC-139)
- **Symptom:** the late-fee message at creation fires only if a tier starts at day 0, and then alongside the creation message.
- **Cause:** creation computes the fee at "now" (SecurityDepositServiceImpl.java:211-212) and sends the late message when it is above 0 (:314-328).
- **Effect:** two clashing messages under a day-0 tier; none otherwise.
- **Risk to a solution:** none beyond the message.

### Payout event amount is 100× small · Low · confirmed · 07-customer-refund (was ISS-NBREC-144)
- **Symptom:** a published payout event states one hundredth of the amount paid.
- **Cause:** the payments service stores rupees (payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutService.java:225) and divides by 100 when publishing (adapter/messaging/PaymentEventPublisher.java:224-226).
- **Effect:** no reader today; any reconciliation reading the event misreads it.
- **Risk to a solution:** fix before building reconciliation on the event.

### Lapse path drops the CSP mobile and logs a false failure · Low · confirmed · 07-customer-refund (was ISS-NBREC-148)
- **Symptom:** the customer backend logs a failed order creation on the lapse path although the order exists.
- **Cause:** it sends partnerMobileNumber (customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:135) where the request field is partnerMobile (customer-profile-service/.../dto/request/SecurityDepositRequest.java:19); its client expects a Boolean (customer-java/.../client/customerprofile/CustomerProfileServiceClient.java:27-28) but the endpoint returns an ApiResponse (SecurityDepositController.java:56-70). The profile service looks the CSP up itself (SecurityDepositServiceImpl.java:189-197, 241-244), which masks the first defect.
- **Effect:** noisy logs; a fallback-only CSP mobile is lost.
- **Risk to a solution:** don't trust lapse-path failure logs as a count of missing orders.

### Order-status lookup logs closed and waiting orders as unmapped · Low · confirmed · 07-customer-refund
- **Symptom:** every status read for a closed or waiting order logs a warning and returns the raw enum name.
- **Cause:** SecurityDepositServiceImpl.java:1405-1422 maps only four statuses; the customer backend handles the raw names (customer-java/.../service/impl/CustomerServiceV2.java:1117-1127, 1145-1147).
- **Effect:** log noise only.
- **Risk to a solution:** none.

### Customer backend maps any non-success payout event to failed · Low · confirmed · 07-customer-refund
- **Symptom:** none today.
- **Cause:** the payout consumer writes FAILED for every status other than SUCCESS (customer-java/src/main/java/com/wiom/config/RabbitMQConsumerConfig.java:120); the payments service publishes only success and failure (payments-service/.../application/webhook/RazorpayWebhookHandler.java:255-262).
- **Effect:** a future pending event would mark the order failed.
- **Risk to a solution:** map statuses explicitly before publishing more of them.

### Client defaults point at QA · Low · confirmed · 07-customer-refund
- **Symptom:** none while an environment sets the hosts.
- **Cause:** the payout and message clients' code default hosts are QA hosts (customer-profile-service/.../client/PaymentClient.java:22; client/WorkflowOrchestratorClient.java:24); what an environment sets is out of scope (rule (4)).
- **Effect:** with no host set, refunds go to the QA hosts.
- **Risk to a solution:** none beyond config hygiene.

### Dormant refund queues · Low · carried from v2, not re-read at this ref · 07-customer-refund (was ISS-NBREC-165)
- **Symptom / Cause / Effect:** v2 issue ISS-NBREC-165 (in `_maintainer/v2/`, (removed 2026-10-14, git history)): a queue path for recovery start and resolution was declared on the customer-deposit side and never wired; the live path is the synchronous call from the customer backend.
- **Risk to a solution:** check before reusing it as a trigger.

### Moved detail (reference, not defects) · 07-customer-refund
- **Message workflows** sent by the customer profile service: `router_pickup_ticket_created`, `router_pickup_upi_submitted_self_drop`, `router_pickup_upi_submitted_pickup_requested`, `router_pickup_upi_submitted_late`, `router_pickup_no_action_slab_change`, `router_pickup_resolved_upi_missing`, `removed_check_deposit_refund_status`, `router_pickup_ticket_resolved`, `router_refund_completed`, `customer_care_triggered_addUPIID` (SecurityDepositServiceImpl.java:261-311, 360-418, 471-504, 839-862, 1180-1331, 1370-1380). Template text lives in the message orchestrator (UNKNOWN). No workflow fires on a failed payout (:1474-1478).
- **App routing:** the add-UPI deep link opens only when the deposit is non-zero, the customer state is pickup pending (2 or 4) and no UPI ID exists, and it opens with self-drop set to "can recharge" (CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:186-190, 238-246; core/model/.../RenewalModels.kt:272-273). The return deep link opens only when the customer can recharge and no pickup exists (:231-236). Manage shows "return" for no order or a closed one and "cancel return" for a created one (feature/renewal/.../viewmodel/ManageViewModel.kt:80-99).
- **Customer status mapping** in the customer backend: detached with no order or a closed one → refund completed; waiting for UPI → created (customer-java/.../service/impl/CustomerServiceV2.java:1117-1123, 1145-1147).
- **UPI check:** the app calls the payments service's UPI check before saving (CustomerApp-KOTLIN/core/data/.../repository/RenewalRepository.kt:388-389; payments-service/.../adapter/rest/controller/PayoutController.java:60-72).
### Wiom Hub promises a manual review for an unpriceable Netbox · builder note · confirmed · 06-csp-money (corrects the Cause line of the existing note; see ISS-NBREC-14)
- **Symptom:** **A Wiom Ops user sees** a manual-review notice in Wiom Hub's mark-lost dialog when a Netbox has no recorded type or install date.
- **Cause:** Wiom Hub pairs a blocked quote or an unknown date with that notice. Asset Custody OS refuses both the quote and the confirm for an untyped Netbox, so an untyped Netbox cannot be marked lost on this route at all. Compensation OS never sees it. An undated Netbox does go through, and Compensation OS prices it at band 1. No review queue exists for either case. The earlier note said Compensation OS drops an untyped Netbox on this route; that is wrong here.
- **Effect:** The Wiom Ops user expects a review that nothing performs. For an untyped Netbox, the user cannot finish the mark-lost at all.
- **Risk to a solution:** Make the notice match each case: "cannot be marked lost" for a missing type, "priced at band 1" for a missing date.
<!-- code: wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:91-100; csp-os-yaml/services/csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:1446-1449, 1503-1505; csp-os-yaml/services/csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:1167-1190 -->

### ISS-NBREC-44 · The older pickup flow's report-unable call sends a field TAS rejects · builder note · confirmed · 03-field-recovery
- **Symptom:** None today. If a screen called the older pickup flow's report-unable, TAS would reject it.
- **Cause:** The CSP app's older pickup client sends `reason`; TAS needs a non-null `reason_code`. No screen calls this client; the main flow uses its own client, which sends the right field.
- **Effect:** A dormant defect; no CSP or record is affected now.
- **Risk to a solution:** Reusing the older client for any report-unable change needs the field fixed first.
<!-- code: wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/PickupApiService.kt:48-53, 79-82; wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RealPickupRepository.kt:167-178; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/dto/ReportUnableRequest.java:15-18 -->


### The cancel-success analytics event counts failed cancels · builder note · confirmed · 05-pickup-called-off (part of ISS-NBREC-74)
- **Symptom:** The customer app's cancel-success analytics event fires on every cancel reply the app reads as success, failed cancels included.
- **Cause:** The app tracks the event after any success-coded reply, from both the manage screen and chat. The customer backend sends failed cancels with that same code (ISS-NBREC-74).
- **Effect:** The event overstates cancelled pickups.
- **Risk to a solution:** Must not use this event as a count of cancelled pickups; read the customer SD order or the connection state.
<!-- code: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:142-146; CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2271-2274 -->


### ISS-NBREC-97 · The CSP app shows a task closed before the not-completed report is confirmed · builder note · confirmed · 03-field-recovery
- **Symptom:** **The CSP sees** a "reported" success message the moment they confirm report-unable, before TAS answers.
- **Cause:** The CSP app shows the success message first and calls TAS after. On failure it shows an error and keeps the task.
- **Effect:** A brief false success; a CSP who leaves at once may believe the pickup went back. TAS's record stays right.
- **Risk to a solution:** Display only. Base any send-back flow on TAS's answer, not the app's first message.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3254-3271; wiom-csp-app/.../ui/TaskDrilldownScreen.kt:1404-1411 -->

### ISS-NBREC-98 · The pickup's update history skips closing, approval and (re)assignment events · builder note · confirmed · 04-photo-review
- **Symptom:** The pickup's update history in the CSP app stops short once a task ends.
- **Cause:** TAS builds the history from its attention log. It writes entries for acknowledge, photo submission, rejection and timers, but none for report-unable, recovery confirmation, approval, or assignment and reassignment.
- **Effect:** The history reads as incomplete. TAS keeps only the latest assignee and a reassignment count, so who held the task over time is not in TAS.
- **Risk to a solution:** Display only, unless a solution needs assignment history; then it must add it, since TAS does not keep it.
<!-- code: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:76, 130, 150-185, 226-262; csp-tas-service/.../VerificationCallbackServiceImpl.java:237; csp-tas-service/.../NbrecTimelineQueryServiceImpl.java:89-96 -->

### ISS-NBREC-99 · A "resolve" action is offered in states where it will fail · builder note · confirmed · 03-field-recovery
- **Symptom:** The CSP app offers its "resolve" entry on a pickup in every state but resolved or spent attempts, including under review, failed and cancelled. Under review, the CSP sees an "acknowledgement failed, try again" message on every tap.
- **Cause:** The app hides the entry only for resolved and spent attempts. The flow then acknowledges first unless the task's reason shows it was acknowledged. Under review the reason is the photo upload, so the app asks TAS to acknowledge, and TAS refuses anything not pending.
- **Effect:** A retry that never succeeds. TAS's guards hold, so no record goes wrong.
- **Risk to a solution:** Display and routing only. Gate actions on TAS's allowed actions.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:456-458, 655-663; wiom-csp-app/.../viewmodel/HomeViewModel.kt:3219-3230; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:60-66 -->


### ISS-NBREC-111 · Asset Custody's duplicate check for deactivation never matches · builder note · confirmed · 01-pickup-raised
- **Symptom:** A replayed deactivation is never caught as a duplicate by Asset Custody OS.
- **Cause:** Asset Custody OS checks for a duplicate under a key built from the connection id, but records the event under a key built from the Netbox id (`accidental`). On a replay, the lookup by connection finds nothing, because the first pass cleared the Netbox's current connection. Asset Custody OS answers "unlinked signal" with HTTP 202, so the replay changes nothing and is not retried.
- **Effect:** Internal only. Replays show as "unlinked signal" in logs. The processed-event table never holds a matching row. The swap failure that the first pass causes is ISS-NBREC-196, not this defect.
- **Risk to a solution:** Fix the key mismatch before adding any side effect ahead of the custody lookup, or it runs again on every replay. Do not count "unlinked signal" logs as real unlinked Netboxes.
<!-- code: csp-os-yaml/services/csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:48, 50-55, 85, 1056-1070; csp-os-yaml/services/csp-asset-custody-service/.../api/GlobalExceptionHandler.java:58 -->

### ISS-NBREC-114 · Scan-confirmed payouts carry no connection reference (money itself is correct) · builder note · confirmed · 06-csp-money
- **Symptom:** Payout events from a CSP scan carry an empty connection id.
- **Cause:** On entry to awaiting recovery, Asset Custody OS moves the connection id to the last-connection field and clears the current one. The scan path then reads the current field, always empty in that state (`accidental`). Compensation OS copies it into the payout event. The warehouse-return path reads the right field. Compensation OS's ledger entry stores no connection id on any recovery payout.
- **Effect:** Analytics only. Scan payouts cannot be joined to the connection; they can be joined by Netbox id. No money moves wrongly.
- **Risk to a solution:** Join recovery payouts by Netbox id and recovery time, not by connection id. A new emitter in a post-recovery state must read the last-connection field.
<!-- code: csp-os-yaml/services/csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:77-78; csp-os-yaml/services/csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:368-369, 1339, 1372-1375; csp-os-yaml/services/csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:1071, 1082-1093 -->

### ISS-NBREC-116 · Every recovery payout is recorded as wallet type RECOVERY_RETURN, even a pickup · moved to issues.md (Low) on 2026-10-02 · 06-csp-money
- **Symptom:** Payment Settlement OS writes every recovery payout as wallet type `RECOVERY_RETURN`. It never writes `RECOVERY_PICKUP`.
- **Cause:** Compensation OS sends its credit type ("RECOVERY_PICKUP" or "RECOVERY_RETURN") in the recovery-type field. Payment Settlement OS checks that field against "CSP_PICKUP", which never matches (`accidental`).
- **Effect:** Wallet data and its label cannot tell a pickup from a self-drop or a warehouse return. The amount is right.
- **Risk to a solution:** Read the recovery method from Asset Custody OS or the payout event's credit type, not from the wallet type. A fix changes both ends together and must decide how a warehouse return is labelled, since no wallet type exists for it.
<!-- code: csp-os-yaml/services/csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:1059-1060, 1082-1093; csp-os-yaml/services/csp-compensation-service/.../domain/event/outbound/CompRecoveryPayoutIssued.java:17-28; csp-os-yaml/services/csp-payment-settlement-service/.../application/impl/InboundEventProcessingServiceImpl.java:825-826, 845-853; csp-os-yaml/services/csp-payment-settlement-service/.../api/appwallet/AppWalletFacadeService.java:767-768 -->

### ISS-NBREC-119 · The "recovery complete" banner never shows the amount earned · builder note · confirmed · 06-csp-money
- **Symptom:** **The CSP sees** "recovery complete" on a finished pickup, never with an amount.
- **Cause:** The CSP app adds the amount only when the task's display field (`commissionDisplay`) is filled. The CSP gateway always sends it empty for pickup tasks.
- **Effect:** Display only. The CSP sees the amount in the wallet, not on the pickup.
- **Risk to a solution:** An amount on a finished pickup must come from the actual payout for that Netbox, since a pickup can finish with no payout. Do not fill it from the payout setting alone.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:486-491; csp-os-yaml/services/csp-gateway-service/.../home/service/HomeFacadeService.java:436-437; csp-os-yaml/services/csp-gateway-service/.../feed/service/HomeFeedService.java:573 -->

### ISS-NBREC-121 · Damage and loss pricing put a Netbox at exactly 12/24/36 months in different age bands · builder note · confirmed · 06-csp-money
- **Symptom:** A Netbox exactly 12, 24 or 36 months old falls in one age band for the damage cap and the next band for loss pricing.
- **Cause:** Compensation OS's damage cap uses "up to and including" cutoffs and applies the floor only in band 4. Loss pricing uses "below" cutoffs and applies the floor in every band. Intent unknown.
- **Effect:** None today. No reachable code calls the damage classification (ISS-NBREC-163), and at code defaults the damage cap never binds. Loss pricing uses one rule throughout.
- **Risk to a solution:** If damage classification is turned on, or band months, rates or the floor are retuned, unify the two band rules first. A floor change also moves loss pricing.
<!-- code: csp-os-yaml/services/csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:1245-1267, 1531-1542; csp-os-yaml/services/csp-compensation-service/.../domain/service/CustodyLossPricingCalculator.java:19-22, 54-58, 86-97 -->

### The carry-fee overflow sweep on wallet credits never finds a due · Low · confirmed · 06-csp-money (was ISS-NBREC-130)
- **Symptom:** the sweep that settles carry-fee overflow dues from each wallet credit always finds none.
- **Cause:** nothing writes a due of that category. Payment Settlement OS records carry-fee overflow as an amount the CSP owes, and the general auto-adjust in the same credit step clears it [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/WalletServiceImpl.java:806-811,832-850; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/persistence/RecoverableDueRepository.java:104-111; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:960,1062,1349; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/LiabilityServiceImpl.java:267-287]].
- **Effect:** none on money; the sweep is dead code.
- **Risk to a solution:** a change that starts writing dues of that category could collect the same carry fee twice, once by the sweep and once by the auto-adjust (`inferred`).

### Two refund pushes carry the refunded amount in a field named "deducted" · Low · needs data · 06-csp-money (was ISS-NBREC-132)
- **Symptom:** the push data for a loss-charge reversal to the wallet or to the Security Deposit names the refunded amount `wallet_deducted` or `sd_deducted`.
- **Cause:** field names in the CSP notification service [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:670-711]].
- **Effect:** the value is right. Message copy built on the name could call a refund a charge; the CleverTap template text is not in the repo.
- **Risk to a solution:** copy only.

### The late-fee message at order creation almost never fires · Low · needs data · 07-customer-refund (was ISS-NBREC-139)
- **Symptom:** the customer profile service sends the late-fee message at order creation only when the day-0 tier carries a fee. If a config charges from day 0, the customer gets it together with the pickup or self-drop message.
- **Cause:** the fee at creation is priced at day 0, and a code comment says it is meant to be ₹0 then [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:210-212,314-328,967-1000]].
- **Effect:** none while day-0 tiers are ₹0. Tier values are polygon data (UNKNOWN).
- **Risk to a solution:** messaging only.


### ISS-NBREC-157 · The blocked-pickup correction window takes any value of 1 minute or more · builder note · confirmed · 06-csp-money
- **Symptom:** Asset Custody OS uses a window that sets how long after a Wiom Ops correction a pickup task must appear. Any value of at least 1 minute is accepted.
- **Cause:** Asset Custody OS checks only that the setting is present and at least 1. A code comment records that the intended 5–30 minute range is left to whoever sets the value (`deliberate`). Prod reads it from Parameter Store (UNKNOWN).
- **Effect:** Too small a value marks blocked pickups "corrected but not raised" early; too large a value delays that by hours. That outcome writes only a warning log. No money moves.
- **Risk to a solution:** Changes no decision: the decision-level facts are the lever itself and that the outcome reaches only a log. Read the prod value before relying on any window length.
<!-- code: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/config/AssetCustodyParameters.java:276-282; csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:252; csp-os-yaml/services/csp-asset-custody-service/.../application/impl/BlockedPickupCorrectionServiceImpl.java:142, 180-189 -->

### ISS-NBREC-160 · The CSP app says a finished pickup closes after some hours, but nothing closes it · builder note · confirmed · 02-pickup-assignment
- **Symptom:** **The CSP sees** a note on a finished pickup that it will close by itself in a number of hours (48, **code default** in TAS and in the app).
- **Cause:** TAS returns the auto-close hours only for display. The task is already finished, and no job closes anything. How long a finished pickup stays listed comes from a separate retention setting (30 days, **code default**), counted from the task's last attention time.
- **Effect:** The note differs from how long the item stays in view. No money or action depends on it.
- **Risk to a solution:** Changes no decision. Do not design on an auto-close event or state; none exists.
<!-- code: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/NbrecCandidateDetailController.java:132; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/infrastructure/config/NbrecParameters.java:43, 61; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:467-471; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/TasCandidatesServiceImpl.java:69-77; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:303-311 -->

### ISS-NBREC-161 · The pickup group line has no "Wiom is handling this pickup" case · builder note · confirmed · 02-pickup-assignment
- **Symptom:** On the CSP app's home feed, the pickup group line never says that Wiom is working on a pickup.
- **Cause:** The CSP gateway chooses the line from nine cases. A code comment records that the tenth, a takeover by Wiom, was left out on purpose: no pickup state, reason or flag in TAS expresses a takeover (`deliberate`).
- **Effect:** The line cannot report a takeover because no takeover exists in the pickup workflow. The decision-level fact, that the Wiom Ops team cannot take over or move a pickup task, sits under ISS-NBREC-36.
- **Risk to a solution:** Changes no decision on its own. A takeover line first needs a takeover state or flag in TAS.
<!-- code: csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/NbrecBatchLineComposer.java:22-39, 57-67; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/model/CandidateState.java:9-27 -->

### ISS-NBREC-162 · A dormant pickup-specific detail screen is commented out · builder note · confirmed in part · 02-pickup-assignment
- **Symptom:** The CSP app shows the shared pickup detail, not the pickup-specific one, and the "tries used" line under a rejection is hidden.
- **Cause:** Both are **removed in code** with a "REVERT … uncomment" note; bringing either back needs an app release.
- **Refuted in part:** The v2 claim that acknowledging has no entry point is wrong at development@8b27cdebe. TAS offers acknowledge as the main action on a pickup no one has acknowledged, and the CSP app sends it. The app also acknowledges before an assignment.
- **Effect:** **The CSP sees** whether a rejection was the last one, from the banner, but not how many tries are used. That gap is already a builder note under 04-photo-review ("CSP app hides tries left"). The dormant screen also covers fewer task states than the live one (ISS-NBREC-202).
- **Risk to a solution:** Changes no decision. Do not count the dormant screen as live, and do not restore it as is.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:943-970; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:124, 426-440, 555-575; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/TasCandidatesServiceImpl.java:131-145; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1989-1990, 2565-2568 -->

### ISS-NBREC-165 · Two message queues for recovery start and resolve have no listener · builder note · confirmed · 07-customer-refund
- **Symptom:** The customer profile service declares two durable queues for "recovery started" and "recovery resolved".
- **Cause:** A code comment says a listener "will be added later". No listener exists, and nothing publishes to the queues. The live path is a direct call from the customer backend.
- **Effect:** None today. This is a mechanism detail.
- **Risk to a solution:** Changes no decision. Do not publish to these queues without adding a consumer; any change to how recovery starts must change the customer backend's calls.
<!-- code: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/config/RabbitMQConfig.java:13-16, 21-22, 44-52; customer-profile-service/.../controller/SecurityDepositController.java:56-69; customer-java/src/main/java/com/wiom/client/customerprofile/CustomerProfileServiceClient.java:24-28 -->

### ISS-NBREC-166 · The connection-keyed deactivation request has no producer · builder note · confirmed · 01-pickup-raised
- **Symptom:** Connection Lifecycle OS accepts two customer deactivation requests: one keyed by connection, one keyed by customer. Only the customer-keyed one is sent.
- **Cause:** The shared event contract names the customer app as producer of the connection-keyed request, but no readable code sends it. The customer backend sends the customer-keyed request. That handler skips the source check, but it looks up only active or paused connections, which has the same effect as the other handler's state check. Both write the same deactivation reason.
- **Effect:** None live: both paths accept the same connection states (`inferred`).
- **Risk to a solution:** Changes no decision. A change to deactivation checks or rescue must cover the customer-keyed handler. The stored reason does not show which path fired.
<!-- code: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/application.yml:106-110; csp-os-yaml/services/csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:692-742, 745-795, 1673-1687; csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/connection/UserDeactivationRequest.java:7-11; customer-java/src/main/java/com/wiom/client/csplifecycle/CspConnectionLifecycleClient.java:19; customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:157-173 -->

### ISS-NBREC-168 · Two debug-only CSP app screens show hard-coded payout and charge outcomes · builder note · confirmed · 06-csp-money
- **Symptom:** A loss-feed screen and a recovery-success screen in the CSP app show hard-coded payout and charge outcomes that differ from what the backend does.
- **Cause:** Only the Netbox debug screen links to them, and the CSP app offers that screen only in debug builds (**build flag**). No live route reaches them.
- **Effect:** None for CSPs on release builds. A tester on a debug build can take the hard-coded outcomes as real.
- **Risk to a solution:** Display only. Do not copy their outcomes into a live surface; drive any payout or charge message from Compensation OS and Payment Settlement OS.
<!-- code: wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/navigation/NetBoxNavGraph.kt:402-424; wiom-csp-app/feature/netbox/.../ui/NetBoxDebugScreen.kt:265-266; wiom-csp-app/feature/netbox/.../ui/NetBoxHomeScreen.kt:154-156; wiom-csp-app/feature/netbox/.../ui/LossFeedScreen.kt; wiom-csp-app/feature/netbox/.../ui/RecoverySuccessScreen.kt -->

### ISS-NBREC-169 · Wiom Hub's reject-photo dialog does not check the reason's length · builder note · confirmed · 04-photo-review
- **Symptom:** A Wiom Ops user who rejects a pickup's photos with a short reason gets an error and must type it again.
- **Cause:** Wiom Hub checks only that the reason is not blank. TAS needs 10 to 500 characters (**code default**) and refuses anything else.
- **Effect:** A wasted round trip. TAS's rule holds, so no record goes wrong.
- **Risk to a solution:** Input check only. Keep TAS's rule as the one that counts.
<!-- code: wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:79, 446; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:183-198; csp-tas-service/src/main/resources/application.yml:464-465 -->

### ISS-NBREC-192 · A pickup push or link opens Home, not the pickup · builder note · confirmed · 02-pickup-assignment
- **Symptom:** Tapping the new-pickup or pickup-assigned push, the CSP payout push, or a link to a pickup task leaves the CSP on Home.
- **Cause:** csp-notification-service names one page for pickup pushes; the CSP app's link router names another for pickup links. The CSP app's page handler covers neither: it handles install and restore tasks only. The payout page is logged as "not yet implemented". Unknown pages stay on Home.
- **Effect:** The CSP must find the pickup in the feed. What the CSP is told does not change, only where the tap lands.
- **Risk to a solution:** Changes no decision. A fix needs one page name across the CSP notification service, the link router and the page handler, plus an app release.
<!-- code: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:56, 152, 292; wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt:8, 22, 58; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3468-3540 (install and restore only; belief-break not implemented; else stays on Home); wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/navigation/DeepLinkRouter.kt:435 -->

### ISS-NBREC-193 · The new-pickup push carries the recovery start as its time · builder note · confirmed · 02-pickup-assignment
- **Symptom:** csp-notification-service stamps the new-pickup push event with the time Netbox recovery started. Install, restore and ISP renewal task pushes use the task's creation time.
- **Cause:** TAS's task-created event carries no creation time, so the translator uses the recovery start. If that is missing it uses the current time.
- **Effect:** A delayed or replayed event reaches the push provider back-dated. Whether that changes delivery or ordering is UNKNOWN (push provider behaviour sits outside code). The push content and quiet-hours gap is ISS-NBREC-239.
- **Risk to a solution:** Changes no decision. Do not use the push event's time as the pickup creation time.
<!-- code: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:95, 146, 163-166, 178 -->

### ISS-NBREC-202 · The dormant pickup detail screen covers fewer states than the live one · builder note · confirmed · 02-pickup-assignment
- **Symptom:** The pickup-specific detail screen in the CSP app is **removed in code** (ISS-NBREC-162). Its state rules cover acknowledged, retry rejection and delegated overdue, and fall to "unknown" for the rest.
- **Cause:** The screen picks its view from the task's reason code and state; any case it does not list maps to an unknown banner with no actions.
- **Effect:** None today, since the live screen handles these states. Restored as it is, the screen would show no actions for a final rejection, a cancelled or failed task and a self-held overdue pickup.
- **Risk to a solution:** Changes no decision. Do not count the dormant screen as live, and do not restore it as is.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:943-972; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecDrilldownContent.kt:266-287, 326 -->

### ISS-NBREC-205 · Wiom Hub's reject example text equals the automated rejection reason · builder note · confirmed · 04-photo-review
- **Symptom:** Wiom Hub's photo-reject box shows "Photos unclear — please resubmit" as its example. TAS uses the same text when an automated rejection arrives with no reason.
- **Cause:** The example text and TAS's default reason are the same words. TAS's rejection-source field tells staff and automated rejections apart; its backfill marks every old row carrying that text as automated.
- **Effect:** A Wiom Ops reviewer who types the example reads, in the reason text, like an automated rejection (`inferred`). Only the source field separates them, and backfilled rows can be mislabelled.
- **Risk to a solution:** Changes no decision. Measure staff and automated rejections by the source field, not the reason text.
<!-- code: wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:428; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:53; csp-os-yaml/services/csp-tas-service/src/main/resources/db/migration/V089__nbrec_add_rejection_reason_source_to_verification_records.sql:15 -->


### ISS-NBREC-216 · The pickup's map link searches the address text, not the customer's stored location · builder note · confirmed · 03-field-recovery
- **Symptom:** In the CSP app and the Technician App, the pickup's map link opens a map search for the shown address words. A vague address can put the pin away from the customer's home.
- **Cause:** Both apps build a free-text map search from the address string. TAS stores the customer's saved-address id, and the CSP gateway passes it to the pickup detail, but neither app uses it. The install task's detail uses coordinates when it has them. Intent unknown.
- **Effect:** A CSP or Technician can go to the wrong place, then report the customer unreachable. Neither the pickup task nor the payout records that the map was the cause.
- **Risk to a solution:** Link only. A routing aid must resolve the saved-address id, which today only the customer backend can do; the pickup task's address is a snapshot never refreshed. With no address at all, see ISS-NBREC-217.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:205-219; Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:445-470; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:122; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/dto/response/NbrecDetails.java:24; wiom-csp-app/feature/home/.../ui/drilldowns/install/InstallDrilldownContent.kt:1135-1145 -->

### ISS-NBREC-219 · The wallet entry's "pickup confirmed" time is when the payout was issued · builder note · confirmed · 06-csp-money
- **Symptom:** **The CSP sees** "पिकअप कन्फर्म" (pickup confirmed at) on a recovery wallet entry. The time shown is when Compensation OS issued the payout, not when the recovery was confirmed.
- **Cause:** Payment Settlement OS writes the recovery-confirmed time into the entry's remarks from the payout event's issue time.
- **Effect:** Under event lag or a replay, the time differs from when the CSP scanned. Matching wallet entries to pickups by this time can fail.
- **Risk to a solution:** Display and analytics only. Asset Custody OS's audit row and TAS's recovery-confirmed event carry the real confirmation time.
<!-- code: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:775-781, 840-842; csp-payment-settlement-service/.../api/appwallet/AppWalletFacadeService.java:615; wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/components/WalletComponents.kt:632; wiom-csp-app/app/src/main/assets/wallet_labels_v1.2_hi_en.json:1022-1024 -->

### ISS-NBREC-220 · Each pickup timeline entry names the current assignee, not who acted · builder note · confirmed · 02-pickup-assignment
- **Symptom:** After a re-delegation, every past entry on the pickup timeline names the new member.
- **Cause:** TAS fills each entry's actor on every read from the pickup task's current assignee (the CSP when none). A code comment records this as chosen to avoid a name lookup per entry (`deliberate`).
- **Effect:** The timeline misattributes past steps.
- **Risk to a solution:** Do not use it as an audit trail or for member credit (ISS-NBREC-218).
<!-- code: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/NbrecTimelineQueryServiceImpl.java:32-35, 138, 144-152 -->

### ISS-NBREC-222 · Link analytics count a pickup link as opened in app before the page handler runs · builder note · confirmed · 02-pickup-assignment
- **Symptom:** The CSP app logs every pickup link activation as opened in app, including links that land on Home.
- **Cause:** The CSP app's link router reports "in app" for any page-name result before the page handler has run; the handler drops pages it does not know (ISS-NBREC-192).
- **Effect:** Open-rate numbers for pickup links overstate how many CSPs reached the pickup.
- **Risk to a solution:** Analytics only. Do not use link-open counts as proof a CSP saw a pickup.
<!-- code: wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/navigation/DeepLinkRouter.kt:54, 110-122 -->

### ISS-NBREC-223 · The scan log loses the label-check rejection reason · builder note · confirmed · 03-field-recovery
- **Symptom:** When the label-text check rejects a matching barcode, the scan-attempt line TAS stores says the Netbox id was not found.
- **Cause:** The CSP app's scanner reports the text-check failure, then a debug callback for the same frame overwrites the stored result with id not found and no id read. Only the last frame of each attempt is logged. The rejection survives only as marker text in the barcode or OCR text fields. Intent unknown.
- **Effect:** ISS-NBREC-204 cannot be measured from the reason field; counts from marker text undercount.
- **Risk to a solution:** Log only. Do not read id-not-found lines as a wrong or unreadable Netbox. The Technician App sends no scan attempts at all (ISS-NBREC-209).
<!-- code: wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/DeviceIdAnalyzer.kt:121-133; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:187-201; wiom-csp-app/feature/pickup/.../screens/ScannerScreen.kt:254-269 -->

### ISS-NBREC-224 · The scan fail sheet blames the barcode whatever the cause · builder note · confirmed · 03-field-recovery
- **Symptom:** Every failed task scan shows one sheet, with tips that the barcode must be clearly visible and to scan in good light.
- **Cause:** The CSP app uses one failed state for no read, the wrong Netbox, a matched barcode rejected by the label check (ISS-NBREC-204), a failed proof upload and a server error after a match. Intent unknown.
- **Effect:** After a label-check rejection, the barcode tip pushes the CSP to frame less label text, which makes the next rejection likelier. After an upload failure, it suggests the scan was wrong.
- **Risk to a solution:** Copy only. Better guidance needs the scanner to tell causes apart, which it does not keep today (ISS-NBREC-223).
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:401-411; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:74, 103-116 -->

### ISS-NBREC-226 · A delegated pickup's detail shows an on-track banner beside a phone-clock deadline pill · builder note · confirmed · 02-pickup-assignment
- **Symptom:** **The CSP sees** an information banner naming the member on a delegated pickup, beside a deadline pill that can turn red as overdue.
- **Cause:** The CSP app maps delegated states to an information banner. The deadline pill works out urgency from the deadline and the phone's clock, with install-task wording, not from TAS's urgent and overdue state.
- **Effect:** The CSP sees mixed urgency on one screen. Other surfaces judge overdue in other ways (ISS-NBREC-100, ISS-NBREC-101).
- **Risk to a solution:** Display only. A reminder or escalation must name one overdue rule.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:241-247, 413-458; wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ScheduleSection.kt:55-56, 165-168 -->

### ISS-NBREC-227 · Group-list rows never show who a pickup is delegated to · builder note · confirmed · 02-pickup-assignment
- **Symptom:** In the CSP app's pickup group, a row never names the member a pickup went to. A delegated, started pickup reads the same as one the CSP holds.
- **Cause:** On the v2 feed the CSP gateway sends each group row TAS's raw state, line template and threshold, with no assignee name and no delegated state. Only the single-pickup detail carries the member.
- **Effect:** The CSP must open each pickup to see who holds it. TAS's record and the group's delegated count stay right.
- **Risk to a solution:** Display only. A solution that needs "who holds what" at a glance must add the member to the group row.
<!-- code: csp-os-yaml/services/csp-gateway-service/.../feed/service/HomeFeedService.java:792-818; csp-os-yaml/services/csp-gateway-service/.../feed/dto/response/BatchItemResponse.java:10-24 -->

### ISS-NBREC-230 · The scan-attempt analytics event is double-counted in the CSP app and success-only in the Technician App · builder note · confirmed · 03-field-recovery
- **Symptom:** Scan-attempt counts from analytics are wrong in both apps.
- **Cause:** The CSP app sends `nbrec_ocr_scan_attempted` twice per attempt under one name: one copy with only an outcome (on match and on timeout), and one with matched, the attempt number and the scan session. A code comment says the first copy no longer fires on match, but it does. The Technician App sends the event only on a match.
- **Effect:** CSP-app attempts are double-counted; Technician scan accuracy reads 100% by construction.
- **Risk to a solution:** Analytics only. Count CSP-app attempts only from copies with an attempt number, or from TAS's scan log. Never measure accuracy from the Technician event (ISS-NBREC-209).
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:54-59, 112-138, 147-174; Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrViewModel.kt:66-72 -->

### ISS-NBREC-235 · After a failed delegation, the CSP app's open pickup detail keeps naming the teammate · builder note · confirmed · 02-pickup-assignment
- **Symptom:** **The CSP sees** an "assign failed" message beside a pickup detail that still says it went to the teammate.
- **Cause:** Before the acknowledge and assign calls, the CSP app writes the teammate into its copy of the pickup. On failure it restores only from the Home feed's copy of the task. The v2 feed carries pickups only inside the group card, so no copy exists and nothing is restored. The detail stays wrong until it reloads. One cause of the failure is ISS-NBREC-211.
- **Effect:** The CSP believes the teammate has it. TAS holds no member, so the Technician never sees the pickup. If the acknowledge worked and the naming failed, the pickup is under way and held by the CSP.
- **Risk to a solution:** Display only. Base any delegation follow-up on TAS's record, not the app's first copy.
<!-- code: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1944-2008 -->

## Budget pass 2026-10-02 · detail moved out of the core and cards

Cut from `00-core.md` and stages 02, 03, 04 and 07 to bring them under budget. None of it changes a decision; each
item still holds in code at the refs in `provenance.md`. Where a fact moved to an issue rather than here, the
card now cites the issue.

- **03 · number lookup order.** At call time the CSP gateway resolves the customer's number from the connection,
  then the customer backend, then the booking service as fallback; TAS's stored copy plays no part.
- **03 · map search.** The CSP app searches the map by the address text TAS copied (see ISS-NBREC-216 above).
- **03 · scan-attempt frames.** The view link for a frame in TAS's scan-attempt log expires after 7 days.
- **03 · scan-success amount.** The sheet reads a display field the CSP gateway always sends empty for pickups, not
  the Compensation OS rate the task carries for the pre-visit line (detail of ISS-NBREC-118).
- **03 · report-unable sheet.** The CSP app shows "closed" before TAS answers (see ISS-NBREC-97 above).
- **03 · per-Netbox charge list.** An app comment says the per-Netbox list of upcoming and taken charges failed on
  QA (card 6 §10 keeps the question).
- **03 · charge warning edge.** A due dated past the next collection date shows no ₹200 before collection (card 6
  §3 keeps the rule: only dues collecting on the next date show).
- **03 · blank-image upload.** The blank proof image's upload already blocks on the network, so an offline match
  fails before confirmation.
- **03 · camera logging.** Logs record a camera start failure as a scan timeout and a camera refusal not at all.
- **04 · Wiom Hub review list.** The pending-photo list sorts newest-created first, and its pending filter also
  returns closed tasks.
- **04 · timeout reason text.** A timeout rejection shows the raw code (see "Timeout rejection shows a raw code"
  above).
- **02 · member push routing.** The member push does not need TAS's producer list: TAS's publisher and the routing
  registry route by subscription alone.
- **02 · install-day reminder.** It runs on a daily EventBridge cron that makes TAS scan open install tasks.
- **02 · cancel display.** The CSP gateway passes the cancel reason to the CSP app, which shows every cancel alike.
- **02 · customer lookup.** TAS's one-time customer lookup goes through Connection Lifecycle OS, then the customer
  backend.
- **02 · Do Not Disturb.** The new-pickup push does not bypass Do Not Disturb; a restore task's push does
  (ISS-NBREC-239 keeps the deadline gap).
- **07 · message text.** The copy of refund messages sits in message-orchestrator templates, which no read
  reached (an open question the card dropped).
- **Core · reward fallback.** The pre-visit reward line shows ₹50 when the CSP gateway's read of Compensation OS
  fails (ISS-NBREC-198).
- **Core · swap-only timer.** Asset Custody OS's callback timer is off by code default and serves only swap
  (a lever).

## Round 2 (2026-10-02) · detail moved to keep cards under budget

- **08 · return flags.** Asset Custody OS's flag names: 3PL return from lost `THREEPL_RECOVERY`, 3PL from elsewhere `THREEPL_ANOMALY`, CSP return from deployed `WRONGFUL_PICKUP`. No readable service reads them.
- **01 · ₹200 display key.** The task's non-recovery value comes from Asset Custody config `customer-non-recovery-sd-deduction-paise`, a deploy setting with no code default.
- **01 · R15 message text.** The copy of the R15 message with amounts and a late-fee date is UNKNOWN (workflow rows not readable).
- **05 · decision points, long form.** (a) reversible needs a rescue-eligible stored reason, with no time limit; (b) an ended-plan cancel unwinds nothing; (c) the ISP renewal window decides active or paused; (d) restorable means awaiting recovery, lost or written off, same CSP; (e) charge back depends on due state and loss type.
- **06 · reward-line fallback.** The pickup task's reward line shows ₹50 when the CSP gateway's read of Compensation OS fails; the Netbox detail's line uses the gateway's own ₹50 (ISS-NBREC-198).
- **06 · mark-lost notice.** Wiom Hub shows a manual-review notice when a Netbox's type or date is missing (see "Wiom Hub promises a manual review" above).
- **07 · failed refund display.** After a failed payout the chat header shows the internet as active (see the 07 note above).
- **07 · gateway binding.** The customer app reaches the customer profile service through the customer gateway with a bearer token; customer-java calls it directly. Kept in ISS-NBREC-250.
- **03 · rescued-task scan, by door.** Main CSP-app door: a 409 refreshes Home with no toast (wiom-csp-app AppNavGraph.kt:1288-1294). Technician App: goes back to the drilldown with no message (Technician-App TechnicianNavHost.kt:583). Older flow: falls to the photo step; the submit error is stored, never read (wiom-csp-app feature/pickup PickupFlow.kt:75-79, :96-97).

## Round 3 (2026-10-02) · moved detail and code-settled points

- **Core §11 observables, long form.** Scan attempts by match (TAS log); photo verdicts by source and reason; loss reason with audit trigger; anomaly and cross-CSP flags; dues rolled to the next date.
- **02 · restore timeline precedent.** TAS's pickup timeline copies restore's, minus the member name and deadline.
- **02 · charge-card detail.** The Netbox-tab charge card now counts only Path B dues collecting on the next date; each pickup's own ₹200 line stays (stage 6 §5).
- **02 · unassigned reads as self.** TAS defaults a new pickup's assignee type to self, and the CSP app reads a pickup with no member as self-held, so "assign team" shows only when the pickup's details fail to load (wiom-csp-app CachingTaskRepository.kt:2613-2616; TAS ExecutionCandidateEntity.java:206).
- **02 · old drilldown.** A commented-out pickup drilldown allowed a change in delegated overdue; it never renders (wiom-csp-app TaskDrilldownScreen.kt:946).
- **02 · group line vs detail.** The group headline counts an under-way member-held overdue pickup as delegated overdue; the detail's state builder never does (gateway NbrecBatchLineComposer.java:163 vs NbrecStateSynthesizer.java:48).
- **01 · closing list caveat.** The gateway fills a row's task id with the connection id whenever Connection Lifecycle OS reports a task type, so a pickup prompt can show with no TAS task (AssuranceStripFacadeService.java:458-462).
- **05 · cancel wording.** The gateway's detail composer renders a report-unable cancel as "यह काम बंद हुआ"; the card label stays "Pickup cancelled" (NbrecReasonComposer.java:43).
- **Open point settled: TAS duplicate guard.** The guard method passed null is dead, but TAS still dedupes by event id, drops a repeat for the same Netbox and connection, supersedes one on another connection, and a database rule allows one open task per Netbox (TAS InboundEventProcessingServiceImpl.java:72-100, 402-417; V013 migration:76-78). Card 02 §1 stands.
- **JSON strictness (settled, round 4).** Asset Custody OS's recovery-confirmed endpoint parses its body with Spring's request-body binding; the service defines no custom mapper and Spring Boot 4 (Jackson 3) ignores unknown fields by default, so TAS's extra event fields cause no rejection (csp-asset-custody-service api/InboundEventController.java:148-157). The earlier "UNKNOWN" note was wrong.
- **Install retry job detail.** Re-drives parked booking-slot confirmations every 5 minutes, 288 tries (code default); runs on every pod, with no lock (ParkedBookingSlotConfirmationRetryJob.java:71, 167-175).

## Round 4 (2026-10-02) · moved detail

- **03 · precedents.** `install-slot-scheduling` (customer confirms a CSP's time) and `execution-blocker-reporting` (Technician send-back) exist but neither reaches pickup code.
- **03 · call lookup.** The number lookup falls back to the booking service; IVR cohort and app flag details sit in ISS-NBREC-175.
- **03 · scan-attempt log fields, full list.** Per attempt: scan flow, task id, session and attempt number, expected and read Netbox ids, match result and source, no-match reason (no text, id not found, text check failed, timeout), label-text flag, OCR text, barcode text, frame link (7-day view link), CSP id, app version, phone model, OS version, scan time (ScanAttemptLogServiceImpl.java:33-85). The main door's debug-text callback overwrites a text-check failure with id not found (NbrecOcrScanScreen.kt:187-196).
- **03 · analytics.** The main door fires a scan-attempt analytics event per attempt with a matched flag and no cause (a comment keeps the cause out on purpose); the Technician App fires it on a match only (NbrecOcrViewModel.kt:159-174).
- **06 · removed row.** Technician at pickup done: sees "pickup complete", no amount; Compensation OS credits only the CSP (now one line in §7).
- **08 · identifiers.** Entry and exit states: `CUSTOMER_RECOVERY_PENDING`, `RETURNED`, `DEACTIVATED`, `DEPLOYED`, `PENDING_DEACTIVATION`, late-recovery hold `RECOVERY_HOLD`; re-dispatch parks via `WIOM_INVENTORY`.

## v4 restructure (2026-10-03)

The folder moved to the v4 layout: `stages/` became `steps/` (git mv), `issues.md` split into `issues/NN-<step>.md`, and the core was cut to nine sections with a problem router. Everything cut is kept below, verbatim.

### Issue homes (id · severity · home file · pre-v4 title)

```
ISS-NBREC-01 | High | home issues/02-pickup-assignment.md | Recovery and pickup timers may not run in production
ISS-NBREC-02 | High | home issues/04-photo-review.md | An approved recovery photo can leave the pickup task stuck forever
ISS-NBREC-03 | High | home issues/04-photo-review.md | A final photo rejection leaves the CSP no way to prove the Netbox, and its "Wiom is looking into it" reaches nobody
ISS-NBREC-04 | Medium | home issues/04-photo-review.md | A verifier timeout is recorded as a human rejection and uses up an attempt
ISS-NBREC-05 | High | home issues/06-csp-money.md | "Wiom will handle it" on an unable-to-recover report is an immediate loss and ₹200 due
ISS-NBREC-06 | High | home issues/05-pickup-called-off.md | A bind to a live connection cancels the pickup but leaves the loss clock running
ISS-NBREC-07 | High | home issues/08-after-recovery.md | A recovered connection can stay open and be revived by a later recharge
ISS-NBREC-08 | High | home issues/01-pickup-raised.md | Many customer pickup requests never produce a CSP pickup task
ISS-NBREC-09 | High | home issues/06-csp-money.md | Accepting a self-drop pays the CSP nothing and leaves the pickup task open until a warehouse return
ISS-NBREC-10 | High | home issues/06-csp-money.md | Compensation OS prices a CSP-declared loss as if the Netbox were never recovering
ISS-NBREC-11 | Critical | home issues/06-csp-money.md | Reopening a wrongly-lost Netbox for recovery can charge the CSP twice
ISS-NBREC-12 | High | home issues/08-after-recovery.md | A warehouse return never reverses an earlier loss charge
ISS-NBREC-13 | Critical | home issues/08-after-recovery.md | A third-party warehouse return still pays the CSP a recovery reward
ISS-NBREC-14 | Medium | home issues/06-csp-money.md | An unrecorded Netbox type makes a loss free; a missing install date prices it wrong
ISS-NBREC-15 | Medium | home issues/06-csp-money.md | The same loss charge refunds differently depending on how the Netbox comes back
ISS-NBREC-16 | Critical | home issues/06-csp-money.md | The wrong-charge refund can pick the wrong record and pay out twice
ISS-NBREC-17 | Medium | home issues/06-csp-money.md | DAMAGE dues record only the highest pocket, so mixed-pocket refunds go wrong
ISS-NBREC-18 | Critical | home issues/03-field-recovery.md | Any CSP can act on another CSP's pickup and confirm recoveries with no proof
ISS-NBREC-19 | Critical | home issues/02-pickup-assignment.md | The recovery system's permission checks do not run
ISS-NBREC-20 | Critical | home issues/03-field-recovery.md | A recovery confirmation trusts whatever CSP and method the caller names
ISS-NBREC-21 | Critical | home issues/03-field-recovery.md | Accepting a self-drop has no ownership check and can seize another CSP's Netbox
ISS-NBREC-22 | Critical | home issues/03-field-recovery.md | A call-connection fallback hands any CSP a customer's real phone number
ISS-NBREC-23 | High | home issues/07-customer-refund.md | A hard-coded ₹500 payout cap blocks every larger customer refund
ISS-NBREC-24 | High | home issues/07-customer-refund.md | A failed refund leaves no record, and a resubmitted bank detail is silently dropped
ISS-NBREC-25 | High | home issues/07-customer-refund.md | Re-running a refund can knock a paid order back to processing or strand a failed one
ISS-NBREC-26 | High | home issues/05-pickup-called-off.md | A later recharge can cancel a refund that was already owed
ISS-NBREC-27 | High | home issues/07-customer-refund.md | The recovery completion route to the customer refund may have no caller at all
ISS-NBREC-28 | High | home issues/07-customer-refund.md | A failed lookup during pickup-closing silently skips the customer's refund
ISS-NBREC-29 | High | home issues/08-after-recovery.md | Two bulk record-closes mark pickups "picked" with no refund
ISS-NBREC-30 | Critical | home issues/01-pickup-raised.md | R15 and R25 silently undo a customer's self-drop choice
ISS-NBREC-31 | High | home issues/01-pickup-raised.md | A customer with no name gets a pickup but no refund order
ISS-NBREC-32 | High | home issues/01-pickup-raised.md | The pickup is sent before the refund order is built, so a failure strands the refund
ISS-NBREC-33 | High | home issues/08-after-recovery.md | A Hub-approved customer exit archives a customer who still holds the Netbox
ISS-NBREC-34 | Medium | home issues/06-csp-money.md | Each Netbox gets a one-shot loss timer, but its handler is a global sweep
ISS-NBREC-35 | Medium | home issues/02-pickup-assignment.md | URGENT and OVERDUE pickup states change only a badge
ISS-NBREC-36 | High | home issues/02-pickup-assignment.md | No path moves a pickup to another CSP, even on exit
ISS-NBREC-37 | High | home issues/01-pickup-raised.md | Netboxes mid-recovery are skipped by the exit retrieval
ISS-NBREC-38 | High | home issues/04-photo-review.md | TAS marks a pickup complete before custody agrees
ISS-NBREC-39 | Low | home issues/03-field-recovery.md | When a CSP reports it cannot complete a pickup, TAS keeps the free-text note but writes th
ISS-NBREC-40 | Medium | home issues/01-pickup-raised.md | Exit retrievals stamp no reason and can be reversed through stale data
ISS-NBREC-41 | High | home issues/03-field-recovery.md | The scan "proof" is a blank image
ISS-NBREC-42 | Low | home issues/03-field-recovery.md | Against fakes, the on-site scan's text check is weak. The CSP app and the Technician App a
ISS-NBREC-43 | Medium | home issues/04-photo-review.md | The photo verifier's address, reasons and labels are untrustworthy
ISS-NBREC-44 | High | home issues/04-photo-review.md | The older pickup flow is still live, through two doors with different records and proof
ISS-NBREC-45 | Medium | home issues/04-photo-review.md | After Asset Custody OS closes a Netbox recovery itself, TAS echoes a recovery confirmation that Asset Custody OS always rejects
ISS-NBREC-46 | Medium | home issues/01-pickup-raised.md | Only R15 starts an automatic lapse pickup; the other three triggers do not run
ISS-NBREC-47 | Critical | home issues/06-csp-money.md | The 30-day payout cut-off is skipped on the main pickup route
ISS-NBREC-48 | Medium | home issues/06-csp-money.md | The write-off total mixes days with money, and a write-off charges nothing
ISS-NBREC-49 | Low | home issues/02-pickup-assignment.md | A blocked-pickup correction records the Netbox as moving from lost or written off to deplo
ISS-NBREC-50 | Medium | home issues/06-csp-money.md | The ₹200 non-recovery charge is all or nothing and never expires
ISS-NBREC-51 | Medium | home issues/06-csp-money.md | With no go-live date, the ₹200 non-recovery charge is never collected
ISS-NBREC-52 | Critical | home issues/08-after-recovery.md | An exiting CSP is paid out in full while a Netbox charge is still open
ISS-NBREC-53 | Low | home issues/06-csp-money.md | The ₹200 non-recovery charge shown to the CSP and the ₹200 charged come from two unlinked 
ISS-NBREC-54 | Critical | home issues/05-pickup-called-off.md | A CSP mismatch leaves a loss charge in place and the pickup task open
ISS-NBREC-55 | Critical | home issues/08-after-recovery.md | An internal-team Netbox recovery starts carry fee on a CSP that never held the Netbox (latent: no caller sends it today)
ISS-NBREC-56 | Low | home issues/06-csp-money.md | Asset Custody OS ranks a CSP's free (no carry fee) Netboxes by receipt date, but starts a 
ISS-NBREC-58 | Low | home issues/06-csp-money.md | Code sets no default for the CSP payout for a Netbox recovery or the carry-fee rate. Compe
ISS-NBREC-59 | Critical | home issues/04-photo-review.md | Internal Netbox recovery and loss endpoints check nobody's identity
ISS-NBREC-60 | Critical | home issues/03-field-recovery.md | The custody-scan confirm doesn't check who holds the Netbox
ISS-NBREC-61 | Critical | home issues/06-csp-money.md | A past holder's self-revert misses the real charge
ISS-NBREC-62 | Medium | home issues/01-pickup-raised.md | Customer-keyed deactivation skips its only source check
ISS-NBREC-63 | Critical | home issues/02-pickup-assignment.md | Any CSP member can act on any of its pickups
ISS-NBREC-64 | High | home issues/07-customer-refund.md | A late payout result reopens a closed customer SD order
ISS-NBREC-65 | High | home issues/07-customer-refund.md | Failed payout events go out from unchanged payout records
ISS-NBREC-66 | High | home issues/07-customer-refund.md | A failed customer refund is silent and never retried
ISS-NBREC-67 | High | home issues/01-pickup-raised.md | Pickup creation reports success when it failed
ISS-NBREC-68 | High | home issues/07-customer-refund.md | Nothing stops two open customer SD orders for one customer
ISS-NBREC-69 | Critical | home issues/07-customer-refund.md | Per-customer refund-duplicate checks: removed in code, so Wiom can refund one customer twice
ISS-NBREC-70 | High | home issues/01-pickup-raised.md | The late fee charged and quoted disagree
ISS-NBREC-71 | High | home issues/07-customer-refund.md | Two definitions of "migrated" create ₹0 customer SD orders
ISS-NBREC-72 | Critical | home issues/07-customer-refund.md | One chat entry silently waives the pickup charge
ISS-NBREC-73 | High | home issues/05-pickup-called-off.md | A plan-inactive cancel says cancelled and cancels nothing
ISS-NBREC-74 | High | home issues/05-pickup-called-off.md | Every cancel failure is shown to the customer as success
ISS-NBREC-75 | High | home issues/08-after-recovery.md | The legacy pickup record and the recovery chain never reconcile
ISS-NBREC-76 | Low | home issues/08-after-recovery.md | Whether the legacy pickup chain still runs past its first step is unknown. The customer ba
ISS-NBREC-77 | Medium | home issues/04-photo-review.md | Two Wiom Hub pickup screens act on different records
ISS-NBREC-78 | Medium | home issues/08-after-recovery.md | Two Netbox ledgers can permanently disagree
ISS-NBREC-79 | Critical | home issues/08-after-recovery.md | A failed internal signal drops a warehouse return, so a returned Netbox can be marked lost
ISS-NBREC-80 | High | home issues/01-pickup-raised.md | Self-drop is invisible to the CSP platform
ISS-NBREC-81 | Critical | home issues/01-pickup-raised.md | System pickups recorded as customer requests
ISS-NBREC-82 | Medium | home issues/01-pickup-raised.md | A pickup trigger sends the pickup and the deactivation twice
ISS-NBREC-83 | High | home issues/01-pickup-raised.md | R15 ignores holds and treats lookup errors as nonpayment
ISS-NBREC-84 | Medium | home issues/01-pickup-raised.md | Missing legacy record, pickup proceeds anyway
ISS-NBREC-85 | Medium | home issues/07-customer-refund.md | Self-drop promises a full refund it doesn't pay
ISS-NBREC-86 | High | home issues/07-customer-refund.md | Pickup summary shows an invented late charge
ISS-NBREC-87 | High | home issues/06-csp-money.md | CSP told a refund is scheduled when it may stall
ISS-NBREC-88 | High | home issues/07-customer-refund.md | Unpaid customer shown as "refund completed"
ISS-NBREC-89 | Medium | home issues/02-pickup-assignment.md | Reward disappears from the screen while still payable
ISS-NBREC-90 | Low | home issues/02-pickup-assignment.md | On the CSP app's home feed, the CSP gateway's group line counts a CSP's own not-started pi
ISS-NBREC-91 | Medium | home issues/04-photo-review.md | Home card tells a finally rejected CSP to resend photos
ISS-NBREC-92 | Low | home issues/03-field-recovery.md | When Asset Custody OS declares a Netbox lost and TAS closes the pickup as failed (`FAILED`
ISS-NBREC-93 | Medium | home issues/02-pickup-assignment.md | "Send back to Wiom" hidden on delegated pickups and on started pickups gone overdue
ISS-NBREC-94 | Low | home issues/02-pickup-assignment.md | Wiom Hub's pickup-task list lets the Wiom Ops team filter by under way, completed, failed 
ISS-NBREC-95 | Low | home issues/07-customer-refund.md | On a customer's detail in Wiom Hub, the customer SD order panel lets a Wiom Ops user only 
ISS-NBREC-96 | Low | home issues/02-pickup-assignment.md | TAS sets a pickup's deadline from when the Netbox entered awaiting recovery (the recovery 
ISS-NBREC-98 | Low | home issues/04-photo-review.md | TAS writes entries in a pickup's updates list only for creation, acknowledgement, photo se
ISS-NBREC-100 | Medium | home issues/02-pickup-assignment.md | Five places decide overdue
ISS-NBREC-101 | Low | home issues/02-pickup-assignment.md | A delegated pickup never shows as overdue on its own row while TAS's timers are off. To de
ISS-NBREC-103 | Low | home issues/04-photo-review.md | Approved pickups are still counted as "being verified" until a recovery is confirmed. Appr
ISS-NBREC-104 | Low | home issues/03-field-recovery.md | "Start pickup" asks whether the Netbox is already back in hand, but only on the primary bu
ISS-NBREC-106 | Low | home issues/02-pickup-assignment.md | A Technician removed from a pickup is never told, and the task just vanishes from their fe
ISS-NBREC-107 | Low | home issues/04-photo-review.md | Photo proof carries no location and no working OCR flag, so fraud checks on it are impossi
ISS-NBREC-108 | Medium | home issues/05-pickup-called-off.md | A rescue can leave the connection paused when no ISP renewal window is open
ISS-NBREC-109 | Low | home issues/02-pickup-assignment.md | The reason a connection was deactivated never reaches the pickup task, so all pickups look
ISS-NBREC-110 | Medium | home issues/01-pickup-raised.md | Pickup trigger and displayed grace period disagree
ISS-NBREC-112 | Medium | home issues/02-pickup-assignment.md | A pickup correction that fails silently
ISS-NBREC-113 | Low | home issues/03-field-recovery.md | A report-unable loss records no actor, so who marked it is blank. When TAS cancels a task 
ISS-NBREC-115 | Low | home issues/06-csp-money.md | One recovery spell earns one payout: every payout route leaves awaiting recovery in one ve
ISS-NBREC-117 | Low | home issues/06-csp-money.md | Warehouse-return payouts send no notification. Compensation OS pays the ₹50 for a Netbox r
ISS-NBREC-118 | Medium | home issues/03-field-recovery.md | "₹50 added to your wallet" is shown before the payout is decided, and is always ₹50
ISS-NBREC-120 | Low | home issues/06-csp-money.md | Non-repairable damage would be charged the flat ₹200 instead of an age-based amount (unrea
ISS-NBREC-122 | Low | home issues/08-after-recovery.md | The write-off sweep can never fire while the retrieval-timeout window is shorter. Asset Cu
ISS-NBREC-123 | Low | home issues/08-after-recovery.md | Asset Custody OS prices a write-off and, when the CSP scans the Netbox back, reports that 
ISS-NBREC-124 | Medium | home issues/06-csp-money.md | Top-up requests repeat on each collection date with a deadline that keeps moving
ISS-NBREC-125 | High | home issues/08-after-recovery.md | The recovery payout skips the exit, restriction and FPV-hold checks, and a credit after exit S4 can never pay out
ISS-NBREC-126 | Low | home issues/06-csp-money.md | Compensation OS pays the ₹50 Netbox-recovery payout only when Asset Custody OS confirms a 
ISS-NBREC-127 | Low | home issues/06-csp-money.md | Tax withholding on the ₹50 recovery credit depends on two remote flags (register on credit
ISS-NBREC-129 | Low | home issues/06-csp-money.md | When Connection Lifecycle OS can't supply a CSP's free-holding allowance and Asset Custody
ISS-NBREC-131 | Low | home issues/06-csp-money.md | When a CSP scans back a lost Netbox whose charge was collected, the CSP sees a penalty rev
ISS-NBREC-133 | Low | home issues/03-field-recovery.md | After a CSP takes a Netbox back from a live home, the CSP app shows it in the CSP's stock 
ISS-NBREC-134 | Low | home issues/08-after-recovery.md | Asset Custody OS emits *Netbox return requested* on 3 of the 9 code paths that put a Netbo
ISS-NBREC-136 | Critical | home issues/04-photo-review.md | Wiom Hub's pickup screen opens to broad staff, and only the browser gates its actions
ISS-NBREC-137 | Low | home issues/07-customer-refund.md | Wiom Hub limits a Wiom CX user to one "add your UPI ID" reminder per customer per 12 hours
ISS-NBREC-140 | Critical | home issues/07-customer-refund.md | The late-fee step-up reads the customer's current deposit config, not the order's
ISS-NBREC-141 | High | home issues/07-customer-refund.md | The customer refund has no floor, so an over-deducted refund stalls
ISS-NBREC-142 | High | home issues/07-customer-refund.md | The pickup charge follows the customer's stated choice, not how the Netbox came back
ISS-NBREC-143 | Critical | home issues/07-customer-refund.md | With no deposit config id, the refund applies no deductions
ISS-NBREC-144 | Low | home issues/07-customer-refund.md | A customer SD refund's own payment record and its result event state the wrong amount. pay
ISS-NBREC-145 | Low | home issues/07-customer-refund.md | Three customer messages, sent when the customer SD order is created, when the late fee ste
ISS-NBREC-146 | Low | home issues/07-customer-refund.md | The UPI ID here is the customer's refund destination, not a CSP's. The customer profile se
ISS-NBREC-147 | Medium | home issues/05-pickup-called-off.md | Customer status reads grace period forever
ISS-NBREC-148 | Low | home issues/07-customer-refund.md | When the customer backend opens a customer SD order itself, it sends the CSP's mobile unde
ISS-NBREC-149 | Low | home issues/01-pickup-raised.md | Ways into the return flow other than the Manage page skip its checks. The Manage page offe
ISS-NBREC-150 | Low | home issues/01-pickup-raised.md | The customer backend listens for the legacy tickets service's pickup-created message, and
ISS-NBREC-151 | Low | home issues/02-pickup-assignment.md | csp-notification-service picks push recipients from a set event-to-role list in its config
ISS-NBREC-153 | Medium | home issues/02-pickup-assignment.md | Six of TAS's ten pickup events have no listener
ISS-NBREC-155 | Low | home issues/06-csp-money.md | Wiom Hub offers "mark as lost" only for idle, custodied and retrieval-pending Netboxes, fr
ISS-NBREC-158 | Low | home issues/02-pickup-assignment.md | The lever for the pickup deadline is TAS's recovery window (no code default; no f
ISS-NBREC-159 | Low | home issues/06-csp-money.md | Carry-fee dates and loss-settlement dates come from two settings in two services. Payment 
ISS-NBREC-163 | Low | home issues/08-after-recovery.md | Four Asset Custody OS actions have no caller in any readable app, Wiom Hub, gateway or ser
ISS-NBREC-164 | Low | home issues/07-customer-refund.md | Three per-polygon customer SD settings are stored, checked and returned by Polygon, but no
ISS-NBREC-167 | Low | home issues/08-after-recovery.md | Many status, reason and anomaly values across the pickup, custody, wallet and deactivation
ISS-NBREC-170 | Medium | home issues/07-customer-refund.md | Wiom Hub hides the fee waiver from the customers who need it most
ISS-NBREC-171 | Medium | home issues/01-pickup-raised.md | A customer pickup with no single live connection starts no CSP task
ISS-NBREC-172 | Low | home issues/02-pickup-assignment.md | TAS's pickup timers and attempt cap, and Compensation OS's recovery payout (no code defaul
ISS-NBREC-173 | Low | home issues/03-field-recovery.md | For a report-unable with the reason "other", only the CSP app asks for text of 3 character
ISS-NBREC-174 | Low | home issues/04-photo-review.md | TAS's *recovery confirmed* event already carries the task id, customer id, method and proo
ISS-NBREC-175 | Critical | home issues/03-field-recovery.md | The "masked" call can hand a CSP the customer's real number
ISS-NBREC-176 | Low | home issues/02-pickup-assignment.md | TAS keeps a closed pickup on the CSP's home feed for 30 days (**code default**; prod set b
ISS-NBREC-177 | Medium | home issues/06-csp-money.md | Path B losses never show the deduction on the Netbox detail
ISS-NBREC-178 | Low | home issues/02-pickup-assignment.md | The Technician App has no surface for a delegated pickup that is overdue and never start
ISS-NBREC-179 | Low | home issues/03-field-recovery.md | The CSP app sends a call context with each masked call, but the CSP gateway passes on only
ISS-NBREC-180 | High | home issues/05-pickup-called-off.md | A paid recharge can fail to rescue a pickup, yet still closes the customer's records
ISS-NBREC-181 | High | home issues/03-field-recovery.md | The CSP app shows a failed recovery scan as a success
ISS-NBREC-182 | Medium | home issues/01-pickup-raised.md | An open shifting task survives a customer recovery
ISS-NBREC-183 | High | home issues/08-after-recovery.md | A Wiom-side collection delay still charges the CSP the full loss value
ISS-NBREC-184 | Medium | home issues/08-after-recovery.md | Handing Netboxes to a Wiom agent may be recorded as a third-party return
ISS-NBREC-185 | Low | home issues/02-pickup-assignment.md | A pickup's place is often blank for the CSP. TAS stores the connection's zone id as the pl
ISS-NBREC-186 | High | home issues/03-field-recovery.md | The Technician App shows a failed recovery scan as a success, and can accept any Netbox
ISS-NBREC-187 | Low | home issues/08-after-recovery.md | When Asset Custody OS confirms a Netbox recovery, it moves the Netbox from awaiting recove
ISS-NBREC-188 | Critical | home issues/08-after-recovery.md | An exiting CSP's in-use Netboxes are moved to hand-back, then written off
ISS-NBREC-189 | High | home issues/06-csp-money.md | An exited CSP's unpaid Netbox liability never blocks their return
ISS-NBREC-190 | High | home issues/08-after-recovery.md | Exit OS's wait for Netbox resolution can never pass
ISS-NBREC-191 | Critical | home issues/08-after-recovery.md | A CSP that once held a Netbox can start, and cancel, its return
ISS-NBREC-194 | Medium | home issues/08-after-recovery.md | The gateway's exit block on Netbox orders never fires
ISS-NBREC-195 | High | home issues/01-pickup-raised.md | A Netbox swap from Wiom Hub never reaches custody
ISS-NBREC-196 | Medium | home issues/01-pickup-raised.md | Ending a connection mid-swap leaves the pickup naming the removed Netbox
ISS-NBREC-197 | Low | home issues/03-field-recovery.md | When a CSP's custody scan finds a Netbox bound to another CSP, Asset Custody OS saves a re
ISS-NBREC-198 | Low | home issues/02-pickup-assignment.md | The CSP gateway takes the CSP payout amount for Netbox recovery from two sources. For the 
ISS-NBREC-199 | Low | home issues/02-pickup-assignment.md | The CSP gateway decides whether to show the CSP payout on two views with two rules. The pi
ISS-NBREC-200 | Low | home issues/01-pickup-raised.md | Support Resolution sets every service request's customer-access state to enabled at intake
ISS-NBREC-201 | Low | home issues/03-field-recovery.md | Before TAS commits a Netbox recovery confirmation, it looks up the customer with two synch
ISS-NBREC-203 | Medium | home issues/04-photo-review.md | After a photo rejection the CSP app offers only more photos from the task
ISS-NBREC-204 | Medium | home issues/03-field-recovery.md | The scan's label-text check can reject the right Netbox
ISS-NBREC-206 | Low | home issues/08-after-recovery.md | Asset Custody OS keeps its own "connection deactivated" flag. It sets the flag, and clears
ISS-NBREC-207 | Medium | home issues/02-pickup-assignment.md | Turning the TAS scheduler on gives no urgent or overdue badge to pickups already open
ISS-NBREC-208 | High | home issues/03-field-recovery.md | A Technician's report-unable charges the CSP ₹200, tells the Technician the office will take over, and hides a failure
ISS-NBREC-209 | Medium | home issues/03-field-recovery.md | A Technician's scan recovery leaves no real image and no scan-attempt record
ISS-NBREC-210 | Low | home issues/02-pickup-assignment.md | An acknowledgement records no actor and no task-level time. TAS's acknowledge command take
ISS-NBREC-211 | Medium | home issues/03-field-recovery.md | Start or assign can be blocked by an acknowledgement that has already happened
ISS-NBREC-213 | High | home issues/03-field-recovery.md | The older pickup flow tells the CSP "pickup completed" before anything is complete
ISS-NBREC-214 | Medium | home issues/01-pickup-raised.md | A stale legacy pickup record closed on replacement reads as a retained customer
ISS-NBREC-217 | Low | home issues/02-pickup-assignment.md | When TAS's address lookup fails at task creation, **the CSP sees** the pickup task's local
ISS-NBREC-218 | Medium | home issues/03-field-recovery.md | A confirmed recovery records which CSP, never which member
ISS-NBREC-221 | Low | home issues/04-photo-review.md | **TAS emits** *candidate completed* only on closures that Asset Custody OS drives: a wareh
ISS-NBREC-225 | Medium | home issues/03-field-recovery.md | The task scan and the custody scan apply different acceptance rules to the same barcode
ISS-NBREC-228 | High | home issues/08-after-recovery.md | A lapse-collected customer can be archived out of reach of their own refund
ISS-NBREC-229 | Low | home issues/07-customer-refund.md | The legacy record never names the person who closed it as picked (`ROUTER_PICKED`), the cl
ISS-NBREC-231 | Medium | home issues/01-pickup-raised.md | Never-installed connections sit forever in the CSP's "closing" list, promising a pickup
ISS-NBREC-233 | Low | home issues/02-pickup-assignment.md | The delegate list offers every active CSP member, the CSP itself and its Admins included; 
ISS-NBREC-234 | Low | home issues/04-photo-review.md | Wiom Hub shows a pickup the verifier approved but that never completed (ISS-NBREC-02) as a
ISS-NBREC-237 | Low | home issues/02-pickup-assignment.md | TAS's pickup settings (the recovery window, the urgent and overdue thresholds, auto-close 
ISS-NBREC-238 | Low | home issues/02-pickup-assignment.md | Naming a member moves no state in TAS (a code comment records this); only an acknowledgeme
ISS-NBREC-239 | Low | home issues/02-pickup-assignment.md | The CSP notification service's new-pickup push carries the recovery start but no deadline,
ISS-NBREC-240 | Medium | home issues/04-photo-review.md | A rejection after verifier approval reopens the task and loses its reason
ISS-NBREC-241 | Medium | home issues/05-pickup-called-off.md | A customer cancel closes cash collection records with no payment
ISS-NBREC-242 | Low | home issues/05-pickup-called-off.md | When RV reports no open ISP renewal window, Connection Lifecycle OS still falls back to it
ISS-NBREC-243 | High | home issues/06-csp-money.md | A CSP due under review can never leave it, and reversals on it are silently dropped
ISS-NBREC-244 | Medium | home issues/07-customer-refund.md | A corrected UPI ID on a failed or processing refund order is dropped while the API reports success
ISS-NBREC-245 | Critical | home issues/08-after-recovery.md | A second same-type warehouse return of a re-dispatched Netbox is silently dropped
ISS-NBREC-246 | Low | home issues/06-csp-money.md | Payment Settlement OS books every recovery payout as a customer return (`RECOVERY_RETURN`)
ISS-NBREC-247 | Medium | home issues/02-pickup-assignment.md | Pickup timers go to install's timer target and may never reach TAS's pickup timer handler
ISS-NBREC-250 | Critical | home issues/07-customer-refund.md | The refund routes check no caller, so anyone who reaches them can trigger or redirect a customer refund
ISS-NBREC-251 | High | home issues/01-pickup-raised.md | A pickup started by a CSP's exit has no customer side: no order, no refund, and a recharge cannot stop it
ISS-NBREC-252 | Critical | home issues/07-customer-refund.md | Late-fee step-ups likely never land: the scheduled event keeps only part of the account id
```

Homes follow each issue's first-listed stage, except these moved to balance file sizes or to sit with the step that acts: 54→05, 59→04, 125→08, 52→08, 20→03, 01→02, 183→08, 89→02, 112→02, 118→03, 30→01, 80→01, 31→01, 32→01, 228→08, 26→05, 70→01, 37→01, 49→02, 198→02, 199→02.

### Dropped from the core (v3 sections the steps now hold)

The per-step issue lists now live in each step's §9; the levers in each step's §5; the observables in `observables.md`. The v3 text, verbatim:

## 8. Issues by stage

Full entries in `issues.md`. Critical first, then the rest.

- **1 Pickup raised.** ISS-NBREC-81 (Critical); ISS-NBREC-08, ISS-NBREC-67, ISS-NBREC-83, ISS-NBREC-195,
  ISS-NBREC-231, ISS-NBREC-251.
- **2 Pickup assignment.** ISS-NBREC-19 (Critical), ISS-NBREC-63 (Critical); ISS-NBREC-35, ISS-NBREC-36,
  ISS-NBREC-207.
- **3 Visit and scan.** ISS-NBREC-18 (Critical), ISS-NBREC-21 (Critical), ISS-NBREC-22 (Critical),
  ISS-NBREC-60 (Critical), ISS-NBREC-175 (Critical); ISS-NBREC-41, ISS-NBREC-44, ISS-NBREC-181, ISS-NBREC-186,
  ISS-NBREC-208, ISS-NBREC-213.
- **4 Photo review.** ISS-NBREC-59 (Critical), ISS-NBREC-136 (Critical); ISS-NBREC-02, ISS-NBREC-03, ISS-NBREC-38.
- **5 Pickup called off.** ISS-NBREC-54 (Critical), ISS-NBREC-81 (Critical); ISS-NBREC-06, ISS-NBREC-73, ISS-NBREC-74,
  ISS-NBREC-180.
- **6 CSP payout and charges.** ISS-NBREC-11 (Critical), ISS-NBREC-16 (Critical), ISS-NBREC-20 (Critical),
  ISS-NBREC-47 (Critical), ISS-NBREC-52 (Critical), ISS-NBREC-61 (Critical); ISS-NBREC-01, ISS-NBREC-05,
  ISS-NBREC-09, ISS-NBREC-10, ISS-NBREC-125, ISS-NBREC-183, ISS-NBREC-189, ISS-NBREC-243.
- **7 Deposit refund.** ISS-NBREC-30 (Critical), ISS-NBREC-69 (Critical), ISS-NBREC-72 (Critical),
  ISS-NBREC-140 (Critical), ISS-NBREC-143 (Critical), ISS-NBREC-250 (Critical), ISS-NBREC-252 (Critical); ISS-NBREC-23, ISS-NBREC-24,
  ISS-NBREC-25, ISS-NBREC-26, ISS-NBREC-27, ISS-NBREC-142, ISS-NBREC-31, ISS-NBREC-32, ISS-NBREC-66, ISS-NBREC-68.
- **8 Netbox back to Wiom.** ISS-NBREC-13 (Critical), ISS-NBREC-55 (Critical), ISS-NBREC-79 (Critical),
  ISS-NBREC-188 (Critical), ISS-NBREC-191 (Critical), ISS-NBREC-245 (Critical); ISS-NBREC-07, ISS-NBREC-12,
  ISS-NBREC-29, ISS-NBREC-33, ISS-NBREC-37, ISS-NBREC-190.

## 10. Levers

| Lever | What it affects | Stage |
|---|---|---|
| Scheduler flags; callers for sweeps | Badges, timeouts, timed loss, collection | 2, 4, 6 |
| Stored reason; rescue-eligible reasons | Which pickups a recharge or cancel reverses | 1, 5 |
| Custody eligibility; re-drive of dropped starts | Starts that become pickup tasks | 1 |
| Deadline; reminder, reassignment, takeover | Whether a late pickup triggers anything | 2 |
| Member and CSP checks; proof at confirmation | Who can complete or charge a pickup | 2, 3 |
| Report-unable outcome and ₹200 | Cost of giving up | 3, 6 |
| Attempt cap, verdict timeout, who completes photos | Photo dead ends; Wiom Ops load | 4 |
| Payout amount and gates; Path B rules, go-live | CSP effort; leaks; whether ₹200 lands | 6 |
| Refund trigger; order close on recharge; ₹500 cap | Whether the customer gets a refund | 7 |
| Connection end at Netbox recovery; hand-back windows; returner rules | Open records; delay charged to CSPs; 3PL payouts | 5, 8 |

## 11. Observables

Section 4's states, plus: starts by door, previous state and reason; task acknowledged, member named, urgent,
overdue; scan attempts (CSP app only: TAS log with cause, label read, app version and phone; an analytics event with no cause); photo verdicts; completion route; recovery method; loss reason; returner;
anomaly flags; Blocked pickup correction; payout or ₹0; dues by path; carry fee; rescue; cancel refused; step-up;
legacy close.

The v3 core's longer §4–§7 and §9 text is in git history (v3 core, 2026-10-02); facts cut from it remain in the step and issues files.

### Moved from steps/01-pickup-raised.md (verbatim)

#### Moved from steps/01-pickup-raised.md (verbatim; cut for budget or replaced)

##### 2. Normal path

From Return request action 5:
> 5. Asset Custody OS fails any Netbox swap in flight. For a deployed Netbox, it moves it to awaiting recovery, asks for a loss timer (scheduler flag on by code default; window: no code default) and emits *Netbox entered recovery*. Stage 2 follows.

(The parenthetical now lives in §5's `recovery-max-window-seconds` and `AWS_SCHEDULER_ENABLED` rows.)

From R15 lapse action 3:
> 3. With no open order, the profile service raises the pickup through the customer backend before it builds the order. R15's own deactivation then arrives second; Connection Lifecycle OS refuses it, as the connection is no longer active or paused.

From CSP exit:
> Connection Lifecycle OS moves all that CSP's live and not-yet-installed connections to pending deactivation in one transaction, under the exit's reason, which no rescue accepts. Step 5 follows; pickups go to the exiting CSP. No customer-side service hears it: no legacy record, order, refund trigger or message (ISS-NBREC-251).

##### 3. Decision points and information flow

> | Save succeeds | Customer | A self-drop or pickup message ; a withdraw option while the order is created | Withdraw (stage 5) | Connection pending deactivation at once | Early loss of access UNKNOWN; self-drop never reaches the CSP platform (ISS-NBREC-80) |

> | Connection closes | CSP, Admin (Technician: nothing) | The connection counted as closing; a pickup prompt on it, sometimes before any task exists | Nothing until stage 2 | The gateway reads the list live from Connection Lifecycle OS; the app refreshes on home load or pull-down. After a landed rescue, a refresh shows the connection active again with no prompt | No reason shown (ISS-NBREC-109); no-task connections sit idle (ISS-NBREC-231) |

> | CSP exit | Customer | Nothing | Recharge, which cannot stop the pickup | No order; reason not rescue-eligible | Loses service and deposit untold (ISS-NBREC-251) |

> | Disposition | Wiom CX user | The legacy record, in Kapture | Create a legacy pickup record | — | Reaching the CSP platform UNKNOWN |

(The Kapture door now sits in §10 open question 2.)

##### 4. Rules, timers and money

> `implemented` unless marked.

> - **Custody check:** Asset Custody OS answers "accepted" to an unlinked Netbox, so the sender never retries, and drops a non-deployed one (ISS-NBREC-08).

(Also in §1 Exit (no task), §6 No task and ISS-NBREC-08.)

> - **R15 timing:** plan-end date (UTC) at the recharge's time of day, plus 15 days. When the plan lapses unpaid, the reminder chain (R7, then R11) re-arms the same R15 to about expiry plus 15 days at midnight UTC; one R15 per customer. R25 honours a customer hold date; R15 does not.

##### 6. Outside the normal case

> `implemented` unless marked.

> - **Pickup without order:** R15 with no name on file, or an order failing after the pickup. **Nobody** refunds the customer (ISS-NBREC-31, ISS-NBREC-32). In the app, a customer with no name cannot start a return and sees a UPI error.

> - **Hub customer exit:** archives a customer who holds the Netbox; no task, no refund (ISS-NBREC-33).

(Also in §3 Customer exit row.)

##### 7. Work and cost today

> - **Customer:** one flow and a UPI ID; a pickup charge unless self-drop; the lost refund when no order exists. **CSP:** no work here. `implemented`

##### 8. Upstream and downstream

> - **Precedents:** TAS install re-drives a parked booking confirmation with an in-process retry job, about every 5 minutes for a day (code default); at the cap it only logs an error, with no alert. Both it and TAS restore's enrichment retry run on TAS's own scheduler.

##### 9. Issues here (replaced by the one-line-per-issue list)

> - **No task, order or record:** ISS-NBREC-08, ISS-NBREC-31, ISS-NBREC-32, ISS-NBREC-84, ISS-NBREC-171, ISS-NBREC-231
> - **False success, duplicates:** ISS-NBREC-67, ISS-NBREC-68, ISS-NBREC-82, ISS-NBREC-150, ISS-NBREC-214
> - **Timers and triggers:** ISS-NBREC-01, ISS-NBREC-83; ISS-NBREC-46: R15 alone runs; ISS-NBREC-110: grace period shown and pickup day can differ
> - **Reason, checks, what people see:** ISS-NBREC-30 (Critical), ISS-NBREC-81 (Critical), ISS-NBREC-251, ISS-NBREC-62, ISS-NBREC-80, ISS-NBREC-109, ISS-NBREC-149; ISS-NBREC-75: legacy record and task never reconcile
> - **Other workflows:** ISS-NBREC-33, ISS-NBREC-37, ISS-NBREC-196; ISS-NBREC-182: shifting request survives recovery; ISS-NBREC-195: Hub and legacy swaps bypass custody

##### 10. Known and assumed

From open question 5:
> Code suggests yes (a test sends that shape); no test covers Exit OS's extra fields.

### Moved from steps/02-pickup-assignment.md (verbatim)

#### Moved from steps/02-pickup-assignment.md (verbatim; cut for budget or replaced)

##### 1. Boundary

From Exit (normal):
> The CSP app acknowledges before a first naming, so most delegated tasks are under way; re-naming or taking back leaves a pending task pending (ISS-NBREC-238). Stage 3 follows.

(Now: §4 "Naming a member changes no state (ISS-NBREC-238)"; detail in ISS-NBREC-238.)

##### 2. Normal path

> 2. TAS opens the task with the deadline and the ₹200 line from the signal, marked unseen.
> 3. The CSP notification service pushes the new task to the CSP's Owner, Manager Plus and Manager users.
> 5. The CSP or an Admin opens the pickup; TAS clears the unseen mark for the whole CSP.

(The recipient roles stay in §5's Push recipients row.)

##### 3. Decision points and information flow

> | Task opens | Technician; customer | Nothing from this stage (customer: stages 1 and 7) | Nothing | No member named | None |

(Folded into the first row's Actor cell.)

From (b) Act or let it sit:
> A countdown, then an overdue display the gateway and apps work out
> Anything above, until the detail reads overdue: then no change link or report unable, and for a member-held pickup only the overflow "resolve" (ISS-NBREC-93)

From (a) Self or delegate, Mismatch:
> The CSP app treats a pickup named to an Admin as someone else's, even for that Admin (ISS-NBREC-233)

From (c) Before acting, Mismatch:
> Nobody says it holds Netbox ordering room (ISS-NBREC-187); the payout line drops at the deadline though still payable (ISS-NBREC-89)

From Rescue or supersede, Mismatch:
> Nothing says why; the CSP app shows every cancel alike

##### 4. Rules, timers and money

> - **Money.** None moves here. The non-recovery line comes from Asset Custody OS (a deploy setting with no code default). Compensation OS sets the payout (stage 6); the CSP app shows ₹50 when it is missing.

From The timed loss:
> The CSP gateway routes its sweep, behind an API key, for an outside scheduler (stage 6).

##### 6. Outside the normal case

> - **Nobody acts.** ... The Netbox stays in Netbox Risk Exposure.

(Also in §3 (c) and §7.)

> - **Snapshot gaps.** TAS never retries a failed customer lookup, so the CSP must call to find the place.

(Folded into §2 action 1.)

> - **CSP exits.** Pickups stay with the exiting CSP. **Nobody** moves them (ISS-NBREC-36).

(Now points to §4, which carries ISS-NBREC-36.)

##### 7. Work and cost today

> - **Technician:** sees only pickups named to them.

(Also in §2 action 6.)

##### 8. Upstream and downstream

> - **Precedents:**
>   - *TAS install-day reminder:* a daily job, outside the per-task scheduler flag, pushes each CSP one summary of open install tasks; a pickup reminder could reuse it.
>   - *Support Resolution OS platform takeover* moves a stalled task to platform ownership; NBREC has nothing like it.
>   - `restore-escalation-ladder`: a CSP can escalate a restore task and gets a deadline warning; NBREC's only hand-back is report unable.
>   - *Netbox-tab charge card:* a code comment records dropping open pickups, which carry no charge yet (`deliberate`); a charge warning on open pickups would reverse that choice.

##### 9. Issues here (replaced by the one-line-per-issue list)

> - **Trust:** ISS-NBREC-18 (Critical) cross-CSP actions · ISS-NBREC-19 (Critical) no permission checks · ISS-NBREC-63 (Critical) any member acts · ISS-NBREC-11 (Critical) Blocked pickup can charge twice.
> - **Timers:** ISS-NBREC-01 timers off · ISS-NBREC-207 no backfill on switch-on · ISS-NBREC-35 badge only · ISS-NBREC-96 two clocks.
> - **Ownership:** ISS-NBREC-36 no CSP move · ISS-NBREC-210 no acknowledging actor · ISS-NBREC-211 stale acknowledgement · ISS-NBREC-233 Admin delegate · ISS-NBREC-106 removed Technician · ISS-NBREC-93 hidden hand-back.
> - **Signals:** ISS-NBREC-239 push lacks deadline · ISS-NBREC-153 unheard events · ISS-NBREC-94 no pending list · ISS-NBREC-109 no reason · ISS-NBREC-151 Manager pushes · ISS-NBREC-176 closed pickups linger greyed, or vanish.
> - **Money and config:** ISS-NBREC-187 ordering room · ISS-NBREC-89 payout line drops · ISS-NBREC-172 outside the System Parameter Registry.

### Moved from steps/03-field-recovery.md (verbatim)

#### Moved from steps/03-field-recovery.md

Lines of the v3 step file that the v4 edit cut or reworded, verbatim, grouped by the section they came from. Where a line was reworded, its decision-relevant facts stay in the step file; this is the original wording.

##### From: 1. Boundary

**Entry.** A pickup task is pending or under way, held by the CSP or a Technician (card 2); the Netbox awaits recovery and the connection is pending deactivation.
| A · scan matches | completed, from any active state | in CSP stock | Cards 6, 8 |
| B · photos | photos sent, then under review | unchanged | Card 4 |
| C · report unable | cancelled | lost (Path B reason) | Card 6 |
Side exits (§6): custody scan, self-drop, loss declaration. A rescue or supersede (card 5) can cancel the task here. 

##### From: 2. Normal path

1. The CSP (owner or Admin) or Technician taps call. The CSP gateway looks up the number live; the IVR service bridges the call, or the app dials it (§5).
2. The CSP visits. 
3. On start, the CSP app stops if the phone is offline, then acknowledges if its copy still shows pending; TAS moves the task to under way.
4. The app reads the task's Netbox id from barcode or label text, in timed attempts with no cap (main door 7 s; older flow 8 s after a 2 s wait). A matching barcode passes only when enough label words show, unless text reading errors.
5. On a match the app uploads a proof image, then posts recovery confirmation only if the upload succeeds (§6). TAS completes the task; Asset Custody OS drops its proof link (ISS-NBREC-174) and moves the Netbox to in CSP stock, which Compensation OS pays on.
6. If scans keep failing, the CSP sends two photos (card 4). 
A delegated Technician runs the same steps from the Technician App.

##### From: 3. Decision points and information flow

| (a) Call | CSP, Technician | A call action, not whether the bridge hides their number | Call from own phone | Bridged only under the global flag or for IVR-cohort CSPs (§5); else the real number | No call outcome kept per pickup (ISS-NBREC-179) |
| (a) Call | Customer | A masked or real-number call; nothing before it | Answer or refuse | Nothing on the task | No visit date or time |
| (b) Visit | CSP | Name and address text TAS copied at task creation (ISS-NBREC-217) | Go or not | No slot, arrival, member location, booking coordinates or voice directions on the task | Nothing refreshes the address; only CleverTap holds the member's location |
| (c) Scan | CSP, Technician | Match, or one "try again" for every cause | Retry, send photos, give up | No attempt table. Each CSP-app attempt, from both doors, leaves a TAS log line with the no-match reason, match result, label check, label and barcode text, expected and read ids, app version, phone model, OS version and a frame link (retention UNKNOWN). Technician scans leave none; no screen reads them | A right barcode failing the label check looks like a wrong Netbox (ISS-NBREC-204); the main door files that case as id not found (§10) |
| (c) Result | CSP, Technician | Success; the CSP app adds a fixed ₹50, not the payout rate the task already carries (ISS-NBREC-118) | Leave | TAS may have refused, or completed after the app gave up | False success (ISS-NBREC-181, ISS-NBREC-186, ISS-NBREC-201) |
| (d) Report unable | CSP | The deduction (when sent); a promise that a Wiom team takes over | Pick a reason, add text | TAS keeps the reason code only in a log line (both apps also send it to analytics); the charge ignores it | No Wiom team takes over (ISS-NBREC-05); the reason is lost (ISS-NBREC-39) |
| (d) Report unable | Technician | No amount; a failed submit just goes back | Submit | The charge lands on the CSP  | Nothing asks the owner first |
| (d) After the task closes | CSP | The Netbox as lost, with no amount or date (ISS-NBREC-177); the ₹200 by Netbox id near and after collection (card 6) | Scan the Netbox back in; top up | Payment Settlement OS holds the ₹200 due from report unable | No surface names the pickup or reason (card 6) |
| (e) Credit | CSP, Technician | Nothing | — | Path CSP id only, no member check | Any CSP login can complete, cancel or charge another's pickups (ISS-NBREC-18 (Critical), ISS-NBREC-19 (Critical)); no record names the member |

##### From: 4. Rules, timers and money

- **Order:** TAS commits completion and its event first; Asset Custody OS checks later and refuses unless the Netbox awaits recovery. A failed customer lookup never blocks it (no timeout, `inferred`).
- **Report unable:** only from pending or under way (`deliberate`, a code comment). TAS keeps the optional text as a note. Asset Custody OS moves the Netbox to lost (recording in CSP stock as the pre-loss state), lowers Netbox Risk Exposure and cancels the loss timer. It records no lost-by actor (ISS-NBREC-113) and charges the recorded holder, not the sender, so under ISS-NBREC-18 (Critical) the victim pays.
- **Timers:** none on the visit (timed loss: cards 2, 6).

##### From: 5. Levers here

| Label-text check | 25% of 27 words (**code default**, a constant; no flag) | App release | Rejects matched barcodes | `deliberate` (anti-fraud comment); the custody scanner's comment rejects it (§8)  |
| Scan rules in both apps | Code constants; no remote flag | App release; the gateway's per-app version setting can force updates | How fast a scan change reaches phones | intent unknown |

##### From: 6. Outside the normal case

- **Wrong Netbox at the home** (unrecorded swap): the scan cannot match.
- **Right Netbox, failing scan** (ISS-NBREC-204): pushed into photo review. Both apps' Latin-only text reader never counts the Hindi third of the label words.
- **False success:** the task stays open; a timed loss can then charge ₹200 while the CSP holds the Netbox.
- **Rescue lands first** (card 5): TAS refuses the scan; the apps go back with no message, or the older flow drops to photos whose refusal it never shows (ISS-NBREC-213).
- **Proof upload fails after a match:** both apps stop short of confirmation and show a missed-scan failure; TAS hears nothing. The CSP or Technician rescans.
- **Camera permission denied:** on the main door the scan button stays greyed with no message and no photo path (photos open only after a failed scan), and nothing logs it. The CSP can only close the screen.
- **Netbox-tab custody scan:** for an awaiting-recovery Netbox it is the Netbox detail's main action ("I brought this Netbox back"); self-drop accept sits behind a secondary button that opens the older flow. It confirms recovery (payout, task closed); from lost or written off it restores CSP stock and reverses the charge. It re-checks no holder (ISS-NBREC-60 (Critical)); its photo is optional (ISS-NBREC-174); another CSP's Netbox raises a flag nothing reads (ISS-NBREC-197).

##### From: 7. Work and cost today

- **CSP:** calls (own minutes when not masked), travel, retries, photos; money as in §4.
- **Technician:** same field work; no money. **Customer:** waits with no time given. **Wiom Ops team:** card 6 corrections.
**Truth owners.** TAS: task state, proof link; log lines for scan attempts (cause, phone details) and report-unable reasons, the latter also in analytics. Asset Custody OS: holder, state, loss reason, flags. Compensation OS, Payment Settlement OS: money. Customer backend: number and address. IVR service: the bridge. CleverTap only: acting member, location.

##### From: 8. Upstream and downstream

**Feeds it:** card 2's task; card 1's Netbox and customer details. **Why it exists:** the scan is the only check that the Netbox came back before money moves. **Depends on it:** cards 4, 5, 6, 8.
- `install-execution-wizard`: a server-checked doorstep code (which binds the acting Technician) and a per-task call-attempt log prove a visit; pickup tasks have neither. 
- Netbox-tab custody scan (§6): keeps the read's frame as its anti-fraud control, without waiting on the upload.
- *TAS install task detail* re-reads the customer's details on every view; a pickup's address is a one-time copy.

##### From: 9. Issues here

- **Trust:** ISS-NBREC-18 (Critical), ISS-NBREC-20 (Critical), ISS-NBREC-21 (Critical), ISS-NBREC-60 (Critical), ISS-NBREC-63 (Critical); numbers: ISS-NBREC-22 (Critical), ISS-NBREC-175 (Critical), ISS-NBREC-179.
- **Scan and proof:** ISS-NBREC-41, -42, -44, -204, -209 (Technician scans leave no frame or log); false success ISS-NBREC-181, -186, -201.
- **Report unable:** ISS-NBREC-05, -39, -113, -173, -208.
- **Records and flow:** ISS-NBREC-09, -10, -104, -197, -211, -217, -218.

##### From: 10. Known and assumed

4. How often does the label check reject a matched barcode? The main door's scan screen relabels that rejection as id not found before logging, but its barcode-text field keeps a "text verification failed" marker, so the log separates past cases.
5. How often do the older flow, and camera failures, decide a pickup? A denied camera leaves no log.

### Moved from steps/04-photo-review.md (verbatim)

#### Moved from steps/04-photo-review.md

Lines of the v3 step file that the v4 edit cut or reworded, verbatim, grouped by the section they came from. Where a line was reworded, its decision-relevant facts stay in the step file; this is the original wording.

##### From: 1. Boundary

**Entry.** The CSP, or a Technician working the task, sends two photos of the Netbox instead of a scan match (card 3: a failed or timed-out scan, or a retry). TAS accepts them only while the task is under way and attempts are below the cap, then moves the task to under review with its photo check pending. The Netbox stays awaiting recovery.
| Wiom Ops approves | Wiom Ops user in Wiom Hub | TAS completes it at once, no proof link; custody treats it as a scan | cards 6, 8 |
| Rejected, tries left | verifier, Wiom Ops user, or the timeout | back to under way  | card 3 |
| Rejected at the cap | same | under way, not actionable by the CSP  | none |
| Outside event | Asset Custody OS, CAEO | rescue or supersede cancels; 30-day loss fails; custody scan or warehouse return completes | cards 5, 6, 8 |
TAS refuses report unable while the task is under review. 

##### From: 2. Normal path

1. The CSP photographs the Netbox front and back and submits. 
2. TAS counts the attempt and marks the task not actionable by the CSP. 

##### From: 3. Decision points and information flow

Decision points: (a) verifier verdict; (b) timeout; (c) Wiom Ops verdict; (d) the CSP's next move.
| Photos sent | CSP; Technician | photos under check; the CSP's part is done; no deadline (older flow: completed, ISS-NBREC-213) | nothing | the verifier call may have failed silently; a rejection can reopen the task | Not told when nothing is checking, or that a rejection reopens it |
| Under review | Wiom Ops user | in Wiom Hub: pending photo checks, each with the CSP, attempts, latest two photos, creation time | approve; reject with a reason | TAS holds the send time; no customer, address or capture place | No alert that photos arrived; wait time unseen; closed tasks mixed in |
| (a) Verifier approves | CSP; Technician; Wiom Ops user | CSP: Netbox verified, no payout or action; Technician: recovery complete; Wiom Ops: approved, no decision offered | CSP: a custody scan outside the task, unprompted; others nothing useful | task stuck | All three read it as done |
| (c) Wiom Ops approves | CSP | completed; then, if Compensation OS pays, a scan's payout push (card 6); the update list still ends at "photos under check" (ISS-NBREC-98) | — | custody may refuse (§2); custody and Compensation OS treat the approval as a scan | If custody refuses: completed, no payout |
| (a)(b)(c) Rejected, tries left | CSP, or the delegated Technician | the stored reason, or generic text; a delegating owner sees the Technician still working | (d) resend photos, report unable (₹200), or find the custody scan outside the task, unprompted | tries used and left | Tries left not shown; a timeout reads as a verdict; the owner is not told |
| Rejected at cap | CSP; Technician; Wiom Ops user | CSP: verification failed, and the home feed says Wiom is looking into it; Technician: an ordinary task with its scan; Wiom Ops: rejected, no action | CSP: report unable only, photos and scan blocked from the task; Technician: scan, which TAS accepts | TAS emits a final rejection and logs "Wiom follow-up"; nothing subscribes | Nobody at Wiom receives the case (ISS-NBREC-03); the update list asks for photos TAS refuses (ISS-NBREC-98); a Technician can finish where the owner can't (`inferred`) |

##### From: 4. Rules, timers and money

- **Attempts.** TAS counts an attempt at submission and calls a rejection final when attempts reach the cap. 
- **Who rejected.** TAS records SYSTEM only when it fills a blank verifier reason; every other rejection, timeout included, reads OPS. 
- **Wiom Ops decision.** TAS accepts it only while the photo check reads pending, on an open task, and records no approver; a rejection needs a reason of 10–500 characters (code default).
- **Timeout.** The verdict timer needs the TAS scheduler (off by code default) and a timer target that reaches TAS (ISS-NBREC-247).
- **Money.** None moves here. Wiom Ops approval leads to the recovery payout only if Asset Custody OS accepts its recovery confirmation (card 6); a stuck task can end in the ₹200 non-recovery charge.

##### From: 5. Levers here

| Attempt cap | no config default (unused field: 2) | deploy setting | retry or final | `deliberate`: a comment records cutting it from 3 to 2 |
| Verdict timeout | no config default (unused field: 48 h) | deploy setting | automatic rejection | `intent unknown` |
| TAS scheduler | off (code default) | deploy setting | whether timeouts exist (§4; ISS-NBREC-247) | `deliberate`: a comment waits on infrastructure |
| Verifier address and key | local fallback, empty key (code default) | deploy setting | whether a verifier exists | `intent unknown` |
| CSP hands the case to Wiom at the cap | rule | code change | no more CSP photos; Wiom takes the case | `deliberate` (the CSP app's copy and a TAS log line); no Wiom receiver exists (ISS-NBREC-03) |
| Scan blocked after a final rejection | rule | app release | CSP's task-level exit | `accidental`: the guard's comments name only photos, and TAS still accepts a scan |
| No capture location or OCR flag sent | rule | app release | fraud checks; verifier input | location `deliberate` (a comment forbids wiring it); OCR flag `accidental` (no slot in the request) |
| Pickup update rows | six reasons, server-side text, code default | TAS release, no app release (`inferred`) | whether the update list shows a verdict or completion (ISS-NBREC-98) | `intent unknown`: a comment fixes six reasons |

##### From: 6. Outside the normal case

- **Verifier absent or down.** With the scheduler off, the photo waits for a Wiom Ops user, if one looks.
- **Approved but stuck.** Only the outside events in §1 close it; a 30-day loss fails it and charges the CSP despite approved photos (card 6).
- **Records that disagree.** After Wiom Ops approval, TAS can say completed while custody says lost (ISS-NBREC-38). Custody never receives the photos; Wiom Hub can read neither TAS's scan proof nor the custody-scan photo (ISS-NBREC-174).
- **Abuse that works today.** Any photo of the right label can pass a reviewer who sees no place, time or customer (`inferred`). Neither the CSP gateway nor TAS checks the Wiom Hub user. Submission trusts the CSP id in the request path.

##### From: 7. Work and cost today

**Truth owners.** TAS: attempts, verdicts, reasons, task completion. Asset Custody OS: custody. Compensation OS and Payment Settlement OS: payout and charge.
A change here touches TAS's verdict path, Wiom Hub, both apps, and Asset Custody OS if completion moves.

##### From: 8. Upstream and downstream

- **Feeds** card 6 (payout, or the ₹200), card 8 (Netbox in CSP stock), card 3 (retry). Card 5 can cancel mid-review. Approval starts no customer SD refund (card 7).
- **Interfaces:** Asset Custody OS (recovery confirmation); the external verifier.

##### From: 9. Issues here

- **Trust:** ISS-NBREC-59 (Critical) verdicts check no identity · ISS-NBREC-136 (Critical) Wiom Hub screen over-open · ISS-NBREC-19 (Critical) callback permission check doesn't run · ISS-NBREC-18 (Critical) (§6).
- **Completion:** ISS-NBREC-02 approval strands the task · ISS-NBREC-38 completes ahead of custody · ISS-NBREC-45 custody refuses TAS's echo · ISS-NBREC-174 no proof readable · ISS-NBREC-221 completion event gaps · ISS-NBREC-246 scan and approval look alike.
- **Rejection:** ISS-NBREC-03 final rejection leads nowhere · ISS-NBREC-203 retries go to photos only · ISS-NBREC-240 rejection after approval · ISS-NBREC-04 timeout reads as Wiom Ops · ISS-NBREC-43 verifier untrustworthy · ISS-NBREC-91, ISS-NBREC-98 feed and update list ask for photos at the cap.
- **Timers and doors:** ISS-NBREC-01, ISS-NBREC-247 timers may not run · ISS-NBREC-107 no location · ISS-NBREC-44, ISS-NBREC-213 older flow · ISS-NBREC-77 two Wiom Hub screens · ISS-NBREC-234 Wiom Hub shows a stuck task as done.

##### From: 10. Known and assumed

  1. Which verdicts does the external verifier send (its code is not in the snapshot), and what share of verdicts does it give?
  2. Where does the timer target send pickup timers? (Run-time flag and timer values are out of scope, rule (4).)

### Moved from steps/05-pickup-called-off.md (verbatim)

#### Moved from steps/05-pickup-called-off.md (decision-free, verbatim)

##### From ## 3. Decision points and information flow

From the "Task called off" row: "Sees or hears" was: No push; the pickup stays greyed in the home group up to 30 days, "Pickup cancelled" for every cause (ISS-NBREC-176). "Can do" was: Nothing; refreshing the closing list shows the connection back (card 1)

##### From ## 9. Issues here (replaced by one line per issue)

- ISS-NBREC-06 (High): a bind leaves the loss clock running.
- ISS-NBREC-54 (Critical): a CSP mismatch keeps the charge.
- ISS-NBREC-81 (Critical): lapse starts pass the rescue gate as customer requests.
- ISS-NBREC-180 (High): a paid recharge can miss the rescue.
- ISS-NBREC-07: a rescue after the scan revives an empty connection.
- ISS-NBREC-26: a recharge cancels a refund already owed.
- ISS-NBREC-73: an ended-plan cancel cancels nothing.
- ISS-NBREC-74: cancel failures read as success.
- ISS-NBREC-108: rescues land paused with no window open.
- ISS-NBREC-123: a written-off reversal moves no money.
- ISS-NBREC-243: a due under review stays charged after a rescue. ISS-NBREC-241: a cancel closes cash-collection records. ISS-NBREC-251: no rescue reverses an exit start.

Related: ISS-NBREC-01, ISS-NBREC-15, ISS-NBREC-75, ISS-NBREC-76, ISS-NBREC-88, ISS-NBREC-147.

##### From ## 8. Upstream and downstream

Precedents, push recipients: "to the CSP's owner and managers" (from: The CSP notification service pushes install cancels and restore recalls to the CSP's owner and managers; a called-off pickup sends none.)

##### From ## 3. Decision points and information flow

"CSP scans after a rescue" row, Sees or hears, was: Main door and Technician App: sent back with no message; older flow: photos, then an unshown refusal

##### From ## 2. Normal path

B3 ended: The customer backend closes the order (no refund) and the legacy record, and sends a message.

##### From ## 10. Known and assumed

  - Which team works manual-review reversals (code says only "finance"). (repeats §6 Who handles what's left)

##### From ## 6. Outside the normal case

Rescue after the task closed, was: If report unable or the timed loss already closed the task, Asset Custody OS still moves the Netbox from lost (or written off) to deployed and requests the loss reversal; TAS leaves the task cancelled or failed, disagreeing with custody and the money.

##### From ## 6. Outside the normal case

Silent non-reversals, second bullet, was (repeats §2 A4): - CAEO has no record, sees a stale recharge, or never saw the pending deactivation.

##### From ## 2. Normal path

C, was: **C. Technician bind.** Asset Custody OS rejects a bind when the install's CSP does not hold the Netbox.  Otherwise it records the new connection. Only when the Netbox was awaiting recovery does it emit 'Netbox rescued', so TAS cancels the pickup. The Netbox stays awaiting recovery until the install completes.

##### From ## 1. Boundary

Exit, rescued, last sentence was: The customer backend closes the customer SD order and the legacy record.

##### From ## 3. Decision points and information flow

"Recharge paid" row, Sees or hears, was: The usual recharge message, nothing on the pickup (`inferred`)

##### From ## 6. Outside the normal case

Technician bind, first sentence was (repeats §3 Bind row): A loss sweep can still mark the Netbox lost and charge the CSP (ISS-NBREC-06).

##### From ## 6. Outside the normal case

Silent non-reversals, first bullet, was (repeats the §10 open question): - The bridge drops a CRV rejection, including a recharge with no payment reference; CRV may pick a newer connection (ISS-NBREC-180).

##### From ## 2. Normal path

A1 opened: 1. The customer pays. The customer backend creates the plan,

##### From ## 6. Outside the normal case

**Silent non-reversals** (`implemented`), while the customer thinks the return is off:

##### From ## 6. Outside the normal case

Abuse, was: A recharge restores a lost Netbox and refunds the CSP on the connection record alone, with no check that the Netbox is at the home.

##### From ## 8. Upstream and downstream

Feeds, interfaces, was (repeats §10): restore and shifting-flow (reaction `UNKNOWN`, §10).

### Moved from steps/06-csp-money.md (verbatim)

#### Moved from steps/06-csp-money.md (decision-free, verbatim)

##### From ## 9. Issues here (replaced by one line per issue)

- **Charges:** ISS-NBREC-05 report unable is immediate · ISS-NBREC-10 declared loss priced Path A, charged to the declarer · ISS-NBREC-11 (Critical) Blocked pickup charges twice · ISS-NBREC-14 pricing gaps · ISS-NBREC-50, -124 all or nothing · ISS-NBREC-51 no go-live · ISS-NBREC-53 shown vs charged.
- **Reversals:** ISS-NBREC-12 warehouse return · ISS-NBREC-15 routes differ · ISS-NBREC-16 (Critical) wrong due, refunded twice · ISS-NBREC-54 (Critical) CSP mismatch · ISS-NBREC-61 (Critical) past holder's self-revert.
- **Payout:** ISS-NBREC-13 (Critical) third-party return pays · ISS-NBREC-20 (Critical) caller-named CSP · ISS-NBREC-47 (Critical), -115, -125 gates · ISS-NBREC-89, -118 CSP told wrong · ISS-NBREC-246 wallet books every payout as a return.
- **Other:** ISS-NBREC-01 timers off · ISS-NBREC-52 (Critical), -125 exit · ISS-NBREC-59 (Critical) unauthenticated endpoints · ISS-NBREC-55 (Critical) carry fee.

##### From ## 3. Decision points and information flow

"Pickup open" row, What the system knows, was: The gateway hides the reward after the pickup deadline or when the task is not actionable

##### From ## 3. Decision points and information flow

"Scan matches" row, Mismatch, was: Fixed ₹50 from the app, not the set rate the pickup line showed; told early (ISS-NBREC-118)

##### From ## 3. Decision points and information flow

"Due open" row, Sees or hears, was: On the Netbox tab, an upcoming-charge list by Netbox id, only in the warning window before collection

##### From ## 3. Decision points and information flow

"Collection date" row, Sees or hears, was: One push per path per run, bypassing Do Not Disturb, opening a breakdown by Netbox id and amount; an "already charged" list; top-up requests

##### From ## 3. Decision points and information flow

"Mark lost" row, What the system knows, was: Asset Custody OS refuses a Netbox with no recorded type; Compensation OS prices an undated one at band 1

##### From ## 4. Rules, timers and money

Payout gates, was: Method first. Compensation OS checks the payout cut-off (core §4) only when the event carries the recovery start time: the custody-scan and warehouse routes send it; the main pickup route clears it, so no cut-off applies there (ISS-NBREC-47 (Critical)).

##### From ## 4. Rules, timers and money

- **No posture check.** The recovery payout skips the exited-CSP check that the connection credit runs. (Repeats §8 Precedents and ISS-NBREC-125.)

##### From ## 4. Rules, timers and money

Two reversal routes, was: The scan route takes the newest open or collected due for that Netbox, for any CSP or category, including an earlier reversal's own collected record (ISS-NBREC-16 (Critical)).  The reversal-request route filters by CSP and loss category.  Both refund collected money to its source. An unknown source goes to manual review.

##### From ## 5. Levers here

"States Wiom Ops can mark lost" row, was: | no fallback | Engineering | Whether Wiom Ops can mark an awaiting-recovery Netbox lost, which prices it Path A, not ₹200 |

##### From ## 6. Outside the normal case

Half-done, was: A Blocked-pickup correction re-opens recovery with no reversal of the first charge. A later success sends none either (every route out of awaiting recovery pays, never reverses), so the CSP keeps the charge and earns the payout (ISS-NBREC-11 (Critical)).

##### From ## 10. Known and assumed

UNKNOWN list opened (repeats §5): - **UNKNOWN:** live payout, cool-offs, dates, rates and tax flags;

##### From ## 10. Known and assumed

which states Wiom Ops can mark lost; (repeats §5)

##### From ## 3. Decision points and information flow

Two rows merged into one; originals: | Scan matches | CSP | Hears that ₹50 is in the wallet   | Nothing | Compensation OS has not decided; may pay ₹0 | Fixed ₹50 from the app, not the set rate the pickup line showed; told early (ISS-NBREC-118) | and | Photos approved | CSP | Hears that the amount is in the wallet  | Nothing | No payout until Asset Custody OS confirms recovery | Told paid before any payout (ISS-NBREC-118) |

##### From ## 3. Decision points and information flow

"Payout decided" row, Sees or hears, was: A wallet credit; a push for the pickup method only (a Wiom Ops photo approval counts as one)

##### From ## 3. Decision points and information flow

"Due open" row, Mismatch, was: Rows name no pickup, customer or reason; nothing shows dues held for go-live

##### From ## 6. Outside the normal case

Exceptions, first sentence was (repeats §2 action 5): For a deposit under ₹200, Payment Settlement OS moves the due to each next date, with no cap or escalation (ISS-NBREC-50).

##### From ## 6. Outside the normal case

Abuse, was: Recovery-confirmation endpoints credit whichever CSP and method the caller names (ISS-NBREC-20 (Critical)). A past holder's self-revert misses the real charge (ISS-NBREC-61 (Critical)).

##### From ## 6. Outside the normal case

Who handles, last sentence was (repeats §8 Precedents): Wrong payouts: the Wiom Finance team can correct by hand through the adjustment batch.

##### From ## 7. Work and cost today

Wiom Ops team, second sentence (repeats §6 Who handles what's left): Manual review and Blocked-pickup clean-up happen outside any tool (`inferred`).

##### From ## 10. Known and assumed

(an app comment says they returned 404 on QA)

##### From ## 6. Outside the normal case

Failure, first sentence was (repeats the §5 schedules row and §10): If nothing calls the collection run or the loss sweep, no timed Path B starts and no due collects.

##### From ## 9. Issues here (line dropped: issue cited only in the old §9, not in the step body)

- ISS-NBREC-54 (Critical) · CSP mismatch · [issues/05](../issues/05-pickup-called-off.md)

##### From ## 9. Issues here (line dropped: issue cited only in the old §9, not in the step body)

- ISS-NBREC-59 (Critical) · Unauthenticated endpoints · [issues/04](../issues/04-photo-review.md)

##### From ## 9. Issues here (line dropped: issue cited only in the old §9, not in the step body)

- ISS-NBREC-01 (High) · Timers may not run · [issues/02](../issues/02-pickup-assignment.md)

##### From ## 4. Rules, timers and money

Collection, last sentence (repeats §2 actions 5 and 6): Path B takes nothing from the wallet; Path A nothing from the deposit.

##### From ## 5. Levers here

"Tax register flags" row, Intent, was: deliberate: a comment says so

### Moved from steps/07-customer-refund.md (verbatim)

#### Moved from steps/07-customer-refund.md (v4 restructure)

Original lines from the pre-v4 step file that were cut or reworded, verbatim, grouped by the section they came from.
Each fact here is still in the step file in shorter words, or held in the issues entry it cites. The old §9 was replaced by the per-issue list.

##### From the header

#### Stage 7 · Deposit refund

##### From 1. Boundary

The customer security deposit goes back by UPI once the Netbox is back; CSP money is card 6.
- **Entry:** the customer profile service creates a customer SD order, fed by the app's return request and the lapse path (R15, R25). A CSP exit's pickup creates none (ISS-NBREC-251).
- **Exit, paid:** the legacy pickup record closes as picked, then the payout succeeds. 
- **Exit, other:** waiting for UPI; failed; closed by recharge or cancel (card 5); stranded (no order, an amount of ₹0 or less or over ₹500, stuck in processing).

##### From 2. Normal path

1. The customer chooses home pickup or self-drop and gives a UPI ID; the app checks it with the payments service. 
2. The customer profile service has the customer backend raise the pickup (card 1), then builds the order and schedules late-fee step-ups.  
3. A CSP or Technician collects the Netbox (cards 2–4), or the customer drops it.
4. The legacy pickup record closes as picked, from the legacy task side or a Wiom CX user's Kapture resolution. 
5. The customer backend frees the Netbox in the Netbox remote service, revokes autopay, marks the customer `REMOVED`, schedules archival, and calls the refund step, ignoring its failure. 
6. With no UPI ID, the customer profile service moves the order to waiting for UPI and sends an add-UPI message. With one, it moves the order to processing, asks the payments service for one Razorpay UPI payout, and messages the customer. A UPI ID added later reruns this step.
7. The customer backend relays the payout result; the customer profile service moves the order to paid with a message, or to failed with none.

##### From 3. Decision points and information flow

| Return request | Customer | Deposit, charges, refund; self-drop promises the full deposit  | Choose method; give a UPI ID; cancel while created  | The order keeps its creation-time late fee, usually ₹0 | Self-drop pays less only if a fee applies (ISS-NBREC-85); a late charge shows that the order lacks (ISS-NBREC-86) |
| Lapse order created | Customer | Messages quoting a refund | Add a UPI ID | No UPI ID; self-drop off | Messages count days differently (ISS-NBREC-70); a self-drop is undone (ISS-NBREC-30 (Critical)) |
| Step-up | Customer | A step-up message, if the event lands | Nothing new | Fee from the customer's current config | The event likely never lands (ISS-NBREC-252 (Critical)); if it does, the fee can follow a config the order never had (ISS-NBREC-140 (Critical)) |
| Netbox handed over | CSP, Technician | Nothing about the refund, ever | Close the pickup task | The CSP platform has the recovery | The scan releases no refund (ISS-NBREC-27) |
| Kapture resolution | Wiom CX user | The Kapture copy of the legacy record | Resolve as `Router Picked`, `Customer Recovered` or unresolved  | No custody check; stores a system id; removes any open legacy task  | A close with no Netbox back still pays (ISS-NBREC-229) |
| Picked, no UPI ID | Customer | An add-UPI message; the app shows an open return and offers recharge  | Add a UPI ID while offered; recharge | Money owed | Recharge forfeits the refund (ISS-NBREC-26); after archival, no add-UPI (ISS-NBREC-228; `inferred`)  |
| Payout requested, then paid | Customer | Refund started, then paid  | Nothing; once paid, chat refuses recharge  | Pending, then paid | A replayed, even failed, payout reads as started (ISS-NBREC-25) |
| Payout failed | Customer | Nothing | Nothing; the backend refuses a new UPI ID  | Failed, no retry | **Nothing tells** the customer (ISS-NBREC-66) |
| Detached, no open order | Customer | Refund shown completed; recharge blocked  | Nothing | Nothing paid | ISS-NBREC-88 |
| Hub review | Wiom Hub user (team UNKNOWN) | Amounts, UPI flag, order status, legacy "CSP collected" flag | Waive the late fee once; send a UPI reminder | Waiting means money owed | Waiting shows as created, any close as a recharge (ISS-NBREC-95); the refund block, waiver included, hides when the refund is ≤ ₹0 (ISS-NBREC-170) |

##### From 4. Rules, timers and money

- **Amount:** deposit − late fee − pickup charge; self-drop removes the pickup charge. No floor (ISS-NBREC-141); some migrated customers get ₹0 orders (ISS-NBREC-71). Nothing reads the polygon fields for refund timing, self-drop and CSP turnaround (ISS-NBREC-164). The pickup charge follows the choice, not how the Netbox came back: the refund step pays the amount stored on the order (ISS-NBREC-142). With no config id, the order deducts nothing (ISS-NBREC-143 (Critical)).
- **Late fee:** starts at 0 unless a tier starts at day 0. It freezes once a UPI ID exists, once waived, or once the order leaves created; the UPI-ID freeze is `deliberate` (code comments). The app saves an order only with a UPI ID, so only lapse orders step up (ISS-NBREC-70), and their step-up events likely never land (ISS-NBREC-252 (Critical)). A Wiom Hub user can waive it once, on a created or waiting order.
- **Payout:** above ₹0 and at most ₹500, unsplit (ISS-NBREC-23).  The payments service keys each payout on the order, so a repeat returns the stored status and pays nothing. 
- **Order writes:** the refund step and payout results overwrite the order whatever its status (ISS-NBREC-64). A reversal or a late failure flips paid to failed (ISS-NBREC-65). A repeat refund step moves a paid or failed order back to processing, where the replayed payout leaves it (ISS-NBREC-25).
- **Closing:** every successful plan activation closes any open order, paid or not.  An active-plan cancel closes it with no refund. An inactive-plan cancel leaves the order and the pickup open, yet still sends a cancel message (ISS-NBREC-73).
- **Release:** in the customer backend, only a close as picked releases the refund; a close as retained releases nothing. The queue and admin bulk closes write picked without telling the customer backend (ISS-NBREC-29 (High)).
- **Caller checks:** neither service checks the caller; anyone reaching them can start a payout, set the first UPI ID on a waiting order, or mark a customer removed, for any account (ISS-NBREC-250 (Critical)). They check only the UPI ID's format (ISS-NBREC-146).

##### From 5. Levers here

| Pickup charge, late-fee tiers | Polygon config | Polygon config API (caller UNKNOWN); a change makes a new config, so existing orders and customers' stored config ids keep old values | Deductions | Tiers as days since creation `deliberate` (a code comment) |
| Payout cap | ₹500 (code default, a constant) | Code release | The payments service refuses larger amounts | Cap `deliberate` (a comment calls it a business decision); value `intent unknown`  |
| Per-customer payout checks | Removed in code (ISS-NBREC-69 (Critical)) | Code release | Wiom can pay one customer twice | `intent unknown`  |
| Closing rules | Any plan activation closes; an active-plan cancel closes with no refund | Code release | A recharge forfeits an owed refund | Both `deliberate` (code comments); `intent unknown` for recharge after pickup  |
| Detached-Netbox rule | Lookup error = attached; no result = detached | Code release | Drives the refund-completed status | Error path `deliberate` (a comment); no-result path `intent unknown`  |
| Archival delay | 30 min (code default) | Config | When the customer backend archives the customer; the effect on add-UPI is UNKNOWN | `intent unknown` |

##### From 6. Outside the normal case

- **No payable order.** The customer profile service raises the pickup before building the order, so a failed build strands the pickup (ISS-NBREC-32). A lapse customer with no name gets no order (ISS-NBREC-31). Two open orders make every later call fail (ISS-NBREC-68).
- **Picked doesn't arrive.** A recovery only the CSP platform sees refunds nobody and leaves the customer not `REMOVED` (ISS-NBREC-27). A failed NAS-details lookup skips all picked handling (ISS-NBREC-28). 
- **Payout failure.** A refused request writes failed, then the transaction rolls it back, on the add-UPI path with the new UPI ID (ISS-NBREC-24). Nothing retries a failure (ISS-NBREC-66, ISS-NBREC-25). A lost result strands the order in processing (ISS-NBREC-65).
- **Clashing updates:** a late result reopens a closed order (ISS-NBREC-64); the chat add-UPI deep link switches nearly everyone it reaches to self-drop (ISS-NBREC-72 (Critical)). 
- **Abuse that works today.** A second payout after a recharge closes the paid order and a new order closes as picked (ISS-NBREC-69 (Critical)); a redirected waiting refund (ISS-NBREC-250 (Critical)).
- **Who handles what's left.** **Nobody** handles failed or stuck payouts, forfeited refunds, archived customers' waiting orders, or pickups with no order: no queue, no alert. A Kapture reopen reverses no customer-side step (card 5). Only Engineering can close an order, fix a UPI ID or re-drive a payout (`inferred`).

##### From 7. Work and cost today

- **Customer:** gives a UPI ID, receives repeated messages, and can lose charges or the refund unexplained.
- **Wiom money:** at most ₹500 per order; over-refunds from missing config, flipped self-drops, stalled step-ups, double refunds (`inferred`).
**Truth owners:** order, amounts, status and UPI ID: customer profile service. Payout: payments service and Razorpay (the order may disagree). Deposit, customer state, "detached", archival: customer backend. Pickup charge and tiers: Polygon config. Netbox picked: legacy pickup record and Kapture.

##### From 8. Upstream and downstream

- **Card 1** creates the order.
- **Cards 3, 4, 8:** TAS emits a customer-addressed recovery event on all three completion paths, with a best-effort customer id; only Asset Custody OS subscribes. The customer backend's completion route has no known caller, refuses an empty customer id and drops the return method (ISS-NBREC-27, ISS-NBREC-142).
- **Card 5** closes the order. **Card 6:** no link, so the CSP's charge and the customer's refund move apart (`inferred`).

##### From 9. Issues here

- **Amount:** ISS-NBREC-23, ISS-NBREC-71, ISS-NBREC-140 (Critical), ISS-NBREC-252 (Critical), ISS-NBREC-141, ISS-NBREC-142, ISS-NBREC-143 (Critical).
- **Order and trigger:** ISS-NBREC-27, ISS-NBREC-28, ISS-NBREC-29 (High), ISS-NBREC-31 (High), ISS-NBREC-32 (High), ISS-NBREC-38 (High), ISS-NBREC-45 (TAS's customer-addressed echo after custody's own closures; its only routed reader rejects it), ISS-NBREC-68 (High), ISS-NBREC-214, ISS-NBREC-229, ISS-NBREC-251.
- **Payout:** ISS-NBREC-24, ISS-NBREC-25, ISS-NBREC-64, ISS-NBREC-65, ISS-NBREC-66, ISS-NBREC-69 (Critical), ISS-NBREC-146, ISS-NBREC-250 (Critical).
- **Clashes:** ISS-NBREC-26, ISS-NBREC-30 (Critical), ISS-NBREC-72 (Critical), ISS-NBREC-80.
- **Told wrongly:** ISS-NBREC-70, ISS-NBREC-85, ISS-NBREC-86, ISS-NBREC-88, ISS-NBREC-95, ISS-NBREC-164, ISS-NBREC-170, ISS-NBREC-228.

### Moved from steps/08-after-recovery.md (verbatim)

#### Moved from steps/08-after-recovery.md (v4 restructure)

Original lines from the pre-v4 step file that were cut or reworded, verbatim, grouped by the section they came from.
Each fact here is still in the step file in shorter words, or held in the issues entry it cites. The old §9 was replaced by the per-issue list.

##### From the header

#### Stage 8 · Netbox back to Wiom: CSP stock, hand-back, warehouse return and end states
Netbox Recovery (NBREC) · stage 8 of 8 · Status: DRAFT

##### From 1. Boundary

**Entry.** The Netbox has left awaiting recovery; Asset Custody OS holds it in one of four states.
- **In CSP stock (`IDLE`):** a scan or a Wiom Ops photo approval completed the pickup (stages 3, 4). 
- **Returned (terminal).** The warehouse logs a return; the bridge relays it per Netbox; Asset Custody OS accepts it from any state, and Connection Lifecycle OS deactivates the connection.

##### From 2. Normal path

3. **Asset Custody OS** emits return-requested; nothing consumes it.

##### From 3. Decision points and information flow

| (a) Netbox lands in stock | CSP, Admin | Stock, shown like never-installed stock | Redeploy, hold, return, declare loss | Carry fee may run; counts as free stock | Not told holding moves the ordering block |
| (a) CSP raises a return | CSP | Days left on the custody window; a loss warning  | Cancel  | Return-requested reaches no one | Not told if or when a collector comes |
| (c) Exit S5 | CSP | An exit-stage push; Netboxes look like plain returns | Cancel, where stale data allows (ISS-NBREC-40) | Write-off may follow at once | Days left may never run |
| (b) Return logged | CSP | No push, even for a payout; CSP-typed shows returned, 3PL a problem | Nothing | Returner, anomaly | A 3PL return reads as the CSP's problem |
| (b) Return cuts a revived connection | Customer | Nothing | — | Connection deactivated | **Nothing tells** the customer |
| (d) Hand-back timeout | CSP | Nothing until the deduction posts  | Revert, or scan | Lost, Path A | Learns at deduction |
| Any time | Wiom Ops team | Asset Ledger: Netbox, CSP, state, days in state  | Mark lost  | Anomalies, return events | Sees no visits, anomalies, dropped returns or stuck exits |

##### From 4. Rules, timers and money

- **Returner.** By-CSP means the CSP; by-RA means a third-party logistics returner (`3PL`); a missing or unknown type counts as the CSP.  The bridge sends no explicit returner; the only returner id is the inventory system's name.
- **Money.** From awaiting recovery, Compensation OS pays the recovery payout inside the payout cut-off (30 days, code default), whoever returned it.  From other states a return pays nothing and reverses no loss charge.  Carry fee closes on return, redeployment, recall, write-off and exit. 
- **Hand-back timeout (d).** A sweep moves Netboxes past the window to lost, reason `RETRIEVAL_TIMEOUT`, priced Path A. It checks state and start date only. 
- **Write-off.** A second sweep picks the same Netboxes on its own window.  Payment Settlement OS posts a ₹0 forfeiture for it. The CSP gateway routes the hand-back sweep, behind an API key, for an outside scheduler; nothing routes the write-off sweep.
- **Exit (c).** At S5, Asset Custody OS moves every Netbox with a legal move, deployed included, to awaiting hand-back. It skips awaiting recovery, lost and written off.  On the same S5, Payment Settlement OS emits exit-completed, and Asset Custody OS writes off every Netbox awaiting hand-back. If exit-completed lands first (a delivery race), deployed Netboxes stay in hand-back, and the hand-back sweep prices them Path A against the exited CSP, beyond collection's reach (ISS-NBREC-188 (Critical)).
- **Connection end.** Connection Lifecycle OS's timer finaliser: removed in code; its completion route waits for a type nothing sends. For a recovered connection, only a warehouse return deactivates it.
- **Free stock.** At the free-stock threshold per type (no code default), ordering puts the CSP on the hoarding path.

##### From 5. Levers here

| Write-off window `write-off-window-days` | no code default | Engineering | Hand-back → written off | intent unknown |
| Shown date `retrieval-deadline-days` | 7, code default  | Engineering | Recall date shown | intent unknown |
| Carry Fee Idle Days Threshold `idle-threshold-days` | 7, code default | Engineering | When stock costs | deliberate |
| Carry-fee cap `carry-fee-hard-cap` | 25, code default | Engineering | Cap, then recall | deliberate |
| Free-stock threshold | 10 per type, prod yml  | Engineering | Hoarding path | deliberate |
| Unknown returner = CSP | rule  | Engineering | Payout, disposition | deliberate (comment: "defensive") |
| No charge reversal on return | rule | Engineering | Charges stand | deliberate: one rule for every return type (a named rule in code) |
| Retrieval only at S5 | rule  | Engineering | Exit hand-back start | deliberate (comment) |

##### From 6. Outside the normal case

- **Exceptions.** A Netbox redeployed before a return leaves its old connection pending deactivation forever. A recharge revives a recovered connection; a later return cuts it (ISS-NBREC-07). A Netbox awaiting recovery at S5 stays with the leaving CSP (ISS-NBREC-37). 
- **Abuse that works today.** A past holder can start a return of another CSP's Netbox; nothing compares caller and holder (ISS-NBREC-191 (Critical)).  A CSP can raise a return to clear the free-stock threshold, order, then cancel (`inferred`).
- **Half-done states.** The bridge and the inventory system's publish both log and drop a failure, no retry.  Asset Custody OS dedups on return type and Netbox, so it ignores a re-dispatched Netbox's second return of the same type.  The warehouse then holds a Netbox custody can time out and charge, with its connection open (ISS-NBREC-79 (Critical)). Re-dispatch takes only returned Netboxes, so that one is stuck too (`inferred`). 
- **Records that disagree.** Nothing syncs inventory with custody; a return message also carries ids the inventory system skipped, which custody marks returned (ISS-NBREC-78). Legacy bulk closes mark pickups picked (ISS-NBREC-29). A Hub customer exit archives a Netbox holder (ISS-NBREC-33). Custody calls a pending connection closed (ISS-NBREC-206).
- **Who handles what's left.** Collection visits: UNKNOWN. A wrongful-pickup cut of live service: **nobody**; only a log line claims a follow-up.  Dropped or flagged returns, open connections, ledger splits, exits stuck at S5: **nobody**.

##### From 7. Work and cost today

- **CSP.** Stores Netboxes until collected; bears carry fee and the ordering block; risks Path A if nobody collects. Compensation OS may pay it for a 3PL's return.

##### From 8. Upstream and downstream

- **Feeds it.** Stages 3 and 4 (stock); stages 3 and 6 (loss); stage 1 (exit); cap recall.
- **Depends on it.** Stage 6 (payout, Path A); stage 7 (only via the legacy pickup record); ordering; exit S6; re-dispatch.
- **Interfaces** (no folder yet): out to `netbox-warehouse-return`, which owns hand-back; shared with `netbox-stock-order` (free stock), `carry-fee-accrual` (spell, recall) and `shifting-flow` (the open connection); in from `csp-exit-journey`, `platform-initiated-exit` (S5 retrieval, write-off).
- **Precedents.** Re-dispatch reuses a returned Netbox and keeps its trail. The CSP gateway turns a "damaged" report on a held Netbox into a return with no charge; the CSP app does not offer it.

##### From 9. Issues here

- **Returns:** ISS-NBREC-13 (Critical) 3PL return pays the CSP · ISS-NBREC-79 (Critical) bridge drops returns · ISS-NBREC-12 (High) no loss-charge reversal · ISS-NBREC-134, -163, -184 signals unconsumed, damage uncalled, collector type unknown.
- **Custody and exit:** ISS-NBREC-188 (Critical) S5 pulls deployed Netboxes into write-off · ISS-NBREC-191 (Critical) past holder starts a return · ISS-NBREC-183 (High) timeout charges for a collection the CSP can't book · ISS-NBREC-37, -190, -194 exit skips recovery, exit gates dead · ISS-NBREC-122, -123 write-off shadowed, ₹0.
- **Money and stock:** ISS-NBREC-125 post-S4 payout stranded · ISS-NBREC-55 (Critical), -187 carry fee and free stock.
- **Records:** ISS-NBREC-29 (High) bulk closes mark picked · ISS-NBREC-33 (High) Hub exit archives a holder · ISS-NBREC-07, -231 connections stay open · ISS-NBREC-75, -78, -206 nothing reconciles · ISS-NBREC-228 archival strands a refund.

##### From 10. Known and assumed

- **inferred:** the cancel-to-order opening; manual reconciliation; dropped returns blocking re-dispatch.
- **UNKNOWN:** who collects, who schedules, and whether inside the window; a collector's return type; whether anything calls the sweeps (the gateway routes the loss and hand-back sweeps, not write-off); whether exits reach S6.

### Pre-v4 issues.md, verbatim (full entries before shortening to 100 words)

#### Netbox Recovery (NBREC): issues

**Status: DRAFT**

##### How to read this page

This page groups issues by severity: Critical, High and Medium entries, then a Low table. Each header names the stages an issue touches. The severity scale:

- **Critical:** A trust or permission gap; money paid wrongly or twice; a record corrupted. Must not rely on it, extend it or expose it more.
- **High:** The flow breaks, stalls, or misleads an actor. Must account for it.
- **Medium:** A real defect with a workaround, or a narrow reach. Should account for it.
- **Low:** A minor gap that still affects a decision. Note it.

**Status** values:
- **confirmed:** Code review or source verified this; treat as current.
- **needs data:** The claim rests on a config value with no production source.

##### Critical

###### ISS-NBREC-11 · Reopening a wrongly-lost Netbox for recovery can charge the CSP twice · Critical · confirmed · 06-csp-money
- **Symptom:** A Wiom Ops user reopens a lost or written-off Netbox for pickup. The first loss charge stays on the CSP, even when the new pickup succeeds; a success also earns the recovery payout. If the new pickup fails, the CSP gets a second charge for the same Netbox.
- **Cause:** Asset Custody OS moves the Netbox from *lost* back to *awaiting recovery*, clears the loss reason and raises a new pickup task. It asks Payment Settlement OS for no reversal. Asset Custody OS sends a reversal request only from the rescue, reinstall and customer-recharge paths, and from a custody scan of a lost Netbox. Every route out of awaiting recovery (scan, TAS confirmation, warehouse return) sends a payout signal, never a reversal. Payment Settlement OS takes no money action on a plain custody change. The reopen restarts the recovery start time, so the payout cut-off starts fresh. Intent unknown: no code comment explains the missing reversal.
- **Effect:** The CSP can pay twice for one Netbox. In this flow, nothing reverses the first charge; a later scan reverses only the newest due (ISS-NBREC-16).
- **Risk to a solution:** Must not treat the reopen as a clean restart, or build on it as is. Any path out of *lost* must ask for the matching reversal. Any path back into *awaiting recovery* needs its own loss timer.

###### ISS-NBREC-13 · A third-party warehouse return still pays the CSP a recovery reward · Critical · confirmed · 08-after-recovery
- **Symptom:** A third-party logistics return brings back a Netbox that was still *awaiting recovery*. Compensation OS pays the holding CSP the recovery payout as if the CSP had recovered it.
- **Cause:** On any warehouse return from *awaiting recovery*, Asset Custody OS emits *recovery confirmed* with the warehouse-return method and the holding CSP, whoever returned the Netbox. Compensation OS counts that method as payable. Asset Custody OS flags a third-party return of an *awaiting recovery* Netbox as an anomaly, "not a recovery", and still emits the payout signal. The payout for a CSP return is deliberate (a code comment calls it payout-eligible); paying it on a third-party return is accidental. The bridge service sets the returner id from the message source, which is always the inventory service, and sends no returner type or id. So every warehouse-return record names the inventory service as returner, and Asset Custody OS cannot raise a cross-CSP return flag (a code comment says so).
- **Effect:** Wiom pays for work the CSP did not do, and Compensation OS overstates CSP recoveries. Payout amount: ₹50 in local config.
- **Risk to a solution:** Must not treat a warehouse-return payout as proof that the CSP recovered the Netbox. A fix can gate the payout only on the return type (returned by the CSP, or by a third party). It cannot key on which CSP or person returned it, because no such id reaches Asset Custody OS: the inventory system's return message carries only Netbox ids and the return type. Asset Custody OS's confirm-return already takes an explicit returner type and id and stores the id on its return record, but its anomaly flags and its payout signal ignore the id. Keying on the returner needs the inventory system and the bridge to send an id, and Asset Custody OS to use it in its flags and payout signal; the custody intake already exists.

###### ISS-NBREC-16 · The wrong-charge refund can pick the wrong record and pay out twice · Critical · confirmed · 06-csp-money
- **Symptom:** A CSP's loss charge can be refunded twice. A scan can also refund an unrelated charge, such as a damage charge, or a due that belongs to another CSP.
- **Cause:** When a CSP scans a lost Netbox, Payment Settlement OS refunds the newest open or collected due for that Netbox. Its lookup filters on neither CSP, charge kind, nor whether the row is itself a reversal record. The rescue and reinstall reversal route writes a collected reversal record, dated after the charge it reverses. So a later scan can pick that record and refund the same amount again: for example, when the Netbox goes lost again and no new due exists yet. The reversal-request route's own lookup skips reversal records, and its code comment names this double refund; the scan route has no such filter. Accidental.
- **Effect:** Wiom pays out twice. Refunds can land on the wrong charge or the wrong CSP, while an older open charge stays.
- **Risk to a solution:** Must not extend the scan refund route or send more cases through it. Any refund lookup must filter by CSP and charge kind and skip reversal records. Must not treat a collected record as a charge still owed.

###### ISS-NBREC-18 · Any CSP can act on another CSP's pickup and confirm recoveries with no proof · Critical · confirmed · 03-field-recovery
- **Symptom:** A CSP who knows another CSP's id and a task id can acknowledge, assign, submit proof, report unable or confirm recovery on that CSP's pickup.
- **Cause:** The CSP gateway takes the CSP id from the URL path whenever one is present. It reads the token only when the path has no id. Its own class comment says the opposite. The CSP app and the Technician App send every pickup command on the path that carries the CSP id; only scan attempts use the token path. TAS then checks only that the path id equals the task's CSP id. TAS accepts a recovery confirmation with any proof reference, or none. Accidental.
- **Effect:** One CSP can report unable on another CSP's pickup. Asset Custody OS then moves the victim's Netbox from *awaiting recovery* to *lost* at once, and the victim owes ₹200 (ISS-NBREC-05). One CSP can also close another CSP's pickup as recovered with nothing returned; Compensation OS pays the task's CSP.
- **Risk to a solution:** Never treat a CSP id from a request path, or a confirmed recovery, as proof of who acted or that a Netbox came back. Any new command must take identity from the verified token. This also confirms ISS-NBREC-20.

###### ISS-NBREC-19 · The recovery system's permission checks do not run · Critical · confirmed · 02-pickup-assignment
- **Symptom:** Every named permission on TAS pickup commands and acknowledgements, and on Asset Custody OS's inbound routes, lets through any caller with a Bearer token whose middle part decodes to JSON.
- **Cause:** The shared permission check has its Permit.io call removed in code (commented out). It decodes the token payload without checking the signature, then lets the call proceed. TAS and Asset Custody OS both use this library. Accidental. Whether the published library version both services build against matches this source is UNKNOWN.
- **Effect:** A caller that reaches these services inside the network, past the CSP gateway, can confirm recoveries, report CSPs unable, reassign tasks or inject custody changes with a forged token.
- **Risk to a solution:** Do not count the named permissions as access control. In this workflow the only identity check runs at the CSP gateway, and ISS-NBREC-18 weakens it. Any new capability must be reached, and checked, there.

###### ISS-NBREC-20 · A recovery confirmation trusts whatever CSP and method the caller names · Critical · confirmed · 06-csp-money
- **Symptom:** A recovery payout can go to a CSP that never held the Netbox. A caller can relabel an internal-team recovery as a paid CSP recovery.
- **Cause:** Asset Custody OS takes the CSP id and the recovery method from the request body on both its recovery-confirmed route and its internal-recovery route. It never compares the CSP id with the Netbox's holder, and it accepts any of the five listed methods, including the warehouse-return one. It then emits *recovery confirmed* with the caller's CSP id, and Compensation OS pays that CSP. On this route Compensation OS also skips its 30-day payout cut-off (ISS-NBREC-47 (Critical)). Intent unknown for the missing holder check.
- **Effect:** The payout can go to the wrong CSP, including a blank id. An internal recovery can earn a payout it should not. A late recovery still earns the payout.
- **Risk to a solution:** Never treat the CSP id or method on a recovery confirmation as checked. Any new caller must check the CSP id against the custody record and limit the methods it may claim.

###### ISS-NBREC-21 · Accepting a self-drop has no ownership check and can seize another CSP's Netbox · Critical · confirmed · 03-field-recovery
- **Symptom:** Any signed-in CSP who knows a Netbox's id can run "accept customer return" on it. On another CSP's lost, written-off or awaiting-recovery Netbox, Asset Custody OS moves it to in CSP stock and then to awaiting hand-back, under the caller's name.
- **Cause:** The CSP gateway passes the CSP id from the caller's token, and Asset Custody OS finds the Netbox by id alone. Nothing compares the caller with the holder. The state rules allow the first move only from awaiting recovery, lost or written off, so a deployed Netbox, the case the action is named for, is refused. Asset Custody OS stamps the return as system-started, so no CSP can cancel it.
- **Effect:** Asset Custody OS writes the audit and emits *custody state changed* under the caller's CSP id, always as "deployed to in CSP stock", whatever the real prior state. No event says a lost Netbox came back, so nothing reverses the holder's loss charge (`inferred`). Neither the holder nor Wiom Ops is told, and no one can undo it.
- **Risk to a solution:** Must not treat this action as proof a customer handed the Netbox back, for a payout or a charge reversal. Must not add callers or widen it. Any new action on a Netbox must compare the caller with the custody holder first.

###### ISS-NBREC-22 · A call-connection fallback hands any CSP a customer's real phone number · Critical · confirmed · 03-field-recovery
- **Symptom:** Any signed-in CSP can get the real phone number of the customer on any connection id it sends, including connections it does not serve.
- **Cause:** The CSP gateway's customer-mobile fallback checks only that the request carries a valid token. It ignores the CSP id in the path and never checks that the CSP serves the connection. It looks up the customer from the connection, then the phone number, and returns the number. The CSP app calls this fallback when it cannot place a masked call.
- **Effect:** Customer phone numbers reach CSPs other than the serving one. The masking this workflow relies on for pickup contact does not hold on this path.
- **Risk to a solution:** Must not describe pickup contact as masked without this caveat. Must not add callers or widen this path. Any contact surface must check that the calling CSP serves the connection before it resolves a number.

###### ISS-NBREC-30 · R15 and R25 silently undo a customer's self-drop choice · Critical · confirmed · 07-customer-refund
- **Symptom:** R15 or R25 switches a customer who chose self-drop back to CSP pickup, and the pickup charge comes back off the refund. **Nothing tells** the customer.
- **Cause:** At R15 and R25, when the customer has not paid, the customer backend raises the pickup again and asks the customer profile service for an order with self-drop off. The customer profile service updates any open customer SD order that is not yet paid: it clears self-drop, adds the pickup charge back and lowers the refund. Neither service checks whether the customer already handed the Netbox over, or whether a payout is in flight. This branch sends no message.
- **Effect:** A customer who already dropped the Netbox off, but whose order has not paid out, gets the pickup charge less. On an order already processing, the order's amount no longer matches the payout sent.
- **Risk to a solution:** Must not let a lapse-timed step overwrite the customer's last choice or an amount already sent. Must not read the order's amount as what Wiom paid the customer.
- **Severity basis (2026-10-02):** Critical because Wiom pays the customer short: money paid wrongly. The order's amount drifting from the payout sent is the same kind of order-status drift as ISS-NBREC-25, ISS-NBREC-64 and ISS-NBREC-65, which stay High: the payments service's payout record keeps the truth there.

###### ISS-NBREC-47 · The 30-day payout cut-off is skipped on the main pickup route · Critical · confirmed · 06-csp-money
- **Symptom:** Compensation OS pays the CSP payout for a Netbox recovery that comes long after the payout cut-off, when the recovery arrives through TAS's confirm route or the internal-recovery route.
- **Cause:** Compensation OS refuses the payout when a recovery comes more than 30 days (code default) after the Netbox entered awaiting recovery (`CUSTOMER_RECOVERY_PENDING`). It reads that start time from Asset Custody OS's recovery event and skips the check when the time is empty. On these two routes Asset Custody OS clears the start time before it builds the event, so the time is always empty. The custody-scan and warehouse-return routes read the time first, so the window applies there. `accidental`: a code comment says the event carries the start time for this check.
- **Effect:** Wiom pays CSP payouts that Compensation OS's own rule refuses. On the main route the window decides nothing. Only the 30-day loss sweep can stop a late payout, and that sweep may not run (ISS-NBREC-01). A Wiom Ops approval of a photo also lands on this route (ISS-NBREC-59).
- **Risk to a solution:** Must not rely on the event's start time as the time a recovery took, or on the window as a cap on late payouts. A fix must change Asset Custody OS (read the time before clearing it). Compensation OS then starts refusing late payouts on the main route, which changes what CSPs earn.

###### ISS-NBREC-52 · An exiting CSP is paid out in full while a Netbox charge is still open · Critical · confirmed · 06-csp-money
- **Symptom:** A CSP that exits with an open Netbox charge gets its whole available wallet balance at exit stage S4 and its whole Security Deposit at S5. Nothing collects the charge.
- **Cause:** At S4, Payment Settlement OS moves the wallet to settling and pays out the available balance. It nets no open due. Its scheduled collection run then skips every CSP whose wallet is settling. At S5, Payment Settlement OS refunds the deposit's ledger balance and reports a residual from a separate record that holds no open dues. So an open loss charge (Path A, wallet first) or non-recovery charge (Path B, Security Deposit) is never collected. `deliberate` for the skip (a code comment: exit settlement supersedes the scheduled run); `intent unknown` for the exit steps, which read no open dues.
- **Effect:** Wiom loses the charge for good. The exit can close as clean while the CSP still owes Wiom. Nothing tells the Wiom Finance team.
- **Risk to a solution:** Must not treat the exit residual, or a clean exit, as the full record of what a CSP owes. Must not add a new Netbox charge on the belief that exit collects it. A fix must net open dues at S4 and at S5, in Payment Settlement OS.

###### ISS-NBREC-54 · A CSP mismatch leaves a loss charge in place and the pickup task open · Critical · confirmed · 06-csp-money, 05-pickup-called-off
- **Symptom:** A customer's connection comes back, by a rescue or a recharge, under a CSP other than the one Asset Custody OS records for the Netbox. Asset Custody OS leaves the Netbox lost, written off or awaiting recovery, and the recorded CSP's loss charge stays. TAS keeps the pickup task open, so a CSP may still collect a Netbox the customer is using.
- **Cause:** Asset Custody OS moves a Netbox back to deployed only when the event's CSP matches its record. On a mismatch the rescue route rejects the event and the recharge route logs and stops. Neither emits the rescued signal, and TAS cancels a pickup task only on that signal. Connection Lifecycle OS has already made the connection active or paused. `deliberate` for refusing the move (a named guard on the rescue route; a code comment says the recharge route must never throw); `intent unknown` for leaving the charge and the pickup task. How a mismatch arises: the custody migration loader overwrites the Netbox's CSP on every run, while the connection loader sets the connection's CSP only on first insert, so a re-run or a second input file can split them. Connection Lifecycle OS also rewrites a connection's CSP on reassignment, and Asset Custody OS moves a Netbox's CSP on reallocation, but no readable service sends either event today. Install and bind check that the CSPs match. So reach is narrow today and comes mainly from migration data (`inferred`).
- **Effect:** The recorded CSP keeps a ₹200 or age-band charge for a Netbox back in service. The customer can lose a working Netbox to a pickup. Asset Custody OS's record disagrees with Connection Lifecycle OS's. **Nobody** reconciles them: no queue, no alert.
- **Risk to a solution:** Must not assume a returning connection always restores the Netbox, reverses its charge or cancels its pickup task. A design that moves a connection to another CSP, or wires the dormant reassignment or reallocation events, must decide who owns the Netbox, its charge and its pickup after the move.
- **Regraded (2026-10-02):** High to Critical: the recorded CSP keeps a charge for a Netbox back in service (money taken wrongly), and custody and connection records stop agreeing. Same shape as ISS-NBREC-61.

###### ISS-NBREC-55 · An internal-team Netbox recovery starts carry fee on a CSP that never held the Netbox (latent: no caller sends it today) · Critical · confirmed · 08-after-recovery
- **Symptom:** When Asset Custody OS confirms a Netbox recovery by Wiom's internal team, it puts the Netbox in the CSP's stock and opens carry-fee tracking against the CSP, as if the CSP held it idle.
- **Cause:** On every confirmed Netbox recovery, Asset Custody OS moves the Netbox from awaiting recovery to idle under its recorded CSP, resets the idle clock and opens carry-fee tracking. For the two internal-team methods it also records that the CSP never had custody (`csp_never_had_custody`). Neither the carry-fee open step nor the eligibility check (status, deployment history, idle days) reads that flag; only episode records copy or clear it. `deliberate` for a fresh spell after a CSP's own recovery (a code comment: every arrival at idle is a fresh spell); `accidental` for the internal case (Asset Custody OS writes the flag for this case, and nothing that charges reads it). No readable code sends an internal-team method today: TAS sends pickup or warehouse return, and the internal-recovery route has no caller in code (ISS-NBREC-163). The routed recovery-confirmed route takes the method as free text from the caller, so any caller could send one (ISS-NBREC-20 (Critical)).
- **Effect:** Once something uses the route and the Carry Fee Idle Days Threshold passes (7 days, code default), the CSP accrues carry fee for a Netbox it does not hold and cannot return. The CSP can do nothing to stop it (`inferred`). Whether anything calls the route needs logs.
- **Risk to a solution:** Must not assume "never had custody" already exempts a Netbox from carry fee; nothing reads it. Must not build a "Wiom collects it directly" option on this route until charging reads the flag, both where tracking opens and in the eligibility check. The route's missing caller check is ISS-NBREC-59.
- **Merged (2026-10-02):** absorbs ISS-NBREC-128, which recorded the same defect. That id now points here.

###### ISS-NBREC-59 · Internal Netbox recovery and loss endpoints check nobody's identity · Critical · confirmed · 06-csp-money, 04-photo-review
- **Symptom:** Any caller that can reach these endpoints can approve or reject a recovery photo, mark a Netbox lost with a charge, or reopen a lost Netbox as a blocked-pickup correction. The record then names whoever the caller chose, or nobody.
- **Cause:** (a) **Photo verdict.** The CSP gateway serves Wiom Hub's verdict call itself. Its security setup lets every request through, its user filter lets a request with no bearer token proceed, and it passes no user on. TAS lists the verdict endpoint as public and records no approver. An approval completes the pickup task and starts the CSP payout. Whether Wiom Hub's internal front door checks the user is UNKNOWN. (b) **Mark lost.** Asset Custody OS lists it as public and takes the Wiom Ops user's email from an unchecked request header. (c) **Blocked-pickup confirm.** Asset Custody OS lists it as public and takes the operator id from the request body. Wiom Hub sends the logged-in user's email, but any caller inside the network can send any name. `deliberate`: a code comment says no Wiom staff identity exists in these services to check against.
- **Effect:** A caller inside the network can move Netbox state that carries money (a CSP payout, a ₹200 or age-band charge, a loss reversal) and leave an audit trail that names anyone. The Wiom Ops team cannot trust who approved, marked or corrected a Netbox.
- **Risk to a solution:** Must not treat the recorded actor on these actions as true. Must not add a money-moving action behind these endpoints, or expose them more widely, without an identity check. Recording a trusted approver needs new identity wiring: no CSP-platform service can check a Wiom Hub user today. Judge a change by the exposure it adds: letting the existing approve act on a state the same caller already reaches adds none (ISS-NBREC-02).

###### ISS-NBREC-60 · The custody-scan confirm doesn't check who holds the Netbox · Critical · confirmed · 03-field-recovery
- **Symptom:** Asset Custody OS can confirm a Netbox recovery, and send the CSP payout to the caller, for a Netbox recorded under another CSP.
- **Cause:** The custody scan makes two calls. The first (resolve) checks that the Netbox's recorded CSP is the caller, and blocks and flags a mismatch. The second (confirm) does not recheck. It checks only a state token, an unexpired scan session and a note. The state token is the record's version and last-update time: not a secret, though a blocked scan does not return it. Confirm also does not check that the scan session belongs to the caller. Asset Custody OS then emits the recovery confirmation under the caller's CSP id, while the Netbox stays under its recorded CSP. `intent unknown`: resolve has a written ownership guard; confirm has none.
- **Effect:** A caller holding a valid token for another CSP's Netbox gets that Netbox's CSP payout, and Compensation OS's record disagrees with Asset Custody OS's. Reach is narrow today (`inferred`): nothing hands the token to a non-owner.
- **Risk to a solution:** Must not treat a valid state token as proof of ownership. Must not return the token to more callers, or add a money-moving step at confirm, without rechecking the Netbox's recorded CSP there.

###### ISS-NBREC-61 · A past holder's self-revert misses the real charge · Critical · confirmed · 06-csp-money
- **Symptom:** A CSP that once held a Netbox can undo its loss after another CSP lost it. Asset Custody OS moves the Netbox out of *lost*, but the current holder's loss charge stays due and collects on its date.
- **Cause:** Asset Custody OS takes the caller's CSP from the request and never compares it with the Netbox's recorded CSP. Its "not yet charged" check asks Payment Settlement OS for the newest open loss charge on the Netbox, whoever owes it. So the current holder's open charge lets any caller pass. Asset Custody OS then restores the Netbox and asks for a loss reversal under the caller's CSP. Payment Settlement OS finds no charge for that CSP and ends the request as a no-op. Through the CSP gateway the CSP comes from a verified token, but the gateway's state pre-read serves a past holder their own old tenure, so the request goes on. A direct call to Asset Custody OS has no check at all: its security chain lets every request through, and its named permission check does nothing. `accidental`: the check finds the charge by Netbox alone, the reversal by Netbox and caller's CSP.
- **Effect:** The current holder pays a loss charge for a Netbox that custody now shows back in stock. Asset Custody OS recounts Netbox Risk Exposure for the caller's CSP, not the holder's. Custody, Netbox Risk Exposure and settlement records stop agreeing, and nothing reconciles them.
- **Risk to a solution:** Must not rely on the CSP named in a call to Asset Custody OS as proof of custody. Must not reuse the charge-status read as an ownership check. Any new action that changes custody or money on a Netbox must first compare the caller with the recorded holder, and a reversal must carry the holder's CSP.

###### ISS-NBREC-63 · Any CSP member can act on any of its pickups · Critical · confirmed · 02-pickup-assignment
- **Symptom:** Any member of a CSP can acknowledge, send photos for, report unable or confirm recovered a pickup task the CSP delegated to another Technician. Naming another CSP is ISS-NBREC-18 (Critical).
- **Cause:** TAS checks only that the CSP in the request path matches the task's CSP, on acknowledge, report unable and recovery confirmation. Photo submission adds only a state and attempt-count check. TAS's only member-aware check covers photo submission: it binds the request to the calling app and, on a delegated task, to the assigned member. Nothing calls it, so its member and app errors never fire. Acknowledge, report unable, recovery confirmation and assign have no member-aware check at all. TAS's named permission checks do nothing. The gateway checks that a task is delegated to the calling Technician only when it builds the task detail, not on these actions. `accidental`: a check written for this case has no caller.
- **Effect:** Delegation shows who should act but does not limit who can. A report unable cancels the pickup task and can lead to a charge; any member can send it. Server records do not show which member acknowledged (ISS-NBREC-210).
- **Risk to a solution:** Must not rely on Technician delegation, or on the CSP in an NBREC request path, to limit who acts on a pickup task. Must not add an action on this path without a member and CSP check tied to the token. Wiring the unused check would limit photo sends only; report unable and confirmation need new checks.

###### ISS-NBREC-69 · Per-customer refund-duplicate checks: removed in code, so Wiom can refund one customer twice · Critical · needs data · 07-customer-refund
- **Symptom:** The same customer can get a second customer SD refund.
- **Cause:** The payments service's checks that refused a payout while another paid or pending payout existed for the same customer: removed in code (commented out). The only duplicate guard left is the payout id, built from the order id. So it stops one order being paid twice, not one customer. The customer profile service refuses a new order while any order for the customer is not closed, so a second payout needs, in order: (1) the first order closed after its payout, by a recharge (the customer backend closes the open order on every recharge, whatever its status, even with a payout in flight), a cancel, or a direct close call; (2) a new order, with a new id and the customer SD fetched again from the customer backend (whether that amount is zeroed after a refund is UNKNOWN), and a UPI ID; (3) a refund trigger, such as a close as picked. A close as picked marks the customer removed and archives them after 30 minutes (code default), which makes step 2 harder from the app. The app's checks are client-side and uneven: the plan-page link blocks recharge while the order is processing, failed or complete; the chat plan button blocks only complete. Limits that stay: the amount must be above ₹0 and at most ₹500 (code default). `intent unknown`: a code comment says only failed payouts should be retried, but the check that would hold that is commented out.
- **Effect:** Wiom can pay one deposit twice, up to ₹500 each time. How often a refunded, or mid-payout, customer gets a second order needs data. Nothing alerts on it.
- **Risk to a solution:** Must not rely on the payments service to stop a second payout to one customer. Any path that closes, reopens or recreates an order, or retries a payout under a new order, must first check that customer's earlier paid and pending payouts. Must not read a closed order as "refund settled".

###### ISS-NBREC-72 · One chat entry silently waives the pickup charge · Critical · confirmed · 07-customer-refund
- **Symptom:** A customer who adds a UPI ID from one chat deep link gets the pickup charge waived and a larger refund, while a CSP still comes to collect the Netbox.
- **Cause:** The customer app opens the UPI step from this chat deep link with self-drop set to whether the customer is active or in the grace period. Every other entry passes an explicit choice, and self-drop is on only after the customer confirms it. The link opens only when a deposit exists, a pickup already exists and no UPI ID is on file. In that state the order reads created and the Netbox attached, and the customer backend then reports active or grace period before and after plan expiry alike (ISS-NBREC-147), so the link turns self-drop on for nearly everyone it reaches. What sends the link, and to whom, is outside the code read (UNKNOWN). A later R15 on the same open order turns self-drop off again (ISS-NBREC-30); on an order already waiting for UPI the flag is ignored. The customer profile service then turns self-drop on for the open order, sets the pickup charge to ₹0 and raises the refund by that charge. Nothing tells the CSP platform (ISS-NBREC-80). `intent unknown`.
- **Effect:** Wiom refunds the pickup charge on a pickup that still costs a CSP visit. The order records a self-drop the customer never chose.
- **Risk to a solution:** Must not derive self-drop from customer status on any entry; pass the customer's explicit choice. Must not read the order's self-drop flag as the customer's choice, or assume the pickup charge comes off whenever a CSP pickup exists.

###### ISS-NBREC-79 · A failed internal signal drops a warehouse return, so a returned Netbox can be marked lost · Critical · confirmed · 08-after-recovery
- **Symptom:** A Netbox already back in the warehouse stays open in Asset Custody OS. It can later move to *lost*, and the CSP is charged.
- **Cause:** Two hand-offs drop a failure. First, the inventory system sets the Netbox in warehouse (`IN_WAREHOUSE`), commits, and only then publishes the return; a publish failure is only logged. Second, the platform bridge calls Asset Custody OS once per Netbox; it logs any failure and acknowledges the message, with no retry and no dead-letter queue. No job compares the two records. `accidental`: both handlers swallow the error.
- **Effect:** Asset Custody OS never records the return, so it never closes the carry fee. A Netbox awaiting recovery keeps its loss deadline (no fallback; 30 days in local config), and the sweep moves it to *lost*, which charges the CSP. Nobody is told. Only a Wiom Ops user who confirms the return by hand clears it. See also ISS-NBREC-245 (repeat returns dropped).
- **Risk to a solution:** Must not treat custody state as proof of whether the warehouse received a Netbox; the inventory system holds the physical truth. Must not fire any charge on the recovery timeout without checking warehouse returns first.

###### ISS-NBREC-81 · System pickups recorded as customer requests · Critical · confirmed · 01-pickup-raised
- **Symptom:** Connection Lifecycle OS stores every pickup the customer backend starts as a customer request. That covers R15 lapse starts, starts from the legacy pickup-task message and starts the customer profile service triggers, not only customers who ask to leave.
- **Cause:** The customer backend sends the reason `USER_DEACTIVATION_REQUEST` on every pickup it raises. Connection Lifecycle OS writes that same hard-coded reason in both its deactivation handlers (keyed by connection and by customer) and tags the start as customer-made. It never reads the sender's reason; it only passes it on downstream. The rescue gate and the internal cancel gate both decide on the stored reason.
- **Effect:** Connection Lifecycle OS cannot tell a nonpayment pickup from a customer leaving. Every customer-side start passes the rescue and cancel gates, with no time limit. Churn data reads system exits as customer choices.
- **Risk to a solution:** Must not rely on the stored reason or initiator to say who started a pickup. Must not widen the rescue or cancel gates on that basis. A fix needs both sides: the customer backend must send a true reason and Connection Lifecycle OS must store it. Changing the customer backend alone changes nothing.

###### ISS-NBREC-136 · Wiom Hub's pickup screen opens to broad staff, and only the browser gates its actions · Critical · confirmed · 04-photo-review
- **Symptom:** any Wiom Hub user with the general CSP-list permission sees the pickup menu. Any signed-in Wiom Hub user can open the screen by its address. Approve, reject and blocked-pickup actions are hidden on screen only.
- **Cause:** Wiom Hub shows the menu to a user holding any one of six permissions, including the general CSP list . The route carries no permission check . Wiom Hub hides the action buttons by permission inside the page . The CSP gateway's pickup endpoints take no user token and trust the network . `intent unknown`.
- **Effect:** a Wiom Hub user without the pickup permissions can read every pickup task with CSP names and proof photos. That user can also call the photo verdict and blocked-pickup actions straight from the browser. Nothing records who acted in a way anyone can trust (ISS-NBREC-59).
- **Risk to a solution:** must not treat Wiom Hub's permission list as access control. Don't add money-moving actions to this screen until a server-side user check exists (ISS-NBREC-59 covers the server side).

###### ISS-NBREC-140 · The late-fee step-up reads the customer's current deposit config, not the order's · Critical · needs data · 07-customer-refund
- **Symptom:** a refund's late fee can step up from another config's tiers, or stop stepping up.
- **Cause:** the customer profile service stores the config id on the order when it creates it, from the same customer backend lookup the step-up uses, so the two match at creation. At each step-up it asks the customer backend again and prices the fee from the answer. They differ when the input changes while the order is open: Polygon's migrated-customer config or the customer's address changes, or the customer's stored config id is rewritten (when that happens is UNKNOWN). For a migrated customer the backend returns the config while the latest plan, expired or not, is PayG. If it returns no id, or the lookup fails, that tier's step-up is skipped. `accidental`: the order holds its own config id and the step-up ignores it.
- **Effect:** when the config changed, the fee follows tiers the order never had, higher or lower. A failed lookup skips a tier, so it only under-charges. All of this needs step-ups to land at all (ISS-NBREC-252). Reach needs data.
- **Risk to a solution:** must not treat the customer's current config as the order's. Only the config id stored on the order fits it. How often the two differ needs data (orders against current customer config).

###### ISS-NBREC-143 · With no deposit config id, the refund applies no deductions · Critical · needs data · 07-customer-refund
- **Symptom:** Wiom refunds the whole customer security deposit, with no late fee and no pickup charge, and the fee never steps up.
- **Cause:** the customer profile service looks up the deduction config only when the deposit is above ₹0 and a config id exists . With no id, or when the config fetch returns nothing, both deductions stay ₹0 and the refund equals the deposit . The step-up also stops with no id . Customer-java returns a deposit amount with no config id when the customer's record holds an amount but no config id . `intent unknown`: no fallback exists for a missing id.
- **Effect:** Wiom pays out more than the order's deductions allow, up to the ₹500 payout cap (ISS-NBREC-23). A ₹0 deposit with no id gives a ₹0 order that the payments service refuses (ISS-NBREC-71).
- **Risk to a solution:** must not assume every order carries a deduction config. A default for a missing id must cover both order creation and the step-up. How many customers hold an amount with no config id needs data.

###### ISS-NBREC-175 · The "masked" call can hand a CSP the customer's real number · Critical · confirmed · 03-field-recovery
- **Symptom:** When a CSP app user starts a masked call to a pickup's customer, the CSP gateway can send back the customer's real mobile number in place of a masked one.
- **Cause:** The IVR service returns the customer's own number in three cases: the caller's user id has no active SIM record, the masked-calling bridge is off and the caller's CSP is not on the IVR service's cohort list, or the caller's SIM list is empty. The bridge flag (`IVR_USER_CONNECTION_ENABLED`) has no code default. With it off, every CSP outside the cohort gets the real number. The CSP gateway takes the user id from the request path and the connection from the request body. It checks only that a valid token is present. It never compares the caller with the connection's CSP or with the pickup's holder.
- **Effect:** Any signed-in CSP app user can get any customer's real number by naming a connection and a user id with no SIM record. The customer's number reaches people who do not serve them. No server record ties the request to a pickup (ISS-NBREC-179).
- **Risk to a solution:** Must not describe this call path as hiding the customer's number, rely on it for privacy, or add callers to it. Any contact feature built on it must first compare the caller with the connection's CSP, and must treat the bridge-off case as exposing the number. The direct number lookup in ISS-NBREC-22 exposes the same number.

###### ISS-NBREC-188 · An exiting CSP's in-use Netboxes are moved to hand-back, then written off · Critical · confirmed · 08-after-recovery
- **Symptom:** When a CSP's exit reaches offboarding (stage `S5`), Asset Custody OS moves every Netbox the CSP holds into awaiting hand-back (`RETRIEVAL_PENDING`). That includes deployed Netboxes still serving a live customer. When the exit completes, Asset Custody OS writes off (`WRITTEN_OFF`) every Netbox still awaiting hand-back.
- **Cause:** Two systems act on the same offboarding event. Asset Custody OS fans out to awaiting hand-back and skips only states with no legal move to it; deployed has one, awaiting recovery has none. Payment Settlement, on the same event, refunds the CSP's Security Deposit balance and at once emits exit completed. On exit completed, Asset Custody OS writes off every Netbox awaiting hand-back. Asset Custody OS has a handler that moves a deployed Netbox to a new CSP on reallocation, but no readable service sends that event. Intent: `accidental` (the reallocation handler waits on an event nothing sends, and the write-off treats every Netbox awaiting hand-back as an unreturned one).
- **Effect:** The custody record of a Netbox at a live customer reads written off. If Asset Custody OS handles exit completed before the fan-out, the Netbox stays in awaiting hand-back instead (`inferred`; order depends on delivery). Either way, when that customer later leaves, Asset Custody OS starts Netbox recovery only from deployed. Its lookup skips written-off Netboxes, and it logs an awaiting-hand-back one as "queued for reconciliation". So **nobody** raises a pickup task, and the Netbox stays at the home. A Netbox left in awaiting hand-back moves to lost when the hand-back sweep runs (window: no code default; its outside caller UNKNOWN). Compensation OS then prices it by age band (Path A) against the exited CSP, whose wallet is settling or closed; collection skips settling wallets and finds no balance after exit (`inferred`), so the charge for a Netbox still in service is in practice uncollectable. Write-off sends Payment Settlement a liability with zero deposit applied and zero residual, so no money moves on the write-off itself.
- **Risk to a solution:** Must not rely on custody state for any Netbox an exited CSP held: it can read written off for a Netbox in service. Must not extend the exit fan-out or the exit write-off before deciding where deployed Netboxes go. A fix needs a real reallocation sender, or a fan-out that leaves deployed Netboxes bound to their connection.

###### ISS-NBREC-191 · A CSP that once held a Netbox can start, and cancel, its return · Critical · confirmed · 08-after-recovery
- **Symptom:** A CSP that held a Netbox in the past can start a return on it, report it damaged (which starts a return), or declare it lost (ISS-NBREC-10), while another CSP holds it now. It can also cancel any return a CSP started on that Netbox. Asset Custody OS moves the current holder's Netbox to awaiting hand-back (`RETRIEVAL_PENDING`), deployed Netboxes at a live customer included.
- **Cause:** The CSP gateway first reads the Netbox's state as the caller. Asset Custody OS answers a past holder with that CSP's own past tenure, not "not found", so the read passes. The gateway then calls start-return or cancel-return and never compares the caller with the holder. Asset Custody OS's start-return looks the Netbox up by id and checks only that the move is legal. Its cancel-return checks only that the Netbox is still awaiting hand-back and that a CSP started the return. The permission check on both actions is per action, not per Netbox. Intent: `accidental` (the read path tells current and past holders apart; the write paths do not).
- **Effect:** The current holder's carry fee pauses, so Wiom collects none while the return stands. A deployed Netbox in awaiting hand-back gets no pickup when its customer leaves, because Asset Custody OS starts Netbox recovery only from deployed. A cancel cannot rescue it: cancel restores the earlier state, and Asset Custody OS has no move from awaiting hand-back back to deployed. If nobody acts, the retrieval-window sweep moves the Netbox to lost under the current holder (window set by env), which starts that CSP's loss-charge path (`inferred`). The audit row and the events carry the caller's CSP id, not the holder's. **Nothing tells** the current holder.
- **Risk to a solution:** Must not reuse the gateway's state read as an ownership check. Must not open start-return or cancel-return to more callers or roles before adding a holder check. Any new return, damage or cancel path must compare the caller with the Netbox's current holder.

###### ISS-NBREC-245 · A second same-type warehouse return of a re-dispatched Netbox is silently dropped · Critical · confirmed · 08-after-recovery
- **Symptom:** A Netbox goes back to the warehouse, is dispatched again, and later comes back the same way a second time (from a CSP, or from a Wiom recovery agent). Asset Custody OS ignores the second return. The warehouse holds the Netbox; custody still shows it where it last was.
- **Cause:** The inventory system names each return message after its return type (from a CSP: `RETURNED_BY_PARTNER`; from an agent: `RETURNED_BY_RA`), not with a unique id. The CSP bridge passes that name on as the return's reference. Asset Custody OS skips any return whose reference and Netbox it has seen before. It keeps those records for good: its clean-up query has no caller. A confirm-return call with no reference uses one fixed key per Netbox, so a second such call is dropped too. Intent unknown; a code comment says the reference was meant to be one id per inventory batch.
- **Effect:** Asset Custody OS leaves the Netbox in awaiting hand-back, CSP stock or lost. It never sends the connection deactivation, so the connection stays pending deactivation. The hand-back timeout can then mark the Netbox lost and charge the CSP for a Netbox the warehouse holds (if the timers run, ISS-NBREC-01). **Nothing tells** the CSP or the Wiom Ops team that the return was dropped. How often a Netbox is re-dispatched and returned the same way twice needs data.
- **Risk to a solution:** Must not treat custody state as proof of where a re-dispatched Netbox is. Must not extend warehouse returns as a trigger (to reverse charges, pay rewards or close pickup tasks) without a unique id per return message, since every such use inherits the drop. Sibling of ISS-NBREC-79.

###### ISS-NBREC-250 · The refund routes check no caller, so anyone who reaches them can trigger or redirect a customer refund · Critical · needs data · 07-customer-refund
- **Symptom:** A caller that reaches the customer profile service or the customer backend can, for any customer account, start the refund payout, set the refund UPI ID on an order waiting for one, or mark the customer removed and archived.
- **Cause:** Neither the customer profile service nor the customer backend has an authentication layer: no security library, no request filter, no token check. The customer profile service takes the account id from the request body or query and checks only that it is above 0. On an order waiting for UPI, it saves the first UPI ID a caller sends and pays out to it at once, with no owner check. Its order-status route starts the payout for any account id, and a sibling route sets any order paid or failed by order id. The customer backend's recovery-completion route marks the customer removed, frees a Netbox named in the body without checking it belongs to that customer, schedules archival and asks for the refund. The customer app reaches the customer profile service through a customer gateway with a bearer token; whether that gateway checks the token, or ties it to the account id in the body, is UNKNOWN (not in the snapshot). The customer backend calls the customer profile service directly, past that gateway. `intent unknown`.
- **Effect:** If the services are reachable without the gateway, or the gateway does not bind the token to the account, a caller can send a customer's deposit refund to their own UPI ID, or archive a customer who still holds a Netbox. Refund money leaves Wiom with no record of who asked.
- **Risk to a solution:** Must not treat the account id or UPI ID in a refund request as checked. Must not add a refund, UPI or close action on these services, or call them from a new client, without a caller check bound to the customer. Settle what the customer gateway and the network allow before sizing this. The UPI format rule is ISS-NBREC-146.

###### ISS-NBREC-252 · Late-fee step-ups likely never land: the scheduled event keeps only part of the account id · Critical · needs data · 07-customer-refund
- **Symptom:** A lapse order's late fee stays at its creation-time tier, usually ₹0, however long the customer waits; no step-up message goes out.
- **Cause:** At order creation the customer profile service asks the customer backend to schedule one late-fee event per later tier, and checks only the reply code. The customer backend stores the event with the account id cut to its local part, unlike its other scheduled events, which keep the full id. When the event fires, it reads that local part as a full id, finds no customer mobile, logs "not processed" and stops. Even past that, the customer profile service looks the order up by the full id and would find none. The outside caller that fires stored events is not in the code read; if it fed the stored full id back in, the step-up would work (UNKNOWN). `accidental`: every sibling scheduler keeps the full id.
- **Effect:** If the round trip fails as the code reads, no order's late fee ever grows, so Wiom refunds more than the tiers set, on every lapse order. ISS-NBREC-140 bites only if step-ups land, and ISS-NBREC-70's quotes overstate the charge further.
- **Risk to a solution:** Must not rely on the late fee growing, or price a design on stepped-up fees, until logs show step-up events processed. A fix belongs in the customer backend's scheduler (keep the full id). Fixing it raises what lapse customers lose at once, which changes refunds and messages.

##### High

###### ISS-NBREC-01 · Recovery and pickup timers may not run in production · High · needs data · 06-csp-money
- **Symptom:** An unrecovered Netbox can sit with no urgent or overdue step, no automatic photo rejection, no automatic loss and no charge collected.
- **Cause:** One scheduler flag gates every timer in this workflow. **TAS:** off by code default; while off, the urgent, overdue and photo-verdict timers only write a log line. **Asset Custody OS:** on by code default; while off, the per-Netbox 30-day loss timer set at deactivation returns at once. The 30-day window itself has no code default. **Payment Settlement OS:** on by code default; while off, it skips its own schedule setup, and no Path A or Path B due is collected unless an outside scheduler (UNKNOWN) calls its collection run. Which value an environment sets is out of scope (rule (4)); the issue was withdrawn on that ruling.
- **Effect:** Wiom may never collect the non-recovery charge, and CSP urgency cues may never appear. The card's "30-day loss timer" holds only if something outside the repo runs the loss sweep.
- **Risk to a solution:** Do not assume any timer here runs. Turning the flag on is a valid option, but in TAS it may not be enough for pickup timers. TAS has no pickup timer target of its own: it sends pickup timers to install's target, which may never deliver them to TAS's pickup timer handler (ISS-NBREC-247). Turning the flag on also needs a backfill for open pickups in TAS (ISS-NBREC-207), and a plan for the loss sweep, which acts on every overdue Netbox at once (ISS-NBREC-34). Asset Custody OS's separate callback timer is off by code default. Only swap uses it today, and a code comment says later timers should reuse it.

###### ISS-NBREC-02 · An approved recovery photo can leave the pickup task stuck forever · High · confirmed · 04-photo-review
- **Symptom:** **The CSP sees** the Netbox marked verified, but the pickup task never completes and has no action left to finish it.
- **Cause:** A verifier's approval is advisory only (a code comment records the decision). TAS marks the photo check approved, keeps the task *under review*, and cancels the verdict timeout. No other system acts on the approval event. The Wiom Ops override works only while the photo check is pending, so a Wiom Ops user cannot complete an approved task either. Only an outside event closes it: a custody scan or a warehouse return.
- **Effect:** The task can stall with no end. While it waits, the Netbox stays *awaiting recovery*, so the loss sweep, if it runs, can charge the CSP ₹200 despite approved proof.
- **Risk to a solution:** Do not treat photo approval as completion. A fix must also tell Asset Custody OS, and must clear every CSP app exit and Wiom Ops action that assumes approval ends the task.

###### ISS-NBREC-03 · A final photo rejection leaves the CSP no way to prove the Netbox, and its "Wiom is looking into it" reaches nobody · High · confirmed · 04-photo-review
- **Symptom:** After the final photo rejection on a pickup the CSP holds, the task offers the CSP no action that proves it. **The CSP sees** on the home feed that photo verification failed and Wiom is looking into it. No Wiom team, queue or alert receives the case. The task's updates list says the opposite: send the photo again (ISS-NBREC-98).
- **Cause:** In the CSP app, the spent-attempts check runs before the app chooses between scan and photo capture, so it blocks the scan from the task too, though a scan uses no photo attempt. Its code comment names only the photo wizard, so blocking the scan looks accidental. The overflow resolve action hides for the same reason. Report unable stays on offer. On the last attempt TAS sets the final reason (`VERIFICATION_REJECTED_FINAL`), marks the task not open to CSP action, and writes a log line naming a Wiom follow-up. The CSP gateway turns the final reason into the "Wiom is looking into it" line. TAS emits *verification rejected*, but no service subscribes to it in repo config. TAS writes the attention entry with the plain rejection reason, so the updates list shows the retry wording. `deliberate` for a hand-over to Wiom (the CSP app's code comment says Wiom takes over; TAS's log line names the follow-up); no readable code builds the receiving side.
- **Effect:** The CSP waits for a follow-up that never comes, while the Netbox stays awaiting recovery (`inferred`). The paths left are a report unable that charges them at once (ISS-NBREC-05), the custody scan outside the task, or a later automatic charge. **Nobody** handles the case: no queue, no alert.
- **Risk to a solution:** Must not leave a CSP who has the Netbox with only paths that charge them, or treat the "Wiom is looking into it" line as a hand-over that happens. Keeping the line needs a real recipient and owner first: a queue, a task or an alert. TAS already emits *verification rejected* at that moment; a recipient can subscribe, but the same event also carries rejections with tries left, so it must read the reason code. Dropping the line means changing the gateway line, the updates list and the CSP app together.
- **Merged (2026-10-02):** absorbs ISS-NBREC-249 (what the CSP hears at the final rejection): same moment, same missing recipient. That id now points here.

###### ISS-NBREC-05 · "Wiom will handle it" on an unable-to-recover report is an immediate loss and ₹200 due · High · confirmed · 06-csp-money
- **Symptom:** **The CSP sees** a warning that Wiom will take over **before** reporting a Netbox unrecoverable. Instead, the Netbox is lost at once and the CSP owes ₹200, whatever reason they give.
- **Cause:** TAS accepts report unable from *pending* as well as *under way*, and cancels the task with reason `CSP_REPORTED_UNABLE`. Asset Custody OS acts on that one reason only: it moves the Netbox from *awaiting recovery* straight to *lost* as not recovered from the customer, skipping the rest of the 30-day window. It ignores a rescue or supersede cancel. No follow-up task or person is assigned.
- **Effect:** CSPs pay for outcomes outside their control, including ones the customer caused, while they believe Wiom will act. Combined with ISS-NBREC-18, one CSP can make another CSP's Netbox lost.
- **Risk to a solution:** Do not describe today's report unable as a hand-off. A design that makes it one must change the charge path and add the receiving state and owner, not only the message.

###### ISS-NBREC-06 · A bind to a live connection cancels the pickup but leaves the loss clock running · High · needs data · 05-pickup-called-off
- **Symptom:** A Netbox already bound to a new connection can still be charged as unrecovered weeks later.
- **Cause:** When a Technician binds an *awaiting recovery* Netbox to a connection, Asset Custody OS records the connection and emits *rescued*, and TAS cancels the pickup task. Asset Custody OS leaves the Netbox *awaiting recovery* and keeps its recovery start time; a code comment says money is untouched until the install completes (deliberate). The loss sweep selects every *awaiting recovery* Netbox past the window, with no check for a bound connection.
- **Effect:** If the install does not complete within the window, the CSP can owe ₹200 for a Netbox that is back in use. This happens only if the loss sweep runs (ISS-NBREC-01).
- **Risk to a solution:** Do not treat a cancelled pickup, or a bind, as proof the Netbox left *awaiting recovery*. Any fix must pause the loss sweep for a bound Netbox, or leave it out.

###### ISS-NBREC-07 · A recovered connection can stay open and be revived by a later recharge · High · confirmed · 08-after-recovery
- **Symptom:** After a normal recovery, the connection stays *pending deactivation* until a warehouse return of the same Netbox. It never closes if the Netbox is redeployed first. A customer recharge meanwhile can revive it with no Netbox behind it.
- **Cause:** Connection Lifecycle OS removed its deactivation timer on purpose; it now accepts the timer call and does nothing. Its code comment names an inbound completion event as the real finaliser. In the readable code, no service sends that event. A rescue intent can still move a *pending deactivation* connection back to paused or active. Asset Custody OS's warehouse return asks Connection Lifecycle OS to deactivate whatever connection the Netbox last held. Accidental: the named replacement has no sender.
- **Effect:** A revived connection runs with no Netbox. A later, unrelated return of the old Netbox then closes whatever that connection has since become.
- **Risk to a solution:** Do not assume a recovered connection is closed, or that a revived one has a Netbox. A finaliser must also stop the recharge and warehouse-return paths from acting on it.

###### ISS-NBREC-08 · Many customer pickup requests never produce a CSP pickup task · High · confirmed · 01-pickup-raised
- **Symptom:** A customer asks for their Netbox to be picked up, but no CSP ever sees a pickup task.
- **Cause:** Asset Custody OS starts a pickup only when the deactivation signal finds a deployed Netbox on that connection. If no Netbox is linked, it raises an unlinked-signal error that its error handler answers with 202 Accepted. The sender's outbox then treats the start as delivered and never retries. If the Netbox is not deployed, Asset Custody OS logs "queued for reconciliation"; no such queue exists and it records nothing. Intent unknown.
- **Effect:** No pickup clock starts, and no CSP payout or charge applies. The Netbox can stay with the customer.
- **Risk to a solution:** Not every no-task case is a dropped start. Never-installed connections also reach *pending deactivation* with no Netbox and, rightly, no task (ISS-NBREC-231). Split any no-task count by the Netbox's previous state and the deactivation reason before sizing this.

###### ISS-NBREC-09 · Accepting a self-drop pays the CSP nothing and leaves the pickup task open until a warehouse return · High · confirmed · 06-csp-money
- **Symptom:** A CSP accepts a Netbox the customer brought in. The CSP gets no payout, the pickup task stays open until the Netbox reaches the warehouse, and any standing loss charge stays.
- **Cause:** The accept-return action makes Asset Custody OS move the Netbox to *idle* and then to *retrieval pending* in one step. It emits no *recovery confirmed*, which both the payout and the task close depend on. It fails for a Netbox still *deployed*. It reports the starting state as *deployed* whatever the real one was. At the later warehouse return, TAS closes the task as returned to warehouse; Asset Custody OS sends the payout signal only for a Netbox still *awaiting recovery*, so none goes out. Intent unknown.
- **Effect:** A real recovery earns ₹0. The task stays open until the warehouse return. A loss charge survives the Netbox's return (see ISS-NBREC-12).
- **Risk to a solution:** Do not treat accept-return as a recovery confirmation. A design that routes self-drops through it must also trigger the payout, close the task and reverse any standing loss charge.

###### ISS-NBREC-10 · Compensation OS prices a CSP-declared loss as if the Netbox were never recovering · High · confirmed · 06-csp-money
- **Symptom:** A CSP can owe the full age-band price, well above the flat ₹200, for a Netbox that was still *awaiting recovery*. The pickup task stays open.
- **Cause:** Compensation OS prices a loss by its reason alone: not recovered from the customer gets the flat charge; every other reason gets the age band. A CSP's own loss declaration records a custody loss, and Asset Custody OS allows it from *awaiting recovery*. The CSP gateway takes the CSP id from the verified token. Its state read stops a CSP that never held the Netbox, but a past holder passes (ISS-NBREC-191 (Critical)), and Asset Custody OS never compares the caller with the holder. The charge always goes to the declaring CSP. TAS closes the pickup only for a not-recovered loss, so this one leaves it open; a later TAS scan completes the task but custody refuses it, so no payout follows. A custody scan from lost reverses the charge. A second route has the same flaw: a Wiom Ops mark-lost always records a Wiom Ops loss (`OPS_MARKED_LOST`), priced by age band. The states it accepts come from a setting with no code default. If the set states include *awaiting recovery*, a Wiom Ops-declared non-recovery costs the CSP far more than ₹200. Wiom Hub's own list leaves that state out (ISS-NBREC-155). Intent unknown.
- **Effect:** The CSP pays an age-band amount instead of the flat charge while the Netbox is still at the home. A past holder that declares the loss pays it, while the real holder's Netbox turns lost uncharged.
- **Risk to a solution:** Pricing must branch on whether the Netbox was *awaiting recovery*, not on the reason alone. Any loss declaration must check the declaring CSP against the custody record. Must not widen the Wiom Ops state list to awaiting recovery without pricing it apart.

###### ISS-NBREC-12 · A warehouse return never reverses an earlier loss charge · High · confirmed · 08-after-recovery
- **Symptom:** A CSP already charged for a lost Netbox keeps paying that charge after the Netbox reaches the warehouse.
- **Cause:** Asset Custody OS's warehouse return accepts a Netbox from any state and applies a no-reversal rule in every state (a code comment records the rule: deliberate). A CSP scan of the same lost Netbox works the other way: Asset Custody OS asks Payment Settlement OS which reversal applies and emits it. Neither the scan nor its custody check compares the scanning CSP with the holder (ISS-NBREC-60).
- **Effect:** A CSP who scans before handing in gets the charge back. A CSP who hands the Netbox straight to the warehouse does not. Nothing in code corrects it afterwards.
- **Risk to a solution:** A fix belongs in the return path and should mirror the scan route's reversal. Do not work around it by refusing returns: the warehouse accepts every Netbox whatever its state.

###### ISS-NBREC-23 · A hard-coded ₹500 payout cap blocks every larger customer refund · High · needs data · 07-customer-refund
- **Symptom:** A customer whose refund is above ₹500, or is zero or below, never gets paid by UPI. Every attempt fails the same way, retries included.
- **Cause:** The payments service rejects any payout above a ₹500 constant (**code default**; a code change, not config) and any amount of zero or less. It rejects before it saves anything, and it has no split-payment path. The customer profile service then rolls its customer SD order back (ISS-NBREC-24). A code comment records the limit (`deliberate`); its effect on refunds is `intent unknown`.
- **Effect:** The customer loses the deposit refund unless someone pays by hand, and nothing records the refusal. How many refunds exceed ₹500 needs data.
- **Risk to a solution:** Any change to deposit amounts, late fees or the pickup charge must keep the refund payable under the cap, or add a split path. Must not read a missing payout as "not owed".

###### ISS-NBREC-24 · A failed refund leaves no record, and a resubmitted bank detail is silently dropped · High · confirmed · 07-customer-refund
- **Symptom:** When a refund payout fails, the customer SD order shows no failure. On the add-UPI path, the UPI ID the customer just gave is lost too, though the customer already got the "refund status" message.
- **Cause:** The customer profile service writes processing, calls the payments service, and on any error writes failed and throws. The throw rolls back both writes, so the order returns to created or waiting for UPI. On the add-UPI path the UPI save shares that transaction and rolls back as well; the message goes out before the payout call and survives. The customer backend catches the error and only logs it.
- **Effect:** Nobody sees failed refunds, so nobody retries them. The customer must give the UPI ID again, with no record of the first try. For a failure after the payments service saved its payout row, any later attempt for the same order replays that row instead of paying (ISS-NBREC-25).
- **Risk to a solution:** Any retry or reconciliation must record the failure outside the step that rolls back. Must not treat a sent customer message as proof anything was saved. A real retry needs a new payout reference.

###### ISS-NBREC-25 · Re-running a refund can knock a paid order back to processing or strand a failed one · High · confirmed · 07-customer-refund
- **Symptom:** Running the refund step again on a paid or failed customer SD order sets it back to processing and resends "refund started". Nothing new happens at the payment gateway, and the order stays processing.
- **Cause:** The customer profile service takes any order not closed, paid and failed included, with no status check. It sets processing and asks the payments service again. The payments service builds the payout reference from the order, finds its existing row and answers success with that row's status, marked as a replay. No new payout means no new webhook, so nothing moves the order on.
- **Effect:** A paid order reads as processing. A failed one can never pay through this path. Money is not paid twice: the payments service row keeps the truth.
- **Risk to a solution:** Must not treat processing as proof a payout is live. A retry design needs a status check before it runs and a fresh payout reference. A repeat close of the legacy pickup record as picked is one way the step re-runs (`inferred`).

###### ISS-NBREC-26 · A later recharge can cancel a refund that was already owed · High · confirmed · 07-customer-refund
- **Symptom:** A customer whose Netbox was already collected, and who only had a UPI ID left to give, loses the refund by recharging first. **Nothing tells** the customer or Wiom Ops.
- **Cause:** After a recharge creates the plan, the customer backend asks the customer profile service to close the customer SD order. The customer profile service closes any order not already closed, whatever its status, waiting for UPI included. The customer backend swallows any error with no log.
- **Effect:** The customer loses a refund already owed, and no path reopens the order. See ISS-NBREC-180 for the recharge closing customer records when the rescue drops.
- **Risk to a solution:** Must not read a closed order as "not owed". Any change to recharge-closes-order must protect an order past Netbox collection.

###### ISS-NBREC-27 · The recovery completion route to the customer refund may have no caller at all · High · needs data · 07-customer-refund
- **Symptom:** A Netbox recovered only through the CSP platform may never trigger the customer's refund, removal or archival.
- **Cause:** The customer backend has a completion route that frees the Netbox in the Netbox remote service, revokes the mandate, marks the customer removed, removes the plan link, schedules archival and asks for the refund. No readable repo calls it. TAS emits *recovery confirmed* with the customer id, but only Asset Custody OS subscribes to it. Producer side `deliberate`; no subscriber wired; consumer `intent unknown`.
- **Effect:** If nothing calls the route, these customers get no refund and stay active unless the legacy pickup record closes as picked. On the app door, **the customer was told**, before choosing home pickup or self-drop, that the refund comes once the Netbox is returned; that promise breaks here, and nothing tells them why.
- **Risk to a solution:** Must not assume a CSP-platform Netbox recovery reaches the refund. Treat the legacy close as picked as the only confirmed trigger. A new consumer needs dedupe, and an emission after custody accepts on the in-task path (ISS-NBREC-38).

###### ISS-NBREC-28 · A failed lookup during pickup-closing silently skips the customer's refund · High · confirmed · 07-customer-refund
- **Symptom:** A customer whose Netbox was collected, and whose legacy pickup record closed as picked, can get no refund, stay active and never be archived.
- **Cause:** The customer backend's close step first looks up the customer's network record; if that lookup fails, it returns early. It then frees the Netbox, revokes the mandate, marks the customer removed, removes the plan link and schedules archival, and only then asks for the refund. Only the refund call has its own error catch. An error in any earlier step ends the close step; the queue handler logs it and drops the message. Nothing retries.
- **Effect:** The legacy record says picked, the customer SD order never moves, and the customer gets no refund. A passing fault is enough.
- **Risk to a solution:** Must not gate the refund on these earlier steps. Must not treat a legacy record closed as picked as proof the refund started.

###### ISS-NBREC-29 · Two bulk record-closes mark pickups "picked" with no refund · High · needs data · 08-after-recovery
- **Symptom:** Two bulk closes mark open legacy pickup records as picked (`ROUTER_PICKED`) with no collection, Netbox release, refund or customer removal behind them. The admin close can also write customer retained or migrated.
- **Cause:** (a) **Queue close-all.** The legacy tickets service's queue-driven close-all writes closed as picked and never sends the message that starts the customer backend's close step. No readable code sends the queue close-all; who sends it is UNKNOWN. (b) **Admin bulk close.** An internal-admin bulk close, by record id or Kapture id, passes "do not notify customer", so the customer backend hears nothing. A code comment marks it temporary and to use with care. It stamps the record "Closed_by: Bulk_Cleanup_Script", sets the admin's user as updater, closes the legacy task side and moves the Kapture copy to closed.
- **Effect:** The customer stays active and unrefunded while the legacy record says the Netbox came back, and nothing will start the refund. The admin close's stamp is the only server-side mark that tells it from a real collection; the queue close leaves no distinguishing updater.
- **Risk to a solution:** Must not treat a legacy record closed as picked as proof of a Netbox recovery or of a refund. A refund or reconciliation design must handle records with the bulk-cleanup stamp, and queue-closed records, which it can detect only as picked with no customer removal and no customer SD order movement.
- **Merged (2026-10-02):** absorbs ISS-NBREC-215 (the admin bulk close): same defect, a second sender. That id now points here.

###### ISS-NBREC-31 · A customer with no name gets a pickup but no refund order · High · confirmed · 07-customer-refund
- **Symptom:** A customer with no name on file cannot start a return from the app; the app shows its "invalid UPI" state. On the R15 or R25 lapse path, the pickup and deactivation go ahead with no customer SD order, so no refund follows.
- **Cause:** The customer profile service rejects a blank name before any order or pickup work. The app sends a blank name when its session holds none. The lapse path sends a blank name when the customer record has none, logs the rejection and carries on.
- **Effect:** On the lapse path the deposit is never refunded. On the app path the customer is stuck and is told, wrongly, that the UPI ID is the problem.
- **Risk to a solution:** Must not read a missing order, or the app's "invalid UPI" state, as proof of a bad UPI ID.

###### ISS-NBREC-32 · The pickup is sent before the refund order is built, so a failure strands the refund · High · confirmed · 07-customer-refund
- **Symptom:** The pickup and connection deactivation go out, then building the customer SD order fails, leaving no refund trail.
- **Cause:** When no open order exists, the customer profile service first asks the customer backend to raise the pickup, which also sends the deactivation request. Only then does it fetch the deposit and CSP details. A failed fetch throws and rolls back the order, but the pickup and deactivation have already gone.
- **Effect:** The deposit is never refunded. Each retry from the app raises the pickup again before it fails again.
- **Risk to a solution:** Must not assume a pickup or a deactivation means a customer SD order exists.

###### ISS-NBREC-33 · A Hub-approved customer exit archives a customer who still holds the Netbox · High · confirmed · 08-after-recovery
- **Symptom:** When a Wiom Hub user approves a customer exit, the customer backend archives the customer and marks the Netbox free in the Netbox remote service. No pickup is raised, and the Netbox stays at the customer's home.
- **Cause:** Exit approval calls archival directly and skips the check the timed archival makes (the customer must already be removed). Archival sends a cancellation to the CSP gateway with a random connection id; the gateway has no route for it (**code default** URL), and the customer backend logs the failure. Nothing raises a deactivation, a pickup or a customer SD order.
- **Effect:** The deposit is never refunded. The CSP platform still shows the Netbox deployed while the Netbox remote service shows it free.
- **Risk to a solution:** Must not treat exit approval, or the legacy free flag, as evidence of a Netbox recovery.

###### ISS-NBREC-36 · No path moves a pickup to another CSP, even on exit · High · confirmed · 02-pickup-assignment
- **Symptom:** A pickup task stays with a CSP that has exited or stopped acting on it.
- **Cause:** TAS can move a pickup task only between members of one CSP. TAS cancels it only when custody moves the Netbox to awaiting hand-back with the reason "exit during recovery", and no Asset Custody OS code sets that reason. The pickup module does not consume the CSP exit-stage event, though other TAS modules do.
- **Effect:** The Netbox stays with the customer longer. The exiting CSP keeps the task and the custody record. **Nobody** moves the work.
- **Risk to a solution:** Moving a pickup task needs a new custody move for an awaiting-recovery Netbox and a TAS reassignment of task, connection and holder together. The exit signal already exists in TAS's other modules (precedent).

###### ISS-NBREC-37 · Netboxes mid-recovery are skipped by the exit retrieval · High · confirmed · 08-after-recovery
- **Symptom:** A Netbox awaiting recovery stays with an exiting CSP; the exit's own sweep leaves it out.
- **Cause:** At offboarding (S5), Asset Custody OS moves each held Netbox to awaiting hand-back only where the state rules allow it. Awaiting recovery cannot move there, so Asset Custody OS skips it. The single-Netbox exit retrieval throws on an awaiting-recovery Netbox, so its code to cancel the loss timer never runs; what retries the failed event is UNKNOWN.
- **Effect:** The loss clock keeps running after the CSP leaves, and Asset Custody OS can mark the Netbox lost after the exit.
- **Risk to a solution:** Must not assume an exit retrieves every Netbox a CSP holds.

###### ISS-NBREC-38 · TAS marks a pickup complete before custody agrees · High · confirmed · 04-photo-review
- **Symptom:** A pickup task reads completed and verified in TAS while Asset Custody OS still holds the Netbox as not recovered, with no CSP payout.
- **Cause:** Both the CSP's in-task scan and a Wiom Ops manual approval call TAS's recovery-confirmed command at once. That command names the method CSP pickup, so Asset Custody OS and Compensation OS treat an approval exactly as a scan: the same pickup payout and push. TAS commits completed and emits *recovery confirmed* in one transaction. Asset Custody OS accepts it only if the Netbox is awaiting recovery, and throws otherwise (for example after the loss sweep). Its handler has no dedupe check, TAS has no way back, and nothing reconciles the two. A code comment records that manual approval skips the two-step flow on purpose (`deliberate`).
- **Effect:** TAS task counts overstate Netbox recoveries. The custody-driven chain, including the CSP payout, does not run for those Netboxes.
- **Risk to a solution:** Must not treat a completed, verified task as proof custody recorded the Netbox recovery.

###### ISS-NBREC-41 · The scan "proof" is a blank image · High · confirmed · 03-field-recovery
- **Symptom:** When a CSP's or a Technician's scan matches on the main path, the proof stored with the Netbox recovery, and behind the CSP payout, is a blank 1×1 image.
- **Cause:** On a match, the main scan screen in both the CSP app and the Technician App hands a new blank image to the recovery step, not the camera frame. The step uploads that image and sends its reference to TAS, which stores it on the task and puts it in its recovery event; Asset Custody OS's route drops it (ISS-NBREC-174). The CSP app also captures a real frame on a match, but sends it only to TAS's scan-attempt log, as a separate best-effort record. The Technician App captures no frame. Only the CSP app's older pickup flow (ISS-NBREC-44) uploads the real frame as proof. `intent unknown`: the code names the image a placeholder, and no comment says why.
- **Effect:** Nothing in the recovery record ties a paid Netbox recovery to a physical Netbox. No read service returns the stored proof, so a Wiom Ops user checking a dispute or a fraud case sees no proof in Wiom Hub; one pulled from the record is a blank image (ISS-NBREC-174). For a CSP-app scan the real frame may sit in the scan-attempt log, if that upload worked.
- **Risk to a solution:** Must not treat the stored proof reference as evidence for a scan-confirmed recovery. A fix that keeps the frame already captured works only in the CSP app; the Technician App needs new capture code (ISS-NBREC-209).

###### ISS-NBREC-44 · The older pickup flow is still live, through two doors with different records and proof · High · confirmed · 04-photo-review, 03-field-recovery
- **Symptom:** The CSP app opens its older pickup flow from two live doors, and **nothing tells** the CSP which flow they are in. (a) The connections view's closing row opens the same-looking pickup detail as every other door, but start there runs the older flow. (b) The Netbox detail's pickup action runs the older screens and sends nothing until the CSP closes them.
- **Cause:** The closing row looks the task up by connection and opens it under the older family label (`NETBOX_RETURN`), which the CSP app sets itself; every other door opens it as `NETBOX_PICKUP`. Variant (a) acknowledges the same TAS pickup task silently and ignores a refusal. A matching scan then confirms the Netbox recovery with the real camera frame as proof: the only TAS completion route with a real image. It has no attempts-used guard. Its scan failures branch differently: a plain retry for the first two misses, then retry or a two-photo path; when the phone's scanner model is not ready, it skips the scan for a one-photo path that sends one photo as both front and back. The main door instead blocks on a failed acknowledgement (ISS-NBREC-211), applies the attempts guard, offers photos after every miss and sends a blank image as proof (ISS-NBREC-41). Variant (b) sends nothing until the CSP closes it, then runs the walk-in return (ISS-NBREC-09). Neither variant calls the legacy pickup system. `intent unknown`.
- **Effect:** CSPs get different outcomes, messages and proof for the same pickup task, and support cannot tell from the CSP's account which flow ran. Under (b), TAS keeps the task open until a warehouse return, and the CSP gets no payout for a Netbox in hand. Under (a), when the one-photo path ran, the Wiom Ops user reviewing sees one angle, not two. Both variants tell the CSP the pickup is complete early (ISS-NBREC-213).
- **Risk to a solution:** A change to start, scan, scan-failure handling, proof or acknowledgement on one door misses the other. A fix must cover both variants or retire the doors; (b) has no completion step to add proof to. The older flow's 4-digit code is made on the phone and no server checks it: do not treat it as a customer handshake or reuse it. Its report-unable call is dormant and broken (builder note under this id).
- **Merged (2026-10-02):** absorbs ISS-NBREC-212 (one pickup, two flows by door), which described variant (a). That id now points here.

###### ISS-NBREC-64 · A late payout result reopens a closed customer SD order · High · confirmed · 07-customer-refund
- **Symptom:** A customer SD order that a recharge closed can turn paid or failed days later. A paid result can send the "refund completed" message again.
- **Cause:** The customer profile service finds the order by id and overwrites its status with the payout result. It never reads the current status first. The customer backend closes the open order on every recharge, including one in processing with a payout in flight. When the result arrives, the closed order reopens. A repeated success result resends the message too. `intent unknown`.
- **Effect:** The order no longer shows its close. The customer can get a late or second "refund completed" message. A reopened order also blocks a later one: the customer profile service creates no new order while any order for the customer is not closed, so a later return gets no customer SD order. If a newer order is open when the old one reopens, every lookup by customer finds two and fails (ISS-NBREC-68). Whether customers reach that case needs data.
- **Risk to a solution:** Must not treat *closed* or *paid* as final on this order; a payout result can overwrite either. Any new reader of order status must expect closed to become paid or failed. Any new caller that closes orders must allow for a payout in flight.

###### ISS-NBREC-65 · Failed payout events go out from unchanged payout records · High · confirmed · 07-customer-refund
- **Symptom:** A customer SD order the customer was told is paid can flip to failed. Nothing tells the customer.
- **Cause:** The payments service publishes a failure event for both a failed and a reversed payout, with the status set to failed. It publishes even when it refused to change its own payout record: it rejects a failure that arrives after a success, and a reversal maps to no status, yet the event still goes out. The customer backend maps anything but success to failed. The customer profile service then overwrites the order with no status check (ISS-NBREC-64). Publisher side `deliberate`: one code comment says a declined event is still published, and another marks a reversal as a failure. The order overwrite is `intent unknown`.
- **Effect:** The order can disagree with the payments service's own record. On a reversal, the money did return to Wiom, but the customer was told it was paid and hears nothing more. On a late failure after success, the customer was paid but the order reads failed. The customer backend also swallows any error at this step, so a customer profile service outage leaves the order in processing for good, with no retry.
- **Risk to a solution:** Must not use the payout event or the order status as the payout's truth; the payments service's payout record owns it. Any reversal handling must change the publisher and the order update together. Any sweep or alert must cover orders stuck in processing.

###### ISS-NBREC-66 · A failed customer refund is silent and never retried · High · confirmed · 07-customer-refund
- **Symptom:** A customer told the refund is on its way can have the payout fail and hear nothing.
- **Cause:** The customer profile service tells the customer the refund has started when it asks for the payout, not when the money moves. A paid result sends a message; a failed result only sets the order to failed. No scheduled job in the customer profile service revisits failed orders. A retry on the same order gets back the old failed payout from the payments service, not a new one (ISS-NBREC-25). `intent unknown`.
- **Effect:** The refund stays unpaid until the customer checks the return in the app and raises it. Nobody is alerted, and no queue holds failed refunds. How often payouts fail needs data.
- **Risk to a solution:** Must not assume every refund outcome reaches the customer, or that a failed order is retried. A retry under a new order needs its own guard against paying twice (ISS-NBREC-69).

###### ISS-NBREC-67 · Pickup creation reports success when it failed · High · confirmed · 01-pickup-raised
- **Symptom:** The customer sees a customer SD order in the app, but no CSP pickup task follows.
- **Cause:** When no open order exists, the customer profile service asks the customer backend to raise the pickup. It logs any error and creates the order anyway. The customer backend answers its own failures (customer not found, no mobile number, lookup or queue errors) with a success reply code and a failure status in the body. The customer profile service checks only the reply code. Even a success body does not mean the deactivation went out, because the customer backend swallows that error too. `accidental`.
- **Effect:** The order sits in *created* with no legacy record, no deactivation and no pickup task. Nobody collects the Netbox and no refund follows. Only a log line records it.
- **Risk to a solution:** Must not read an order as proof that a pickup task, a legacy record or a deactivation exists; check each. Must read the body status of a customer backend reply, not the reply code. On the lapse path, the customer backend raises its own pickup after this call. That hides a failure here, and on success sends the pickup twice.

###### ISS-NBREC-68 · Nothing stops two open customer SD orders for one customer · High · confirmed · 07-customer-refund
- **Symptom:** A customer can end up with two open customer SD orders. After that, every order action for that customer fails, the payout included.
- **Cause:** The customer profile service checks for an open order and then inserts, with no lock. The table has no unique rule on the customer; only the order id, built from the clock in milliseconds, is unique. Two creates at once (an app return and the lapse path, or two taps) can both insert. Every lookup by customer expects one open order and fails when it finds two. `accidental`.
- **Effect:** Create, UPI update, self-drop, late-fee step-up, close and payout all fail for that customer. The refund is stuck until someone repairs the data by hand; no alert fires. Because the payout step fails too, this race blocks the refund rather than paying it twice. Whether such pairs exist needs a prod query.
- **Risk to a solution:** Must not assume one open order per customer until a database rule enforces it. Must not add another concurrent order creator before that.

###### ISS-NBREC-70 · The late fee charged and quoted disagree · High · confirmed · 07-customer-refund
- **Symptom:** The R16 and R19 post-expiry messages quote one late fee, and a lower fee comes off the refund.
- **Cause:** The customer profile service counts days since order creation and reads the late-fee tiers as days since creation. The customer backend's R16 and R19 messages for new customers price the same tiers at fixed days 16 and 19 after plan expiry. A lapse order raised at R15 is about one day old at R16, so the message quotes the day-16 fee and the order charges the day-1 fee. Only lapse orders step up at all, if step-ups land (ISS-NBREC-252): the app saves an order only with a UPI ID, and the step-up stops once an order has one, so an app order keeps its creation-time fee (₹0 unless a tier starts at day 0). The old-user R16 and R19 messages quote no late fee at all. Each basis is `deliberate` (a code comment defines the charge's day count); the mismatch is `intent unknown`.
- **Effect:** The customer hears one amount and loses another, which invites disputes (`inferred`).
- **Risk to a solution:** Must not use the message's day count to work out or check the charge; read the order. A change to either basis must change both together.

###### ISS-NBREC-71 · Two definitions of "migrated" create ₹0 customer SD orders · High · needs data · 07-customer-refund
- **Symptom:** A customer flagged as plan-migrated can get a ₹0 customer SD order, have the Netbox picked up, and get no deposit back.
- **Cause:** The customer backend's lapse path creates an order when the customer has a deposit amount or carries the plan-migration flag. Its deposit lookup counts a customer as plan-migrated only when all three deposit fields are empty and the active plan is PayG. Only then does it fetch the plan-migration deposit from polygon config; otherwise it returns 0. The PayG check reads "no" on any lookup error or a missing NAS ID. So a flagged customer outside the narrower rule gets 0. The customer profile service still creates the order, with no charges and a ₹0 refund. At payout, the payments service refuses any amount of ₹0 or less. The app return has no plan-migration gate and creates ₹0 orders too. `intent unknown`.
- **Effect:** The customer is shown a return with a refund that cannot pay, even if a plan-migration deposit is owed. How many flagged customers fall in the gap needs data.
- **Risk to a solution:** Must not use the plan-migration flag as proof of a refundable deposit, or the empty-fields-plus-PayG rule as proof of plan migration; change both together. Must treat a 0 from the deposit lookup as a possible failure. Must not read an order's existence as a real refund.

###### ISS-NBREC-73 · A plan-inactive cancel says cancelled and cancels nothing · High · confirmed · 05-pickup-called-off
- **Symptom:** A customer whose plan has ended cancels the return. The customer backend answers "cancelled", and the app shows success (ISS-NBREC-74). The CSP pickup task, the deactivation, the customer SD order and the legacy record all stay open.
- **Cause:** The customer backend needs only an open legacy record to accept a cancel. When it judges the plan inactive, it skips the CSP cancel, the order close and the legacy close. It sends the plan-inactive message and still answers cancelled. `deliberate`: a code comment says an inactive plan has no deactivation, order or record to unwind. The lapse path contradicts that: R15 and R25 raise the pickup, the deactivation and an order for exactly these customers. The plan check also reads "inactive" on any lookup error. What the plan-inactive message tells the customer is UNKNOWN; the chat mapping names a sibling variant "recharge to cancel".
- **Effect:** The customer believes the return is off while a CSP still comes. A lookup failure turns an active-plan cancel into the same no-op. The customer app offers cancel whenever the order is *created*, with no plan check. Nobody follows up on the gap.
- **Risk to a solution:** Must not read a "cancelled" reply from this cancel as proof that anything was undone. A redesign must say what happens to each open record (deactivation, custody and TAS, order, legacy record), or refuse the cancel. Must not reuse this plan check as plan truth; it fails to "inactive".

###### ISS-NBREC-74 · Every cancel failure is shown to the customer as success · High · confirmed · 05-pickup-called-off
- **Symptom:** When a cancel fails, the customer app still shows success and removes the cancel option.
- **Cause:** The customer backend answers every cancel outcome with a success reply code and puts any failure only in the body: no open legacy record, the CSP cancel failing, customer not found. The customer app reads only the reply code. On any such reply it clears the cached order status, which hides the cancel option. The app decides eligibility from the order (*created*); the customer backend decides it from the legacy record. They read different records, so a cancel can fail with every service healthy. `accidental`.
- **Effect:** The customer thinks the return is off. The deactivation, the CSP pickup task and the order stay live, and a CSP may still come. The customer cannot retry until the option comes back. Nobody is told of the failed cancel.
- **Risk to a solution:** Must read the body status of a customer backend reply. Must not assume the app's and the customer backend's cancel eligibility agree. A change to the reply must change the app's reading at the same time.

###### ISS-NBREC-75 · The legacy pickup record and the recovery chain never reconcile · High · confirmed · 08-after-recovery
- **Symptom:** The customer's view and the CSP's view of one return can disagree on whether it is done.
- **Cause:** One pickup request writes two unlinked records. The customer backend queues a legacy record, which the legacy tickets service opens as assigned to the CSP. It also sends the deactivation that starts the TAS pickup task (stages 01 and 02). Only some actions close both. An active-plan cancel closes the deactivation, the order and the legacy record. A recharge closes the legacy record. The customer backend's recovery-completion step frees the Netbox, marks the customer removed and calls the refund step, but never closes the legacy record; whether anything calls that step is ISS-NBREC-27. A plan-inactive cancel closes nothing (ISS-NBREC-73). `intent unknown`.
- **Effect:** Customer state, and with it chat and the cancel check, reads the legacy record. The CSP sees the TAS pickup task. One can show done while the other stays open. So the customer can be offered a cancel for a finished pickup, or the CSP keeps a task for a closed one. Nothing reconciles them.
- **Risk to a solution:** Must not treat the legacy record and the TAS pickup task as one pickup. Any new pickup action (cancel, reschedule, complete) must name every record it closes: legacy record, order, connection, custody and TAS.

###### ISS-NBREC-80 · Self-drop is invisible to the CSP platform · High · confirmed · 07-customer-refund
- **Symptom:** A customer who chooses self-drop still gets a CSP pickup task raised. Nothing tells the CSP that the customer will bring the Netbox.
- **Cause:** Self-drop lives only on the customer SD order in the customer profile service, where it waives the pickup charge. With no open order, the customer profile service asks the customer backend to raise the pickup with the account id alone. The customer backend then sends the usual deactivation, which starts the CSP pickup task. With an open order, switching self-drop changes only the order and tells no one. No CSP platform service, the CSP app or the Technician App carries a self-drop field in readable code. The drop-off point stored on the order is the CSP's own address and mobile number, from the legacy CSP lookup. `intent unknown`.
- **Effect:** A CSP can travel to collect a Netbox the customer plans to bring. Wiom waives the pickup charge while the CSP still makes the visit. Where a self-dropped Netbox is received, and how custody closes for it, is UNKNOWN in code. Nothing reconciles the customer's choice with the CSP's task.
- **Risk to a solution:** Must not assume the CSP platform knows a pickup is self-drop. Any self-drop-aware CSP behaviour needs a new field carried to Connection Lifecycle OS, Asset Custody OS and TAS. Must not use the order's stored CSP address as a drop-off point.

###### ISS-NBREC-83 · R15 ignores holds and treats lookup errors as nonpayment · High · confirmed · 01-pickup-raised
- **Symptom:** R15 starts a pickup and a deactivation for a customer on a payment hold, and for a paying customer whose payment-status lookup fails.
- **Cause:** R15 starts a pickup whenever the customer backend's payment status is anything but paid. It never checks the hold date; R25 does, and reschedules itself to the hold date. The customer backend's status lookup returns "removed" when it cannot resolve the NAS, the account or the plan, or cannot work out the status. R15 reads that as not paid.
- **Effect:** A customer promised a hold, or a paying customer hit by a lookup error, loses service. A customer SD order opens and its late fee starts to step up. The only way back today is a rescue, which works because of ISS-NBREC-81.
- **Risk to a solution:** Must not treat "not paid" as real nonpayment; it is also the error fallback. A change to R15 should take R25's hold check or say why not.

###### ISS-NBREC-86 · Pickup summary shows an invented late charge · High · confirmed · 07-customer-refund
- **Symptom:** **The customer sees** a late charge and a refund on the pickup summary reached from chat that are both wrong. They also differ from the amount on the return-method screen for the same order.
- **Cause:** The customer profile service sends `totalPickUpCharge` as the customer SD minus the pickup charge: a net refund with no late fee in it. The customer app reads it as the sum of all charges. It shows a late charge of the customer SD minus twice the pickup charge, and a refund equal to the pickup charge. For example, a ₹1,000 deposit and a ₹100 pickup charge show a ₹800 late charge and a ₹100 refund.
- **Effect:** Every customer with a customer SD who opens this summary sees a refund far below what the customer profile service will pay. That can put them off returning the Netbox or send them to the Wiom CX team.
- **Risk to a solution:** Must not read that field as a total of charges on any new surface. A fix needs explicit late fee, total charges and refund fields, and both screens changed together.

###### ISS-NBREC-87 · CSP told a refund is scheduled when it may stall · High · confirmed · 06-csp-money
- **Symptom:** When a Netbox marked lost is found again, **the CSP is told** a refund is scheduled to a named pocket (wallet or Security Deposit). Payment Settlement OS may instead park the charge in manual review and move no money.
- **Cause:** Asset Custody OS decides "credit scheduled" from Payment Settlement OS's collection status: settled, or any amount recovered. The CSP notification service then names the pocket from the loss reason (customer non-recovery means Security Deposit; CSP custody loss means wallet), not from where the money came. Payment Settlement OS refunds only charges it took from the wallet, loss excess or the Security Deposit. A charge taken from future payouts goes to manual review. So does a part-collected charge, since Payment Settlement OS records the source only on full settlement.
- **Effect:** The CSP expects money in a place it may never reach. It moves only if the Wiom Finance team clears the review, and nothing moves a case out of manual review today (ISS-NBREC-243).
- **Risk to a solution:** Must not treat the "scheduled" message as proof money will move. A messaging fix must wait for Payment Settlement OS's own outcome and show manual review as its own state.

###### ISS-NBREC-88 · Unpaid customer shown as "refund completed" · High · confirmed · 07-customer-refund
- **Symptom:** **The customer app shows** service stopped and the refund complete for a customer who was never refunded. It then blocks recharge from chat and hides the return option.
- **Cause:** The customer backend returns "refund order completed" (`ROUTER_REFUND_ORDER_COMPLETED`) when it cannot find the customer's NAS ID. It returns the same for a Netbox no longer found in inventory when the customer SD order is closed, absent, or its lookup failed. The order lookup returns nothing on any error, so a passing error lands in this status. The customer app maps the status to service stopped. A plan request in chat then starts a "recharge not available" message, and the manage screen hides the Netbox return entry.
- **Effect:** A customer with no refund paid can be blocked from recharging and from starting a return. The Wiom CX team handles what is left.
- **Risk to a solution:** Must not treat this status as proof a refund was paid. A new gate must tell no order, closed, lookup failed and paid apart.

###### ISS-NBREC-125 · The recovery payout skips the exit, restriction and FPV-hold checks, and a credit after exit S4 can never pay out · High · confirmed · 06-csp-money
- **Symptom:** A CSP whose exit has reached S4, or whose exit settlement Compensation OS has closed, or who is under restriction or an FPV hold, still earns the recovery payout when Asset Custody OS confirms a Netbox recovery: a scan, a photo a Wiom Ops user approves, or a warehouse return. The credit shows in the wallet ledger. For an exited CSP, no withdrawal and no exit tranche ever pays it.
- **Cause:** Compensation OS pays after checking only the return method and the 30-day window (code default). Six other credit handlers in the same class refuse a CSP whose exit settlement is closed; this one skips that check (`accidental`: the shared guard is missing here). Payment Settlement OS applies a wallet credit with only an amount check, in any wallet state. At S4 it pays out the wallet balance and moves the wallet to settling (`SETTLING`); at S5 it pays out only the Security Deposit balance, then moves the wallet to closed (`CLOSED`). A withdrawal needs an active wallet. An FPV hold puts the wallet on hold, which blocks withdrawals only. Exit offboarding skips Netboxes still at a customer's home, so a recovery can land after exit (ISS-NBREC-37). Whether a restricted or held CSP should earn it: `intent unknown`.
- **Effect:** An exited CSP loses recovery money it earned (no code default; ₹50 in local config), and Payment Settlement OS keeps a wallet balance that no path pays. A held CSP's credit waits behind the hold; a restricted CSP earns it. Code shows no payout paid twice or to the wrong CSP here. How often a recovery lands after exit needs data.
- **Risk to a solution:** Must not rely on Compensation OS or Payment Settlement OS to stop payouts to exited or held CSPs, or on the wallet to deliver any payout issued after S4. A new CSP payout on this route inherits both gaps. A design that holds or defers CSP payouts across exit (for example until hand-back) must route post-S4 credits into a settlement path, or the held money strands the same way.
- **Merged and regraded (2026-10-02):** absorbs ISS-NBREC-232 (post-S4 credits stranded), which shared this cause: the missing exit check on this credit. That id now points here. Regraded from Critical to High: no money moves wrongly or twice, and it corrupts no record; the payout strands or waits, which breaks the flow.

###### ISS-NBREC-141 · The customer refund has no floor, so an over-deducted refund stalls · High · confirmed · 07-customer-refund
- **Symptom:** a refund can come to ₹0 or less. The customer is sent that figure in messages, and the payout never happens.
- **Cause:** the customer profile service subtracts the late fee and the pickup charge from the customer security deposit with no lower bound, at creation and at each step-up . Polygon checks only that each fee is ₹0 or more, not that the fees fit inside the deposit . The payments service refuses any amount of ₹0 or less . The customer profile service then marks the order failed and throws inside one transaction, which also undoes the failed mark (`inferred`) . `intent unknown`.
- **Effect:** the customer gets no refund and no message after the Netbox is back. The order stays open with no failure on record. The creation and step-up messages carry the negative amount . Whether any live config can push fees past the deposit needs polygon data.
- **Risk to a solution:** any change to the fees must keep the refund above ₹0 and at most ₹500 (ISS-NBREC-23). Don't read a refused payout as a customer dispute. **Nobody** handles a stalled order today: no queue, no alert.

###### ISS-NBREC-142 · The pickup charge follows the customer's stated choice, not how the Netbox came back · High · confirmed · 07-customer-refund
- **Symptom:** a customer who chose pickup but brought the Netbox in still loses the pickup charge. A customer who chose self-drop pays none, even when a CSP collects the Netbox.
- **Cause:** the customer profile service adds the pickup charge only when the order's self-drop flag is off, at creation and at each step-up . The customer can flip the flag while the order is open . Neither refund trigger carries how the Netbox came back: the live one, a legacy record closed as picked, has no method field; the customer backend's completion route has one but drops it, and nothing calls that route (ISS-NBREC-27). `intent unknown`: no code says whether the choice or the return should decide.
- **Regraded (2026-10-02):** Critical to High: with intent unknown, code does not show the charge is wrong, only that it ignores the return.
- **Effect:** the refund is off by the pickup charge whenever choice and return differ. Either Wiom or the customer loses that amount.
- **Risk to a solution:** must not treat the stored self-drop choice as proof of how the Netbox came back. Calling the completion route, with or without the real return method, leaves the charge as it is. A fix needs the customer backend to pass the method, and the customer profile service's refund step to take it and recompute the amount before payout.

###### ISS-NBREC-180 · A paid recharge can fail to rescue a pickup, yet still closes the customer's records · High · confirmed · 05-pickup-called-off
- **Symptom:** A customer who recharges during a pickup can still lose the Netbox. TAS's pickup carries on, Asset Custody OS can later move the Netbox to lost, and the CSP can take the ₹200 Security Deposit deduction. Meanwhile the customer side reads as settled: the customer SD order is closed and the legacy pickup record is queued to close.
- **Cause:** The customer backend makes the customer-side closes on every recharge, whatever happens on the CSP side. It asks the customer profile service to close any customer SD order that is not already closed, and it queues a "customer recharged" message that closes the legacy pickup record. The CSP-side rescue runs apart from both. The bridge service forwards the payment to CRV once. If CRV answers with a 4xx (no connection found, or a payload it rejects), the bridge service logs it and drops it, with no retry and no dead-letter queue. A 5xx or network error falls to the message framework's defaults: three tries, each with a fresh event id, then it discards the message, with no dead-letter queue (code default). CRV takes the customer's newest connection, whatever its state, so for a customer with more than one connection the rescue can land on the wrong one. CAEO and Connection Lifecycle OS apply their own checks after that, and can also stop it.
- **Effect:** The customer paid but can still lose the Netbox and the service. The CSP can recover a Netbox from a paying customer, or take a deduction for one. **Nothing tells** the customer, the CSP or the Wiom Ops team that the rescue was dropped; only a bridge service log line records it. If the Netbox is then collected, the closed order holds no refund (overlaps ISS-NBREC-26).
- **Risk to a solution:** Must not assume every paid recharge reaches the rescue, or reaches the connection under recovery. Must not read a closed customer SD order or a closed legacy pickup record as proof the pickup was called off; read TAS and Connection Lifecycle OS. A fix must make the customer-side closes and the CSP-side rescue agree, or retry and flag a dropped rescue.

###### ISS-NBREC-181 · The CSP app shows a failed recovery scan as a success · High · confirmed · 03-field-recovery
- **Symptom:** After a scan, **the CSP sees** the success sheet, with its reward line (ISS-NBREC-118), even when TAS refused the recovery confirmation or never got it. TAS's pickup stays open.
- **Cause:** The CSP app's pickup repository turns every failure except a 403 or a 409 into a failure result. The scan step never reads that result before it shows success. So a server error, a network timeout, a not-found, and TAS's own refusal of a Netbox that does not match the pickup all show as success. TAS raises the Netbox mismatch as a plain argument error. TAS's pickup error handler has no mapping for it, so it never comes back as 403 or 409. The CSP app also logs its "recovery confirmed" analytics event on each of these failures.
- **Effect:** The CSP believes the Netbox is returned and the reward earned. The pickup stays open, so Asset Custody OS can later move the Netbox to lost and the CSP can take the ₹200 deduction for a Netbox they hold. On a timeout TAS may in fact have completed it (ISS-NBREC-201), so the sheet can be true, false or undetermined. Analytics counts of confirmed recoveries run high.
- **Risk to a solution:** Must not treat the app's success sheet or its analytics event as proof a recovery landed; read TAS's task state. A fix must check TAS's answer before showing success, in both apps (the Technician App: ISS-NBREC-186).

###### ISS-NBREC-183 · A Wiom-side collection delay still charges the CSP the full loss value · High · confirmed · 06-csp-money
- **Symptom:** A Netbox in awaiting hand-back (`RETRIEVAL_PENDING`) past the retrieval window moves to lost. Compensation OS then prices it at the full age-band loss value (Path A), even when the CSP was waiting for a Wiom agent to collect it.
- **Cause:** Asset Custody OS's retrieval-timeout sweep picks every Netbox in awaiting hand-back whose retrieval started longer ago than the hand-back window (no config fallback, so the 30-day field value never applies). It checks nothing else: not who started the return, and not whether a collection visit was ever booked. Asset Custody OS stamps accepted self-drops and recalls as system-started, and sweeps them alike. It records each as a system loss for retrieval timeout. Compensation OS prices a retrieval-timeout loss like a CSP custody loss: the Netbox's full cost times its age-band rate, with a floor (no code default for the rates). The sweep runs when Asset Custody OS's own scheduler fires it (flag on by code default) or when something calls its batch trigger, which the CSP gateway routes; that caller is UNKNOWN.
- **Effect:** **The CSP sees**, on the Netbox tab, that these Netboxes must go to a Wiom agent or be marked lost and charged. The CSP cannot book the agent, and cannot cancel a system-started return. So the CSP carries the cost of Wiom's own collection delay, at the full loss value rather than the ₹200 non-recovery charge.
- **Risk to a solution:** Must not treat a retrieval-timeout loss as proof of CSP fault, or reuse it as a fault signal. A change must split the charge by who started the return and whether a Wiom collection was due. It must allow for the sweep's prod caller being UNKNOWN.

###### ISS-NBREC-186 · The Technician App shows a failed recovery scan as a success, and can accept any Netbox · High · confirmed · 03-field-recovery
- **Symptom:** **The Technician sees** a pickup-successful message for a recovery TAS never accepted; the pickup stays open. When the pickup detail carries no Netbox id, the scanner accepts any barcode, or any text that passes its label check, and the app sends the task id in the Netbox id's place.
- **Cause:** The same flaw as ISS-NBREC-181: the Technician App's repository turns every failure except a 403 or a 409 into a failure result, and the scan step sets success without reading it. With no expected Netbox id, the scanner skips the match against the pickup's Netbox. The app then confirms with the task id as the Netbox id. TAS refuses that as a Netbox mismatch, and the app still shows success. How often the detail lacks a Netbox id is UNKNOWN.
- **Effect:** The Technician believes the Netbox is handed in, and the scan does not prove it is the right Netbox. The pickup stays open, so Asset Custody OS can later move the Netbox to lost and the CSP can take the deduction while the Technician holds it.
- **Risk to a solution:** Must not treat the Technician App's success, or a scan in it, as evidence a recovery happened; read TAS and custody state. A fix must check TAS's answer, and must not scan without the pickup's expected Netbox id.

###### ISS-NBREC-189 · An exited CSP's unpaid Netbox liability never blocks their return · High · confirmed · 06-csp-money
- **Symptom:** Exit OS lets a CSP that exited owing money re-enter, whatever it owes.
- **Cause:** Exit OS's re-entry check blocks only when the exit record's residual due is above zero. No code writes that field. Payment Settlement sends a residual amount on exit completed: its total liability for the CSP, Netbox losses included. Exit OS's handler marks settlement complete and drops the amount. Intent: `accidental` (a guard reads a field that nothing writes).
- **Effect:** Netbox losses, write-offs and carry fees left unpaid at exit carry no consequence for re-entry. Exit OS never sees the debt. Its financial status for a forced closure always reads "written off", never "residual due", because the residual is always empty (ISS-NBREC-190).
- **Risk to a solution:** Do not treat Exit OS's financial status or its re-entry check as a debt gate. A solution that wants unpaid Netbox liability to block re-entry must first store the residual on the exit record.

###### ISS-NBREC-190 · Exit OS's wait for Netbox resolution can never pass · High · confirmed · 08-after-recovery
- **Symptom:** No exit closes on custody resolution. Exit OS holds every exit at offboarding; only its absolute cap (empty by code default, so no cap; a bare number set is read as milliseconds) forces it closed as "written off", whatever happened to the Netboxes.
- **Cause:** Exit OS closes an offboarding exit only after custody confirmed arrives with custody type "exit release". Asset Custody OS's custody confirmed event has no custody type field, so Exit OS drops every one. Exit OS also routes Netbox write-off confirmations to the same handler; they carry no custody type either. Custody stays pending, the gate fails, and only the cap sweep closes the exit. Separately, Asset Custody OS sends custody confirmed only when the CSP has no non-final Netbox. A Netbox awaiting recovery is non-final, and the exit fan-out does not move it (ISS-NBREC-188). Intent: `accidental` (a filter on a field the sender never fills).
- **Effect:** Exit OS's tranche-2 trigger on custody resolution never fires. Payment Settlement runs tranche 2 on the offboarding event instead: it refunds the CSP's Security Deposit balance before any Netbox is handed back. A Netbox loss priced after that finds no deposit to draw on (`inferred`). Exit OS's record of an exit says nothing true about custody.
- **Risk to a solution:** Do not assume this gate holds an exit open until Netboxes are resolved. A working gate needs the sender to fill the custody type. It must also cover Netboxes awaiting recovery, which reach no final state on exit today.

###### ISS-NBREC-195 · A Netbox swap from Wiom Hub never reaches custody · High · confirmed · 01-pickup-raised
- **Symptom:** After a Wiom Ops user swaps a Netbox from the customer detail in Wiom Hub, Asset Custody OS still binds the old Netbox to the connection. A later pickup task names the old Netbox, not the one at the home.
- **Cause:** Wiom Hub sends the swap to inventory-service. inventory-service calls the legacy router service to change the device, rewrites its own two device rows, saves a swap audit and publishes an inventory-swapped message. No readable service listens for that message, and inventory-service never calls Asset Custody OS. Asset Custody OS runs its own swap saga only for swaps raised through Support Resolution. inventory-service checks only that both Netboxes share a CSP and the new one is not in transit; its in-use checks are commented out. Intent: `intent unknown`.
- **Effect:** The pickup asks for a Netbox that is no longer at the home. In custody, the Netbox at the home stays in CSP stock or custodied, counts as free stock and in Netbox Risk Exposure, and may accrue carry fee (`inferred`). A CSP who holds the old Netbox can scan it and complete the pickup, while the Netbox at the home is never collected (`inferred`). How often Wiom Ops swaps this way: needs data.
- **Risk to a solution:** Do not trust custody's bound Netbox as the one at the home when a Wiom Hub swap exists; check inventory-service's swap audit first. A fix routes Wiom Hub swaps through Asset Custody OS's swap saga or adds a listener that moves custody.

###### ISS-NBREC-208 · A Technician's report-unable charges the CSP ₹200, tells the Technician the office will take over, and hides a failure · High · confirmed · 03-field-recovery
- **Symptom:** **The Technician sees** a warning that the task will be cancelled and "the office will handle recovery" **before** confirming report-unable. Nothing tells the Technician or the CSP owner that the CSP will bear a charge. If the report fails, the Technician App still returns to the previous screen with no error.
- **Cause:** The Technician App logs the "unable reported" analytics event first. It then calls TAS directly, with no CSP owner step, ignores the result and always navigates back. On success, TAS cancels the pickup task with reason CSP reported unable (`CSP_REPORTED_UNABLE`). Asset Custody OS then moves the Netbox from awaiting recovery to *lost* with loss reason not recovered from customer (`NOT_RECOVERED_FROM_CUSTOMER`). Compensation OS records a flat customer non-recovery liability (`CUSTOMER_NONRECOVERY`) against the CSP: ₹200 (**code default**). Any CSP member may send this command (ISS-NBREC-63 (Critical)).
- **Effect:** One tap by a Technician puts a ₹200 liability on the CSP and marks the Netbox lost, while the Technician believes Wiom took the pickup over. On a failed call, the pickup task stays open, the Technician believes it went back, and analytics counts a report that never landed. The CSP owner learns of neither outcome from the Technician's action.
- **Risk to a solution:** Must not treat a report-unable as a hand-back to Wiom; today it is a loss with a charge. A send-back or owner-approval flow must change what Asset Custody OS and Compensation OS do with this cancellation reason, not only the Technician's warning. Base any result on TAS's answer, not on the app returning.

###### ISS-NBREC-213 · The older pickup flow tells the CSP "pickup completed" before anything is complete · High · confirmed · 03-field-recovery, 04-photo-review
- **Symptom:** **The CSP sees** "नेट बॉक्स का पिकअप पूरा हो गया" (Netbox pickup completed) the moment a scan matches or a photo is sent, before TAS or Asset Custody OS has accepted anything. On the Netbox-detail door, a photo path then shows a ₹50 reward that this path never pays.
- **Cause:** In the older pickup flow, "completed" is the verification-pending step. On the connections-row door, the CSP app moves to it first and sends the recovery confirmation after. A failed scan confirmation moves the CSP on to the photo step. A failed photo submit stays on "completed": the CSP app stores the error but never shows it. A sent photo has only reached photo review and can still be rejected. On the Netbox-detail door the flow runs with no server link at all. Scan and photo both end in Asset Custody OS's walk-in return, which pays nothing and leaves the pickup task open until a warehouse return (ISS-NBREC-09). The photo branch shows a hard-coded ₹50 reward first. Intent unknown.
- **Effect:** A CSP who holds the Netbox can leave believing the pickup is done and paid. The pickup task may stay open, run to its deadline and end in a Security Deposit deduction for a Netbox the CSP believes it returned.
- **Risk to a solution:** Must not read "completed" in this flow as a TAS or custody outcome. A fix must wait for the server answer and treat photo review as its own state. It must also cover both doors into this flow (ISS-NBREC-44).

###### ISS-NBREC-228 · A lapse-collected customer can be archived out of reach of their own refund · High · suspected · 07-customer-refund, 08-after-recovery
- **Symptom:** A customer whose Netbox was collected after a lapse pickup is owed a customer SD refund that waits for a UPI ID. Soon after the collection, the customer app may stop offering the add-UPI step, and archival may cut the customer off from the account.
- **Cause:** The lapse start (R15) builds the customer SD order with no UPI ID. Unless the customer added one first, a "picked" close leaves the order waiting for UPI (`ROUTER_PICKED_BUT_NO_UPI`). On that close the customer backend frees the Netbox in the Netbox remote service and marks the customer removed. The customer backend reports the customer state as removed (`REMOVED`) whenever the legacy Netbox lookup returns nothing or fails. The customer app opens the add-UPI step from a pushed link only while that state reads pickup pending or pickup raised. A chat message's add-UPI button opens it with no check. Thirty minutes after the close (**code default**), archival renames the customer's mobile, deletes WiFi credentials and bookings, and deletes the mapping from login to account in the customer login service. The customer profile service would still take a UPI ID on the waiting order. Intent unknown.
- **Effect:** The customer can lose the whole refund with no notice. The money stays with Wiom, and the order waits for UPI with no end. Which customers are cut off depends on when the lookup stops finding the Netbox, and on which entry a message carries. `implemented` up to the state rule, the two entries and the mapping delete. Whether a freed Netbox empties the lookup, and whether the old login still reaches the order, are UNKNOWN: the legacy Netbox service and the login service are not readable.
- **Risk to a solution:** Blocking the recharge forfeit (ISS-NBREC-26) does not by itself let a removed or archived customer add a UPI ID. Three routes exist: collect the UPI ID before the close, hold archival while an order waits for UPI, or give the customer a way in that depends on neither the old login nor the removed state. Do not treat a returning customer's new account as the owner of the old order or its deposit terms.

###### ISS-NBREC-243 · A CSP due under review can never leave it, and reversals on it are silently dropped · High · confirmed · 06-csp-money
- **Symptom:** A loss charge that Payment Settlement OS parks for review stays there for good. The CSP stays charged for a Netbox that came back, and has no way to dispute a charge.
- **Cause:** When a loss reversal arrives and the money came from a pocket Payment Settlement OS cannot refund itself (future payouts, or no recorded source), it moves the due to manual review (`MANUAL_REVIEW_REQUIRED`) and moves no money. A code comment records this as a hand-off to the Wiom Finance team (`deliberate`). No code in the CSP platform moves a due out of manual review. No code writes the disputed state (`DISPUTED_PENDING_REVIEW`): it appears only in a seed list, a field comment and two checks that read it. No CSP dispute route exists. A later reversal request for the same Netbox finds the due in either review state, is logged and does nothing; nothing stores it or replays it when review ends.
- **Effect:** Payment Settlement OS keeps the money collected for a Netbox that is back. It moves only if someone acts outside the code (UNKNOWN; for example a direct database change by the Wiom Finance team). Meanwhile the CSP is told a refund is scheduled (ISS-NBREC-87).
- **Risk to a solution:** Must not assume manual review has an exit, or that a reversal request always reaches its due. Must not treat a CSP dispute or the disputed state as existing. A design that adds review needs an exit that moves money and replays any reversal held while the due was in review.

###### ISS-NBREC-251 · A pickup started by a CSP's exit has no customer side: no order, no refund, and a recharge cannot stop it · High · confirmed · 01-pickup-raised, 05-pickup-called-off, 07-customer-refund
- **Symptom:** When a CSP's exit deactivates its connections, each customer with a deployed Netbox gets a CSP pickup task but no legacy pickup record and no customer SD order. If the customer recharges, the pickup goes on.
- **Cause:** Exit OS sends one CSP-wide deactivation, naming no connection, when an integrity exit starts and at the reallocation timeout; an exit that starts any other way sends nothing until that timeout. Connection Lifecycle OS moves every requested, pending-install, active and paused connection of that CSP to pending deactivation, all in one transaction, and stores the exit's own reason (enforcement action or reallocation failure). Neither reason is rescue-eligible. Asset Custody OS ignores the reason and starts a normal pickup. No service on the customer side (customer backend, customer profile service, legacy tickets service) listens for CSP-platform deactivation events, so nothing writes a legacy record or an order. On a recharge CAEO sends a rescue intent, which Connection Lifecycle OS refuses for the reason; the customer backend still runs its usual closes, with nothing to close. Whether Connection Lifecycle OS's event parsing accepts Exit OS's extra fields is UNKNOWN (code suggests it does). `intent unknown`.
- **Effect:** The customer loses the Netbox and the connection with no message, no deposit refund trigger and no way back by paying. **Nobody** tells the customer or handles the deposit.
- **Risk to a solution:** Must not assume every pickup has a customer SD order or a legacy record, or that a recharge rescues every pickup. A design that moves an exiting CSP's customers to another CSP must stop these pickups or make them rescuable, and must create the customer-side records if the Netbox is to come back.

##### Medium

###### ISS-NBREC-04 · A verifier timeout is recorded as a human rejection and uses up an attempt · Medium · needs data · 04-photo-review
- **Symptom:** When the photo verifier does not answer in time, the CSP gets a rejection that counts as a used attempt.
- **Cause:** TAS's verdict timeout files a rejection with the reason `VERIFICATION_SERVICE_TIMEOUT`. TAS marks any rejection with a non-blank reason as a Wiom Ops decision (source `OPS`), so it records the timeout as one. It then runs the normal rejection path, which can make it the final rejection. Intent unknown. The timeout runs only if the TAS scheduler is on (ISS-NBREC-01) and the timer reaches TAS's pickup timer handler (ISS-NBREC-247).
- **Effect:** Verifier outages look like Wiom Ops rejections in the record. Repeats can push a CSP to a final rejection and a charge (ISS-NBREC-03).
- **Risk to a solution:** Must not count rejections marked `OPS` as real Wiom Ops decisions without filtering out the timeout reason.

###### ISS-NBREC-14 · An unrecorded Netbox type makes a loss free; a missing install date prices it wrong · Medium · confirmed · 06-csp-money
- **Symptom:** On the age-band routes (CSP loss declaration, retrieval timeout), a lost Netbox with no recorded type is never charged. One with no recorded install date, or a future one, is priced in the youngest band.
- **Cause:** Compensation OS skips an untyped Netbox with a warning, and no retry or review queue picks it up. It treats a missing or future install date as age zero (a code comment records the band-1 rule: deliberate). The Wiom Ops mark-lost route works differently: Asset Custody OS refuses both the quote and the confirm when the type is missing, so a Wiom Ops user cannot mark an untyped Netbox lost there at all. Only an undated Netbox reaches pricing on that route, at band 1. Band rates have no code default, so which band costs most is not in the code.
- **Effect:** Wiom absorbs some losses for free. Some CSPs pay the band-1 rate for what may be an old Netbox.
- **Risk to a solution:** Do not assume every loss creates a charge, or that an age-band charge reflects the Netbox's real age. A reversal design must not assume a charge exists to reverse.

###### ISS-NBREC-15 · The same loss charge refunds differently depending on how the Netbox comes back · Medium · confirmed · 06-csp-money
- **Symptom:** A CSP who scans a lost Netbox can end up with less spendable wallet money than one whose Netbox comes back by a rescue or reinstall, for the same charge.
- **Cause:** Payment Settlement OS reverses a loss charge by two routes. The scan route credits the wallet through the normal credit path, which then sweeps other outstanding liabilities; it writes no separate reversal record. The rescue and reinstall route uses a raw reversal credit with no sweep, and writes a reversal record. Intent unknown.
- **Effect:** CSPs get different refunds for the same outcome, and the scan route leaves nothing separate to audit.
- **Risk to a solution:** Any change to how a loss charge is reversed must change both routes together, and must say which route it changes.

###### ISS-NBREC-17 · DAMAGE dues record only the highest pocket, so mixed-pocket refunds go wrong · Medium · confirmed · 06-csp-money
- **Symptom:** A damage charge paid from more than one pocket refunds to the wrong place, or stalls.
- **Cause:** Payment Settlement OS collects a damage due from wallet, then future payouts, then the Security Deposit. It records only the last pocket it used, never a split. A refund then sends the whole amount back to that one pocket, or parks it for manual review when the pocket is future payouts. Intent unknown. Today a damage due reaches a refund only through the scan route's unfiltered lookup (ISS-NBREC-16).
- **Effect:** Money taken from the wallet can go back to the Security Deposit, or a paid charge sits unresolved.
- **Risk to a solution:** Must not treat the recorded pocket as a full split; this path keeps no per-pocket data.

###### ISS-NBREC-34 · Each Netbox gets a one-shot loss timer, but its handler is a global sweep · Medium · needs data · 06-csp-money
- **Symptom:** Asset Custody OS marks an awaiting-recovery Netbox lost, and the CSP's charge follows, whenever something runs the loss sweep, not on that Netbox's own day.
- **Cause:** On entry to awaiting recovery, Asset Custody OS asks its scheduler for a one-shot timer at its loss deadline (no fallback in the service config; 30 days in local config). The scheduler flag (`AWS_SCHEDULER_ENABLED`) is on by code default; while it is off, no per-Netbox timer arms. The timer's endpoint ignores which Netbox fired it and sweeps every Netbox past the window. With the flag off, the sweep runs only when an outside caller hits it through the CSP gateway, or someone calls the backfill endpoint. That caller and its cadence are UNKNOWN.
- **Effect:** Losses land late, never early. If no outside caller runs, no awaiting-recovery Netbox is ever marked lost and no charge follows. CSP money timing follows the caller, not the window.
- **Risk to a solution:** Must not assume Asset Custody OS marks a Netbox lost on day 30. Settle the sweep caller before resting a design on the timer. A design that rests on the sweep needs a way to see that it fired (`inferred`).

###### ISS-NBREC-35 · URGENT and OVERDUE pickup states change only a badge · Medium · confirmed · 02-pickup-assignment
- **Symptom:** When a pickup task nears or passes its deadline, **the CSP sees** an urgent or overdue badge, and nothing else happens.
- **Cause:** TAS's urgent and overdue timers set a display state and raise the attention count. They emit no event, move nothing, alert no one and close nothing. Only TAS's own read and acknowledge paths use the state. `intent unknown`.
- **Effect:** A pickup task the CSP ignores can stay open with no Wiom Ops alert. **Nobody** handles it.
- **Risk to a solution:** Must not treat the badge as proof anyone was alerted or that the task moved.

###### ISS-NBREC-40 · Exit retrievals stamp no reason and can be reversed through stale data · Medium · confirmed · 01-pickup-raised
- **Symptom:** An exiting CSP can cancel the exit's Netbox retrieval and move the Netbox back to an older state that carries a carry fee.
- **Cause:** Both exit retrieval paths in Asset Custody OS move a Netbox to awaiting hand-back without writing who started it or its prior state. A CSP-started return cancelled earlier leaves "started by CSP" and its prior state on the record, because cancel never clears them. So a later cancel passes the CSP-started check, restores that older state and resumes the carry fee. Cancel also never compares the caller with the holder.
- **Effect:** The custody record loses why the Netbox went to hand-back, and a reversal lands it in a wrong, fee-bearing state.
- **Risk to a solution:** Must not trust "who started the retrieval" or "prior state" as history; the exit paths never set them.

###### ISS-NBREC-43 · The photo verifier's address, reasons and labels are untrustworthy · Medium · needs data · 04-photo-review
- **Symptom:** Every automatic photo rejection gives the CSP the same reason, and the verifier's prod address is UNKNOWN.
- **Cause:** TAS sends photos to an outside verifier at an address set at run time. The repo falls back to a local address (code default). A code comment reports that the verifier's rejections never carry a reason (`reported (TAS code comment)`). TAS puts in one fixed text and labels its source as system. `deliberate` for the fixed text (the comment explains it). TAS's label for a timeout is ISS-NBREC-04.
- **Effect:** **The CSP gets** no real reason to fix a photo. If no real verifier answers, every photo waits for the timeout, which needs the scheduler (ISS-NBREC-01), or for a Wiom Ops user.
- **Risk to a solution:** Confirm whether prod has a real verifier before relying on its verdicts, its reasons or the source labels.
- **Overlap (2026-10-02):** the timeout-as-Wiom Ops label sat here and in ISS-NBREC-04; it now lives only in ISS-NBREC-04.

###### ISS-NBREC-45 · After Asset Custody OS closes a Netbox recovery itself, TAS echoes a recovery confirmation that Asset Custody OS always rejects · Medium · confirmed · 04-photo-review, 07-customer-refund
- **Symptom:** After every Netbox recovery that Asset Custody OS closes itself (custody scan, internal recovery, warehouse return), TAS emits a recovery confirmation that Asset Custody OS rejects. The rejection holds only for these echoes. When a Wiom Ops user approves photos, TAS sends the same event while the Netbox still awaits recovery. Asset Custody OS acts on that one: it moves the Netbox to idle and emits its own recovery confirmation, which starts the payout path (card 6).
- **Cause:** When TAS closes the pickup task on Asset Custody OS's signal, it also emits its own recovery confirmation with a customer id, so a refund system has someone to act for. The customer id is best-effort: it is empty when the Connection Lifecycle OS lookup fails or the task has no last connection, and TAS emits the event anyway (a code comment leaves the customer to manual resolution). Asset Custody OS is the only routed reader. By then it has moved the Netbox out of awaiting recovery, to idle or returned, so its guard refuses the event every time. `deliberate` for the emission (a code comment names the refund trigger); `accidental` for the rejection.
- **Effect:** No record changes, but every such closure leaves a failed delivery. No customer-side reader of the customer-addressed event exists in readable code.
- **Risk to a solution:** A new refund or customer message must not hang on this event without its own subscription and a check of who reads it.

###### ISS-NBREC-46 · Only R15 starts an automatic lapse pickup; the other three triggers do not run · Medium · confirmed · 01-pickup-raised
- **Symptom:** A lapsed customer gets an automatic pickup only from R15. The R25 start, the paused-connection timeout and the zone-supply-exhausted deactivation never start one.
- **Cause:** The customer backend schedules only R15 when a plan ends; R25 is scheduled only from a chain whose first step nothing schedules. Connection Lifecycle OS no longer arms its pause timeout. Exit OS arms its zone-supply timer only when `U2_MAX_DAYS` is set; its code default is empty, so no timer arms, and a bare number set for it is read as milliseconds, not days. When that timer fires, Exit OS emits a deactivation that names no connection and no CSP, only the zone. Connection Lifecycle OS needs one or the other, so it rejects the event. `deliberate` for the pause timeout (a code comment: pause length is not Connection Lifecycle OS's to judge); `intent unknown` for R25; `accidental` for the zone case (an Exit OS comment expects Connection Lifecycle OS to deactivate the zone's connections).
- **Effect:** Lapse pickups ignore any hold date the dormant R25 start would have honoured. Paused and zone-exhausted connections never reach pending deactivation on their own, so no pickup follows.
- **Risk to a solution:** Do not design on the dormant triggers; R15 is the only live lapse-to-pickup start. Turning on the zone trigger needs Exit OS and Connection Lifecycle OS changed together, since setting `U2_MAX_DAYS` alone leads to rejected events.

###### ISS-NBREC-48 · The write-off total mixes days with money, and a write-off charges nothing · Medium · confirmed · 06-csp-money
- **Symptom:** When Asset Custody OS writes off a Netbox, it stores a total that is not a money amount, and no money moves from the CSP.
- **Cause:** Asset Custody OS writes off a Netbox still awaiting retrieval after the write-off window. It adds the capped carry-fee unit count (days) to the device value (a bare number from a run-time setting) and stores the sum (`totalLiability`). Payment Settlement OS receives it and applies a zero deposit amount and a zero charge, so nothing moves. `intent unknown` for both.
- **Effect:** A screen or report that reads the total as rupees is wrong. The CSP pays nothing for a written-off Netbox; whether that is meant is UNKNOWN.
- **Risk to a solution:** Must not show or build on the stored total as money. A fix needs Asset Custody OS and Payment Settlement OS to agree on whether a write-off charges.

###### ISS-NBREC-50 · The ₹200 non-recovery charge is all or nothing and never expires · Medium · confirmed · 06-csp-money
- **Symptom:** A CSP whose Security Deposit cannot cover the full ₹200 never pays it and keeps getting top-up requests, with no end date.
- **Cause:** On each cadence date Payment Settlement OS tries to take the full charge from the Security Deposit. If the deposit cannot carry it, Payment Settlement OS takes nothing, counts a failed attempt and moves the charge to the next cadence date. It raises a top-up request whenever the deduction would take the deposit below its minimum. It has no partial take, no wallet fallback and no attempt limit; nothing reads the attempt count. `deliberate` for all or nothing (a code comment: a partial take would put the due and the deposit ledger out of step); `intent unknown` for no limit.
- **Effect:** The charge stays open for good unless the CSP tops up, while the CSP is asked again and again.
- **Risk to a solution:** Must not treat the charge as sure to be taken on a near date shown to the CSP. A retry limit or another funding source is new behaviour.

###### ISS-NBREC-51 · With no go-live date, the ₹200 non-recovery charge is never collected · Medium · needs data · 06-csp-money
- **Symptom:** A CSP with no go-live date recorded never pays its ₹200 non-recovery charge, though the CSP app shows the ₹200 consequence on the pickup task.
- **Cause:** Payment Settlement OS holds every loss charge while a CSP has no go-live date. When the date is later set (by a direct database update; no app sets it), its next run marks every held charge created before that date as not collectable, for good. Asset Custody OS stamps the ₹200 on the Netbox either way. `deliberate` (code comments cite the go-live rule, and dates only move forward).
- **Effect:** Wiom loses every such charge raised before go-live. **The CSP sees** a deduction warning that never comes true. How many CSPs lack a go-live date needs data.
- **Risk to a solution:** Must not assume a charge is collectable because it exists; check the CSP's go-live date. Any process that sets go-live must decide what happens to held charges.

###### ISS-NBREC-62 · Customer-keyed deactivation skips its only source check · Medium · confirmed · 01-pickup-raised
- **Symptom:** Any caller that names a customer can move that customer's connection to *pending deactivation* and start the pickup chain. The stored reason always reads as the customer's own request.
- **Cause:** Connection Lifecycle OS has two deactivation entries. The connection-keyed one checks that the stated source is the customer app. The customer-keyed one, which the customer backend uses, checks no source; its only gate is finding one active or paused connection. Both store the same customer-request reason and initiator. The source check reads a value the caller supplies, and the service lets every request through its security chain, so the missing check adds little exposure on its own. The customer-keyed entry also looks the connection up before its replay check. A request redelivered after success finds no active connection and fails, rather than passing as a repeat. `accidental`: the sibling entry has the check.
- **Effect:** Today only the customer backend calls it, always naming the customer app, so reach is narrow. A new caller could start a customer's pickup with no record of who asked. A transport retry after success reads as a failure, and the customer backend swallows every error here.
- **Risk to a solution:** Must not read the stored reason as proof the customer asked (see ISS-NBREC-81). Any access control added here must cover both entries and bind the real caller, not a field it supplies. A retry must not treat this failure as "not done".

###### ISS-NBREC-77 · Two Wiom Hub pickup screens act on different records · Medium · confirmed · 04-photo-review
- **Symptom:** A Wiom Ops user who approves a pickup's photos on one Wiom Hub screen can find the same pickup still pending on the other.
- **Cause:** Wiom Hub's older pickup screen lists and approves `partner-slot` verification rows, and `partner-slot` passes the result to the legacy task service. Wiom Hub's Netbox pickup screen goes through the CSP gateway to the TAS pickup task. Neither backend calls the other. Wiom Hub routes both screens. `intent unknown`.
- **Effect:** Approval on one screen leaves the other record open. Either the legacy task never closes, or the TAS pickup task never reaches recovery confirmation, which holds custody and the CSP's recovery payout. Whether one pickup shows on both screens depends on ISS-NBREC-76, which is why reach is narrow or unknown.
- **Risk to a solution:** Must not treat approval on either screen as approval of "the pickup". Merging or retiring a screen must name which backend owns the truth and move the other's pending rows.

###### ISS-NBREC-78 · Two Netbox ledgers can permanently disagree · Medium · confirmed · 08-after-recovery
- **Symptom:** Asset Custody OS can show a Netbox recovered while the inventory system still shows it installed or awaiting pickup, or the reverse.
- **Cause:** The inventory system keeps its own Netbox status. On pickup, only a legacy queue feed and a manual warehouse return change it. Asset Custody OS, TAS and the CSP gateway never call the inventory system in readable code. The feed's consumer logs and drops errors, with no dead-letter queue. On a warehouse return the inventory system publishes the whole requested id list, including ids it skipped as unknown and ones whose update failed, and Asset Custody OS accepts each from any state; so custody reads returned for a Netbox the inventory system never recorded. `intent unknown`.
- **Effect:** A pickup confirmed only on the CSP platform never moves the inventory system's status. The CSP Netbox counts that the inventory system reports (installed, idle, lost, awaiting pickup) can be wrong either way. These counts touch device ordering, another workflow. Nothing detects the gap.
- **Risk to a solution:** Must not read either ledger as the truth for the other's purpose. A pickup redesign that should move stock must write the inventory system itself. Must not assume the legacy feed is live; its producer is not readable.

###### ISS-NBREC-82 · A pickup trigger sends the pickup and the deactivation twice · Medium · confirmed · 01-pickup-raised
- **Symptom:** One R15 start, for a customer with a customer SD and no open customer SD order, sends two legacy pickup-task messages and two deactivation requests.
- **Cause:** R15 asks the customer profile service to open the customer SD order. With no open order, the customer profile service first calls the customer backend's create-pickup endpoint. That queues a legacy pickup-task message and sends a customer deactivation request. Control then returns to R15, which sends its own message and its own deactivation. The legacy tickets service drops the second message when an open pickup task under 50 days old exists for the same NAS ID. Connection Lifecycle OS refuses the second deactivation, since the connection already sits in pending deactivation. So the deactivation the customer profile service raised always lands first.
- **Effect:** The customer backend logs an expected deactivation failure on every such start, which hides real failures. A second legacy pickup task is possible only if the two messages race. No second TAS task results.
- **Risk to a solution:** Any side effect added to R15 or the pickup-start code runs twice in one start. Must not read the logged deactivation error as a failed pickup, or assume R15's own request is the one Connection Lifecycle OS stored. The nested call repeats the plan lookup, which narrows ISS-NBREC-84.

###### ISS-NBREC-84 · Missing legacy record, pickup proceeds anyway · Medium · confirmed · 01-pickup-raised
- **Symptom:** A CSP pickup task runs while the customer has no legacy pickup record. **Nothing tells** the customer a pickup is under way, the customer cannot cancel it, and the refund step tied to closing that record never fires.
- **Cause:** The customer backend puts the NAS ID on the legacy message only when its plan lookup returned one. On the lookup's error path the result is empty, so the message has no NAS ID and the legacy tickets service drops it. The customer backend still sends the deactivation, keyed on the account. So Connection Lifecycle OS, Asset Custody OS and TAS all start the pickup. Customer cancel needs an open legacy record, and so does the refund step that runs when the record closes. The customer backend has a second entry that runs the same refund step, but no code read calls it (UNKNOWN).
- **Effect:** The customer gets a pickup they cannot see or cancel, and may wait for a refund that never starts. Legacy pickup counts run short. For a customer with a customer SD, the nested call in ISS-NBREC-82 repeats the lookup and may create the record, so the gap is widest for customers with no customer SD order and for lookups that keep failing.
- **Risk to a solution:** Must not use the legacy record as proof a pickup is under way; use Connection Lifecycle OS or TAS. A fix must handle the missing NAS ID on both sides.

###### ISS-NBREC-85 · Self-drop promises a full refund it doesn't pay · Medium · confirmed · 07-customer-refund
- **Symptom:** **The customer sees** the full customer SD as the refund **when choosing** self-drop. The customer profile service pays the customer SD less the late fee.
- **Cause:** Choosing self-drop makes the customer profile service drop only the pickup charge. The late fee stays in the payout. The customer app shows the deposit amount alone; the deposit data it gets carries no late fee. On the app door the fee is usually ₹0, since an app order keeps its creation-time fee (ISS-NBREC-70); the gap shows when a lapse order stepped up before the customer added a UPI ID, or when a tier charges from day 0.
- **Regraded (2026-10-02):** High to Medium: narrow reach (lapse orders that stepped up first, or a day-0 tier).
- **Effect:** A self-drop customer hears one amount and gets a smaller one, with no reason given. The Wiom CX team takes the dispute. A Wiom Ops user with the waive permission can waive the late fee in Wiom Hub.
- **Risk to a solution:** Any refund figure shown must come from a field that already includes the late fee. Must not assume self-drop is fee-free. Late-fee tier values are Polygon config rows, not code.

###### ISS-NBREC-89 · Reward disappears from the screen while still payable · Medium · needs data · 06-csp-money
- **Symptom:** **The CSP app stops showing** the recovery reward while the CSP can still earn it.
- **Cause:** The CSP gateway drops the reward once the TAS task's deadline passes. TAS sets that pickup deadline one pickup window after the Netbox entered awaiting recovery (no code default: TAS's config binds it to an env key with no fallback, so the 7-day Java field value never applies, ISS-NBREC-237). Compensation OS pays the reward if recovery is confirmed within 30 days of entering awaiting recovery (**code default**).
- **Effect:** If prod sets TAS's pickup window to 7 days and Compensation OS's payout cut-off to 30, then from day 8 to day 30 the CSP sees no reward for a pickup that would still pay one. This likely weakens late recoveries (`inferred`).
- **Risk to a solution:** Must not use the display deadline as the earnability signal. Drive every reward surface from Compensation OS's payout cut-off. The gap's size depends on two prod values.

###### ISS-NBREC-91 · Home card tells a finally rejected CSP to resend photos · Medium · confirmed · 04-photo-review
- **Symptom:** After TAS finally rejects a CSP's photos, the pickup group line on the CSP app's home feed still leads with "resend photos" for that pickup. The pickup itself offers no resend, and TAS refuses one.
- **Cause:** TAS marks every rejection as rejected and puts the task back under way. It tells a final rejection apart only by the reason and the spent attempts. The CSP gateway's group line checks only "rejected", ranks it above every other case, and keeps it until something else closes the task.
- **Effect:** The CSP is told to redo work they cannot redo. The dead pickup can sit above urgent ones on the group line.
- **Risk to a solution:** Must not read a bare "rejected" as "resubmission possible". A change to resubmission rules must change the group line, the pickup detail and TAS's allowed actions together.

###### ISS-NBREC-93 · "Send back to Wiom" hidden on delegated pickups and on started pickups gone overdue · Medium · confirmed · 02-pickup-assignment
- **Symptom:** **The CSP app hides** "send back to Wiom" (report-unable) on a delegated pickup, and on a self-held pickup that was started and then went overdue. A self-held pickup never started keeps it, even past its deadline.
- **Cause:** The CSP app offers the option only for the display states pending and under way. The CSP gateway rewrites a delegated pickup to a delegated state, and a started self-held pickup to overdue once TAS's overdue timer fires. TAS itself allows report-unable from pending and under way, whoever holds the pickup.
- **Effect:** A CSP who cannot finish a delegated pickup must first move it back to self, which the app allows only while the pickup reads pending, under way or delegated (not started or in progress). Once the detail reads delegated overdue or overdue, the CSP app shows no change link, no report unable and, for a pickup a member holds, no main action; only the overflow "resolve" remains, which acknowledges and opens the scan. After that a delegated pickup reads delegated in progress and the change link returns (`inferred`). TAS itself allows naming and report unable in both states. Otherwise the pickup stays open until the loss path closes it, with the deduction that brings. The detail shows the overdue states only from TAS's overdue flag, which needs its scheduler, off by code default; so with the code default this hits mainly delegated pickups, and turning the scheduler on strands delegated overdue ones as well.
- **Risk to a solution:** Gate report unable and naming on TAS's allowed actions, not on the app's display state. Check every new display state against every action gate. A "what happens now" line for an overdue delegated pickup must not promise a take-back the app hides. Turning the scheduler on extends the gap to started self-held pickups and to delegated overdue ones.

###### ISS-NBREC-100 · Five places decide overdue · Medium · confirmed · 02-pickup-assignment
- **Symptom:** The CSP gets different overdue signals for one pickup. While TAS's scheduler is off, the pickup's status banner says pending or under way past the deadline, while its deadline row and the group line say overdue.
- **Cause:** Four places decide overdue. (1) The CSP gateway's group line: TAS's overdue flag, or the deadline passed. (2) The group card's rows: TAS's flag. (3) The status banner: the CSP gateway's display state, which turns overdue only from TAS's flag. (4) The deadline row: the CSP app compares the deadline with the phone's clock. TAS sets its flag only by timer, and the timer scheduler is off by code default, so the flag stays normal. (5) The gateway's single-card feed, which the Technician App reads, turns a card overdue once the deadline passes; the CSP app's grouped feed hides these cards while any pickup is open.
- **Effect:** The CSP gets mixed signals when deciding whether to act on a pickup or send it back. With the scheduler off, the banner never warns.
- **Risk to a solution:** A single owner of "overdue" needs CSP app changes as well as CSP gateway changes. Turning the scheduler on lets the banner show overdue, but also hides report-unable on started pickups (ISS-NBREC-93).

###### ISS-NBREC-108 · A rescue can leave the connection paused when no ISP renewal window is open · Medium · needs data · 05-pickup-called-off
- **Symptom:** A customer recharges while the connection is pending deactivation, and the pickup is called off. The connection can still land paused, not active. The customer who just paid then stays without service until the CSP does an ISP renewal.
- **Cause:** CAEO sends a rescue intent only when a customer recharge arrives while its copy of the connection reads pending deactivation. Connection Lifecycle OS then asks RV for the connection's open window. It falls back to its own stored window end when RV reports no open window or fails. RV's windows come from CSP ISP renewal confirmations and telemetry, not from the customer's recharge. With a window end in the future, Connection Lifecycle OS moves the connection to active and emits the activation event. Otherwise it moves the connection to paused, with pause reason `RESCUE`, a reset pause clock and a higher pause count, and emits only the rescue event. A code comment records that the paused branch keeps the earlier behaviour on purpose (`deliberate`).
- **Effect:** On a paused landing, CAEO moves the customer to blocked by supply (`CAEO_STATE_BLOCKED_BY_SUPPLY`). If customer entitlement remains, CAEO opens a reactive supply obligation for the CSP. So paused versus active turns on the CSP's ISP renewal window, not on the customer's recharge. The CSP gets ISP renewal work on a connection it was just told to collect the Netbox from. If the Netbox is already in CSP stock (ISS-NBREC-07), that work sits on a connection with no Netbox at the home (`inferred`). How often a rescue lands paused needs data. Rescue pauses also raise the pause count.
- **Risk to a solution:** Do not assume a rescued connection is active, or that every rescue emits the activation event; read the rescue event's target state. Do not count a `RESCUE` pause as a customer or expiry pause. A change to the window rule must keep the RV query and the stored fallback in step. The opposite failure is ISS-NBREC-242.

###### ISS-NBREC-110 · Pickup trigger and displayed grace period disagree · Medium · needs data · 01-pickup-raised
- **Symptom:** The customer can be told they are still in the grace period after the pickup has been raised. Or the customer is told the grace period has ended while no pickup comes until day 15.
- **Cause:** At each recharge, the customer backend schedules R15, which raises the pickup, at the end of the customer's plan plus a fixed 15 days. R11 moves R15 to now plus a fixed 4 days. The per-plan pickup-days value (`router_pickup_days_after_expiry`; fallback 15, **code default**) feeds only the grace period days and grace period status that the customer backend reports to the customer app. Changing it does not move R15. Intent unknown.
- **Effect:** For any plan whose value is not 15, the grace period the customer sees and the pickup date differ. A customer on a plan set to 30 days reads the grace period until day 30, but the pickup starts on day 15. Whether any prod plan differs from 15 needs prod plan data.
- **Risk to a solution:** Do not treat the per-plan value as the pickup trigger, or R15 as plan-configurable. A change to the grace period or pickup window must move R15's schedule, R11's reschedule and the per-plan value together. Check prod plan values before relying on either number.

###### ISS-NBREC-112 · A pickup correction that fails silently · Medium · confirmed · 06-csp-money
- **Symptom:** A Wiom Ops user confirms a Blocked pickup correction in Wiom Hub, but no pickup task appears. The Netbox sits awaiting recovery with no task, and nothing raises one again.
- **Cause:** On confirm, Asset Custody OS moves a lost or written-off Netbox to awaiting recovery. It emits the event TAS uses to create a pickup task, and asks its scheduler for one check after the correction window (scheduler flag on by code default; while off, the check runs only when someone reads the result). Its eligibility check reads a failed TAS lookup as "no task", so a correction can pass while a task exists. If TAS has no task when someone reads the result, Asset Custody OS reports "corrected but not raised" and only writes a warning log. A code comment says the case reaches support through a log alert; whether that alert exists is UNKNOWN. Nothing sends the event again. The correction cannot be confirmed a second time, because confirm acts only on a lost or written-off Netbox (`accidental`).
- **Effect:** **The Wiom Ops user sees** "Corrected, but pickup task not raised" when Wiom Hub reads the result, but has no action to raise the task. **Nothing tells** the CSP to collect the Netbox. If Asset Custody OS's 30-day sweep runs (ISS-NBREC-01), it moves the Netbox to lost (`NOT_RECOVERED_FROM_CUSTOMER`) with no pickup task ever raised. The loss then charges the CSP for a Netbox it was never asked to collect (`inferred`).
- **Risk to a solution:** Do not assume a confirmed correction always yields a pickup task, or that "corrected but not raised" reaches anyone. Asset Custody OS works it out on each read; it stores no such state. A solution built on Blocked pickup needs a real follow-up: send the event again, give the Wiom Ops team a task, or allow a second confirm.

###### ISS-NBREC-118 · "₹50 added to your wallet" is shown before the payout is decided, and is always ₹50 · Medium · confirmed · 06-csp-money
- **Symptom:** **The CSP sees** that a fixed ₹50 "has been added to your wallet" the moment the scan's recovery confirmation call returns. Compensation OS decides the payout later, and can pay nothing or a different amount.
- **Cause:** The CSP app opens the scan-success sheet on any answer from TAS's recovery confirmation route, through the CSP gateway, except a 403 or a 409 (ISS-NBREC-181). The amount is the task's display field (`commissionDisplay`) with a "₹50" fallback written in the app. The CSP gateway always sends that field empty for pickup tasks. A code comment calls the app's "₹50" a placeholder until the field is filled (`accidental`). Once the pickup detail has loaded, the same task already carries a second amount field. The CSP gateway fills it from Compensation OS's payout setting for the pre-visit reward line, and the sheet does not read it. That field is blank after TAS's deadline or when the task is not the CSP's to act on (ISS-NBREC-89, ISS-NBREC-199), and reads ₹50 when the gateway's fetch fails (ISS-NBREC-198). Compensation OS pays only within 30 days of the Netbox entering recovery (**code default**), but skips that check on this route, because Asset Custody OS sends no start time (ISS-NBREC-47). It pays an amount set from the environment (no code default; ₹50 in local config).
- **Effect:** A CSP whose scan TAS refused or never got is still told ₹50 was credited, and gets nothing (ISS-NBREC-181). A late scan is not refused for time on this route: Compensation OS's 30-day window decides nothing here, so a scan while the Netbox is still awaiting recovery pays (ISS-NBREC-47). If the set amount is not ₹50, every scan names the wrong amount, and the sheet disagrees with the pre-visit line, which shows the set amount. In the current task detail, the photo-approval message with the same "added to your wallet" wording opens only from a debug-build panel. The older pickup flow shows its own fixed ₹50 (ISS-NBREC-213).
- **Risk to a solution:** Do not treat the scan sheet as proof of a payout or of its amount. The truth is Compensation OS's credit and the wallet entry. An amount shown before the payout needs a real source and must read as expected, not credited. A source already exists: the pre-visit line's field, filled by the CSP gateway from Compensation OS. But it is the set rate, not Compensation OS's decision on this recovery: it ignores the 30-day window and the payout gates (ISS-NBREC-125), goes blank after TAS's deadline, and shows ₹50 during an outage (ISS-NBREC-198). A change to the payout amount must update or remove the app's fallback.

###### ISS-NBREC-124 · Top-up requests repeat on each collection date with a deadline that keeps moving · Medium · confirmed · 06-csp-money
- **Symptom:** a CSP whose Security Deposit can't cover a due gets a top-up push on every collection date. Each push shows a fresh deadline 14 days out, but the breach notice fires on the first deadline stored. A CSP with no wallet record gets the push every date and is never charged.
- **Cause:** in reconciliation, Payment Settlement OS sends the top-up request before it tries the deduction, whatever the outcome . Each request carries today plus 14 days (code default; no config key found ). Payment Settlement OS stores a deadline only when none exists, and checks the breach against the stored one . A failed all-or-nothing deposit charge moves the due to the next date, so the request repeats . With no wallet record it skips the deduction and stores no deadline . The CSP notification service puts each request's own deadline in the push . `accidental`: the stored and the sent deadlines are computed apart.
- **Effect:** the CSP is told a later deadline than the one Payment Settlement OS enforces, and gets a breach notice before the date last shown. Today the breach only sends a notice; no other service subscribes to it (`inferred` from the subscriber search).
- **Risk to a solution:** don't treat repeated pushes as new shortfalls, or show the push's own deadline as the enforced one. A timing fix must change both together.

###### ISS-NBREC-147 · Customer status reads grace period forever · Medium · confirmed · 05-pickup-called-off
- **Symptom:** After plan expiry, while the Netbox is still attached, the customer backend reports the customer as in the grace period (`GRACE`) for as long as that lasts. The status never moves on past the grace period. This holds when the customer has no customer SD order, a closed one, a just-created one, or one where the Netbox was picked up but no UPI ID was given.
- **Cause:** The customer backend computes the grace period end (plan expiry plus the Netbox-recovery days) but never reads it. Its check returns `GRACE` for any day after expiry, so the past-grace-period branch a code comment describes cannot run. No plan found, or any error, also returns `GRACE`. Intent: `accidental` (a value computed and never read; a comment marks a branch that cannot run).
- **Effect:** The customer app reads the grace period status as "may start a return" on the Manage page and through the return-page link, so both stay open with no end. The chat status line shows "internet inactive" for the grace period status and for the order-created value alike, so **the customer sees** the same chat status either way. Anything that keys on this status to tell the grace period from after it (messages, offers, a cut-off) never sees the grace period end.
- **Risk to a solution:** Do not treat this status as proof the customer is inside the grace period. A solution that needs "the grace period has ended" must compute it from plan expiry and the grace period length, or fix this check first. Fixing it would close the Manage-page return option and the return-page link for every attached customer past the grace period at once (`inferred`); recharge stays open, since the app also allows it on the order-created value.

###### ISS-NBREC-153 · Six of TAS's ten pickup events have no listener · Medium · confirmed · 02-pickup-assignment
- **Symptom:** **Nothing tells** the CSP, an Admin or the Technician by push when a pickup task is acknowledged, proof is submitted, photos are approved or rejected, or the task completes or fails. Nothing pushes when a deadline nears or passes either.
- **Cause:** TAS registers ten pickup events as a producer. In readable services only four have a listener: task created and task assigned (csp-notification-service), task cancelled and recovery confirmed (Asset Custody OS). Acknowledged, proof submitted, verification approved, verification rejected, completed and failed have none. TAS's urgent and overdue timers only update the task's attention marker and log; they publish no event. Intent: `intent unknown`.
- **Effect:** **The CSP learns** of a photo rejection only on opening the app, where the attention marker and the update history change. With few photo tries and a running deadline (TAS's pickup window: no code default, ISS-NBREC-237), a CSP who does not open the app loses time to resubmit. No downstream system reacts to a completed or failed pickup through these events.
- **Risk to a solution:** Do not design on these six events being acted on today. Custody changes come from recovery confirmed and task cancelled, not from completed. Adding a push needs a subscription, a handler and a role mapping in csp-notification-service; a deadline push also needs a new TAS event or a timer on the notification side. Subscriptions live in the routing registry, so an unmapped service could hold one (UNKNOWN; prod registry rows settle it).

###### ISS-NBREC-170 · Wiom Hub hides the fee waiver from the customers who need it most · Medium · needs data · 07-customer-refund
- **Symptom:** On a customer's detail in Wiom Hub, the whole customer SD refund panel, waiver action included, disappears when the refund total is zero or below. Those are the customers whose late fee and pickup charge have used up the whole deposit.
- **Cause:** Wiom Hub shows the panel only when the refund total is above zero. The customer profile service computes that total as deposit minus late fee minus pickup charge, with no floor. The late fee steps up with days since the order was created, from tiers in Polygon config rows; the code sets no cap.
- **Effect:** A Wiom Ops user cannot see or waive the late fee in Wiom Hub for exactly the customers it hurts most. The customer profile service's waiver still works when called directly. How many customers reach a zero total needs data.
- **Risk to a solution:** Must not gate a waiver or refund action on the refund total. Base it on the order's own state, and treat the total as possibly negative wherever it is used.

###### ISS-NBREC-171 · A customer pickup with no single live connection starts no CSP task · Medium · confirmed · 01-pickup-raised
- **Symptom:** When the customer backend raises a pickup for a customer with no active or paused connection, or with more than one, no TAS pickup starts. The legacy pickup record and the customer SD order go ahead.
- **Cause:** Connection Lifecycle OS's customer deactivation handler looks for the customer's active or paused connections. It throws if it finds none or more than one. The customer backend sends this request after it has queued the legacy pickup message; it catches the error and only logs it. Nothing retries.
- **Effect:** The customer sees a pickup under way on the legacy pickup record. **Nothing tells** the customer, or anyone, that no CSP was asked. No Netbox moves to awaiting recovery, so no CSP collects it, and the refund that waits on the legacy pickup record closing as picked does not come. With several connections, none of them deactivates. **Nobody** handles these cases: no queue, no alert.
- **Risk to a solution:** Must not assume a customer-raised pickup always reaches TAS. A fix must target the connection the Netbox sits on, not "the customer's one connection", and must surface a refused request.

###### ISS-NBREC-177 · Path B losses never show the deduction on the Netbox detail · Medium · confirmed · 06-csp-money
- **Symptom:** When a Netbox is lost because the pickup failed (report-unable or the 30-day loss sweep, Path B), the CSP app's Netbox detail never says a Security Deposit deduction is coming or has happened. Before and after the deduction it shows the same lost warning with no date or amount, and keeps offering the "mark found" reversal.
- **Cause:** The CSP app shows its deduction notice only for the lost reason `PICKUP_FAILED`, which nothing writes. Asset Custody OS writes `NOT_RECOVERED_FROM_CUSTOMER` for these losses. The CSP gateway looks for a deduction date only among Path A loss dues. It withdraws the reversal action only for a settled Path A loss, so for Path B the app always reads the loss as not yet settled.
- **Effect:** The CSP gets no Netbox-level notice of the ₹200 deduction. The CSP may try a reversal that Asset Custody OS refuses once the deduction has posted. The ₹200 warning before report-unable is the only notice (stage 3).
- **Risk to a solution:** Must not key deduction messages on `PICKUP_FAILED`. Key them on the reason Asset Custody OS writes, and read the Path B charge record for amount and date.

###### ISS-NBREC-182 · An open shifting task survives a customer recovery · Medium · confirmed · 01-pickup-raised
- **Symptom:** A CSP can hold an open shifting task and a pickup task for the same connection at once.
- **Cause:** Support Resolution OS closes a shifting request only when Connection Lifecycle OS emits *connection deactivated*. Connection Lifecycle OS emits that only when the connection leaves pending deactivation, at warehouse return or a later timeout, not when a pickup starts. Neither Support Resolution OS nor TAS's service-task module listens for *deactivation initiated*, the event a pickup start sends.
- **Effect:** The CSP gets two clashing jobs: move the service, and collect the Netbox. The shifting task's clock runs against a connection being closed (`inferred`). **Nobody** reconciles the two.
- **Risk to a solution:** Decide once which wins: close shifting when recovery starts, or hold the pickup while shifting is open. Either change touches Support Resolution OS's event subscriptions and TAS.

###### ISS-NBREC-184 · Handing Netboxes to a Wiom agent may be recorded as a third-party return · Medium · needs data · 08-after-recovery
- **Symptom:** **The CSP app tells** the CSP to hand Netboxes in awaiting hand-back to a visiting Wiom agent. Which return type that handover is recorded as is UNKNOWN.
- **Cause:** The warehouse inventory service has two return actions: returned by CSP and returned by RA. Asset Custody OS reads the RA return as a third-party return. For a third-party return of a Netbox that is not lost, Asset Custody OS flags an anomaly. It then closes the custody record's episode with a third-party closing trigger and a lost liability outcome. The caller that picks the return action sits outside the code read.
- **Effect:** If agent handovers take the RA action, a normal CSP return is flagged as an anomaly, and its custody episode closes as lost, not returned. Limits on recording who returned a Netbox: ISS-NBREC-13.
- **Risk to a solution:** Must not rely on the returner or the episode outcome for agent-collected Netboxes until data shows which action they take. If they take the RA action, these are corrupted custody records.

###### ISS-NBREC-194 · The gateway's exit block on Netbox orders never fires · Medium · confirmed · 08-after-recovery
- **Symptom:** A CSP in an active exit can still order Netboxes through the CSP gateway.
- **Cause:** The CSP gateway blocks an order when Exit OS reports the exit state as "ACTIVE". Exit OS returns the stage name (`S1` to `S5`) or "NONE", never "ACTIVE". On any error the gateway gets an empty answer and lets the order through. Asset Custody OS's own order checks (the ordering switch, enforcement, an open order, a pending receipt) include no exit check. The gateway computes the same "is exiting" flag for the Netbox home view and never uses it. Intent: `accidental` (a comparison against a value the sender never returns).
- **Effect:** Netboxes ordered during an exit join the CSP's stock and, at offboarding, the exit fan-out and write-off (ISS-NBREC-188). Workaround: Wiom Ops can turn device ordering off for one CSP with the ordering switch Payment Settlement holds.
- **Risk to a solution:** Do not reuse this comparison as an exit guard. A fix must match Exit OS's stage values and fail closed when Exit OS cannot be reached.

###### ISS-NBREC-196 · Ending a connection mid-swap leaves the pickup naming the removed Netbox · Medium · confirmed · 01-pickup-raised
- **Symptom:** If a connection's deactivation starts while a Netbox swap waits for confirmation, the pickup task names the Netbox just taken out, not the one now at the home.
- **Cause:** Asset Custody OS's swap saga asks the router service to swap the Netbox first. It then waits as provisional for up to the swap exhaust cap (a deploy setting with no code default) before it moves custody. When a deactivation arrives in that window, Asset Custody OS fails the swap, then starts Netbox recovery on the Netbox still bound: the old one. Failing a swap neither undoes the router-side swap nor moves custody. Support Resolution keeps the service task open on swap failed. Intent: `deliberate` for failing the swap (a code comment: never commit a swap onto a dead connection); `intent unknown` for leaving the physical swap in place.
- **Effect:** The pickup asks for the old Netbox, which the CSP or Technician already holds. Scanning it completes the pickup and earns the CSP payout (`inferred`). In custody, the Netbox at the home stays in CSP stock with no pickup. Reach is narrow: only deactivations inside the 20-minute window.
- **Risk to a solution:** Do not assume the pickup's named Netbox is at the home when a failed swap exists for the connection. A fix must either commit or reverse the custody move when it fails a swap after the router-side swap.

###### ISS-NBREC-203 · After a photo rejection the CSP app offers only more photos from the task · Medium · confirmed · 04-photo-review
- **Symptom:** After a photo rejection with tries left, the task's start-work action takes the CSP to photos, never to the scan. After the final rejection, the CSP app blocks start-work entirely, scan included.
- **Cause:** The CSP app picks the route from the task's reason code. A retry rejection (`VERIFICATION_REJECTED_RETRY`) goes to photos; every other code goes to the scan. The app's "tries used up" guard stops start-work before any route. TAS still accepts a Netbox recovery confirmation from the under-way state a rejection returns the task to, and a scan uses no photo try. Intent: `deliberate` for blocking photos once tries are spent (a code comment cites the guardrail); `intent unknown` for sending a retry to photos only.
- **Effect:** A CSP who holds the Netbox and could prove it by a scan is pushed into more photo tries, toward the final-rejection dead end (ISS-NBREC-03) and the ₹200 charge paths after it. Workarounds exist in code: the Netbox-tab custody scan, and the Connections view's older pickup flow (ISS-NBREC-44). Whether CSPs find them is UNKNOWN.
- **Risk to a solution:** Do not assume a rejected task can fall back to the scan from the task itself. Re-offering the scan means changing the app's route rule and its tries-used guard together, and needs an app release.

###### ISS-NBREC-204 · The scan's label-text check can reject the right Netbox · Medium · needs data · 03-field-recovery
- **Symptom:** A CSP or Technician pointing the camera at the right Netbox's barcode can get no match, and falls back to photos.
- **Cause:** The CSP app and the Technician App accept a matched barcode only if the same frame's text holds at least 25% of 27 label words, so 7. The text reader reads Latin script only, so the 9 Hindi words never count. That leaves 7 of 18 Latin entries that must be legible with the barcode. The apps accept the barcode without text only when the text reader itself errors. Intent: `deliberate` for the check (a code comment calls it anti-fraud against paper or screen copies); `accidental` for Hindi words that can never match.
- **Effect:** Genuine Netbox recoveries move off the instant scan path, which earns the CSP payout at once, into photo review with its delays, rejections and try cap (ISS-NBREC-03, ISS-NBREC-203). How often depends on the label and the phone camera. TAS's scan-attempt log can settle it for CSP-app scans: the main door files these as id not found, but the barcode-text field marks the text-check failure, and each line carries app version and phone model.
- **Risk to a solution:** Do not read repeated scan failures as proof the CSP lacks the Netbox, or as only a guidance problem. Tightening the check worsens this issue; loosening it weakens the guard against fakes (ISS-NBREC-42). A design must weigh both.

###### ISS-NBREC-207 · Turning the TAS scheduler on gives no urgent or overdue badge to pickups already open · Medium · confirmed · 02-pickup-assignment
- **Symptom:** If someone sets TAS's scheduler flag to on (it is off by code default), only pickup tasks created afterwards can ever turn urgent or overdue in TAS, and only if their timers reach TAS's pickup timer handler (ISS-NBREC-247). Pickup tasks already open stay normal for good, and their photo reviews never time out.
- **Cause:** TAS arms the urgent and overdue timers once, when it creates the pickup task, for a fixed number of hours after creation. It arms the photo-review timeout once, when the photo is sent. While the flag is off, arming only writes a log line. Nothing arms the timers later: no reconcile, backfill or sweep. A config comment says to turn the flag on once the dispatcher and role exist (`deliberate` rollout gate).
- **Effect:** Turning the scheduler on escalates none of the backlog. TAS's badge and attention log undercount urgent and overdue pickups. Asset Custody OS's 30-day sweep does the opposite: it acts on every overdue Netbox at once (ISS-NBREC-01).
- **Risk to a solution:** A design that turns the scheduler on for badges, reminders or escalation needs its own backfill for open pickup tasks. It also needs a timer target that reaches TAS's pickup timer handler (ISS-NBREC-247). Do not read TAS's normal badge as "not overdue" for a pickup task created while the flag was off; compare the deadline with the current time.

###### ISS-NBREC-209 · A Technician's scan recovery leaves no real image and no scan-attempt record · Medium · confirmed · 03-field-recovery
- **Symptom:** After a Technician's scan confirms a recovery, no server record holds a picture of the Netbox, and TAS holds no record of any scan attempt, matched or failed.
- **Cause:** On a match, the Technician App captures no camera frame. It uploads a blank 1×1 image as the proof (ISS-NBREC-41). Unlike the CSP app, it never sends scan attempts to TAS's scan-attempt log. Intent unknown.
- **Effect:** Wiom Ops cannot check a disputed Technician recovery against an image, and nobody can measure the Technician's scan accuracy from server data. The Technician App's own analytics fire only on a match, so they cannot measure it either.
- **Risk to a solution:** A fix that keeps the frame the CSP app already captures does not reach the Technician App; it needs new capture code and an app release. Any fraud check or scan-quality measure built on TAS's scan log covers CSP-app scans only.

###### ISS-NBREC-211 · Start or assign can be blocked by an acknowledgement that has already happened · Medium · confirmed · 03-field-recovery
- **Symptom:** **The CSP sees** "acknowledgement failed, try again" on every start tap, or "assign failed" on assign, for a pickup task that a teammate or an earlier tap already acknowledged. Retrying never helps until the CSP reopens the pickup.
- **Cause:** Before start or assign, the CSP app decides whether to acknowledge from the copy of the pickup task it holds, not from TAS. If that copy still shows pending, the CSP app asks TAS to acknowledge. TAS refuses an acknowledgement for any pickup task that is not pending. On failure, the CSP app shows the error and refetches nothing. Triggers: the detail was opened before a teammate started, an earlier acknowledgement's response was lost, or the detail failed to load. Intent unknown.
- **Effect:** The CSP cannot start or delegate a pickup it is entitled to work, with no reason given. Delay can push the pickup task toward its deadline and a loss charge.
- **Risk to a solution:** Any new action that acknowledges first inherits this. Decide from TAS's current state, or treat "already acknowledged" as success. ISS-NBREC-99 covers the photo-review states; ISS-NBREC-235 covers what the CSP app shows after a failed assign.

###### ISS-NBREC-214 · A stale legacy pickup record closed on replacement reads as a retained customer · Medium · confirmed · 01-pickup-raised
- **Symptom:** When a new pickup request arrives for a Netbox whose open legacy pickup record is over 50 days old, the legacy tickets service closes the old record as customer retained (`RECOVERED`). It adds the comment `ticket marked closed by customer_recharged key` and moves the Kapture copy to closed. Nobody recharged and nothing was collected.
- **Cause:** The 50-day check (**code default**, hard-coded) calls the generic close routine built for the recharge case. That routine always writes the recharge comment and pushes it with a closed status to Kapture. When the record sat with a CSP, it also tells the legacy task side to mark the CSP's task resolved with a score. Nothing goes to the customer backend, so no refund or customer state change follows. Intent unknown.
- **Effect:** Wiom CX users see a closed "recharged" record for an abandoned pickup. Counts of retained customers from legacy pickup records include these. What the resolved-with-score message does is UNKNOWN, since the legacy task side is not readable; a CSP may get credit for a pickup that never happened (`inferred`).
- **Risk to a solution:** Must not treat customer retained, the recharge comment or Kapture's closed status on a legacy pickup record as proof of a recharge or a collection. Sibling: ISS-NBREC-28.

###### ISS-NBREC-218 · A confirmed recovery records which CSP, never which member · Medium · confirmed · 03-field-recovery
- **Symptom:** Once a pickup task is confirmed recovered, no server record shows whether the owner, an Admin or a Technician collected and scanned the Netbox, or which member.
- **Cause:** TAS's recovery-confirmed command takes the CSP from the request path and an optional proof reference. It reads no member. TAS's task update, its recovery-confirmed event, Asset Custody OS's audit row and the payout all name only the CSP. The only member trace is each app's analytics identity on its recovery event. The Technician App fires that event when the photo flow returns, whether or not TAS accepted it. Intent unknown.
- **Effect:** Neither Wiom CX, Wiom Ops nor the CSP owner can tie a recovery, or a disputed one, to a member from server data.
- **Risk to a solution:** Member-level credit, payout splits or accountability cannot rest on existing records; the actor must be captured at the confirmation command. Do not use the timeline's actor (builder note ISS-NBREC-220) or the Technician's analytics event as proof. Siblings: ISS-NBREC-113, ISS-NBREC-210.

###### ISS-NBREC-225 · The task scan and the custody scan apply different acceptance rules to the same barcode · Medium · confirmed · 03-field-recovery
- **Symptom:** The CSP app's task scan rejects a matching barcode unless the frame also shows 7 of 27 label words (25%, **code default**). The Netbox-tab custody scan accepts the same barcode with no text check.
- **Cause:** The task scanner's code comment calls the text check anti-fraud against paper or screen copies. The custody scanner's comment rejects that view: gating barcodes dropped genuine Netboxes silently, and no threshold over sticker text can tell a real device from a photocopy of its label. The custody scanner checks text only for an id read from the printing. The custody comment names a different anti-fraud control: the frame captured at the read, kept with the record for server-side review. Asset Custody OS stores that frame's link on its audit row when the custody scan confirms a recovery. The upload is best effort: a failed upload sends no link and the confirmation goes ahead, and the CSP app does not check the storage reply. The two comments record opposite decisions (`deliberate`, each side).
- **Effect:** A CSP failing the task scan can close the same recovering Netbox's pickup task from the Netbox tab. A fraud rule built on the task-scan check is bypassed there.
- **Risk to a solution:** Neither rule is settled policy. Tightening the task scan worsens genuine rejections (ISS-NBREC-204); loosening it widens fake acceptance (ISS-NBREC-42). A design must pick one rule for both scanners.

###### ISS-NBREC-231 · Never-installed connections sit forever in the CSP's "closing" list, promising a pickup · Medium · confirmed · 01-pickup-raised, 08-after-recovery
- **Symptom:** **The CSP sees** connections that were never installed in its closing list, under a line saying their Netbox must be picked up. No pickup task ever comes, and the rows never leave.
- **Cause:** Connection Lifecycle OS also moves connections to pending deactivation before install. Three routes do this: a customer booking cancel (`USER_CANCELLATION`), install retry exhaustion (`RETRY_EXHAUSTION`), and the exit fan-out, which covers the exiting CSP's requested and pending-install connections. The CSP stays attached, and the closing list selects only by CSP and state. With no deployed Netbox, Asset Custody OS raises no pickup, which is right. These reasons cannot be rescued and nothing finalises them (ISS-NBREC-07), so the rows stay. Intent unknown.
- **Effect:** The CSP is shown pickups that will never exist, mixed in with real ones. Any count of "pending deactivation with no pickup task" is inflated by cancelled bookings and failed installs.
- **Risk to a solution:** Do not read every no-task pending deactivation as a dropped pickup start (ISS-NBREC-08); split it by previous state and deactivation reason first. A fix that routes every no-task case to the Wiom Ops team would queue every cancelled booking. Cheaper options: label or exclude never-installed rows, or finalise them.

###### ISS-NBREC-240 · A rejection after verifier approval reopens the task and loses its reason · Medium · needs data · 04-photo-review
- **Symptom:** A pickup whose photo the verifier approved can come back as rejected. **The CSP sees** no rejection reason, or an older attempt's reason.
- **Cause:** Before acting on a verifier verdict, TAS checks only that the task is under review. Approval leaves the task under review (ISS-NBREC-02) and marks the attempt's record approved. A later rejection from the verifier (a second verdict, or a late one for an earlier attempt) passes the check. TAS moves the task back to under way, but finds no attempt awaiting a verdict, so it writes the reason nowhere in its records; only the rejection event carries it. The CSP's view reads the reason from the latest rejected attempt. A Wiom Ops override cannot cause this, since it needs a pending verdict. Intent unknown.
- **Effect:** A CSP already approved is asked to redo the photo, with no reason or a stale one. With attempts spent, the task becomes a final rejection (ISS-NBREC-03). Whether the verifier ever sends a second or late verdict needs data.
- **Risk to a solution:** Do not treat verifier approval as final in TAS. A fix that completes the task on approval (ISS-NBREC-02) also closes this door. A fix that keeps approval advisory must refuse a verdict that matches no pending attempt.

###### ISS-NBREC-241 · A customer cancel closes cash collection records with no payment · Medium · confirmed · 05-pickup-called-off
- **Symptom:** When a customer with an active plan cancels a pickup, the legacy tickets service also closes any open cash collection record for the same Netbox. No cash was taken and no recharge happened.
- **Cause:** The customer backend's cancel sends the legacy tickets service the close key it sends after a recharge (`CUSTOMER_RECHARGED_V2`); a code comment records the reuse. The legacy tickets service's handler for that key closes every open pickup record and cash collection record for the Netbox, and removes their Kapture tasks. It does not know why the message came. Intent unknown for the cash collection side.
- **Effect:** A cash collection the CSP or the Wiom CX team was working on disappears with no money in. **Nothing tells** them why. How often a cancel meets an open cash collection record needs data.
- **Risk to a solution:** Any solution that reuses this close key (for a cancel, a rescue or a correction) also closes cash collection records. A cancel-only close needs its own key that touches only the pickup record.

###### ISS-NBREC-244 · A corrected UPI ID on a failed or processing refund order is dropped while the API reports success · Medium · confirmed · 07-customer-refund
- **Symptom:** A customer who sends a new UPI ID for a customer SD refund that failed, or is processing, is told the order was updated. The order keeps the old UPI ID.
- **Cause:** The customer profile service first tries an update that accepts only orders created (`CREATED`) or waiting for UPI. Any other open order falls through to the create path. That path finds the order, writes a UPI ID only if the order has none, and the endpoint answers "Order updated successfully". Separately, the payments service keys each payout on the order id; a code comment calls it the payout's idempotency key. So a second payout for the same order returns the first one's result, even with a new UPI ID.
- **Effect:** A customer whose refund failed on a wrong UPI ID cannot correct it, and is told they did. The refund stays unpaid. The Wiom CX team takes the follow-up, with no record of the attempt.
- **Risk to a solution:** A retry design must let a failed order take a new UPI ID and start a fresh payout, not replay the old one (ISS-NBREC-25). Do not treat the endpoint's success reply as proof that the UPI ID changed. See also ISS-NBREC-24.

###### ISS-NBREC-247 · Pickup timers go to install's timer target and may never reach TAS's pickup timer handler · Medium · suspected · 02-pickup-assignment, 04-photo-review
- **Symptom:** If someone turns TAS's scheduler flag on, pickup urgent, overdue and photo-verdict timers may still never act. Pickups would get no badge, and photos would never time out, just as today.
- **Cause:** TAS arms every pickup timer through install's shared scheduler wrapper. That wrapper sends each timer to one target, `AWS_SCHEDULER_API_DESTINATION_ARN`, and install's own reminders use the same target. Code comments say this target posts to install's reminder route. That route refuses any body without a connection id and a reminder type. A pickup timer carries only the pickup task id and the timer kind. TAS's pickup timer handler is a separate route, and it is not on TAS's open callback list, where install's and restore's callback routes are. Restore and recharge each have a target of their own; pickup has none. The config comments call the target a dispatcher Lambda. Its routing is set outside the repo, so where it sends a pickup timer is UNKNOWN. Intent unknown: the pickup scheduler's comment calls install's wrapper a generic utility and names no target.
- **Effect:** Turning the flag on may change nothing for pickups. If the target posts to install's reminder route, TAS refuses each pickup timer and writes only a log line, and **nobody** is told (`inferred`). Timer logs from a run with the flag on can show whether pickup timers arrive.
- **Risk to a solution:** A design that turns the TAS scheduler on for pickup badges, reminders or photo timeouts must also give pickup timers a target that reaches TAS's pickup timer handler, and must check that they arrive. Do not count an armed pickup timer as one that fires.

##### Low

| ID | Stage | Issue | Status |
|---|---|---|---|
| ISS-NBREC-39 | 03-field-recovery | When a CSP reports it cannot complete a pickup, TAS keeps the free-text note but writes the chosen reason code only to a log line; both apps also send it to analytics (with the task id), a second place to count them. TAS's cancellation event carries only "CSP reported unable" and the note. Refused, unreachable, wrong-address and damaged cases cannot be told apart from server records, and nothing on the server varies by reason. | confirmed |
| ISS-NBREC-42 | 03-field-recovery | Against fakes, the on-site scan's text check is weak. The CSP app and the Technician App accept a matched Netbox id when 7 of 27 expected words also show; 9 of those are Hindi words that the default Latin text reader cannot read (`inferred`). When text reading errors after a barcode match, both apps skip the check and accept. The CSP can rescan without limit. The custody scan has no text check on barcodes (ISS-NBREC-225). The opposite failure, real Netboxes rejected, is ISS-NBREC-204; tightening one worsens the other. | confirmed |
| ISS-NBREC-49 | 06-csp-money | A blocked-pickup correction records the Netbox as moving from lost or written off to deployed, in Asset Custody OS's audit trail and in its state-change event, while Asset Custody OS saves it as awaiting recovery. Visibility OS's Wiom Ops view of the CSP's Netboxes shows deployed. `deliberate` (a code comment: deployed is never saved; the correction's result lookup finds it by that audit row). A solution that reads custody events to spot recoveries will miss these. | confirmed |
| ISS-NBREC-53 | 06-csp-money | The non-recovery amount shown to the CSP and the ₹200 charged come from two unlinked settings: the shown amount is an Asset Custody OS deploy setting with no code default, and Compensation OS's code default sets the charged one. Changing one leaves the other. | confirmed |
| ISS-NBREC-56 | 06-csp-money | Asset Custody OS ranks a CSP's free (no carry fee) Netboxes by receipt date, but starts a recovered Netbox's carry-fee clock on the day it came back. A recovered Netbox keeps its old receipt date, so it ranks oldest and is the first pushed out of the free set. `deliberate` (a code comment: a returned Netbox must not push out one the CSP never installed). It weakens the CSP's reason to recover. Another comment says the rank and the fee clock can never disagree; for a recovered Netbox they do. | confirmed |
| ISS-NBREC-58 | 06-csp-money | Code sets no default for the CSP payout for a Netbox recovery or the carry-fee rate. Compensation OS reads both from run-time settings with no repo value and does not start if either is missing. The TAS-side equivalent is ISS-NBREC-237. | needs data |
| ISS-NBREC-76 | 08-after-recovery | Whether the legacy pickup chain still runs past its first step is unknown. The customer backend still queues the legacy record, the legacy tickets service still opens it for the CSP, and live code reads it (customer state, the cancel check). The later steps cannot be read: the legacy task service is not in any readable repo, `partner-slot`'s create endpoint has no caller in readable code, and the inventory system's pickup feed comes from the same unreadable source. If the chain is dead, Wiom Hub's older pickup screen (ISS-NBREC-77) and the legacy "picked" close are dead too; if it is live, ISS-NBREC-75 and ISS-NBREC-77 apply in full. | needs data |
| ISS-NBREC-90 | 02-pickup-assignment | On the CSP app's home feed, the CSP gateway's group line counts a CSP's own not-started pickups as needing assignment. TAS stores no member for a self-held pickup, so the CSP gateway cannot tell self-held from never assigned; a pickup taken back from a team member looks the same. A real "unassigned" state needs TAS and the group line changed together. | confirmed |
| ISS-NBREC-92 | 03-field-recovery | When Asset Custody OS declares a Netbox lost and TAS closes the pickup as failed (`FAILED`), the CSP app has no failed outcome for the pickup. **Nothing tells** the CSP on the pickup that it failed, or that a Security Deposit deduction may follow; the pickup still offers start and assign actions that TAS refuses. | confirmed |
| ISS-NBREC-94 | 02-pickup-assignment | Wiom Hub's pickup-task list lets the Wiom Ops team filter by under way, completed, failed and cancelled, but not by pending or under review, though the CSP gateway accepts those states. The Wiom Ops team cannot pull the pickups a CSP has never acknowledged. | confirmed |
| ISS-NBREC-95 | 07-customer-refund | On a customer's detail in Wiom Hub, the customer SD order panel lets a Wiom Ops user only waive the late fee and send a UPI reminder. It has no action to raise a pickup, retry a failed payout or correct a payment detail; only raising a blocked pickup exists, on Wiom Hub's pickup-task list. | confirmed |
| ISS-NBREC-96 | 02-pickup-assignment | TAS sets a pickup's deadline from when the Netbox entered awaiting recovery (the recovery window), but starts its urgent and overdue timers when TAS creates the task. All three have no code default: TAS's config binds them to env keys with no fallback, so the Java field values (7 days, 120 h, 168 h) never apply (ISS-NBREC-237). Any lag between the two starts, or set values that differ, makes the deadline and TAS's overdue flag disagree. | confirmed |
| ISS-NBREC-101 | 02-pickup-assignment | A delegated pickup never shows as overdue on its own row while TAS's timers are off. To delegate a not-started pickup, the CSP app first acknowledges it, so TAS moves it to under way, then assigns the Technician. The CSP gateway maps every under-way pickup held by a Technician to delegated in progress and ignores overdue; its delegated-overdue state needs a not-started pickup. The CSP app tints a row only from TAS's own overdue mark, which TAS's timers set, and those are off by code default. The group line still counts the same pickup as delegated and overdue from the deadline. So the CSP has no per-row cue to chase the Technician; only the detail's deadline pill turns red (ISS-NBREC-226). | confirmed |
| ISS-NBREC-103 | 04-photo-review | Approved pickups are still counted as "being verified" until a recovery is confirmed. Approval leaves the TAS task under review (`VERIFICATION_PENDING`); TAS completes it only when Asset Custody OS confirms a recovery or a Wiom Ops user overrides. The CSP gateway's group line puts every task under review in the "being verified" count without checking the review result, though its own comment says an approved proof belongs in no count. **The CSP is told** the check is still running when it has passed, and is not told it now owes a scan or warehouse return. Sibling of ISS-NBREC-02 and ISS-NBREC-234. | confirmed |
| ISS-NBREC-104 | 03-field-recovery | "Start pickup" asks whether the Netbox is already back in hand, but only on the primary button. A self-held CSP who taps it is asked "did you bring back the Netbox?"; "no" only closes the question, and "yes" acknowledges the task in TAS and opens the scan. Delegating, or choosing "myself", acknowledges without asking. So TAS's acknowledged time means the Netbox was in hand on one path and the delegation time on the others. Do not read it as the time the CSP set out. | confirmed |
| ISS-NBREC-106 | 02-pickup-assignment | A Technician removed from a pickup is never told, and the task just vanishes from their feed. TAS's assignment event names only the new holder, never the previous one. The CSP notification service drops every assignment event that does not name a Technician, so a move back to the CSP sends nothing; a move from one Technician to another tells only the new one. The CSP gateway shows a Technician only tasks they hold and refuses the old task's detail. A removed Technician may still travel to the home or keep the Netbox. | confirmed |
| ISS-NBREC-107 | 04-photo-review | Photo proof carries no location and no working OCR flag, so fraud checks on it are impossible. The CSP app's location capture has no production caller; a code comment forbids wiring device GPS until a product and consent decision (`deliberate`). The app tracks whether OCR matched but never sends it, because the submit call has no such field, so TAS stores false on every photo proof and passes false to the reviewer (`accidental`). | confirmed |
| ISS-NBREC-109 | 02-pickup-assignment | The reason a connection was deactivated never reaches the pickup task, so all pickups look alike. Connection Lifecycle OS sends Asset Custody OS the reason, source and holds. Asset Custody OS reads none of them, stores none, and sends TAS only ids, the start time and the ₹200 display. So TAS cannot tell a self-drop request, an R15 lapse and a CSP exit apart. A rule that varies a pickup by cause needs the reason added to that event, stored by Asset Custody OS (Blocked pickup re-sends the event with no reason in hand), and read by TAS. | confirmed |
| ISS-NBREC-113 | 03-field-recovery | A report-unable loss records no actor, so who marked it is blank. When TAS cancels a task as `CSP_REPORTED_UNABLE`, Asset Custody OS moves the Netbox to lost but never sets the lost actor. Every other path into lost does. The 30-day sweep writes the same lost reason with actor `SYSTEM`. So **the Wiom Ops user sees** a blank "marked by" in Wiom Hub's asset ledger, and cannot tell from it whether the CSP reported the loss or the sweep caused it. Asset Custody OS's audit row still records "csp". | confirmed |
| ISS-NBREC-115 | 06-csp-money | One recovery spell earns one payout: every payout route leaves awaiting recovery in one version-locked step, Compensation OS listens only to Asset Custody OS's confirmation, and Asset Custody OS refuses TAS's later echo. The guard is Asset Custody OS's state check; Compensation OS itself de-duplicates only per event. A Netbox that re-enters recovery (a rescue then a new deactivation, or a Blocked pickup correction) earns again on its next recovery. Whether that is intended is unknown; no recovery-spell id exists to key on. | confirmed |
| ISS-NBREC-117 | 06-csp-money | Warehouse-return payouts send no notification. Compensation OS pays the ₹50 for a Netbox returned to the warehouse with credit type `RECOVERY_RETURN`. The CSP notification service drops every recovery payout except `RECOVERY_PICKUP`, so it sends neither the payout push nor the wallet-credit event. **Nothing tells** the CSP it was paid; only the wallet shows it. A code comment cites a rule for the filter (`deliberate`). | confirmed |
| ISS-NBREC-120 | 06-csp-money | Non-repairable damage would be charged the flat ₹200 instead of an age-based amount (unreachable). Compensation OS prices non-repairable damage from the same value as the ₹200 non-recovery charge (**code default**) and exempts it from the age-band cap. So a change to the ₹200 charge also changes this one. No reachable code calls the damage classification today (ISS-NBREC-163). | confirmed |
| ISS-NBREC-122 | 08-after-recovery | The write-off sweep can never fire while the retrieval-timeout window is shorter. Asset Custody OS has two sweeps over Netboxes awaiting retrieval, keyed on the same start date: one moves them to lost (`RETRIEVAL_TIMEOUT`), the other to written off. If the lost window is shorter, the lost sweep always wins, and lost Netboxes are priced while a write-off moves no money. Neither window has a code default. Write-off on CSP exit still works. | confirmed |
| ISS-NBREC-123 | 08-after-recovery | Asset Custody OS prices a write-off and, when the CSP scans the Netbox back, reports that amount as cleared. Payment Settlement OS books a write-off at ₹0 and never charges it (`deliberate`: a code comment says no real charge exists to reverse). The CSP is told no money was taken, which matches. Any reader that takes Asset Custody OS's write-off amount as money owed or collected is wrong. The found-after-loss refund lookup is ISS-NBREC-16.  | confirmed |
| ISS-NBREC-126 | 06-csp-money | Compensation OS pays the ₹50 Netbox-recovery payout only when Asset Custody OS confirms a Netbox out of awaiting recovery: a CSP scan, a completed pickup, or a warehouse return from that state. A Netbox found after it went lost, returned to the warehouse from lost, or taken back from a live home earns nothing; the CSP only gets any loss charge back. A rescue keeps the Netbox at the home and pays nothing. `intent unknown`.  | confirmed |
| ISS-NBREC-127 | 06-csp-money | Tax withholding on the ₹50 recovery credit depends on two remote flags (register on credit, withholding batch). Both are off by code default. A code comment records them as a `deliberate` rollout gate. Withdrawn 2026-10-14: the live value of a remote flag is out of scope (rule (4)). | withdrawn |
| ISS-NBREC-129 | 06-csp-money | When Connection Lifecycle OS can't supply a CSP's free-holding allowance and Asset Custody OS holds none, Asset Custody OS leaves that CSP's idle Netboxes uncharged and un-notified, retrying daily, until each passes the age limit (remote flag). Only a warning log records it. `deliberate`: a code comment says both wrong answers can't be undone. | confirmed |
| ISS-NBREC-131 | 06-csp-money | When a CSP scans back a lost Netbox whose charge was collected, the CSP sees a penalty reversal with its amount and pocket, but no date. Asset Custody OS reads a credit date that Payment Settlement OS never sends, so the field is always empty, and no CSP app screen reads it. `accidental`.  | confirmed |
| ISS-NBREC-133 | 03-field-recovery | After a CSP takes a Netbox back from a live home, the CSP app shows it in the CSP's stock with a return option. Asset Custody OS has already put it into a return that nobody can cancel. The CSP app's entry to this flow is removed in code, so no CSP reaches it today.  | confirmed |
| ISS-NBREC-134 | 08-after-recovery | Asset Custody OS emits *Netbox return requested* on 3 of the 9 code paths that put a Netbox into awaiting retrieval (`RETRIEVAL_PENDING`), and no service subscribes to it. Nothing tells a warehouse or logistics provider that a Netbox needs collecting. Who schedules the collection is UNKNOWN.  | confirmed |
| ISS-NBREC-137 | 07-customer-refund | Wiom Hub limits a Wiom CX user to one "add your UPI ID" reminder per customer per 12 hours, but only in that browser's storage. The customer profile service sends a reminder on every call while the UPI ID is missing. Another Wiom CX user, browser or a cleared storage can resend at once, so the customer can get repeat reminders.  | confirmed |
| ISS-NBREC-144 | 07-customer-refund | A customer SD refund's own payment record and its result event state the wrong amount. payments-service stores a refund payout's amount in whole rupees, but its event builder treats that value as paise and divides by 100, so a ₹450 refund is reported as 4.50. Razorpay gets the right amount. The customer backend reads only the result and the order id, so no money moves wrongly today. Any solution that measures or reconciles refunds paid must use the customer SD order's refund amount or Razorpay's record, not payments-service's amount. | confirmed |
| ISS-NBREC-145 | 07-customer-refund | Three customer messages, sent when the customer SD order is created, when the late fee steps up and when the customer chooses self-drop, carry the current late-fee step's end date in the slot meant for the next step's date. The customer profile service computes the right next date and never uses it. Whether a live message template shows this value is UNKNOWN (templates sit outside code); if one does, **the customer is told** the wrong date for the next late-fee step. | confirmed |
| ISS-NBREC-146 | 07-customer-refund | The UPI ID here is the customer's refund destination, not a CSP's. The customer profile service accepts any UPI ID that contains "@" and is 5–100 characters long, and never checks it with the payment provider. payments-service checks only that it is not blank. Only the customer app's UPI step checks it, and saves it only on a valid result. A code comment says the check is stubbed in one environment; which one runs is out of scope (rule (4)). Any new way to collect or change the refund UPI ID must add the same check, or a bad ID reaches the refund payout and fails there. | confirmed |
| ISS-NBREC-148 | 07-customer-refund | When the customer backend opens a customer SD order itself, it sends the CSP's mobile under a field name the customer profile service does not read, so the value is dropped. The customer profile service looks up the CSP itself and uses the sent value only when its own lookup returns nothing. In that case the order has no CSP mobile, and **the customer's** self-drop message and refund details carry no number to call. Separately, the customer backend expects a true/false reply but gets an object, so its "failed to create" log does not show whether the order exists (`inferred`; no decode was run). | confirmed |
| ISS-NBREC-149 | 01-pickup-raised | Ways into the return flow other than the Manage page skip its checks. The Manage page offers a return only with a nonzero customer SD and status active or grace period. The return-page link checks status and that no pickup is open, but not the customer SD. Chat prompts open the return choice, the pickup summary and the UPI step with no checks. The customer profile service does not refuse a zero customer SD, and raises the pickup before it reads the customer SD. So a customer with no customer SD can start a pickup and a zero-value customer SD order (`inferred` from the arithmetic). A chat "don't return" reply only starts a chat message flow; nothing in the backend stops the lapse or the pickup. When the chat bot shows these prompts is set outside code (UNKNOWN). | confirmed |
| ISS-NBREC-150 | 01-pickup-raised | The customer backend listens for the legacy tickets service's pickup-created message, and re-runs its whole pickup routine for any pickup in it. That sends another legacy pickup request and another deactivation request with a fresh event id. Nothing checks for an open pickup, or for a message the customer backend caused itself. The producer (`ticket-service-java`) is not readable, so whether it fires for pickups the customer backend raised is UNKNOWN. Connection Lifecycle OS refuses a repeat while the connection is already pending deactivation, but a late or redelivered message after the customer cancelled the return could deactivate the connection again (`inferred`). | needs data |
| ISS-NBREC-151 | 02-pickup-assignment | csp-notification-service picks push recipients from a set event-to-role list in its config. The new-pickup push and the Security Deposit loss-deduction push reach the CSP and Admins with manager plus or manager roles. The recovery CSP payout, the wallet loss deduction, the Security Deposit top-up and minimum-breach pushes and the carry-fee push reach only the CSP and manager-plus Admins. A code comment records the choice to keep money events from the manager role (`deliberate`). So an Admin with the manager role who runs pickups hears nothing when the payout lands or a top-up falls due. | confirmed |
| ISS-NBREC-155 | 06-csp-money | Wiom Hub offers "mark as lost" only for idle, custodied and retrieval-pending Netboxes, from its own hard-coded list. Asset Custody OS reads its own list from config (no code default). So a Wiom Ops user can never mark lost, through the Hub, a Netbox awaiting customer recovery. That Netbox leaves the state only by the recovery timeout or a CSP report. Changing the backend list alone changes nothing in the Hub. Backend pricing of a Wiom Ops loss is under ISS-NBREC-10. | confirmed |
| ISS-NBREC-158 | 02-pickup-assignment | The lever for the pickup deadline is TAS's recovery window (no code default; no fallback in TAS's config, so the 7-day Java field value never applies, ISS-NBREC-237). Asset Custody OS also binds a recovery window, and will not start without it, but no code reads it; Asset Custody OS uses only its separate 30-day maximum window. Changing Asset Custody OS's value does nothing, and the two copies can drift apart unseen. | confirmed |
| ISS-NBREC-159 | 06-csp-money | Carry-fee dates and loss-settlement dates come from two settings in two services. Payment Settlement's loss cadence has no fallback. Asset Custody OS's carry-fee cadence falls back to the 1st and 16th (**code default**) and is read from another key. Only comments say they must match, and one wrongly says they share a path. If the set values differ, a CSP's carry fee starts on one set of dates and loss charges settle on another. | confirmed |
| ISS-NBREC-163 | 08-after-recovery | Four Asset Custody OS actions have no caller in any readable app, Wiom Hub, gateway or service code: internal-team recovery (no routing subscription), late recovery from lost to recovery hold (`RECOVERY_HOLD`), late handover from recovery hold to returned, and damage classification, the only source of the condition-classified event. So internal-team recoveries, late recoveries and damage charges never happen. A lost Netbox that comes back goes through the ordinary warehouse return instead. If the late handover were ever wired, Asset Custody OS would close the custody episode as lost (the loss charge stands) and emit a returned state change. It would not emit the returned event (`ASSET_CUSTODY_DEVICE_RETURNED`) that makes Connection Lifecycle OS deactivate the connection; the ordinary warehouse return does emit it. | confirmed |
| ISS-NBREC-164 | 07-customer-refund | Three per-polygon customer SD settings are stored, checked and returned by Polygon, but no logic anywhere reads them: days from plan expiry to auto-refund, days from expiry to show self-drop, and a CSP turnaround limit. The customer backend and the customer profile service only carry them as fields. Changing them per polygon changes nothing. They are not levers today; a solution that needs these windows must first add a reader. | confirmed |
| ISS-NBREC-167 | 08-after-recovery | Many status, reason and anomaly values across the pickup, custody, wallet and deactivation records are defined but never written. Examples: Asset Custody OS's transfer-in and transfer-out episode triggers, and the lost reason `PICKUP_FAILED`, which the CSP gateway and the CSP app still check for (ISS-NBREC-177). The reverse also happens: Connection Lifecycle OS writes the deactivation reason `USER_DEACTIVATION_REQUEST` for customer-raised pickups, and its rescue check keys on it, but its own reason list leaves it out. An observable or a rule keyed on these values matches nothing, or misses real rows. | confirmed |
| ISS-NBREC-172 | 02-pickup-assignment | TAS's pickup timers and attempt cap, and Compensation OS's recovery payout (no code default; ₹50 in local config), are plain service config set by env. No approval, version history or hot reload sits behind them. Code comments call the timers and the attempt cap "SPR-registered", but TAS does not use the System Parameter Registry. A change to any of them needs a deploy, and leaves no record of who changed it or when. | confirmed |
| ISS-NBREC-173 | 03-field-recovery | For a report-unable with the reason "other", only the CSP app asks for text of 3 characters or more. TAS takes the text as optional; a code comment records that the backend rule was dropped on purpose (`deliberate`). The Technician App offers "other" too, but never sends any text. So a Technician's "other" reports reach TAS with no explanation. | confirmed |
| ISS-NBREC-174 | 04-photo-review | TAS's *recovery confirmed* event already carries the task id, customer id, method and proof reference. Asset Custody OS's route reads only the Netbox, the CSP and the method, and drops the rest. Every *device recovery confirmed* Asset Custody OS emits, which Compensation OS pays on, carries an empty proof, the custody scan's included. Proof from a TAS scan or photo stays in TAS. After a Wiom Ops photo approval, TAS's completed task also holds no proof link; the photos sit only in the task's photo fields and its attempt records. Only a Netbox-tab custody scan keeps its photo, as a link on Asset Custody OS's audit row. Even that link is weak. The photo is optional, and the CSP app keeps the link without checking storage's reply, so it can name no image. Asset Custody OS never sets the audit row's missing-photo flag, so the flag stays false when no photo came; only the cross-CSP flag record sets its own (intent unknown). A design that pays or audits on proof must read it from TAS. | confirmed |
| ISS-NBREC-176 | 02-pickup-assignment | TAS keeps a closed pickup on the CSP's home feed for 30 days (**code default**), counted from the pickup's last attention time, not from the close. It sits greyed inside the pickup group. A rescue, report unable and an exit cancel all read "Pickup cancelled"; an app test requires the three labels to match, so the CSP sees that a pickup ended, not why. Creation, start, photo submit, photo rejection and timer badges move that time; assignment, report-unable, recovery confirmation and every close do not. So a pickup whose last such touch is 30 days old vanishes the moment it closes, and **the CSP sees** no trace of the outcome. That includes a failed pickup that brings a deduction. | confirmed |
| ISS-NBREC-178 | 02-pickup-assignment | The Technician App has no surface for a delegated pickup that is overdue and never started. The CSP gateway's feed (the one the Technician App reads) already labels a pending pickup named to a member "delegated overdue" once its deadline passes, with TAS's flag off. The detail the app opens reads TAS's raw flag, and maps "delegated overdue" to an unknown surface with no start, photo or report-unable action. That detail state needs TAS's overdue flag, which needs TAS's timer scheduler, off by code default. Turning the scheduler on strands these pickups for Technicians, once pickup timers reach TAS's pickup timer handler (ISS-NBREC-247). | confirmed |
| ISS-NBREC-179 | 03-field-recovery | The CSP app sends a call context with each masked call, but the CSP gateway passes on only the connection, and the IVR service gets only the customer's number and the caller's user id. So no server record ties a call to a pickup; server side, calls match pickups only by number and time. The CSP app's call-tapped analytics event does carry the pickup task, the call method and the user, so taps (not connected calls) per pickup are countable from analytics. | confirmed |
| ISS-NBREC-185 | 02-pickup-assignment | A pickup's place is often blank for the CSP. TAS stores the connection's zone id as the place, or "UNKNOWN". The CSP gateway turns only all-digit zone ids into zone names. The CSP app hides digits, zone codes and "UNKNOWN". On the pickup group's list the place is blank outright, so a place search there matches nothing. The CSP cannot sort pickups by area without opening each one (pickup detail fallback: ISS-NBREC-217). | confirmed |
| ISS-NBREC-187 | 08-after-recovery | When Asset Custody OS confirms a Netbox recovery, it moves the Netbox from awaiting recovery to in CSP stock (`IDLE`). In-CSP-stock and custodied Netboxes of one type count as free stock in the order check; awaiting recovery does not. At the free-stock threshold or more (no code default), the CSP leaves the ordering path that grants up to a set maximum and enters the hoarding path, where install pace sets the quantity and can block the order. Both states still count in Netbox Risk Exposure, which the deposit-backed ordering room subtracts; only a loss, write-off or warehouse return frees that slot. So recovering a Netbox can cut what the CSP may order next, while leaving it at the customer does not, until a loss charge lands. The pull toward delay is `inferred`; how far it moves CSPs needs data. | confirmed |
| ISS-NBREC-197 | 03-field-recovery | When a CSP's custody scan finds a Netbox bound to another CSP, Asset Custody OS saves a review flag with a support reference and emits a cross-CSP flag event. **The CSP sees** that the Netbox belongs to another CSP, with the support reference and a prompt to talk to Wiom support. No readable service listens for the event, and no code, Wiom Hub included, reads the flag table; only its save is called. So **nobody** reviews these flags: no queue, no alert. A support agent given the reference has no screen to look it up. | confirmed |
| ISS-NBREC-198 | 06-csp-money | The CSP gateway takes the CSP payout amount for Netbox recovery from two sources. For the pickup task's reward line it reads the amount from Compensation OS; on any error it shows a hard-coded ₹50 (**code default**) and marks nothing as a fallback. For the Netbox detail's reward line it asks Compensation OS only when the Netbox is lost, yet it shows that reward only while the Netbox is awaiting recovery. So the Netbox detail always shows the CSP gateway's own ₹50 and never Compensation OS's amount. Compensation OS pays the amount set by env (no code default; ₹50 in local config). If the set value is not ₹50, **the CSP sees** a wrong reward on the Netbox detail every time, and on the pickup task during an outage. A change to the payout amount never reaches the Netbox detail. | confirmed |
| ISS-NBREC-199 | 06-csp-money | The CSP gateway decides whether to show the CSP payout on two views with two rules. The pickup task view shows it only while TAS marks the task as the CSP's to act on and before TAS's deadline. The Netbox detail view uses TAS's deadline only while the task is the CSP's to act on; otherwise it uses a hard-coded 30 days from the start of Netbox recovery. So whenever TAS does not mark an open pickup as the CSP's to act on, **the CSP sees** the payout on the Netbox detail, for up to 30 days, and not on the task. The two views can disagree for the same Netbox. | confirmed |
| ISS-NBREC-200 | 01-pickup-raised | Support Resolution sets every service request's customer-access state to enabled at intake (a code comment: "v1 defaults to ENABLED"). Its branches that redirect requests from customers whose access is blocked, or blocked by supply, can never run. Such a request is classified as normal and can raise a CSP service task, including while that customer's Netbox pickup is open (`inferred`). | confirmed |
| ISS-NBREC-201 | 03-field-recovery | Before TAS commits a Netbox recovery confirmation, it looks up the customer with two synchronous calls inside the same transaction: Connection Lifecycle OS, then the customer API. The client they use sets no time limit, so a hung lookup holds the confirmation open past the CSP app's wait (`inferred`; depends on library defaults). The CSP app ignores the result of its confirm call and shows success on any outcome other than a 403 or 409, timeouts and server errors included. So **the CSP sees** success whether TAS later commits the pickup or not. | confirmed |
| ISS-NBREC-206 | 08-after-recovery | Asset Custody OS keeps its own "connection deactivated" flag. It sets the flag, and clears the Netbox's current connection, when Netbox recovery starts, and sets it again on recovery confirm. All that time Connection Lifecycle OS still holds the connection as pending deactivation (ISS-NBREC-07). So when a CSP later proves custody of a lost or written-off Netbox, Asset Custody OS sends the reconfirmation with no connection, and Connection Lifecycle OS's close-on-reconfirm does nothing for any Netbox that went through recovery. Its code comment assumes the ordinary recovery flow has already closed the connection, which ISS-NBREC-07 shows it has not (`accidental`). Do not read the custody flag as connection state. | confirmed |
| ISS-NBREC-210 | 02-pickup-assignment | An acknowledgement records no actor and no task-level time. TAS's acknowledge command takes only the CSP and the pickup task. TAS stores the acknowledgement only as an attention-log row: the time, the acknowledged reason and a fixed "CSP acknowledge" trigger. The pickup task keeps only an assigned time and the latest assignee. The acknowledged event has no subscriber. Start, the overflow resolve and assign all acknowledge, so neither Wiom CX nor Wiom Ops can tell which member acknowledged, or through which action. Showing "acknowledged by" needs a new field. Siblings: ISS-NBREC-113, ISS-NBREC-218. | confirmed |
| ISS-NBREC-217 | 02-pickup-assignment | When TAS's address lookup fails at task creation, **the CSP sees** the pickup task's locality in the address slot of the pickup detail, as if it were the customer's address. TAS stores no address and sets the locality to the raw zone id, or to "UNKNOWN" when there is no zone. The CSP app's detail falls back from address to locality with no zone-name lookup, and its map search uses that text. The Technician App shows no address in this case. TAS takes the address once at creation and never refreshes it. The CSP gets a confident-looking address that points nowhere and must call the customer to find the place (`inferred`). Extends ISS-NBREC-185. | confirmed |
| ISS-NBREC-221 | 04-photo-review | **TAS emits** *candidate completed* only on closures that Asset Custody OS drives: a warehouse return and the Netbox-tab custody scan. A Wiom Ops approval and the CSP's or Technician's in-task scan both run TAS's recovery-confirmed command, which emits only *recovery confirmed*, with the method CSP pickup in both cases. An Ops approval first emits *verification approved*; an advisory automated approval that completes nothing emits that same event. Only the published event's causation id carries a "manual-override-" prefix; TAS stores no such marker and records no approver. In TAS's tables an Ops-approved task reads completed with no proof reference and an approved verification record; app scans always send a reference (a blank image), though the API accepts none. No CSP platform service subscribes to *candidate completed* or *verification approved* today (ISS-NBREC-153), so nobody loses yet. A completion push, metric or close-out keyed on *candidate completed* would miss approvals and task scans; *recovery confirmed* is the one event on every completion. | confirmed |
| ISS-NBREC-229 | 07-customer-refund | The legacy record never names the person who closed it as picked (`ROUTER_PICKED`), the close that releases the customer's refund. A Kapture close stores one fixed system id as the updater, plus Kapture's resolution subtype; the Kapture assignee is not stored. The legacy task side stores the CSP's id; the internal-admin bulk close stores the acting user, and the queue bulk close sets no new updater (both ISS-NBREC-29). So the updater tells close sources apart, but no refund-releasing Kapture close can be traced to a Wiom CX user from Wiom's own records. | confirmed |
| ISS-NBREC-233 | 02-pickup-assignment | The delegate list offers every active CSP member, the CSP itself and its Admins included; the CSP gateway filters only by active status. In the CSP app, "self" means held by the CSP, not "named to me", so a pickup named to an Admin is someone else's job for every viewer, that Admin too. The named Admin gets no start action; only the overflow "resolve" entry runs the start flow, in every state short of resolved unless photo attempts are spent. Only the Technician App has a start for the named member. TAS lets any member act (ISS-NBREC-63), so this is a hidden path, not a dead end. | confirmed |
| ISS-NBREC-234 | 04-photo-review | Wiom Hub shows a pickup the verifier approved but that never completed (ISS-NBREC-02) as approved, with its raw review state, since Wiom Hub's state filter and labels omit the review states. Wiom Hub offers Approve and Reject only while the verdict is pending, so the detail offers nothing. **The Wiom Ops user sees** a stuck pickup that reads as done, with no action; nobody picks these up from Wiom Hub. ISS-NBREC-103 covers the CSP side. | confirmed |
| ISS-NBREC-237 | 02-pickup-assignment | TAS's pickup settings (the recovery window, the urgent and overdue thresholds, auto-close hours, the photo-attempt cap and the verdict timeout) bind to environment values with no fallback in TAS's config. The Java field values (7 days, 120 h, 168 h, 48 h, 2 attempts, 48 h) never apply while those keys exist. An unset value stays literal text, the number bind fails and TAS does not start; a test config comment records this for auto-close hours. Quote them as deploy settings with no code default, not as code defaults; what an environment sets is out of scope (rule (4)). Related: ISS-NBREC-58, ISS-NBREC-96, ISS-NBREC-172. | confirmed |
| ISS-NBREC-238 | 02-pickup-assignment | Naming a member moves no state in TAS (a code comment records this); only an acknowledgement moves a pickup from pending to under way. The CSP app acknowledges before naming only when its copy of the pickup reads pending. The CSP gateway shows a pending pickup named to a member as "delegated, not started", so naming someone else, or taking it back, skips the acknowledgement and leaves the pickup pending. The Technician App then offers its own acknowledge. So a named pickup can be not started, and "under way" starts at acknowledgement, not at naming. Related: ISS-NBREC-210, ISS-NBREC-211. | confirmed |
| ISS-NBREC-239 | 02-pickup-assignment | The CSP notification service's new-pickup push carries the recovery start but no deadline, and does not bypass Do Not Disturb. Its new service task (restore) push carries the deadline and bypasses Do Not Disturb. So a CSP on Do Not Disturb may not hear of a new pickup until they open the app (whether CleverTap honours the flag is UNKNOWN). Related: ISS-NBREC-193. | confirmed |
| ISS-NBREC-242 | 05-pickup-called-off | When RV reports no open ISP renewal window, Connection Lifecycle OS still falls back to its own stored window end, though the rescue handler's comment says the fallback is for an RV failure only. The RV adapter returns the same empty answer for "no window" and "query failed", and the port's comment asks callers to treat both as unknown. A stored window end in the future then lands the rescue active while RV says no window is open. The stored copy is fed from RV, so this needs a stored window RV no longer counts (for example one RV has already marked expired); whether that happens needs data. The opposite failure is ISS-NBREC-108. | suspected |
| ISS-NBREC-246 | 06-csp-money | Payment Settlement OS books every recovery payout as a customer return (`RECOVERY_RETURN`), CSP pickups included. Compensation OS puts its credit type (`RECOVERY_PICKUP` or `RECOVERY_RETURN`) in the event's method field. Payment Settlement OS books a pickup only when that field reads `CSP_PICKUP`, which Compensation OS never sends. Compensation OS's own ledger stores the Netbox but no method (credit type `RECOVERY_PAYOUT`). So no money record tells a CSP pickup from a customer or warehouse return. Only the payout event and Asset Custody OS's record hold the method. The CSP app labels the return type as a pickup, so the CSP sees every payout, warehouse returns included, as a pickup. The push still follows the method, because the CSP notification service reads the credit type. `accidental`: Payment Settlement OS's mapping comment and its two entry types expect the method. Compensation OS's earnings summary also counts every recovery payout as a pickup, and its payout type merges customer and warehouse returns. The join exists: each Compensation OS ledger row's causation id is Asset Custody OS's *recovery confirmed* event id, and the wallet entry references the payout event and notes the Netbox and connection. Asset Custody OS keeps that event id only in its outbox (retention UNKNOWN), and keeps the method in `recovery_method`, which the next recovery overwrites, and in its audit row. A solution that counts or audits pickup payouts against return payouts (ISS-NBREC-13, ISS-NBREC-20) must join to Asset Custody OS, not read the wallet ledger. | confirmed |
| ISS-NBREC-98 | 04-photo-review | TAS writes entries in a pickup's updates list only for creation, acknowledgement, photo sent, rejection and the two deadline timers. It writes none for an approval, a Wiom Ops approval, a completion (scan or warehouse return), a report unable, a cancellation, a loss or naming a Technician. Every rejection entry, the final one included, reads "send the photo again". The CSP app shows TAS's text as it comes, on every pickup. So after an approval the list stops at "photo is being verified", and after a final rejection it asks for a photo that TAS refuses. Each entry's actor is the current assignee, not who acted, so the list cannot attribute work. Adding entries or changing wording is a TAS-only change (its reason list and copy file), with no app release. Related: ISS-NBREC-03, ISS-NBREC-02. | confirmed |

## v4 fix pass 1 (2026-10-03) · text moved out of step files (verbatim)

Each line is the text before the edit; the step now holds a shorter form or the issue file holds the fact.

- From steps/04-photo-review.md: | No capture location or OCR flag sent | rule | app release | fraud checks; verifier input (ISS-NBREC-107) | location `deliberate`; OCR flag `accidental` |
- From steps/04-photo-review.md: | Pickup update rows | six reasons, server-side text, code default | TAS release only (`inferred`) | whether updates show verdicts or completion | `intent unknown` |
- From steps/04-photo-review.md: - **Late, racing or overturning verdicts** (§4). A late verdict lands on the newest attempt and, of two at once, one fails (`inferred`); after an overturned approval the attempt record still reads approved.
- From steps/04-photo-review.md: - **Verdict intake.** TAS drops repeated callbacks and discards a verdict once the task has left review. It checks task state only, so a rejection after a verifier approval still reopens the task (ISS-NBREC-240). A verdict names no attempt; TAS applies it to the latest pending one.
- From steps/04-photo-review.md: - **Precedents.** Install verification review in Wiom Hub has fault reason codes, scrutiny depth, a pass-to-admin step and a review window. Restore's verification callbacks always move its task (complete or reopen). Liability dispute holds contested dues in review states.
- From steps/04-photo-review.md: **Entry.** The CSP, or a Technician working the task, sends two photos of the Netbox instead of a scan match (workflow step 3: a failed or timed-out scan, or a retry). TAS accepts them only while the task is under way and attempts are below the cap, then moves the task to under review with its photo check pending. The Netbox stays awaiting recovery.
- From steps/07-customer-refund.md: - **Install security fee payment** picks the deposit config by location; the refund reads the config id on the customer.
- From steps/07-customer-refund.md: - **CSP wallet withdrawal** retries a failed payout once, then reverses the debit with a reason; the refund does neither.
- From steps/07-customer-refund.md: - **Asset Custody OS's recovery-confirmed event** fires when the Netbox reaches CSP stock and names the connection, not the customer. Using it needs a subscription, an in-task emission after custody agrees (ISS-NBREC-38 (High)), dedupe and a legacy close (`inferred`).
- From steps/07-customer-refund.md: - **UNKNOWN:** (1) Does anything call the completion route? Logs. (2) Is Kapture on; how often do Wiom CX users choose `Router Picked`? Kapture data. (3) Live deposit, charges, tiers; refunds of ₹0 or less, or over ₹500? Polygon and order data. (4) Orders stuck in processing, failed, waiting, or closed after picked? Order data. (5) Can an archived customer reach a waiting order? Customer backend owners. (6) Does the customer gateway bind caller to customer? Gateway config.
- From steps/07-customer-refund.md: - **Reuse:** the customer profile service's by-customer route, which already returns deposit, late fee, pickup charge and refund (the app reads only the order status and UPI flag); the order's stored config id; the payments service's per-order payout record; Wiom Hub's waiver and reminder; TAS's customer-addressed recovery event; the CSP wallet withdrawal's retry-then-reverse.
- From steps/07-customer-refund.md: - **Truth owners:** order, amounts, status, UPI ID: customer profile service. Payout: payments service and Razorpay. Deposit, customer state, "detached", archival: customer backend. Charges and tiers: Polygon config. Netbox picked: legacy pickup record and Kapture.
- From steps/07-customer-refund.md: 6. The customer profile service moves the order to waiting for UPI (no UPI ID; an add-UPI message), or to processing: it asks the payments service for one Razorpay UPI payout and messages the customer. A later UPI ID reruns this action.
- From steps/07-customer-refund.md: - **Amount:** deposit − late fee − pickup charge; nothing charges the customer beyond the deposit, and no clock releases or forfeits it (only a recharge or cancel closes the order); self-drop removes the pickup charge.
- From steps/07-customer-refund.md: | Order created, Netbox not yet collected | Customer | Grace period status with no end: chat reads "net inactive" with a recharge button; Manage offers a cancel; no screen shows deposit, charges, refund or a date | Cancel; recharge | The order holds the full breakdown | The customer can't see what comes back, or when (ISS-NBREC-147) |
- From steps/07-customer-refund.md: | Kapture resolution | Wiom CX user | Kapture's copy | Resolve as `Router Picked`, `Customer Recovered` or unresolved | No custody check; stores a system id; removes any open legacy task | No Netbox back, still pays (ISS-NBREC-229) |
- From steps/07-customer-refund.md: | Hub review | Wiom Hub user (team UNKNOWN) | Amounts, order status | Waive the late fee once, while created or waiting; remind for UPI | Waiting means money owed | Waiting shows as created, any close as a recharge (ISS-NBREC-95); hidden at a refund ≤ ₹0 (ISS-NBREC-170) |
- From steps/07-customer-refund.md: - ISS-NBREC-85 (Medium) · Self-drop overpromise · [issues/07](../issues/07-customer-refund.md)
- From steps/07-customer-refund.md: - **Wiom money:** at most ₹500 per order, plus the over-refunds in §9 (`inferred`).
- From steps/02-pickup-assignment.md (run-time values cut under rule (4)): - UNKNOWN: do pickup timers reach TAS's handler (ISS-NBREC-247)? Does anything keep calling the 30-day loss, so an ignored pickup ever closes (ISS-NBREC-34)? Do CleverTap campaigns change who hears?
- From steps/02-pickup-assignment.md: - **Interfaces:** `task-delegation` (install and restore share the roster and member push); `threshold-attention-ladder` (NBREC reuses its badges as display only); CSP exit (no pickup move); Netbox ordering through Netbox Risk Exposure.
- From steps/03-field-recovery.md: - *TAS install task detail* re-reads the customer's details on every view.
- From steps/05-pickup-called-off.md: - **Precedents:** recharge reclaim restores written-off Netboxes. The CSP's hand-back cancel checks the initiator and that the Netbox has not moved on. The CSP notification service pushes install cancels and restore recalls; a called-off pickup sends none.
- From steps/05-pickup-called-off.md: - Whether a paid recharge can arrive with no payment reference, which CRV rejects (`UNKNOWN`).
  - How restore and shifting flows react to a revived connection (`UNKNOWN`).
- From steps/06-csp-money.md: - **Precedents:** `installation-payout-credit` checks posture and `wallet-posture-ladder` holds money on fraud; the recovery payout does neither. Enforcement OS's FPV hold and the Wiom Finance team's adjustment batch are manual money corrections outside this workflow.
- From steps/06-csp-money.md (run-time values cut under rule (4)): - **UNKNOWN**: whether anything calls the collection run or the loss sweep from outside, and keeps calling (ISS-NBREC-34); how many CSPs lack go-live; how exit money reaches a bank.

- **Photo key detail (ISS-NBREC-253).** Both apps upload to `netbox-recovery/{cspId}/{candidateId}/{front|back}.jpg`; TAS signs and stores the key as sent.
- **Old-bucket photos.** Stored URLs before 2026-04-23 name an older bucket; TAS strips it when signing, but the gateway's Wiom Hub signer uses the stored bucket, so Wiom Hub shows "no image" for those rows.
- **Technician photo send causes.** Network, cap reached (409), task cancelled (409), wrong state (400) and CSP mismatch (403) all show the same "Upload failed".

## v4 fix pass 2 (2026-10-03) · text moved out of step files (verbatim)

- From steps/05-pickup-called-off.md: **Truth owners.** Connection Lifecycle OS: connection state, stored reason, pause count. Renewal Validator: ISP renewal window (copy in Connection Lifecycle OS). CAEO: rescue intent, supply obligation. Asset Custody OS: custody, binding, exposure. Payment Settlement OS: dues, reversals. TAS: pickup task, cancel reason. Customer profile service: customer SD order. Customer backend: plan, cancel entry. Legacy tickets service: legacy record.
- From steps/05-pickup-called-off.md: | Recovery called off | Wiom CX team | Only the legacy record | Reopen it in Kapture | Reopening moves nothing else (ISS-NBREC-76) | Unlinked records (ISS-NBREC-75) |
- From steps/05-pickup-called-off.md: **Decision points:** (a) reversible? (stored reason); (b) recharge or cancel; (c) active or paused landing; (d) restorable? (state, same CSP); (e) charge back (§4).
- From steps/05-pickup-called-off.md: | Rescue-eligible reasons | Two, in code  | Engineering | Which starts a recharge can reverse | intent unknown |
| No time limit | Removed in code  | Engineering | A late rescue still restores | deliberate: a code comment records it |
- From steps/05-pickup-called-off.md: 3. The platform bridge passes the recharge to CRV, which picks the customer's newest connection in any state.   
4. CAEO sends a rescue intent only if it holds a record for that connection, the recharge is not stale, and its copy reads pending deactivation.
- From steps/05-pickup-called-off.md: - **Exit, not reversed:** a link drops it silently; the recovery carries on (steps 2 to 8).
- From steps/05-pickup-called-off.md: At the install form both apps check custody first: the CSP app lets custodied, in stock, awaiting recovery, lost and written off through; the Technician App only custodied and in stock, showing "already in use, please recheck" otherwise.
- From steps/05-pickup-called-off.md: - **Fed by:** step 1 (the stored reason); steps 2 to 4 (the task in flight); step 3 and the loss sweep (lost Netboxes).
- From steps/05-pickup-called-off.md: - **Feeds:** step 6 (reversals); step 7 (order closed); step 8 (a revived connection). Interfaces: renewal-recharge-habit (owns the recharge); ISP renewal work after a paused landing; restore and shifting-flow.
- From steps/05-pickup-called-off.md: - **Cancel closes cash collection.** The cancel reuses the recharge close, so the legacy tickets service also closes any open cash-collection record unpaid (ISS-NBREC-241).
- From steps/05-pickup-called-off.md: - **Rescue after the scan.** Asset Custody OS leaves a Netbox in CSP stock alone. The connection revives with no Netbox until a warehouse return ends it (ISS-NBREC-07).  A paused landing can then open CSP work for it (`inferred`).
- From steps/05-pickup-called-off.md: - **Paused landing opens CSP work.** CAEO moves the customer to blocked by supply and, with entitlement left, opens a supply obligation for the CSP.
- From steps/08-after-recovery.md: - **Truth owners.** Custody, returner, sweeps, free stock, Netbox Risk Exposure (count of held Netboxes): Asset Custody OS. Physical stock and eligible limits: the inventory system. Connection end: Connection Lifecycle OS. Exit stages: Exit OS. Exit write-off trigger, the CSP's Security Deposit: Payment Settlement OS. Payout, carry fee: Compensation OS. Customer archival: the customer backend, via the legacy pickup record.
- From steps/08-after-recovery.md: - **Why it exists** (`inferred`). One return closes custody, the CSP's Netbox Risk Exposure and the connection.
- From steps/08-after-recovery.md: - **UNKNOWN:** who collects, who schedules, and whether inside the window; a collector's return type (ISS-NBREC-184); whether anything calls the sweeps; whether exits reach S6.
- From steps/08-after-recovery.md: 4. **A collector** (a "Wiom agent" in the CSP app; who, and who schedules, UNKNOWN) takes the Netbox.
- From steps/08-after-recovery.md: 5. **The warehouse** logs it as by-CSP (`RETURNED_BY_PARTNER`) or by-RA (`RETURNED_BY_RA`). **The inventory system** clears its links and sets `IN_WAREHOUSE`.
- From steps/02-pickup-assignment.md: | Netbox counts in Netbox Risk Exposure; Compensation OS sets the payout (step 6) |
- From observables.md: - **Carry fee** opened, accrued and closed.
- From observables.md: - **Scan attempt** (CSP app only):
- From steps/08-after-recovery.md: | Hand-back window `max-retrieval-window-days` | no config fallback (unused field: 30 days) |
- From steps/08-after-recovery.md: | Write-off window `write-off-window-days` | no code default |
- From steps/08-after-recovery.md: | Shown date `retrieval-deadline-days` | 7, code default |
- From steps/08-after-recovery.md: | Carry Fee Idle Days Threshold `idle-threshold-days` | 7, code default |
- From steps/08-after-recovery.md: | Carry-fee cap `carry-fee-hard-cap` | 25, code default |
- From steps/08-after-recovery.md: | Any time | Wiom Ops team | Asset Ledger: state, days in state | Mark lost | Anomalies, return events | Sees no visits, anomalies, dropped returns or stuck exits |
- From steps/08-after-recovery.md: | Return cuts a revived connection | Customer | Nothing | — | Connection deactivated | **Nothing tells** the customer |
- From steps/08-after-recovery.md: - **Depends on it.** Step 6 (payout, Path A); step 7 (only via the legacy pickup record); ordering; exit S6; re-dispatch.
- From steps/02-pickup-assignment.md: (a recovery won't lower it; the CSP sees it only as NetBox credit, step 8)
- From steps/08-after-recovery.md: - **Returner.** By-CSP means the CSP; by-RA means a third-party logistics returner (`3PL`); a missing or unknown type counts as the CSP. The bridge's only returner id is the inventory system's name.
- From steps/08-after-recovery.md: - **Cap recall.** At the carry-fee cap, Asset Custody OS recalls stock as a system return; a paused CSP return reaching the cap becomes one too.
- From steps/08-after-recovery.md: - **Failure and recovery.** A dropped return needs a manual confirm-return, which no Hub screen calls. Without a sweep caller, nothing times out or writes off.
- From steps/08-after-recovery.md: - **Exit.** At S5, Asset Custody OS moves every Netbox with a legal move, deployed included, to awaiting hand-back. It skips awaiting recovery, lost and written off. On the same S5,
- From steps/08-after-recovery.md: **Entry.** The Netbox has left awaiting recovery; in this workflow step Asset Custody OS holds it in one of four states.
- From steps/08-after-recovery.md: - **implemented:** sections 1, 2, 4; the system column of section 3.
- From steps/08-after-recovery.md: - **Records that disagree.** Nothing syncs inventory with custody (ISS-NBREC-78). Legacy bulk closes mark pickups picked (ISS-NBREC-29). A Hub customer exit archives a Netbox holder (ISS-NBREC-33). Custody calls a pending connection closed (ISS-NBREC-206).
- From steps/08-after-recovery.md: - **Who handles what's left.** Collection visits: UNKNOWN. A wrongful-pickup cut of live service: **nobody**; only a log line claims a follow-up. Dropped or flagged returns, open connections, ledger splits, exits stuck at S5 (ISS-NBREC-190): **nobody**.

- **Install-form custody check detail.** The CSP app allows `CUSTODIED`, `IDLE`, `CUSTOMER_RECOVERY_PENDING`, `LOST`, `WRITTEN_OFF`; the Technician App allows `CUSTODIED`, `IDLE` and shows "Net Box already in use. Please recheck" otherwise. Both read the state from the CSP gateway, scoped to the holder.
- **Netbox Risk Exposure mechanics.** Loss and return emit −1; write-off drops the Netbox from the count but emits nothing; a restore from lost or written off emits +1; Payment Settlement OS stores the emitted count; the deposit screen shows NetBox credit as the deposit-backed ceiling minus the count.
- **Recovery-confirmed analytics event.** `DEVICE_RECOVERY_CONFIRMED` with `execution_id`, `device_id`, `flow_used` = `ocr_scan`.

## Observables (for data and implementation)

Moved from `observables.md` in the v5 restructure (2026-10-06), verbatim.

### Netbox Recovery (NBREC) · Observables

**Status:** DRAFT · **As of:** 2026-10-03. Business names of the states, events and outcomes data can track, by
workflow step. Every state in the core's §5 is also an observable. Where a name sits only in a log or an
analytics event, it says so.

#### 1. Pickup raised
- **Pickup start, by door:** return request (app or chat), R15 lapse, legacy pickup-created message, CSP exit.
- **Start's previous state and stored reason:** customer request, pause exceeded, or an exit reason.
- **Dropped start:** a pending-deactivation connection with no pickup task, split by previous state and reason.
- **Customer SD order created**, with or without a UPI ID, self-drop on or off.
- **Legacy pickup record opened**, and stale records closed on replacement.

#### 2. Pickup assignment
- **Pickup task opened**, with its pickup deadline.
- **Task acknowledged**, and when.
- **Member named**, renamed or taken back.
- **Urgent and overdue badges** (only when TAS's scheduler runs).
- **Blocked pickup correction** confirmed, and whether a task followed.
- **Closed pickup kept on the home feed**, and for how long.

#### 3. Visit and scan
- **Recovery-confirmed analytics event** (CSP app): task id, Netbox id and flow; fires on any answer but 403 or 409, failed calls included (ISS-NBREC-181).
- **Scan attempt** (CSP app only): match result and source, no-match reason, label check, app version, phone
  model (TAS log line); a per-attempt analytics event with a matched flag and no cause.
- **Recovery confirmed by scan**, with proof reference present or blank.
- **Report unable**, with reason code (TAS log and analytics) and sender.
- **Masked call placed**, and whether the real number came back.
- **Custody scan from the Netbox tab**, by starting state; cross-CSP flags.

#### 4. Photo review
- **Photos sent**, attempt number. The Technician App logs its photo-sent analytics event only after TAS accepts, so it cannot measure failed sends; app logs hold those. The useful measure is time from under review to verdict.
- **Verdict**, by source (verifier, Wiom Ops user, timeout) and reason.
- **Approved but still under review** (stuck).
- **Final rejection.**
- **Completion route:** scan, Wiom Ops approval, custody scan, warehouse return.

#### 5. Pickup called off
- **Rescue**, landing active or paused.
- **Rescue refused**, by cause: reason, CSP mismatch, dropped recharge.
- **Customer cancel**, accepted, refused or answered "cancelled" with nothing undone.
- **Bind** (a new install) cancelling a pickup, by app; refusals at the install form.
- **Supersede.**

#### 6. CSP payout and charges
- **Recovery payout credited, or ₹0**, by recovery method and reason for ₹0.
- **Path B and Path A dues**, opened, dated, collected, rolled to the next date, never collectable.
- **Reversal**, by route (scan, rescue), and dues sent to manual review.
- **Top-up request** raised.
- **Carry fee** opened, accrued and closed.
- **Netbox Risk Exposure** per CSP (a Netbox count, stored by Payment Settlement OS), and the NetBox credit shown.

#### 7. Deposit refund
- **Order states over time:** created, waiting for UPI, processing, paid, failed, closed.
- **Late-fee step-up** applied (or not).
- **Late-fee waiver.**
- **Legacy record closed as picked or as retained**, and by whom (Kapture, legacy task side, bulk close).
- **Refund payout requested, paid, failed, replayed.**
- **Order closed by a recharge** while money was owed.

#### 8. Netbox back to Wiom
- **Warehouse return**, by returner type (by-CSP, by-RA) and starting custody state.
- **Return flags** (3PL anomaly, wrongful pickup).
- **Dropped return:** inventory shows in warehouse, custody does not.
- **Hand-back timeout** to lost; **write-off.**
- **Redeploy** of a recovered Netbox.
- **Connection deactivated** after a return; recovered connections still pending deactivation.

## v5 restructure (2026-10-06)

The folder moved to v5: issues/ became `_maintainer/issues-register.md`; observables.md moved above; intent labels were removed; exceptions, abuse, half-done states, clashing records, failure handling, races, recovery, "who handles what's left", and work, cost and reuse left the step files. Each step's removed v4 text follows, verbatim, headed by the v4 section it came from.

### Dropped from the v4 core

The v4 core's problem-router "Key issues" column, its non-Critical issue ids and its intent labels were dropped; facts stayed where a step holds them. The v4 core text is in git history (2026-10-03).

### Moved from steps/01-pickup-raised.md (v4 text, verbatim)

#### Moved from steps/01-pickup-raised.md (v4, As of 2026-10-02) in the v5 rewrite

Verbatim text removed from the step, headed by the v4 section it came from. Where a design needs the fact, v5 restates it in plain words without non-Critical ids (noted per block). Everything else belongs to the implementation stage or the issues register.

##### From v4 §1 Boundary — Exit (normal) wording and the S5 line; v5 §1 restates both (records by door; S5 links step 8)

- **Exit (normal):** Connection Lifecycle OS moves the connection to pending deactivation; Asset Custody OS moves the Netbox to awaiting recovery and emits *Netbox entered recovery* to TAS. The customer backend also writes a legacy pickup record and, on some doors, a customer SD order; on a CSP exit, neither.
- **Exit (CSP offboarding, S5):** Asset Custody OS moves the exiting CSP's deployed or idle Netboxes to awaiting hand-back, no pickup task; step 8 follows.

##### From v4 §2 Normal path, R15 lapse action 3 — removed (an ordering race between two deactivation requests; v5 keeps only "with no open order, the profile service raises the pickup, then builds the order")

3. With no open order, the customer profile service raises the pickup first; Connection Lifecycle OS refuses R15's own, later deactivation.

##### From v4 §2 Normal path, CSP exit — removed clauses ("other exits send nothing before it" and the non-Critical id); v5 keeps the branch

**CSP exit:** Exit OS sends one CSP-wide deactivation when an integrity exit starts (B2, S1) and at the S3 reallocation timeout; other exits send nothing before it. Connection Lifecycle OS moves all that CSP's live and not-yet-installed connections to pending deactivation in one transaction, under the exit's reason. Action 5 follows; pickups go to the exiting CSP, and no customer-side service hears it (ISS-NBREC-251).

##### From v4 §3 Decision points and information flow — full table (v5 §3 keeps the mismatches in plain words; the Save fails, Start dropped and no-task rows are failure handling and move out; non-Critical ids dropped)

###### v4 3. Decision points and information flow

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Before R15 | Customer | Messages quoting the R15 date | Recharge | R15 acts unless status reads "paid" | Lookup errors read as unpaid (ISS-NBREC-83) |
| Return option | Customer | Shown with a deposit, active or grace period, no open order | Self-drop or pickup; UPI ID | No date or visit window | Chat skips these checks (ISS-NBREC-149) |
| Save fails | Customer | "Invalid UPI ID" | Retry | The pickup may be raised already | Nothing says so (ISS-NBREC-67) |
| Save succeeds | Customer | A confirmation; withdraw while the order is created | Withdraw (step 5) | Connection pending deactivation at once | Early access loss UNKNOWN; CSPs never learn of self-drop (ISS-NBREC-80) |
| R15 fires | Customer | With a new order: amounts and a late-fee date; else nothing | Add UPI ID; recharge | An open order flips from self-drop to pickup | Untold (ISS-NBREC-30 (Critical)) |
| After start | Customer | A state from the legacy record | — | A CSP task may not exist | ISS-NBREC-75 |
| Connection closes | CSP, Admin (Technician: nothing) | A closing connection with a pickup prompt, sometimes before any task | Nothing until step 2 | Live from Connection Lifecycle OS; active again after a rescue | No reason (ISS-NBREC-109); no-task rows sit (ISS-NBREC-231) |
| CSP exit | Exiting CSP | Pickups on its own connections | Work them | The exit reason | Nothing hands them on |
| CSP exit | Customer | Nothing | Recharge (cannot stop it) | No order; reason not rescue-eligible | Loses service and deposit untold (ISS-NBREC-251) |
| Customer exit | Wiom Hub user | A warning to collect the Netbox first | Approve one or a bulk sheet | Customer archived; Netbox freed in the Netbox remote service | No recovery starts (ISS-NBREC-33) |
| Start dropped | Wiom Ops team | Nothing: no queue, no alert | — | Logs only | ISS-NBREC-08 |

##### From v4 §4 Rules, timers and money — bullets as they stood (v5 §4 restates the rules without ids; removed outright: the order-of-calls bullet, "best effort; nothing retries", and "Asset Custody OS's replay check never matches")

###### v4 4. Rules, timers and money

- **Connection check:** Connection Lifecycle OS refuses a customer-keyed request when the customer has none or several active or paused connections (ISS-NBREC-171).
- **Stored reason:** customer request for every customer-side start, R15 included; an exit keeps its own reason. The step 5 rescue accepts only customer request and pause-exceeded.
- **Which CSP:** the connection's; Asset Custody OS ignores its own holder.
- **R15 timing:** plan end plus 15 days; on an unpaid lapse, R7 then R11 re-arm it to about expiry plus 15 days; one R15 per customer. R25 honours a hold date; R15 does not (ISS-NBREC-83, ISS-NBREC-110).
- **Customer SD order:** on R15 and R25 only, the customer backend asks for one (the app builds its own) if the customer has a deposit or is migrated, with self-drop off and no UPI ID. The customer profile service refuses a blank name and starts the late-fee clock at creation (ISS-NBREC-70).
- **Order of calls:** order, legacy record, deactivation, each best effort; nothing retries.
- **Money:** Asset Custody OS stamps the non-recovery value (no code default); step 6 decides the charge.
- **Duplicates:** one open order per customer (ISS-NBREC-68); one open legacy record per NAS ID under 50 days old, an older one closed as `RECOVERED` (ISS-NBREC-214). Asset Custody OS's replay check never matches.

##### From v4 §5 Levers here — full table with the Intent column (v5 drops the Intent column and the intent labels; values and sources kept)

###### v4 5. Levers here

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| R15 offset | 15 days (code default) | Code change | When a lapse becomes a pickup | `deliberate` (a code comment) |
| Customer-keyed reason | Always customer request (code default) | Code change | Rescue eligibility | `accidental` (a comment expects system pickups refused on cancel; ISS-NBREC-81 (Critical)) |
| Non-recovery value shown on the task | no code default | Asset Custody config | Shown, not charged (ISS-NBREC-53) | `deliberate` (a comment) |
| `recovery-max-window-seconds` (loss deadline) | No config fallback (unused field: 30 days) | Asset Custody config | When the Netbox goes lost | `intent unknown` |
| `AWS_SCHEDULER_ENABLED` (Asset Custody) | true (code default) | Deployment config | Whether the loss timer arms | `intent unknown` |
| Pause timer | Removed in code | Code change | A paused connection ends only on a recharge or request | `deliberate` (a comment) |

##### From v4 §6 Outside the normal case — whole section (exceptions, abuse, half-done states; out of the folder)

###### v4 6. Outside the normal case

- **No task:** no single connection, or an unlinked or non-deployed Netbox; a legacy record and maybe an order remain. **Nobody** acts until custody shows the Netbox lost or written off (ISS-NBREC-08, ISS-NBREC-171).
- **Pickup without order:** R15 with no name on file, or an order failing after the pickup; **nobody** refunds (ISS-NBREC-31, ISS-NBREC-32).
- **False success, duplicates:** ISS-NBREC-67; a return racing R15 can open two orders (ISS-NBREC-68); R15 and the pickup-created message re-run the routine (ISS-NBREC-82, ISS-NBREC-150).
- **No NAS ID:** the legacy tickets service drops the record; the customer cannot cancel (ISS-NBREC-84).
- **Zone supply exhausted:** Connection Lifecycle OS refuses Exit OS's zone-wide deactivation (ISS-NBREC-46).
- **CSP exit at S5:** Asset Custody OS skips Netboxes awaiting recovery (ISS-NBREC-37).
- **Abuse:** the customer-keyed deactivation has no source check (ISS-NBREC-62); chat lets a zero-deposit customer raise a pickup and a ₹0 order (ISS-NBREC-149).
- **Mid-swap:** the pickup can name the Netbox a failed swap already removed (ISS-NBREC-196).

##### From v4 §7 Work and cost today — whole section (work, cost and reuse; truth owners restated in v5 §1)

###### v4 7. Work and cost today

- **Customer:** one flow and a UPI ID; a pickup charge unless self-drop; no refund when no order exists. **CSP:** no work here. `implemented`
- **Wiom Ops team, Wiom CX users:** no queue shows a failed start; finding one takes comparing four records. `inferred`
- **Truth owners:** Connection Lifecycle OS (state, reason); Asset Custody OS (custody, timer); customer profile service (order, self-drop); the legacy tickets service (pickup record, customer state); customer backend (R15); Exit OS; TAS. `implemented`
- **Reuse:** Connection Lifecycle OS's pending-deactivation record; *Netbox entered recovery*; the per-Netbox loss timer; the customer SD order and legacy record; the inventory service's swap audit; TAS install's retry job (§8).

##### From v4 §8 Upstream and downstream — precedent removed (a retry job for failure recovery); the rest restated in v5 §6

###### v4 8. Upstream and downstream

- **Feeds:** the doors in §1; Enforcement OS and Demand Allocation OS feed Exit OS.
- **Why it exists:** Wiom owns the Netbox, and the customer refund waits on its return. `inferred`
- **Depends on it:** step 2 (task, CSP, Netbox); step 5 (reason, legacy record); step 6 (₹200, loss timer); step 7 (order, charges, late-fee clock); step 8 (connection pending until a warehouse return).
- **Interfaces:** recharge, CSP exit, Netbox swap, shifting, Hub customer exit, booking.
- **Precedent:** TAS install's in-process retry job re-drives a parked booking confirmation about every 5 minutes for a day (code default), then only logs.

##### From v4 §9 Issues here — whole list (v5 keeps only the Critical ids, as design hazards in §7)

###### v4 9. Issues here

- ISS-NBREC-30 (Critical) · Lapse undoes self-drop · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-81 (Critical) · Reason always customer request · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-08 (High) · Requests never become tasks · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-31 (High) · No name, no order · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-32 (High) · Pickup before refund order · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-37 (High) · Exit skips Netboxes mid-recovery · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-67 (High) · False pickup success · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-70 (High) · Late fee mismatch · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-80 (High) · Self-drop invisible to CSPs · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-83 (High) · R15 ignores holds, errors · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-195 (High) · Hub swap misses custody · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-251 (High) · Exit pickups: no customer side · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-01 (High) · Timers may not run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-33 (High) · Hub exit archives holder · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-68 (High) · Two open customer SD orders · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-75 (High) · Legacy record never reconciles · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-40 (Medium) · Exit retrieval stamps no reason · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-46 (Medium) · Only R15 starts lapse pickups · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-62 (Medium) · Customer-keyed deactivation unchecked · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-82 (Medium) · Pickup sent twice · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-84 (Medium) · No legacy record · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-110 (Medium) · Grace period vs pickup day · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-171 (Medium) · No single connection · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-182 (Medium) · Shifting task survives recovery · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-196 (Medium) · Mid-swap pickup, wrong Netbox · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-214 (Medium) · Stale record reads retained · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-231 (Medium) · Never-installed rows sit closing · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-149 (Low) · Return doors skip checks · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-150 (Low) · Legacy message re-runs pickup · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-200 (Low) · Customer block ignored · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-53 (Low) · ₹200 shown vs charged · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-109 (Low) · Reason never reaches task · [issues/02](../issues/02-pickup-assignment.md)

##### From v4 §10 Known and assumed — whole section (the `implemented` label is retired; open questions 2 to 5 restated in v5 §8; 1 is production data)

###### v4 10. Known and assumed

- `implemented` for §1 to §6 unless marked; not proof of field behaviour.
- **Open questions:**
  1. How many starts end with no task, by cause and previous state?
  2. Who sends the legacy pickup-created message (no repo read publishes it)? Do records Wiom CX users create in Kapture reach the CSP platform?
  3. Does a return request cut access before plan end?
  4. (Cut: which exit timer fires first turns on run-time values, out of scope under rule (4).)
  5. Does Connection Lifecycle OS accept Exit OS's CSP-wide deactivation? Code suggests yes; no test covers Exit OS's extra fields.

### Moved from steps/02-pickup-assignment.md (v4 text, verbatim)

#### Moved from steps/02-pickup-assignment.md (v4, As of 2026-10-02) in the v5 rewrite

Verbatim text removed from the step, headed by the v4 section it came from. Where a design needs the fact, v5 restates it in plain words without non-Critical ids (noted per block). Everything else belongs to the implementation stage or the issues register.

##### From v4 header — label line removed (the `implemented` label is retired)

Claims are `implemented` unless labelled otherwise.

##### From v4 §1 Boundary — First check and Opens lines (v5 §1 and §2 restate them; the gloss on `RESCUED` is the core's)

- **First check:** TAS drops a repeat signal for the same Netbox and connection, and cancels an open task for the Netbox on another connection as `RESCUED` (here: the Netbox moved on, not the customer keeping service).
- **Opens:** one pickup task in *pending* for the named CSP, badge *normal*, no member named. Deadline: recovery start plus the pickup window (§5).
- **Exit (no field work):** TAS cancels on rescue, supersede, or report unable from pending; fails it on the timed loss. A warehouse return or custody scan completes it even from pending (steps 3, 8).

##### From v4 §2 Normal path — actions as they stood (v5 drops "never retries", the non-Critical ids and the scheduler detail in action 4; the rest is restated)

Actions:

1. TAS looks up the customer once, best effort, and never retries; on failure the place is "UNKNOWN" (ISS-NBREC-217).
2. TAS opens the task with the deadline and the ₹200 line from the signal.
3. The CSP notification service pushes the new task to the CSP and its Admins (§5).
4. TAS asks for urgent and overdue badge timers; its scheduler, off by code default, skips them.
5. The CSP or an Admin takes the pickup and opens the scan, or names a member, whom TAS records; either way the app acknowledges first.
6. The CSP notification service pushes to the named member alone. The CSP gateway shows a Technician only tasks named to them.

##### From v4 §3 Decision points and information flow — full table (v5 §3 keeps the mismatches in plain words; non-Critical ids dropped)

###### v4 3. Decision points and information flow

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Task opens | CSP, Admins (Technician, customer: nothing) | One push per pickup, no deadline (ISS-NBREC-239) | Open it | Deadline, customer details | A restore push carries its deadline |
| (c) Before acting | CSP, Admins | Customer, place, deadline, a recovery payout, a ₹200 Security Deposit warning | Take it, name a member, report unable | Netbox counts in Netbox Risk Exposure (a recovery won't lower it; seen only as NetBox credit, step 8); Compensation OS sets the payout (step 6) | Ordering room held, untold (ISS-NBREC-187); payout line drops while payable (ISS-NBREC-89) |
| (a) Self or delegate | CSP, any Admin | Every active CSP member, any role | Keep it or name one | TAS stores any member sent, unchecked | A named Admin sees it as someone else's (ISS-NBREC-233) |
| After naming | Named member | A push; a Technician sees it under way | Work it (step 3) or report unable | Under way, member named | Taking it yourself sends no push; a removed Technician hears nothing (ISS-NBREC-106) |
| (b) Act or let it sit | CSP, Admins | A countdown, then an overdue display | All the above until the detail reads overdue; then no change or report unable (ISS-NBREC-93) | Badge stays normal; TAS does nothing at the deadline | Nothing escalates or tells anyone (ISS-NBREC-35); the detail turns overdue only on TAS's flag, off today |
| Stuck pickups | Wiom Ops user | Wiom Hub list by Netbox, CSP and state | Look up; raise a Blocked pickup correction | TAS knows pending, deadline, member | No pending filter (ISS-NBREC-94), deadline or member; no tool reassigns or takes over |
| (d) Blocked pickup | Wiom Ops user | Eligibility result | Confirm | Asset Custody OS moves a lost or written-off Netbox back to *awaiting recovery*, with a fresh recovery start | Operator id is self-asserted; the first charge stays even if the new pickup succeeds (ISS-NBREC-11 (Critical)) |
| Rescue or supersede | CSP, member | No push; the pickup leaves the open list | Nothing | Cancelled, `RESCUED`; only Asset Custody OS hears, and ignores this reason | Every cancel looks alike (ISS-NBREC-176) |

##### From v4 §4 Rules, timers and money — bullets as they stood (v5 §4 restates the rules; removed outright: the supersede intent label, the badge-backfill sentence, the sweep behind an API key (step 6), and the ₹50 fallback on a failed payout lookup)

###### v4 4. Rules, timers and money

- **One open task per Netbox,** backed by a database rule. Supersede is `deliberate`: a code comment says the old task blocked later recoveries.
- **TAS sets the task's CSP once,** from the signal; nothing moves it, and its exit cancel waits for a reason no code sets (ISS-NBREC-36).
- **Who may act:** TAS checks only the request path's CSP id, which the CSP gateway takes from the URL (ISS-NBREC-18 (Critical)). TAS's permission check is removed in code (ISS-NBREC-19 (Critical)). The only member-aware check, for photo sends, has no caller; other commands have none (ISS-NBREC-63 (Critical)).
- **Naming a member** changes no state (ISS-NBREC-238); TAS allows it in pending or under way and counts reassignments.
- **Acknowledgement** works only from pending, records no acting member (ISS-NBREC-210), and its event has no subscriber (ISS-NBREC-153).
- **Two clocks:** the deadline runs from the recovery start, badge timers from task creation (ISS-NBREC-96). Badges send no push. Turning the scheduler on badges only new pickups, and only if their timers reach TAS (ISS-NBREC-207, ISS-NBREC-247).
- **The timed loss** at the loss deadline is Asset Custody OS's; its scheduler flag is on by code default. The CSP gateway exposes its sweep, behind an API key, for an outside scheduler (UNKNOWN; step 6, ISS-NBREC-34).
- **Money:** none moves here. The non-recovery line is Asset Custody OS's (no code default) and the payout Compensation OS's (step 6); the CSP gateway shows ₹50 when that lookup fails (ISS-NBREC-198).
- **Report unable** (pending or under way) makes Asset Custody OS move the Netbox to *lost* at once, not after 30 days.

##### From v4 §5 Levers here — full table with the Intent column (v5 drops the Intent column and the intent labels; values and sources kept)

###### v4 5. Levers here

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Pickup window | no config fallback (unused field: 7 days) | Deploy setting | Deadline; when the payout line drops | `intent unknown` |
| Badge thresholds (urgent, overdue) | no config fallback (unused fields: 120 h, 168 h) | Deploy setting | Badge timing | `intent unknown`; overdue matches the window by hand |
| TAS scheduler | false (code default) | Deploy setting | Badge and photo-timeout timers, if they reach TAS (ISS-NBREC-247) | `deliberate`: a comment says wait for the timer target |
| Push recipients | New pickup: Owner, Manager Plus, Manager; naming: the member only | Config; release | Who hears | `deliberate` for the member filter (a check written for it) |
| CSP-id check alone | Code | Release | Who can act | `accidental`: the photo-only member check sits unused |

##### From v4 §6 Outside the normal case — whole section (exceptions, abuse, half-done states; the CSP-exit business branch is kept in v5 §2 in plain words)

###### v4 6. Outside the normal case

- **No task:** an unlinked or undeployed Netbox sends no signal, and nobody is told (step 1, ISS-NBREC-08).
- **Nobody acts:** the task stays pending until rescue, warehouse return, custody scan or the timed loss, which needs a scheduler or outside caller (ISS-NBREC-01). **Nobody** handles a pickup left pending: no queue, alert or takeover.
- **CSP exits:** **nobody** moves the exiting CSP's pickups (§4), and nothing hides them or blocks the CSP's login: the gateway's exiting flag goes unused and TAS's lists have no exit filter.
- **Abuse:** any CSP login can report unable on another CSP's pickup, bringing it the ₹200 charge (ISS-NBREC-18 (Critical); step 6).
- **Half done:** an acknowledge that succeeds before a failed naming leaves the task under way with no member. A teammate's earlier acknowledgement makes the app's fail, blocking start and naming until the pickup reopens (ISS-NBREC-211).
- **Blocked pickup** needs a lost or written-off Netbox, a connection pending deactivation, no open task (a failed TAS lookup counts as none), and the same customer and CSP. A confirm that raises no task stays silent: the follow-up check needs Asset Custody OS's scheduler (ISS-NBREC-112).

##### From v4 §7 Work and cost today — whole section (work, cost and reuse; owners restated in v5 §1, the listener fact in v5 §6)

###### v4 7. Work and cost today

- **CSP and Admins:** triage each pickup from one push and the feed. Inaction costs nothing unless the 30-day loss runs (step 6), but holds Netbox ordering room.
- **Wiom Ops team:** no queue for pending or overdue pickups (§3).
- **Standing:** only Asset Custody OS and the CSP notification service subscribe to pickup events; lateness touches no quality or allocation record (`inferred`).
- **Owners:** TAS (state, deadline, member, badge); Asset Custody OS (recovery start, loss clock, ₹200, Netbox Risk Exposure); Connection Lifecycle OS (CSP); customer backend (address); Compensation OS (payout); CSP gateway (overdue display, Technician gate); CSP notification service, CleverTap (who hears).
- **Reuse:** TAS's attention log and badges; the Blocked pickup correction; the member push; the exit-stage event other TAS modules consume; Asset Custody OS's callback timer (off by code default, swap only; a code comment invites reuse); the install-day reminder (§8).

##### From v4 §8 Upstream and downstream — as it stood (v5 §6 restates it; removed: the Netbox-tab charge card precedent and its intent label)

###### v4 8. Upstream and downstream

- **Fed by** step 1 and Blocked pickup. It puts one accountable CSP on a Netbox still at a home (`inferred`).
- **Feeds:** steps 3 (a held, under-way task), 4, 5, 6 (payout, ₹200) and 8.
- **Interfaces:** `task-delegation` (shared roster and member push); `threshold-attention-ladder` (badges, display only); CSP exit (no pickup move); Netbox ordering.
- **Precedents:** TAS's install-day reminder (a daily job outside the per-task scheduler flag; one summary push per CSP); Support Resolution OS's platform takeover of stalled tasks; `restore-escalation-ladder` (CSP escalation and a deadline warning; NBREC's only hand-back is report unable); the Netbox-tab charge card, which leaves out open pickups (`deliberate`, a code comment).

##### From v4 §9 Issues here — whole list (v5 keeps only the Critical ids, as design hazards in §7)

###### v4 9. Issues here

- ISS-NBREC-19 (Critical) · Permission checks off · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-63 (Critical) · Any member acts · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-18 (Critical) · Cross-CSP actions · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-11 (Critical) · Double loss charge · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-01 (High) · Timers may not run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-36 (High) · No CSP move · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-08 (High) · Dropped starts · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-35 (Medium) · Badge only · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-89 (Medium) · Reward hidden early · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-93 (Medium) · Send-back hidden · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-100 (Medium) · Five overdue rules · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-112 (Medium) · Silent correction · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-153 (Medium) · Six events unheard · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-207 (Medium) · No badge backfill · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-247 (Medium) · Timers miss TAS · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-211 (Medium) · Stale acknowledgement · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-34 (Medium) · Global loss sweep · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-49 (Low) · Logged as deployed · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-90 (Low) · Self-held unassigned · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-94 (Low) · No pending filter · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-96 (Low) · Two clocks · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-101 (Low) · Delegated never overdue · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-106 (Low) · Removed Technician untold · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-109 (Low) · Reason never passed · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-151 (Low) · Manager misses payouts · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-158 (Low) · Unused custody window · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-172 (Low) · Outside the registry · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-176 (Low) · Closes unexplained · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-178 (Low) · Technician overdue gap · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-185 (Low) · Place often blank · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-187 (Low) · Ordering room · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-198 (Low) · Two payout sources · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-199 (Low) · Two payout rules · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-210 (Low) · No acknowledging actor · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-217 (Low) · Zone as address · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-233 (Low) · Admin delegate hidden · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-237 (Low) · Settings lack fallbacks · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-238 (Low) · Naming moves nothing · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-239 (Low) · Push lacks deadline · [issues/02](../issues/02-pickup-assignment.md)

##### From v4 §10 Known and assumed — whole section (restated in v5 §8 without ids; the sweep-caller question is step 6's)

###### v4 10. Known and assumed

- UNKNOWN (CleverTap and timer logs settle; run-time values cut under rule (4)): do pickup timers reach TAS (ISS-NBREC-247)? Does anything keep calling the timed loss (ISS-NBREC-34)? Do CleverTap campaigns change who hears?
- **Open question:** on CSP exit, should open pickups move to a successor? Code has no path.

### Moved from steps/03-field-recovery.md (v4 text, verbatim)

#### Moved from steps/03-field-recovery.md (v4 → v5, 2026-10-06)

Verbatim text removed from the v4 step file. Whole sections are copied in full where v5 dropped or replaced them; for sections v5 kept in part, only the removed sentences or rows are listed. Facts that v5 kept are restated there in plain words without non-Critical ISS ids.

##### 1. Boundary (v4) — removed sentences (rewritten in v5 where still needed)

> A pickup task is pending or under way, held by the CSP or a Technician (workflow step 2); the Netbox awaits recovery and the connection is pending deactivation.
> Side exits (§6): custody scan, self-drop, loss declaration. A rescue or supersede (step 5) can cancel the task here.

##### 2. Normal path (v4) — removed sentences (rewritten in v5 where still needed)

1. The CSP (owner or Admin) or Technician taps call; the IVR service bridges the call, or the app dials it (§5).
4. The app reads the Netbox id from barcode or label text, in timed attempts with no cap. A matching barcode passes only with enough label words, unless text reading errors.
5. On a match the app uploads a proof image and, only if that succeeds, posts recovery confirmation. TAS completes the task; Asset Custody OS drops the proof link (ISS-NBREC-174) and moves the Netbox to in CSP stock, which Compensation OS pays on.
6. If scans keep failing, the CSP or Technician sends two photos; the Technician App confirms only after TAS stores them (step 4).

##### 3. Decision points and information flow (v4) — whole section, replaced

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| (a) Call | CSP, Technician | Not whether the bridge hides their number | Call | Bridged only under the global flag or for IVR-cohort CSPs (§5); else the real number | No per-pickup call outcome (ISS-NBREC-179) |
| (a) Call | Customer | A masked or real-number call, unannounced | Answer or refuse | Nothing on the task | No visit date or time |
| (b) Visit | CSP | Name and address TAS copied at creation (ISS-NBREC-217) | Go or not | No slot, arrival, member location, booking coordinates or voice directions | The address never refreshes; only CleverTap holds the member's location |
| (c) Scan | CSP, Technician | Match, or one "try again" for every cause | Retry, send photos, give up | CSP-app attempts (both doors) leave TAS log lines with cause and frame link (retention UNKNOWN). Technician scans leave none; no screen reads them | A right barcode failing the label check reads as a wrong Netbox, filed as id not found (ISS-NBREC-204) |
| (c) Result | CSP, Technician | Success; the CSP app shows a fixed ₹50, not the task's payout rate (ISS-NBREC-118) | Leave | TAS may have refused, or completed after the app gave up | False success (ISS-NBREC-181, ISS-NBREC-186, ISS-NBREC-201) |
| (d) Report unable | CSP | The deduction (when sent); a promise that a Wiom team takes over | Pick a reason, add text | TAS logs the reason code only; the charge ignores it | No Wiom team takes over (ISS-NBREC-05); the reason is lost (ISS-NBREC-39) |
| (d) Report unable | Technician | No amount; a failed submit just goes back | Submit | The charge lands on the CSP | Nothing asks the owner (ISS-NBREC-208) |
| Throughout | Wiom Ops team | Nothing | — | Reasons, flags, call outcomes: logs or unread tables | No queue |

##### 4. Rules, timers and money (v4) — removed sentences (rewritten in v5 where still needed)

- **Identity:** every pickup command trusts the path CSP id: any CSP login can complete, cancel or charge another's pickups (ISS-NBREC-18 (Critical), ISS-NBREC-19 (Critical)); no record names the member (ISS-NBREC-218).
- **Order:** TAS commits completion and its event first; Asset Custody OS later refuses unless the Netbox awaits recovery. A failed customer lookup never blocks it (no timeout, `inferred`).
- **Report unable:** only from pending or under way (`deliberate`, a code comment); the optional text becomes a note. Asset Custody OS moves the Netbox to lost (pre-loss state: in CSP stock), lowers Netbox Risk Exposure, cancels the loss timer and records no lost-by actor (ISS-NBREC-113). It charges the recorded holder, not the sender, so under ISS-NBREC-18 (Critical) the victim pays.
- **Money:** ₹200 non-recovery charge (Path B; **code default**) from the CSP's Security Deposit. Recovery payout: no code default, ₹50 in local config. Technicians earn and bear nothing.
- **Timers:** none on the visit (timed loss: steps 2, 6).

##### 5. Levers here (v4) — whole section, replaced

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Masked-calling flag, IVR cohort; app IVR flag | flag: no code default; app flag: remote flag | Engineering | Masked or real number | `deliberate`: a log line and a comment name the fallback |
| Label-text check | 25% of 27 words (**code default**, a constant; no remote flag) | App release; the gateway's per-app version setting can force updates | Rejects matched barcodes | `deliberate` (anti-fraud comment); the custody scanner's comment rejects it (ISS-NBREC-225) |
| CSP id source | path over token | Engineering | Who can act | intent unknown: comments conflict |
| Member check | photo sends only; never called | Engineering | Would bind photo sends to the member; other commands have none | `accidental`: nothing calls it |

##### 6. Outside the normal case (v4) — whole section, replaced

- **Customer-caused failure** (unreachable, refused, wrong address, broken Netbox): report unable still costs ₹200.
- **Wrong Netbox at the home** (unrecorded swap): no match is possible.
- **Right Netbox, failing scan** (ISS-NBREC-204): pushed into photo review.
- **False success:** the task stays open; a timed loss can charge ₹200 while the CSP holds the Netbox.
- **Rescue lands first** (step 5): TAS refuses the scan; the apps go back silently, or the older flow drops to photos whose refusal it never shows (ISS-NBREC-213).
- **Partial completion:** TAS completes, custody refuses; no payout.
- **Proof upload fails after a match:** both apps skip confirmation and show a missed scan; TAS hears nothing; the user rescans.
- **Camera denied:** on the main door, no scan and no photo path, and nothing logs it.
- **Netbox-tab custody scan:** for an awaiting-recovery Netbox it confirms recovery (payout, task closed); from lost or written off it restores CSP stock and reverses the charge. It re-checks no holder (ISS-NBREC-60 (Critical)); its photo is optional; another CSP's Netbox raises a flag nothing reads (ISS-NBREC-197).
- **Self-drop accepted:** pays nothing; the task stays open until a warehouse return (ISS-NBREC-09).
- **Loss declaration** on a recovering Netbox: priced as a custody loss; the task stays open (ISS-NBREC-10).
- **Second door** (ISS-NBREC-44): the older flow uploads the real frame and offers no report unable.
- **Abuse that works today:** the Critical issues in §9, and closing one's own pickups for the payout without the Netbox, since the stored proof is a blank image (ISS-NBREC-41).
- **Who handles what's left:** **nobody** handles customer-caused failures, wrong Netboxes, false successes, rescues that land first or partial completions: no queue, no alert.

##### 7. Work and cost today (v4) — whole section, replaced

- **CSP:** calls (own minutes when not masked), travel, retries, photos; money as in §4. **Technician:** same field work. **Customer:** waits with no time given. **Wiom Ops team:** step 6 corrections.
- **Truth owners.** TAS: task state, proof link, scan-attempt and report-unable log lines. Asset Custody OS: holder, state, loss reason, flags. Compensation OS, Payment Settlement OS: money. Customer backend: number, address. IVR service: the bridge. CleverTap only: acting member, location.
- **Reuse:** TAS's scan-attempt log and the frame the CSP app already captures; the custody scan's audit-row frame link; the cross-CSP flag and its support reference; the pre-visit payout field the CSP gateway fills from Compensation OS; the call-tapped analytics event, which names the pickup; the unused member check.

##### 8. Upstream and downstream (v4) — removed sentences (rewritten in v5 where still needed)

> **Feeds it:** step 2's task; step 1's Netbox and customer details. **Why it exists:** the scan is the only check that the Netbox came back before money moves. **Depends on it:** steps 4, 5, 6, 8.
> **Interfaces:** `device-pickup-return` (older flow, same task); `netbox-swap` (which Netbox the task names); masked calling, shared with install and service tasks.
- `install-execution-wizard`: a server-checked doorstep code (binding the acting Technician) and a per-task call-attempt log prove a visit; pickup tasks have neither.
- `swap-self-attestation-escape`: after three failed retries the CSP self-confirms, recorded as an override.
- *Report a held Netbox damaged:* the CSP gateway turns it into a return with no charge; the CSP app does not offer it today.

##### 9. Issues here (v4) — whole section, replaced

- ISS-NBREC-18 (Critical) · Cross-CSP pickup commands · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-19 (Critical) · Permission checks don't run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-20 (Critical) · Confirmation trusts caller's CSP · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-21 (Critical) · Self-drop accept seizes Netboxes · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-22 (Critical) · Call fallback exposes numbers · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-60 (Critical) · Custody confirm skips holder · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-175 (Critical) · Masked call exposes numbers · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-05 (High) · Report unable charges ₹200 · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-09 (High) · Self-drop pays nothing · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-10 (High) · Declared loss mispriced · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-41 (High) · Scan proof is blank · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-44 (High) · Older flow, two doors · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-181 (High) · CSP app's false success · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-186 (High) · Technician App's false success · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-208 (High) · Technician's silent ₹200 charge · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-213 (High) · Older flow's early "completed" · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-118 (Medium) · "₹50 added" too early · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-204 (Medium) · Label check rejects real Netboxes · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-209 (Medium) · Technician scans leave no trace · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-211 (Medium) · Stale acknowledgement blocks · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-218 (Medium) · No member on recoveries · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-225 (Medium) · Two scans, two rules · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-39 (Low) · Report reason only logged · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-42 (Low) · Text check weak against fakes · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-92 (Low) · No failed pickup shown · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-104 (Low) · Acknowledged time is ambiguous · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-113 (Low) · Report-unable loss has no actor · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-133 (Low) · Live-home takeback return · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-173 (Low) · Technician "other" sends no text · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-174 (Low) · Custody drops recovery proof · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-179 (Low) · Calls untied to pickups · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-197 (Low) · Cross-CSP flags unread · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-201 (Low) · Untimed lookup in confirmation · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-217 (Low) · Address copied once · [issues/02](../issues/02-pickup-assignment.md)

##### 10. Known and assumed (v4) — whole section, replaced

Claims are `implemented` unless labelled. **Not proof of a Netbox recovery:** a completed task, method `CSP_PICKUP`, a payout, a success event.

**Open questions**
1. How large is the IVR cohort?
2. (Cut: whether the timers run turns on run-time values, out of scope under rule (4).)
3. Should a customer-caused report unable cost ₹200, and should TAS keep the reason?
4. How often does the label check reject a matched barcode?
5. How often do the older flow, and camera failures, decide a pickup?

### Moved from steps/04-photo-review.md (v4 text, verbatim)

#### Moved from steps/04-photo-review.md (v4 → v5, 2026-10-06)

Verbatim text removed from the v4 step file. Whole sections are copied in full where v5 dropped or replaced them; for sections v5 kept in part, only the removed sentences or rows are listed. Facts that v5 kept are restated there in plain words without non-Critical ISS ids.

##### 1. Boundary (v4) — removed sentences or rows (rewritten in v5 where still needed)

| Wiom Ops approves | Wiom Ops user | TAS completes it at once, no proof link; custody and Compensation OS treat it as a scan | steps 6, 8 |
| Verifier approves | external photo verifier | stays under review; only the photo check reads approved | none inside the task |
| Outside event | Asset Custody OS, CAEO | rescue, supersede or a new install's bind cancels (photo check left pending); 30-day loss fails; custody scan or warehouse return completes | steps 5, 6, 8 |

##### 2. Normal path (v4) — removed sentences or rows (rewritten in v5 where still needed)

6. **Rejection:** TAS moves the task back to under way and stores the reason. With tries left, the task reopens photo capture, never the scan, and offers report unable.

##### 3. Decision points and information flow (v4) — whole section, replaced

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Photos sent | CSP; Technician | photos under check; the CSP's part is done; no deadline (older flow: completed, ISS-NBREC-213). The Technician App shows "submitted" only after TAS stores the attempt; any failure keeps the screen open with one "Upload failed" and a retry | Technician: retry; photos live in phone memory only, no queue | the verifier call may have failed silently | Not told when nothing is checking, or that a rejection reopens it; the Technician's error names no cause |
| Under review | Wiom Ops user | Wiom Hub's verification-pending filter: task and Netbox ids, CSP, attempts, latest two photos; no customer | approve; reject with a reason | TAS holds the send time; no customer, address or capture place | No alert that photos arrived; wait time unseen |
| Under review | Customer | nothing | — | — | Nothing tells the customer |
| Verifier approves | CSP; Technician; Wiom Ops user | CSP: Netbox verified, no payout or action; Technician: recovery complete; Wiom Ops: approved, no decision offered | CSP: an unprompted custody scan outside the task; others nothing | task stuck (ISS-NBREC-02) | All three read it as done |
| Wiom Ops approves | CSP | completed; then, if Compensation OS pays, a scan's payout push (step 6); the update list still ends at "photos under check" (ISS-NBREC-98) | — | custody may refuse (§2) | If custody refuses: completed, no payout (ISS-NBREC-38) |
| Rejected (verifier, Wiom Ops or timeout), tries left | CSP, or the delegated Technician | the stored reason, or generic text; a delegating owner sees the Technician still working | resend photos, report unable (₹200), or find the custody scan outside the task, unprompted | tries used and left | Tries left not shown; a timeout reads as a verdict; the owner is not told |
| Rejected at cap | CSP; Technician; Wiom Ops user | CSP: verification failed; home feed: Wiom is looking into it. Technician: an ordinary task with its scan. Wiom Ops: rejected, no action | CSP: report unable only; Technician: scan, which TAS accepts | TAS emits a final rejection; nothing subscribes | Nobody at Wiom receives the case (ISS-NBREC-03); a Technician can finish where the owner can't (`inferred`) |
| Any verdict | CSP, Technician | no verdict push; only the payout push above, which a Manager misses (ISS-NBREC-151) | — | — | Learns of a rejection, or of an approval that pays nothing, only by opening the app |

##### 4. Rules, timers and money (v4) — removed sentences or rows (rewritten in v5 where still needed)

- **Verdict intake.** TAS drops repeat callbacks and verdicts on a task that left review; it checks state only, so a rejection after a verifier approval reopens the task (ISS-NBREC-240).
- **Who rejected.** TAS records SYSTEM only when it fills a blank verifier reason; every other rejection, timeout included, reads OPS (ISS-NBREC-04).
- **Wiom Ops decision.** TAS accepts it only while the photo check reads pending, on an open task, and records no approver (ISS-NBREC-59 (Critical)).
- **Timeout.** The verdict timer needs the TAS scheduler (off by code default) and a timer target that reaches TAS (ISS-NBREC-247).
- **Money.** None moves here. Wiom Ops approval pays only if Asset Custody OS accepts (step 6); a stuck task can end in the ₹200 charge.

##### 5. Levers here (v4) — whole section, replaced

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Attempt cap; verdict timeout | no config default (unused fields: 2; 48 h) | deploy setting | retry or final; automatic rejection | cap `deliberate` (a comment records cutting it from 3 to 2); timeout `intent unknown` |
| TAS scheduler | off (code default) | deploy setting | whether timeouts exist (§4) | `deliberate`: a comment waits on infrastructure |
| Verifier address and key | local fallback, empty key (code default) | deploy setting | whether a verifier exists (ISS-NBREC-43) | `intent unknown` |
| Who completes: verifier approval advisory, Wiom Ops approval at once | rule | code change | verifier approval never completes; Wiom Ops skips custody's confirmation | `deliberate`: comments give completion to custody, whose event "may never arrive" |
| CSP hands the case to Wiom at the cap | rule | code change | no more CSP photos; Wiom takes the case | `deliberate` (app copy, a TAS log line); no receiver exists |
| Scan blocked after a final rejection | rule | app release | CSP's task-level exit (ISS-NBREC-203) | `accidental`: the guard's comment names only photos |

##### 6. Outside the normal case (v4) — whole section, replaced

- **Verifier absent or down.** With the scheduler off, the photo waits for a Wiom Ops user.
- **Approved but stuck.** Only the outside events in §1 close it; a 30-day loss fails it and charges the CSP despite approved photos (step 6).
- **Final rejection.** The CSP reports unable for the ₹200, finds the custody scan, or waits (`inferred`).
- **Late or racing verdicts** land on the newest attempt; of two at once, one fails (`inferred`; ISS-NBREC-240).
- **Records that disagree.** After Wiom Ops approval, TAS can say completed while custody says lost. Custody never receives the photos; Wiom Hub can read neither TAS's scan proof nor the custody-scan photo (ISS-NBREC-174).
- **Half-done.** An upload failure sends nothing. If TAS stores the photos but the reply is lost, the Technician App shows "Upload failed", and every retry fails while TAS holds the photos: a false failure, never a false success. A mid-review closure leaves the photo check pending; Wiom Hub offers verdicts TAS refuses.
- **Old photos.** Photos stored before a 2026 bucket switch show as "no image" in Wiom Hub (ISS-NBREC-174).
- **Abuse that works today.** Any photo of the right label can pass a reviewer who sees no place, time or customer (`inferred`). Neither the CSP gateway nor TAS checks the Wiom Hub user (ISS-NBREC-59 (Critical)). Submission trusts the CSP id in the request path (ISS-NBREC-18 (Critical)).
- **Who handles what's left:** **nobody** handles an absent verifier nobody watches, a stuck approval or a final rejection: no queue, no alert.

##### 7. Work and cost today (v4) — whole section, replaced

- **CSP or Technician:** two photos per attempt; an open-ended wait; after a stuck approval or final rejection, a custody scan to find, or the ₹200.
- **Wiom Ops team:** no verifier verdict completes a task, so every photo completion needs a Wiom Ops approval, unless a scan or warehouse return closes the task first.
- **Truth owners.** TAS: attempts, verdicts, reasons, task completion. Asset Custody OS: custody. Compensation OS and Payment Settlement OS: payout and charge. A change here touches TAS's verdict path, Wiom Hub, both apps, and Asset Custody OS if completion moves.
- **Reuse:** TAS's *verification rejected* event, already emitted at a final rejection with its reason code; the latest photo pair and attempt records TAS keeps (each resend overwrites the photos, ISS-NBREC-253); the *recovery confirmed* event every completion emits (ISS-NBREC-221); Wiom Hub's approve and reject.

##### 8. Upstream and downstream (v4) — removed sentences or rows (rewritten in v5 where still needed)

- **Feeds** step 6 (payout, or the ₹200), step 8 (Netbox in CSP stock), step 3 (retry). Step 5 can cancel mid-review. Approval starts no customer SD refund (step 7).
- **Interfaces:** Asset Custody OS (recovery confirmation); the external verifier; `device-pickup-return` (older flow, ISS-NBREC-44).
- **Precedents.** Install verification review in Wiom Hub (fault reason codes, a pass-to-admin step, a review window). Restore's verification callbacks always move its task. Liability dispute holds contested dues in review states.

##### 9. Issues here (v4) — whole section, replaced

- ISS-NBREC-18 (Critical) · Cross-CSP pickup commands · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-19 (Critical) · Permission checks never run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-59 (Critical) · Verdicts check no identity · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-136 (Critical) · Wiom Hub screen over-open · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-01 (High) · Timers may not run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-02 (High) · Approval strands the task · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-03 (High) · Final rejection leads nowhere · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-38 (High) · Completes before custody · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-44 (High) · Older flow, two doors · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-213 (High) · Older flow's early "completed" · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-04 (Medium) · Timeout reads as Wiom Ops · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-43 (Medium) · Verifier untrustworthy · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-45 (Medium) · Custody refuses echo · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-77 (Medium) · Two Wiom Hub screens · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-91 (Medium) · Feed asks resend at cap · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-203 (Medium) · Retries go to photos only · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-240 (Medium) · Rejection after approval · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-247 (Medium) · Timers may miss TAS · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-253 (Medium) · Resends overwrite earlier photos · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-98 (Low) · Update list asks for photos · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-103 (Low) · Approved reads "being verified" · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-107 (Low) · No location or OCR flag · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-151 (Low) · Managers miss payout push · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-174 (Low) · No proof readable · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-221 (Low) · Completion event gaps · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-234 (Low) · Wiom Hub shows stuck as done · [issues/04](../issues/04-photo-review.md)

##### 10. Known and assumed (v4) — whole section, replaced

- Unlabelled claims are `implemented`.
- **Open questions:**
  1. Which verdicts does the external verifier send, and what share of verdicts does it give?
  2. Where does the timer target send pickup timers? (Run-time values are out of scope, rule (4).)
  3. Does the Wiom Hub front door check the user before the CSP gateway?
  4. How many tasks sit approved-but-open or finally rejected, and for how long?

### Moved from steps/05-pickup-called-off.md (v4 text, verbatim)

#### Moved from steps/05-pickup-called-off.md (v4, As of 2026-10-02) in the v5 rewrite

Verbatim text removed from the step, headed by the v4 section it came from. Facts that a design needs were restated in plain words in the v5 step (noted per block); everything else here belongs to the implementation stage or the issues register.

##### From v4 §2 Normal path (A. Customer recharge), action A2 — removed; the exit-start fact is restated as a business branch in v5 §2, without the non-Critical id

2. On an exit start there is neither to close, and the rescue below fails (ISS-NBREC-251).

##### From v4 §2 Normal path, C. Bind — sentence removed (who can redeploy restated in v5 §3/§4 without the role claim)

So only an owner or Admin in the CSP app can redeploy an awaiting-recovery Netbox.

##### From v4 §3 Decision points and information flow — full table (v5 §3 keeps the mismatches in plain words, without non-Critical ids; the scan-after-rescue row is a race and moves out)


| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Order created | Customer | A cancel offer, any plan state | Cancel or recharge | Only an active plan unwinds | An ended plan cancels nothing |
| Cancel answered | Customer | Success on any reply  | Nothing more | Failure may sit in the reply body  | The CSP may still come (ISS-NBREC-74) |
| Recharge paid | Customer | Nothing on the pickup (`inferred`) | — | Order closed in any status | Forfeits a refund owed, untold (ISS-NBREC-26) |
| Task called off | CSP and Admin | No push; "Pickup cancelled" for every cause (ISS-NBREC-176) | Nothing | TAS stores the reason `RESCUED` | Cannot tell a rescue from a supersede or a report unable |
| CSP scans after a rescue | CSP or Technician | Sent back with no message (older flow: photos, then an unshown refusal) | Nothing records the Netbox | Deployed at the customer | Netbox in hand, records say at home |
| Charge reversed | CSP | Nothing | Nothing | Credited back | Silent refund |
| Bind | Installer (CSP app; the Technician App refuses an awaiting-recovery Netbox) | A cancelled task with no step | Finish the install | Still awaiting recovery | Loss clock runs on (ISS-NBREC-06) |
| Supersede | CSP of the old task | Nothing | Nothing | Cancelled as a rescue | Looks like a customer rescue |
| Recovery called off | Wiom Ops team | Nothing | Nothing | Only the customer backend calls the staff cancel | Staff cannot stop an unwanted pickup |
| Recovery called off | Wiom CX team | Only the legacy record | Reopen it in Kapture | Moves nothing else | Unlinked records (ISS-NBREC-75) |


##### From v4 §4 Rules, timers and money — lines carrying non-Critical ids, migration detail or reversal mechanics (reversal mechanics now live in step 06)

- **Rescue gate.** Connection Lifecycle OS needs pending deactivation, a stored reason of customer request or pause exceeded, and an open prior CAEO state. The cancel route accepts only customer request and fakes the prior state. Lapse starts arrive as customer requests and pass too (ISS-NBREC-81 (Critical)).
- **Landing state.** Connection Lifecycle OS asks the Renewal Validator for the ISP renewal window, using its own stored copy when it gets none (ISS-NBREC-108, ISS-NBREC-242). A future window lands active; otherwise paused, resetting the pause clock and raising the pause count.
- **CSP match.** A mismatch errors on the rescue route; the recharge route skips it silently. Either way the Netbox's state, charge and any open pickup stay (ISS-NBREC-54 (Critical)). Mismatches come mainly from migration data; the reassignment and reallocation events that could cause one have no sender today.
- **Money on reversal.** Payment Settlement OS cancels an uncollected due, refunds a collected one to its source, or sends an unknown source to manual review (ISS-NBREC-15, ISS-NBREC-243).

##### From v4 §5 Levers here — full table with the Intent column (v5 drops the Intent column and intent labels)


| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Rescue-eligible reasons; no time limit | Two, in code; time limit removed in code | Engineering | Which starts a recharge can reverse, however late | reasons intent unknown; no limit deliberate (a code comment) |
| Active vs paused by window | Code  | Engineering | Paused delays service, opens CSP work | deliberate: a comment names the deadlock it avoids |
| CSP match on restore | Code  | Engineering | A cross-CSP rescue reverses nothing | deliberate: a comment says the recharge route must never throw |
| Plan check on cancel | Code; a lookup error counts as ended | Engineering | Who can cancel | `deliberate` (a comment: nothing to unwind on an ended plan), on a premise the lapse path breaks (ISS-NBREC-73) |
| Order close on recharge, any status | Code  | Engineering | Forfeits refunds owed | intent unknown |
| Written-off reversal | Code | Engineering | No money moves: Payment Settlement OS booked the write-off at ₹0 (ISS-NBREC-123) | intent unknown |

##### From v4 §6 Outside the normal case — whole section


**Silent non-reversals**, while the customer thinks the return is off:
- The bridge drops a CRV rejection; CRV may pick a newer connection (ISS-NBREC-180).
- CAEO's checks fail (A4).
- The reason fails the gate, the CSP differs (ISS-NBREC-54 (Critical)), or the plan has ended (ISS-NBREC-73).

**Records that disagree**
- **Rescue after the task closed.** If report unable or the timed loss closed the task, Asset Custody OS still moves the Netbox to deployed and requests the reversal; TAS leaves the task cancelled or failed. **Who handles it:** nobody.
- **Rescue after the scan.** The Netbox stays in CSP stock; the connection revives with no Netbox until a warehouse return ends it (ISS-NBREC-07), and a paused landing can open CSP work (`inferred`).
- **Bind.** Loss clock runs on (ISS-NBREC-06). The old connection, order and legacy record stay open (`inferred`). A rescue or recharge on the old connection before the install completes rebinds the Netbox to the old connection; the install's completion then moves it back to the new one.
- **Due under review.** A disputed or manual-review due stays charged, and nothing re-sends the reversal (ISS-NBREC-243).
- **Cancel closes cash collection** records unpaid, since it reuses the recharge close (ISS-NBREC-241).

**Abuse that works today** (`inferred`). A recharge restores a lost Netbox and refunds the CSP without checking the Netbox is at the home. Raise-then-cancel cycles have no cap.

**Who handles what's left.** Nobody handles dropped recharges, a rescued Netbox in the CSP's hands, or forfeited refunds. Manual-review reversals: code tags them for finance review, with no queue or named owner. A failed cancel: the customer, if they notice.

##### From v4 §7 Work and cost today — whole section


- **Customer:** may forfeit a refund by recharging, or repeat a cancel that only looked done.
- **CSP:** wasted visits on silent cancels; no recovery payout for work before a rescue; charges held until a silent refund, or kept.
- **Wiom Ops team:** reconciles the legacy record by hand (ISS-NBREC-75), with no cancel tool.

**Truth owners.** Connection Lifecycle OS: connection, reason. Renewal Validator: ISP renewal window. CAEO: rescue intent. Asset Custody OS: custody, binding. Payment Settlement OS: dues. TAS: pickup task. Customer profile service: order. Legacy tickets service: legacy record.
- **Reuse:** TAS's stored cancel reason (`RESCUED`); Asset Custody OS's 'Netbox rescued' event; the rescue event's target state; Payment Settlement OS's reversal-request route (filters by CSP and category).

##### From v4 §8 Upstream and downstream — removed lines

- **Precedents:** recharge reclaim restores written-off Netboxes; the hand-back cancel checks the initiator and that the Netbox has not moved; install cancels and restore recalls get a push, a called-off pickup none.

##### From v4 §9 Issues here — whole list (only Critical ids stay in the v5 step, in §7)


- ISS-NBREC-54 (Critical) · CSP mismatch keeps charge · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-81 (Critical) · Lapse passes gate · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-06 (High) · Bind keeps loss clock · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-26 (High) · Recharge forfeits refund · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-73 (High) · Ended-plan cancel empty · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-74 (High) · Failed cancel shows success · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-180 (High) · Recharge misses rescue · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-01 (High) · Timers may not run · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-07 (High) · Recovered connection revives · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-75 (High) · Legacy record unreconciled · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-243 (High) · Due stuck in review · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-251 (High) · Exit pickup unstoppable · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-108 (Medium) · Rescue lands paused · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-147 (Medium) · Status reads grace period forever · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-241 (Medium) · Cancel closes cash collection · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-15 (Medium) · Reversal routes differ · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-242 (Low) · Stale window lands active · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-76 (Low) · Legacy chain unknown · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-123 (Low) · Write-off reversal moves nothing · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-176 (Low) · Closed pickup lingers · [issues/02](../issues/02-pickup-assignment.md)

##### From v4 §10 Known and assumed — whole section (v5 §8 Unknowns restates the open questions)


- Claims are `implemented` unless marked `inferred`.
- **Open questions:**
  - How often recharges miss the rescue, or land paused (data).
  - Whether the loss sweep runs in production (ISS-NBREC-01).
  - Whether a paid recharge can lack a payment reference, which CRV rejects; how restore and shifting react to a revived connection (`UNKNOWN`).

### Moved from steps/06-csp-money.md (v4 text, verbatim)

#### Moved from steps/06-csp-money.md (v4, As of 2026-10-02) in the v5 rewrite

Verbatim text removed from the step, headed by the v4 section it came from. Facts a design needs were restated in plain words in the v5 step (noted per block); the rest belongs to the implementation stage or the issues register.

##### From v4 header line — label removed (`implemented` is not an allowed v5 label)

Workflow step 6 of 8 · Status: DRAFT · As of: 2026-10-02 · Every claim is `implemented` unless marked.

##### From v4 §3 Decision points and information flow — full table (v5 §3 keeps the mismatches in plain words, without non-Critical ids; the gateway's hidden reward line is copy detail and moves out; the report-unable row now links to step 03)


| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Pickup open | CSP | Reward amount (Compensation OS's set rate) and the ₹200 consequence | Recover, report unable, or wait | The gateway can hide the reward | Reward hidden while still payable (ISS-NBREC-89) |
| Report unable | CSP | ₹200 warning, and that Wiom will handle it | Confirm or cancel | Netbox lost now; ₹200 due opens | Not told the loss is immediate (ISS-NBREC-05) |
| Scan matches or photos approved | CSP | Hears the amount is in the wallet | Nothing | Compensation OS has not decided; may pay ₹0 | A fixed ₹50, told early (ISS-NBREC-118) |
| Payout decided | CSP | A wallet credit; a push for pickups only (ISS-NBREC-117) | Check the wallet | Amount, method, any ₹0 reason | Nothing says why a payout was ₹0 |
| Due open | CSP | An upcoming-charge list, only in the warning window before collection | Top up; scan a found Netbox | Undated and never-collectable dues too | Nothing shows dues held for go-live |
| Collection date | CSP | One push per path per run, with amounts; top-up requests | Top up | Path B failed for a short deposit | Top-up request repeats each date (ISS-NBREC-124) |
| Mark lost | Wiom Ops user | Path A quote | Confirm with a remark | Untyped refused, undated at band 1 (ISS-NBREC-14) | A promised review has no queue |
| Reversal | CSP | A push on the scan route only  | Nothing | Refund to source, or manual review | Push says scheduled even for manual review (ISS-NBREC-87); rescue route silent |

##### From v4 §4 Rules, timers and money — lines restated without non-Critical ids

- **One payout per recovery spell:** each payout route leaves awaiting recovery in one locked step; a Netbox that re-enters recovery can earn again (ISS-NBREC-115).
- **Dispute and review block a reversal.**  No CSP-platform code sets a due to disputed or moves one out of manual review (ISS-NBREC-243).

##### From v4 §5 Levers here — full table with the Intent column (v5 drops the Intent column, intent labels and non-Critical ids)


| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Recovery payout | no fallback; local ₹50 | Engineering | Payout and the reward lines (ISS-NBREC-198) | intent unknown |
| Payout cut-off | 30 days, code default | Engineering | Late confirmation pays ₹0 | deliberate |
| Path B charge | ₹200, code default  | Engineering | Amount charged | deliberate: a comment calls it friction, not replacement |
| Path B shown | no code default | Engineering | Amount shown (ISS-NBREC-53) | intent unknown |
| Cool-offs, collection dates | no fallback | Engineering | When dues collect | deliberate |
| Path A rates, full costs | no fallback | Engineering | Path A amount | deliberate |
| Deposit minimum | ₹20,000, code default | Engineering | Top-up trigger | deliberate |
| CSP go-live date | per CSP, direct database update  | Wiom Ops team | Dues dated or never collectable | deliberate |
| Collection-run and loss-sweep schedules | on (code default) | Engineering | Whether dues collect and timed Path B starts | intent unknown |
| Tax register flags | off, code default | Wiom Ops team, after the Wiom Finance team confirms | Tax entry per credit | deliberate: a code comment |
| States Wiom Ops can mark lost | no fallback (ISS-NBREC-155) | Engineering | Whether Wiom Ops can mark an awaiting-recovery Netbox lost, at Path A price | intent unknown |

##### From v4 §6 Outside the normal case — whole section (Critical facts kept only as v5 §7 design hazards)


- **Exceptions.** For a deposit under ₹200, the re-dating has no cap or escalation (ISS-NBREC-50). For a CSP with no wallet record Payment Settlement OS makes no attempt; the next run re-dates the due. An unknown Netbox type makes a Path A loss free (ISS-NBREC-14). 
- **Abuse that works today.** Recovery confirmations credit the caller-named CSP and method (ISS-NBREC-20 (Critical)); a past holder can self-revert a loss (ISS-NBREC-61 (Critical)). A CSP that keeps its deposit under ₹200 escapes Path B, though it loses Netbox ordering (`inferred`).
- **Half-done.** A Blocked-pickup correction re-opens recovery with no reversal of the first charge; a later success pays but never reverses (ISS-NBREC-11 (Critical)).
- **Records that disagree.** A third-party warehouse return still pays the recovery payout (ISS-NBREC-13 (Critical)). A warehouse return reverses no charge (ISS-NBREC-12).
- **Failure.** A ₹0 decision writes no ledger row, so nobody can replay it.
- **Who handles what's left.** Manual-review dues: code tags them for finance review; no queue, tool or named owner. Dues that keep moving, open dues at exit, double charges after Blocked pickup, and payouts credited after S4 (ISS-NBREC-125): **nobody**. Wrong payouts: the Wiom Finance team's adjustment batch (§8).

##### From v4 §7 Work and cost today — whole section


- **CSP:** gains the payout per paid recovery, less what it owes; loses ₹200 from the deposit or the Path A price from the wallet. Technicians get nothing.
- **Wiom:** pays per paid recovery, third-party returns included; forgoes ₹200 through deposit, go-live and exit gaps (`inferred`).
- **Wiom Ops team:** sets go-live by database update and flips tax flags.
- **Truth owners:** Netbox recovery fact and method, Asset Custody OS. Payout and loss price, Compensation OS. Dues, wallet, deposit, go-live, exit money, Payment Settlement OS.
- **Reuse:** Asset Custody OS's *recovery confirmed* event, whose id each payout ledger row keeps; Payment Settlement OS's reversal-request route; the §8 precedents.

##### From v4 §9 Issues here — whole list (only Critical ids stay in the v5 step, in §7)


- ISS-NBREC-11 (Critical) · Reopen double-charges · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-16 (Critical) · Scan refunds twice · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-47 (Critical) · Cut-off skipped · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-61 (Critical) · Past-holder self-revert · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-13 (Critical) · Third-party payout · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-20 (Critical) · Caller-named CSP · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-52 (Critical) · Exit ignores dues · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-55 (Critical) · Non-holder carry fee · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-05 (High) · Report unable loses · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-09 (High) · Self-drop unpaid · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-10 (High) · Declared loss overpriced · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-87 (High) · False "scheduled" · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-189 (High) · Exit debt ignored · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-243 (High) · Review never ends · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-12 (High) · Return keeps charge · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-125 (High) · Payout skips exit · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-14 (Medium) · Pricing gaps · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-15 (Medium) · Uneven reversals · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-17 (Medium) · Damage pocket · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-34 (Medium) · Global loss sweep · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-48 (Medium) · Write-off total · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-50 (Medium) · All-or-nothing ₹200 · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-51 (Medium) · No go-live · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-124 (Medium) · Moving deadline · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-177 (Medium) · Path B unshown · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-89 (Medium) · Reward hidden · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-118 (Medium) · ₹50 told early · [issues/03](../issues/03-field-recovery.md)
- ISS-NBREC-53 (Low) · Two ₹200 settings · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-56 (Low) · Free-set rank · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-58 (Low) · Payout rate unknown · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-115 (Low) · One payout per spell · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-117 (Low) · Silent return payout · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-120 (Low) · Damage at ₹200 · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-126 (Low) · Narrow payout trigger · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-127 (Low) · Tax flags · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-129 (Low) · Idle Netboxes uncharged · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-131 (Low) · Reversal undated · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-155 (Low) · Hub mark-lost list · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-159 (Low) · Two cadences · [issues/06](../issues/06-csp-money.md)
- ISS-NBREC-198 (Low) · Two payout sources · [issues/02](../issues/02-pickup-assignment.md)
- ISS-NBREC-246 (Low) · Payouts booked as returns · [issues/06](../issues/06-csp-money.md)

##### From v4 §10 Known and assumed — whole section (v5 §8 Unknowns restates the code-level unknowns and policy questions)


- **Inferred:** the CSP's choice framing; Wiom's losses.
- **UNKNOWN** (besides §5's prod values): whether the collection run and loss sweep get called, and keep being called (ISS-NBREC-34); how many CSPs lack go-live; how exit money reaches a bank; whether the per-Netbox charge lists run.
- **Open questions:** Should a third-party return clear a charge? Should Path B fall back to the wallet? Should exit net open dues? Is a second payout meant after re-entry?

### Moved from steps/07-customer-refund.md (v4 text, verbatim)

#### Moved out of steps/07-customer-refund.md (v4 → v5)

Verbatim v4 text that v5 no longer carries, headed by the v4 section it came from. Where a v4 section was rewritten
rather than cut, the whole v4 section is kept here and a note says where its surviving facts went.

##### Header (v4)

Status: DRAFT

##### 1. Boundary (v4) — rewritten; kept facts are in v5 §1. Removed: the non-Critical ids and the "stranded" exit list.

This workflow step refunds the customer security deposit by UPI once the Netbox is back (CSP money: step 6).

- **Entry:** the customer profile service creates a customer SD order from the app's return request or the lapse path (R15, R25). A CSP exit's pickup creates none (ISS-NBREC-251).
- **Exit, paid:** the legacy pickup record closes as picked; the payout succeeds.
- **Exit, other:** waiting for UPI; failed; closed by recharge or cancel (step 5); stranded (no order, an amount ≤ ₹0 or > ₹500, stuck in processing).

##### 2. Normal path (v4) — rewritten as v5 §2 actions; no fact removed.

Actions:

1. The customer picks home pickup or self-drop and gives a UPI ID; the app checks it with the payments service.
2. The customer profile service has the customer backend raise the pickup (step 1), then builds the order and schedules late-fee step-ups.
3. A CSP or Technician collects the Netbox (steps 2–4), or the customer drops it.
4. A legacy task-side close or a Wiom CX user's Kapture resolution closes the legacy pickup record as picked.
5. The customer backend frees the Netbox in the Netbox remote service, revokes autopay, marks the customer `REMOVED`, schedules archival and requests the refund, ignoring any failure.
6. The customer profile service moves the order to waiting for UPI (with an add-UPI message), or to processing: it asks the payments service for one UPI payout and messages the customer. A later UPI ID reruns this action.
7. The customer backend relays the payout result; the customer profile service marks the order paid, with a message, or failed, with none.

##### 3. Decision points and information flow (v4) — the table is replaced by v5 §3 one-liners. Rows or cells cut: lapse day-count mismatch, step-up "may use another config" (now §7 hazard), Hub review row, label and threshold details, all non-Critical ids.

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Return request | Customer | Deposit, charges, refund; self-drop shows the full deposit | Choose method; give a UPI ID; cancel while created | Creation-time late fee, usually ₹0 | Self-drop pays less if a fee applies (ISS-NBREC-85); a late charge the order lacks (ISS-NBREC-86) |
| Lapse order created | Customer | Messages quoting a refund | Add a UPI ID | No UPI ID; self-drop off | Day counts differ (ISS-NBREC-70); self-drop undone (ISS-NBREC-30 (Critical)) |
| Step-up | Customer | A message, if the event lands | Nothing new | Fee from the customer's current config | Likely never lands (ISS-NBREC-252 (Critical)); else may use another config (ISS-NBREC-140 (Critical)) |
| Netbox handed over | CSP, Technician | Nothing about the refund | Close the pickup task | The CSP platform has the recovery | Releases no refund (ISS-NBREC-27) |
| Kapture resolution | Wiom CX user | Kapture's copy | Close as picked or retained | No custody check; stores a system id | No Netbox back, still pays (ISS-NBREC-229) |
| Picked, no UPI ID | Customer | An add-UPI message; an open return; recharge offered | Add a UPI ID while offered; recharge | Money owed | Recharge forfeits the refund (ISS-NBREC-26); archival ends add-UPI (ISS-NBREC-228; `inferred`) |
| Payout requested, then paid | Customer | Refund started, then paid | Nothing; once paid, chat refuses recharge | Pending, then paid | A replayed, even failed, payout reads as started (ISS-NBREC-25) |
| Order created, not collected | Customer | Endless grace period status: chat "net inactive" with recharge; Manage offers cancel; no deposit, charges, refund or date shown | Cancel; recharge | The order holds the breakdown | Can't see what comes back, or when (ISS-NBREC-147) |
| Payout failed | Customer | Chat falls back to "net active" | Nothing; the backend drops a new UPI ID (ISS-NBREC-244) | Failed, no retry | **Nothing tells** the customer (ISS-NBREC-66) |
| Detached, no open order | Customer | Refund completed; recharge blocked | Nothing | Nothing paid | ISS-NBREC-88 |
| Hub review | Wiom Hub user (team UNKNOWN) | Amounts, order status | Waive the late fee once; remind for UPI | Waiting means money owed | Labels mislead (ISS-NBREC-95); hidden at a refund ≤ ₹0 (ISS-NBREC-170) |

##### 4. Rules, timers and money (v4) — rewritten as v5 §4. Removed: intent label, ids, the order-writes rule, "Caller checks" id wording.

- **Amount:** deposit − late fee − pickup charge (none on self-drop). Nothing charges the customer beyond the deposit, and no clock releases or forfeits it. The refund pays the amount stored on the order, so the charge follows the choice, not the return (ISS-NBREC-142). No floor (ISS-NBREC-141); some migrated customers get ₹0 orders (ISS-NBREC-71); no config id means no deductions (ISS-NBREC-143 (Critical)).
- **Late fee:** starts at 0 unless a tier starts at day 0. It freezes once a UPI ID exists (`deliberate`, code comments), once waived, or once the order leaves created. App orders carry a UPI ID, so only lapse orders step up (ISS-NBREC-70).
- **Payout:** above ₹0 and at most ₹500, unsplit (ISS-NBREC-23). The payments service keys each payout on the order, so a repeat replays the stored status and pays nothing.
- **Order writes:** refund requests and payout results overwrite the order whatever its status (ISS-NBREC-64, ISS-NBREC-65, ISS-NBREC-25).
- **Release:** only a close as picked releases the refund; a close as retained releases nothing. Bulk closes write picked silently (ISS-NBREC-29 (High)).
- **Caller checks:** none on either service (ISS-NBREC-250 (Critical)); they check only the UPI ID's format (ISS-NBREC-146).

##### 5. Levers here (v4) — the Intent column is dropped; rows kept in v5 §5.

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Pickup charge, late-fee tiers | Polygon config | Polygon config API (caller UNKNOWN); a change makes a new config, so open orders and stored config ids keep old values | Deductions | Tiers by days since creation `deliberate` (a code comment) |
| Payout cap | ₹500 (code default, a constant) | Code release | Larger amounts refused | Cap `deliberate` (a comment: business decision); value `intent unknown` |
| Per-customer payout checks | Removed in code (ISS-NBREC-69 (Critical)) | Code release | One customer paid twice | `intent unknown` |
| Closing rules | Any plan activation closes an open order, even a paid one; an active-plan cancel closes with no refund; an inactive-plan cancel closes nothing (ISS-NBREC-73) | Code release | A recharge forfeits an owed refund | `deliberate` (code comments); `intent unknown` for recharge after pickup |
| Detached-Netbox rule | Lookup error = attached; no result = detached | Code release | Refund-completed status | Error path `deliberate` (a comment); no-result path `intent unknown` |
| Archival delay | 30 min (code default) | Config | When archival runs | `intent unknown` |

##### 6. Outside the normal case (v4) — moved out whole.

- **No payable order:** the pickup goes out before the order exists (ISS-NBREC-32); a nameless lapse customer (ISS-NBREC-31); two open orders (ISS-NBREC-68).
- **Picked doesn't arrive:** a CSP-platform-only recovery (ISS-NBREC-27); a failed NAS-details lookup (ISS-NBREC-28).
- **Payout failure:** the failed mark and any new UPI ID roll back (ISS-NBREC-24); nothing retries (ISS-NBREC-66, ISS-NBREC-25); a lost result strands processing (ISS-NBREC-65).
- **Clashing updates:** a chat link flips customers to self-drop (ISS-NBREC-72 (Critical)).
- **Abuse that works today:** a second payout through a new order (ISS-NBREC-69 (Critical)); a redirected waiting refund (ISS-NBREC-250 (Critical)).
- **Who handles what's left.** **Nobody** handles failed or stuck payouts, forfeited refunds, archived customers' waiting orders, or pickups with no order: no queue, no alert. A Kapture reopen reverses no customer-side action (step 5). Only Engineering can close an order, fix a UPI ID or re-drive a payout (`inferred`).

##### 7. Work and cost today (v4) — moved out whole (truth owners now in v5 §1; reuse items kept as precedents in v5 §6).

- **Customer:** gives a UPI ID; can lose charges or the refund unexplained.
- **Wiom Hub user, Wiom CX user:** one customer at a time; a Kapture close releases the refund when the legacy task side doesn't (`inferred`).
- **CSP:** no work or money here, though a self-drop still raises a CSP pickup (ISS-NBREC-80).
- **Audit:** the order keeps no status history or waiver author; its paid time survives a flip to failed.
- **Truth owners:** order, amounts, UPI ID: customer profile service. Payout: payments service. Customer state, archival: customer backend. Charges: Polygon config. Netbox picked: legacy record, Kapture.
- **Reuse:** the customer profile service's by-customer route, which already returns deposit, late fee, pickup charge and refund (the app reads only order status and UPI flag); the order's stored config id; the per-order payout record; Wiom Hub's waiver and reminder; TAS's customer-addressed recovery event.

##### 8. Upstream and downstream (v4) — rewritten as v5 §6. Removed: "(all three completion paths, best-effort customer id)", the completion route's input checks, ISS ids.

- **Step 1** creates the order. **Step 5** closes it. **Step 6:** no link, so the CSP's charge and the customer's refund move apart (`inferred`).
- **Steps 3, 4, 8:** TAS's customer-addressed recovery event (all three completion paths, best-effort customer id) reaches only Asset Custody OS. The completion route refuses an empty customer id and drops the return method (ISS-NBREC-27, ISS-NBREC-142).
- **Why it exists:** to return the deposit held against the Netbox, less charges. **Depends on it:** the app's customer status, the Hub tab, refund messages.
- **Precedents:**
  - **CSP wallet withdrawal** retries a failed payout once, then reverses the debit; the refund does neither.
  - **Asset Custody OS's recovery-confirmed event** names the connection, not the customer; using it needs a subscription, dedupe and a legacy close (ISS-NBREC-38 (High); `inferred`).

##### 9. Issues here (v4) — moved out whole; Critical ones are v5 §7.

- ISS-NBREC-69 (Critical) · Double refund · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-72 (Critical) · Chat link waiver · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-140 (Critical) · Wrong step-up config · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-143 (Critical) · No config, no deductions · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-250 (Critical) · No caller check · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-252 (Critical) · Step-ups never land · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-30 (Critical) · Self-drop undone · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-23 (High) · ₹500 cap · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-24 (High) · Failure unrecorded · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-25 (High) · Re-run strands order · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-27 (High) · Completion route uncalled · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-28 (High) · Lookup skips refund · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-64 (High) · Late result reopens · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-65 (High) · False failure events · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-66 (High) · Failed refund never retried · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-68 (High) · Two open orders · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-71 (High) · ₹0 orders · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-86 (High) · Invented charge · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-88 (High) · Unpaid shown refunded · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-141 (High) · No refund floor · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-142 (High) · Charge follows choice · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-26 (High) · Recharge forfeits refund · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-29 (High) · Bulk closes skip refund · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-31 (High) · Nameless customer · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-32 (High) · Pickup before order · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-38 (High) · TAS completes before custody · [issues/04](../issues/04-photo-review.md)
- ISS-NBREC-70 (High) · Late fee mismatch · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-73 (High) · Cancel does nothing · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-80 (High) · Self-drop invisible · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-228 (High) · Archival strands refund · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-251 (High) · Exit pickup has no order · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-85 (Medium) · Self-drop overpromise · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-147 (Medium) · Endless grace period status · [issues/05](../issues/05-pickup-called-off.md)
- ISS-NBREC-170 (Medium) · Waiver hidden · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-244 (Medium) · UPI fix dropped · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-95 (Low) · Thin Hub panel · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-137 (Low) · Reminder limit · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-144 (Low) · Amount misstated · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-145 (Low) · Wrong step-up date · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-146 (Low) · Weak UPI check · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-148 (Low) · CSP mobile dropped · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-164 (Low) · Polygon settings unread · [issues/07](../issues/07-customer-refund.md)
- ISS-NBREC-229 (Low) · Unattributed close · [issues/07](../issues/07-customer-refund.md)

##### 10. Known and assumed (v4) — label line removed; unknowns kept in v5 §8 (questions 2 and 4 reworded).

- **`implemented`:** §1–§6 unless marked.
- **UNKNOWN:** (1) Does anything call the completion route? (2) How often do Wiom CX users close as picked in Kapture? (3) Live deposit, charges, tiers; refunds ≤ ₹0 or > ₹500? (4) Orders stuck in processing, failed, waiting, or closed after picked? (5) Can an archived customer reach a waiting order? (6) Does the customer gateway bind caller to customer? Logs, Kapture, Polygon and order data settle these.

### Moved from steps/08-after-recovery.md (v4 text, verbatim)

#### Moved out of steps/08-after-recovery.md (v4 → v5)

Verbatim v4 text that v5 no longer carries, headed by the v4 section it came from. Where a v4 section was rewritten
rather than cut, the whole v4 section is kept here and a note says where its surviving facts went.

##### Header (v4)

Netbox Recovery (NBREC) · step 8 of 8 · Status: DRAFT

##### 1. Boundary (v4) — rewritten as v5 §1. Removed: the late-handover exit (no caller, ISS-NBREC-163, Low) and "the old connection stays pending deactivation" (now in v5 §4 "Connection end").

**Entry.** The Netbox has left awaiting recovery; in this workflow step it is in one of four states.
- **In CSP stock (`IDLE`):** a scan or a Wiom Ops photo approval completed the pickup (steps 3, 4).
- **Awaiting hand-back (`RETRIEVAL_PENDING`):** raised by the CSP, a carry-fee cap recall, a self-drop accept, or exit offboarding.
- **Lost (`LOST`)** or **written off (`WRITTEN_OFF`)**.

**Exits.**
- **Returned (terminal):** a warehouse return from any state (actions 5–8).
- **Redeployed.** An install on a new connection moves the Netbox to deployed; the old connection stays pending deactivation.
- **Late handover** (via late-recovery hold) has no caller (ISS-NBREC-163).

##### 2. Normal path (v4) — rewritten as v5 §2 actions. Removed: ISS-NBREC-134 id on action 3.

Actions:

1. **Asset Custody OS** holds the recovered Netbox in CSP stock and opens a carry-fee spell where eligible.
2. **The CSP** redeploys, holds, or raises a return. **Asset Custody OS** moves a return to awaiting hand-back, marks the CSP as starter, and pauses carry fee. An accepted self-drop is a system return instead: its carry fee ends at once, and no CSP can cancel it.
3. **Asset Custody OS** emits return-requested; nothing consumes it (ISS-NBREC-134).
4. **A collector** (a "Wiom agent" in the CSP app; UNKNOWN who) takes the Netbox.
5. **The warehouse** logs it as by-CSP or by-RA; **the inventory system** marks it in warehouse.
6. **The inventory system** publishes one message per batch; **the bridge** calls Asset Custody OS once per Netbox.
7. **Asset Custody OS** moves the Netbox to returned, sets the returner, flags anomalies, closes carry fee and the custody episode.
8. **Asset Custody OS** emits device-returned for the current, else last, connection. **Connection Lifecycle OS** deactivates it from any state.
9. **Asset Custody OS** can re-dispatch a returned Netbox on a stock order, in a new episode.

##### 3. Decision points and information flow (v4) — the table is replaced by v5 §3 one-liners. Cells cut: ids, "Cancel, where stale data allows (ISS-NBREC-40)", "a 3PL return shows as a problem", "Days left may never run", "Revert, or scan" at timeout, "Admin" as a second actor on stock, the Wiom Ops "stuck exits" cell.

| Moment | Actor | Sees or hears | Can do | What the system knows | Mismatch |
|---|---|---|---|---|---|
| Netbox lands in stock | CSP, Admin | Stock, shown like never-installed stock | Redeploy, hold, return, declare loss | Carry fee may run; counts as free stock | Not told holding moves the ordering block (ISS-NBREC-187) |
| CSP raises a return | CSP | Days left on the custody window; a loss warning | Cancel | Return-requested reaches no one | Not told if or when a collector comes |
| Cap recall | CSP | A date 7 days from start | Nothing | Loss clock is the hand-back window | The shown date isn't the loss date |
| Exit S5 | CSP | An exit-stage push; Netboxes look like plain returns | Cancel, where stale data allows (ISS-NBREC-40) | Write-off may follow at once | Days left may never run |
| Collection | Collector, warehouse | UNKNOWN | Log by-CSP or by-RA | — | Warehouse sees no custody state |
| Return logged | CSP | No push, even for a payout; a 3PL return shows as a problem | Nothing | Returner, anomaly | A 3PL return reads as the CSP's problem |
| Return cuts a revived connection | Customer | Nothing | — | Deactivated | **Nothing tells** the customer |
| Hand-back timeout | CSP | Nothing until the deduction posts | Revert, or scan | Lost, Path A | Learns at deduction |
| Any time | Wiom Ops team | Asset Ledger: state, days in state | Mark lost | Anomalies, return events | No visits, anomalies, dropped returns or stuck exits shown |

##### 4. Rules, timers and money (v4) — rewritten as v5 §4. Removed: ISS ids (non-Critical), "(ISS-NBREC-13 (Critical))" and "(ISS-NBREC-188 (Critical))" now in v5 §7; "No returner id reaches custody" reworded.

- **Accept-all.** Asset Custody OS accepts a return from every state but returned; it flags, never rejects.
- **Returner.** By-CSP means the CSP; by-RA a third-party (3PL) returner; an unknown type counts as the CSP. No returner id reaches custody.
- **Disposition and flags.** A CSP return closes the episode as returned, a 3PL return as lost. Asset Custody OS flags every 3PL return and a CSP return from deployed; no readable service reads the flags.
- **Money.** From awaiting recovery, Compensation OS pays the recovery payout inside the payout cut-off (30 days, code default), whoever returned it (ISS-NBREC-13 (Critical)). From other states a return pays nothing and reverses no loss charge (ISS-NBREC-12). Carry fee closes on return, redeployment, recall, write-off and exit.
- **Inventory system.** By-CSP raises the CSP's eligible stock limit when the earlier status allows; by-RA logs a loss against the CSP. Its active-plan check: removed in code.
- **Hand-back timeout.** A sweep moves Netboxes past the window to lost, reason `RETRIEVAL_TIMEOUT`, priced Path A. It checks state and start date only (ISS-NBREC-183).
- **Write-off.** A second sweep picks the same Netboxes on its own window (ISS-NBREC-122). Payment Settlement OS posts a ₹0 forfeiture for it (ISS-NBREC-123). The CSP gateway routes the hand-back sweep for an outside scheduler; nothing routes the write-off sweep.
- **Cancel.** A CSP can cancel a CSP-started return while awaiting hand-back; Asset Custody OS checks the starter type, not which CSP, then restores the earlier state and resumes carry fee.
- **Cap recall.** At the carry-fee cap, Asset Custody OS recalls stock as a system return, paused CSP returns included.
- **Exit.** At S5, Asset Custody OS moves every Netbox with a legal move, deployed included, to awaiting hand-back, skipping awaiting recovery, lost and written off. On the same S5, Payment Settlement OS emits exit-completed, and Asset Custody OS writes off every Netbox awaiting hand-back (ISS-NBREC-188 (Critical)).
- **Connection end.** Connection Lifecycle OS's timer finaliser: removed in code; its completion route waits for a type nothing sends. For a recovered connection, only a warehouse return deactivates it (ISS-NBREC-07).

##### 5. Levers here (v4) — the Intent column is dropped; rows kept in v5 §5 (shown recall date renamed "Shown hand-back date": the gateway shows it for every hand-back, not only a cap recall).

| Setting or rule | Value and source | Who can change it | Effect | Intent |
|---|---|---|---|---|
| Hand-back window | no config fallback (unused field: 30 days) | Engineering | Hand-back → lost | intent unknown |
| Write-off window | no code default | Engineering | Hand-back → written off | intent unknown |
| Shown recall date | 7, code default | Engineering | Recall date shown | intent unknown |
| Carry Fee Idle Days Threshold | 7 days, code default | Engineering | When stock costs | deliberate |
| Carry-fee cap | 25, code default | Engineering | Cap, then recall | deliberate |
| Free-stock threshold | per type, no code default | Engineering | Hoarding path | deliberate |
| Unknown returner = CSP | rule | Engineering | Payout, disposition | deliberate (comment: "defensive") |
| No charge reversal on return | rule | Engineering | Charges stand | deliberate (a named rule in code) |
| Retrieval only at S5 | rule | Engineering | Exit hand-back start | deliberate (comment) |

##### 6. Outside the normal case (v4) — moved out whole (Critical ids 79, 191, 245 are v5 §7 hazards).

- **Exceptions.** A Netbox awaiting recovery at S5 stays with the leaving CSP (ISS-NBREC-37).
- **Abuse that works today.** A past holder can start a return of another CSP's Netbox (ISS-NBREC-191 (Critical)). A CSP can raise a return to clear the free-stock threshold, order, then cancel (`inferred`).
- **Half-done states.** Asset Custody OS never records a return whose hand-off failed (ISS-NBREC-79 (Critical)) or that repeats a same-type return (ISS-NBREC-245 (Critical)). The warehouse then holds a Netbox custody can time out and charge, with its connection open. Re-dispatch takes only returned Netboxes, so that one is stuck too (`inferred`).
- **Records that disagree:** inventory and custody (ISS-NBREC-78); bulk closes marked picked (ISS-NBREC-29); a Hub exit archiving a Netbox holder (ISS-NBREC-33); custody calling a pending connection closed (ISS-NBREC-206).
- **Failure and recovery.** A dropped return needs a manual confirm-return, which no Hub screen calls.
- **Who handles what's left.** Collection visits: UNKNOWN. **Nobody** handles a wrongful-pickup cut of live service, dropped or flagged returns, open connections, ledger splits, or exits stuck at S5 (ISS-NBREC-190).

##### 7. Work and cost today (v4) — moved out whole (truth owners now in v5 §1; reuse items kept as precedents in v5 §6).

- **CSP.** Stores Netboxes until collected; bears carry fee and the ordering block; risks Path A if nobody collects.
- **Wiom.** Pays for collection (cost UNKNOWN); loses Netboxes on dropped returns.
- **Wiom Ops team** (`inferred`). Reconciles by hand, if at all.
- **Truth owners.** Custody, returner, sweeps, free stock, Netbox Risk Exposure: Asset Custody OS. Physical stock, eligible limits: the inventory system. Connection end: Connection Lifecycle OS. Deposit, exit write-off: Payment Settlement OS. Payout, carry fee: Compensation OS.
- **Reuse.** Asset Custody OS's confirm-return (takes a returner type and id), anomaly flags and return-requested event; the Asset Ledger; the scan route's charge reversal; re-dispatch's trail.

##### 8. Upstream and downstream (v4) — rewritten as v5 §6. Removed: ISS ids, "a restore from lost raises it", "the CSP app does not offer it" (not re-verified), "step 7 (via the legacy record only)".

- **Feeds it.** Steps 3 and 4 (stock); steps 3 and 6 (loss); step 1 (exit); cap recall.
- **Why it exists** (`inferred`). One return closes custody and the connection, and lowers the CSP's Netbox Risk Exposure: a count of its Netboxes custodied, deployed, in stock, awaiting recovery, awaiting hand-back or in recovery hold. A recovery or install leaves the count unchanged; a loss, return or write-off lowers it; a restore from lost raises it. The CSP sees it only as NetBox credit (deposit-backed ceiling minus the count) and as ordering room.
- **Depends on it.** Step 6 (payout, Path A); step 7 (via the legacy record only); ordering; exit S6; re-dispatch.
- **Interfaces** (no folder yet): out to `netbox-warehouse-return`, which owns hand-back; shared with `netbox-stock-order` (free stock), `carry-fee-accrual` (spell, recall) and `shifting-flow` (the open connection); in from `csp-exit-journey`, `platform-initiated-exit` (S5 retrieval, write-off; ISS-NBREC-52 (Critical), ISS-NBREC-125).
- **Precedents.** The CSP gateway turns a "damaged" report on a held Netbox into a return with no charge; the CSP app does not offer it.

##### 9. Issues here (v4) — moved out whole; Critical ones are v5 §7.

- ISS-NBREC-13 (Critical) · 3PL return paid · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-52 (Critical) · Exit skips open charge · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-55 (Critical) · Non-holder carry fee · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-79 (Critical) · Dropped return, lost · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-188 (Critical) · Exit writes off in-use · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-191 (Critical) · Past holder returns · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-245 (Critical) · Repeat return dropped · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-07 (High) · Connection stays open · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-12 (High) · No charge reversal · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-29 (High) · Bulk closes · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-33 (High) · Hub exit archives holder · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-75 (High) · No reconciliation · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-125 (High) · Post-S4 payout strands · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-183 (High) · Charged for Wiom's delay · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-190 (High) · Exit gate never passes · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-228 (High) · Archival strands refund · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-37 (High) · Exit skips mid-recovery · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-78 (Medium) · Ledgers disagree · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-184 (Medium) · Agent handover as 3PL · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-194 (Medium) · Exit order block dead · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-40 (Medium) · Stale-data exit reversal · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-231 (Medium) · Never-installed stay closing · [issues/01](../issues/01-pickup-raised.md)
- ISS-NBREC-76 (Low) · Legacy chain unknown · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-122 (Low) · Write-off shadowed · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-123 (Low) · Write-off ₹0 · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-134 (Low) · Return request unheard · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-163 (Low) · Uncalled custody actions · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-167 (Low) · Unwritten values · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-187 (Low) · Recovery cuts ordering · [issues/08](../issues/08-after-recovery.md)
- ISS-NBREC-206 (Low) · Misleading connection flag · [issues/08](../issues/08-after-recovery.md)

##### 10. Known and assumed (v4) — label line and open design questions removed; unknowns kept in v5 §8.

- **implemented:** §1, §2, §4; §3's system column.
- **UNKNOWN:** who collects and schedules; a collector's return type (ISS-NBREC-184); whether anything calls the sweeps; whether exits reach S6.
- **Term mismatch (not resolved here):** the terminology file defines Netbox Risk Exposure as financial exposure net of the deposit; code holds a Netbox count (§8).
- **Open questions.** Should a CSP-typed return reverse a loss charge? Should a recovered connection close at recovery? Should a recall or exit hand-back be chargeable on timeout? Which ledger owns Netbox stock?


## v5 pass 1 (2026-10-06) · checker leads: replaced and moved text, verbatim

Every line below left the core or a step in this pass, either rewritten in place or moved here as failure handling or field-level detail (lead 26), or as a repeat of a fact whose one home is elsewhere (lead 25). The register carries new entries ISS-NBREC-254, -255 and -256; ISS-NBREC-140 is regraded to High.

### 00-core.md (before pass 1)

```text
  CAPP -- "return request, cancel, recharge" --> CB[Customer backend]
  CAPP -- "UPI ID, self-drop choice" --> CPS[Customer profile service]
  CB -- "build, close, refund the order" --> CPS
  CB -- "payment confirmed" --> CRV[CRV and CAEO]
  CRV -- "rescue intent" --> CL
  CL -- "deactivation started, rescue" --> ACO[Asset Custody OS]
  HUB --> GW
  GW -- "custody scan, accept return, mark lost" --> ACO
  INV -- "warehouse return" --> ACO
  PSO -- "payout and deduction pushes" --> NOTIF[CSP notifications]
| Customer app | — | Customer backend; customer profile service (through the customer gateway) | Return request, cancel, recharge; UPI ID and self-drop choice |
| Customer backend | Customer and plan state; the R15 lapse timer | Connection Lifecycle OS, legacy tickets service, customer profile service, CRV | Deactivation request; legacy pickup record; order build, close and refund trigger; payment confirmed; payout result relay |
| Customer profile service | Customer SD order: amounts, UPI ID, self-drop | Customer backend, payments service | Order and refund amounts; UPI payout request |
| CRV and CAEO | Customer access record | Connection Lifecycle OS | Rescue intent after a recharge |
| Connection Lifecycle OS | Connection state and stored deactivation reason | Asset Custody OS | Deactivation started; rescue; deactivation on return |
| Asset Custody OS | Netbox custody state, holder, loss reason; Netbox Risk Exposure | TAS, Compensation OS, Payment Settlement OS, Connection Lifecycle OS | Netbox entered recovery; rescued; recovery confirmed; lost; returned |
| TAS | Pickup task: state, member, deadline, photos, verdicts | CSP gateway, Asset Custody OS, CSP notifications | Task commands; recovery confirmed; task cancelled |
| CSP gateway | Nothing of its own here: the front door for both CSP apps and Wiom Hub's pickup screen | TAS, Asset Custody OS, Compensation OS, IVR service | Pickup and custody commands; reward line; masked call |
| Compensation OS | CSP entitlement: payouts and loss prices | Payment Settlement OS | Recovery payout; Path A or Path B loss charge |
| Payment Settlement OS | Wallet, CSP Security Deposit, dues | Compensation OS, Asset Custody OS, Exit OS | Credits, due collection, reversals, exit settlement |
| Inventory system | Warehouse stock | Asset Custody OS (through a bridge) | Warehouse return, by return type |
| Exit OS | Exit case and stage | Connection Lifecycle OS, Asset Custody OS, Payment Settlement OS | CSP-wide deactivation; offboarding hand-back; exit completed |
  S4 -->|final rejection| STUCK([Task stuck at the cap])
  S3 -->|report unable| LOST([Netbox lost])
  S2 -.->|customer recharges or cancels| S5[5 Pickup called off]
  S3 -.->|install bind or supersede| S5
| 2 Pickup assignment | Task opens pending → under way | Take it, name a member, wait, give up | CSP, Admin | [02](steps/02-pickup-assignment.md) |
| 3 Visit and scan | Under way → completed by scan, sent to photos, or cancelled by report unable | Call, scan, photos, give up | CSP, Admin, Technician | [03](steps/03-field-recovery.md) |
| 4 Photo review | Under review → completed, back to under way, or stuck at the cap | Who rules: verifier, timeout, Wiom Ops | CSP, Technician, Wiom Ops user | [04](steps/04-photo-review.md) |
| 5 Pickup called off | Recharge, cancel, install bind or supersede → task cancelled | Rescue-eligible reason? Plan active? Same CSP? | Customer, installer, CAEO | [05](steps/05-pickup-called-off.md) |
| 7 Deposit refund | Order created → paid after a close as picked; or waiting, failed, closed | Closed as picked? UPI ID on file? Recharge first? | Customer, Wiom CX user | [07](steps/07-customer-refund.md) |
| 8 Netbox back to Wiom | CSP stock or hand-back → warehouse return; redeploy; hand-back timeout; write-off | Redeploy, hold or return; return type | CSP, collector, warehouse; Exit OS | [08](steps/08-after-recovery.md) |
| Connection (Connection Lifecycle OS) | active `ACTIVE` · paused `PAUSED` · pending deactivation `PENDING_DEACTIVATION` · deactivated `DEACTIVATED`. A rescue needs the stored reason customer request `USER_DEACTIVATION_REQUEST` or pause exceeded `PAUSE_DURATION_EXCEEDED`; an exit's reason fails |
| Netbox custody (Asset Custody OS) | deployed `DEPLOYED` · awaiting recovery `CUSTOMER_RECOVERY_PENDING` · in CSP stock `IDLE` · awaiting hand-back `RETRIEVAL_PENDING` · lost `LOST` (Path B if the reason is `NOT_RECOVERED_FROM_CUSTOMER`, otherwise Path A) · written off `WRITTEN_OFF` · returned `RETURNED` |
1. **One start writes four records, each best effort.** The customer backend, customer profile service,
   Connection Lifecycle OS and Asset Custody OS each write their own; nothing retries or compares them, so a start
   can leave an order with no task or a task with no order. See [step 01](steps/01-pickup-raised.md).
7. **Report unable is an immediate ₹200 loss** for the recorded holder, whatever the reason; no Wiom team takes
   over. See [step 03](steps/03-field-recovery.md).
10. **The refund follows the legacy record, not the Netbox.** Only a close as picked releases it, and any plan
    activation closes the order, paid or not. See [step 07](steps/07-customer-refund.md).
    not told why a pickup started or ended, and sees a ₹50 credit before Compensation OS decides. A Technician is
```

### steps/01-pickup-raised.md (before pass 1)

```text
  Cu->>CA: picks self-drop or home pickup, enters UPI ID
  CA->>CA: checks the UPI ID is valid
    CB->>LEG: legacy pickup record keyed by NAS ID
  CB->>CB: on an unpaid lapse, R7 then R11 re-arm R15
1. The customer picks self-drop or home pickup and enters a UPI ID; the customer app checks the ID.
4. The customer backend queues a legacy pickup record keyed by NAS ID and sends Connection Lifecycle OS a
   deactivation request keyed by customer.
  home pickup with no UPI ID, and the customer profile service rewrites any open order to home pickup.
  included; an exit start keeps Exit OS's reason. The rescue in step 5 accepts only customer request and pause
  exceeded (`PAUSE_DURATION_EXCEEDED`).
- **Which CSP:** the connection's CSP, as Connection Lifecycle OS holds it; Asset Custody OS passes that CSP on.
- **R15 timing:** each recharge arms R15 at the plan-expiry date plus 15 days (UTC). On an unpaid lapse, R7 (about
  expiry plus 7 days) arms R11 four days later, and R11 arms R15 four days after that. The customer backend keeps
| R7 and R11 re-arm gaps | 4 days each (code default) | Customer backend release | When R15 fires after an unpaid lapse |
  must not rely on the stored reason or initiator, or widen the rescue and cancel gates on it; a fix spans the
  customer backend and Connection Lifecycle OS.
- ISS-NBREC-250 · the customer profile service and the customer backend take the customer's account from the
  request, with no caller check · must not add return, UPI or close actions on these routes without a
  customer-bound caller check.
```

### steps/02-pickup-assignment.md (before pass 1)

```text
  TAS->>TAS: looks up customer and place once, best effort
  Note over CSP: Payout line shows until the deadline passes
1. TAS checks for an open task on the Netbox, looks up the customer once, and opens a pending task for the
   signal's CSP.
  custody scan or the timed loss.
- **CSP and Admins, before acting:** the payout line disappears once the deadline passes, yet Compensation OS still
  pays until its own cut-off ([step 6](06-csp-money.md)).
- **Naming a member:** allowed in pending or under way; it changes no state, and TAS counts each reassignment.
  ₹200 value, and arms no loss timer. The first loss charge stays.
- ISS-NBREC-18 · the CSP gateway prefers a CSP id in the request path to the token, and TAS checks only that id ·
  must not rely on a path CSP id to scope a pickup action; take identity from the token.
- ISS-NBREC-11 · the Blocked pickup correction reopens a lost Netbox without reversing its loss charge or arming a
  loss timer · must not build on the reopen; any path out of lost must reverse the charge, and any path back
  needs a loss timer.
```

### steps/03-field-recovery.md (before pass 1)

```text
        Note over CSP,APP: success sheet with the payout amount the task carries
4. The app reads the Netbox id from the barcode or the label text, in 7-second attempts with no cap. A read that matches the task's Netbox passes only if enough label words also show.
- **CSP:** the success sheet shows the task's payout amount, or ₹50 when the task carries none, before Asset Custody OS or Compensation OS has acted. The CSP app shows success for any confirmation failure except a refusal for identity or state.
- **Order of records.** TAS completes the task and emits *recovery confirmed* first. Asset Custody OS then moves the Netbox only if it still awaits recovery. TAS looks up the customer for the event; a failed lookup sends the event with no customer.
- **Who pays the charge.** Compensation OS charges the CSP that Asset Custody OS records as holder, not the user who reported. The reason chosen does not change the charge.
- **Identity.** TAS checks only the CSP id; it holds no member check on these commands. The CSP gateway takes the CSP id from the request path when the path carries one, else from the token.
- **Money.** Recovery payout ₹50 (local config), paid only for CSP pickup, customer return or warehouse return. Non-recovery charge ₹200 (**code default**), against the CSP's Security Deposit. Compensation OS credits and charges the CSP, never the Technician. Detail: [step 6](06-csp-money.md).
| Label-text check | 25% of 27 label words (**code default**, a constant in the CSP app) | App release | Rejects a matched read whose label text falls short |
| Scan attempt length | 7 seconds, no cap on attempts (**code default**) | App release | How soon "try again" shows |
| Where the CSP id comes from | request path over token, in the CSP gateway | Engineering | Who can act on a pickup |
| Non-recovery charge | ₹200 (**code default**) | Deploy setting, Compensation OS | Cost of giving up |
| Recovery payout | ₹50 (local config) | Deploy setting, Compensation OS | Reward for a recovery |
- ISS-NBREC-19 · the named permission checks in TAS and Asset Custody OS let any token through · must not count them as access control.
- ISS-NBREC-63 · any member of the CSP can acknowledge, send photos, report unable or confirm on a pickup delegated to someone else · must not rely on delegation to limit who acts.
- ISS-NBREC-47 · confirmations from this step reach Compensation OS with no recovery start time, so the 30-day payout cut-off never applies · must not rely on the cut-off as a cap.
```

### steps/04-photo-review.md (before pass 1)

```text
    TAS->>VER: both photos for checking, errors ignored
3. TAS sends both photos to the external verifier, ignores any error, and sets a verdict timer.
- **Verdict intake.** TAS drops repeat callbacks and any verdict on a task that has left review. It checks the task state only, so a verifier rejection after a verifier approval still reopens the task.
- **Wiom Ops decision.** TAS accepts it only while the photo check is pending. A reject needs a reason of 10 to 500 characters. TAS records no approver.
| Reject reason length | 10 to 500 characters (**code default**) | Deploy setting, TAS | TAS refuses a Wiom Ops reject outside it |
- ISS-NBREC-47 · a Wiom Ops approval reaches Compensation OS with no recovery start time, so the 30-day payout cut-off never applies · must not rely on the cut-off to cap photo-approved payouts.
- ISS-NBREC-18 · photo sends trust the CSP id in the request path · must not treat a photo attempt as sent by the task's CSP.
- ISS-NBREC-63 · any member of the CSP can send photos on a pickup delegated to someone else; TAS's member check for photo sends has no caller · must not rely on delegation to limit who submits proof.
- ISS-NBREC-19 · the named permission checks in TAS let any token through · must not count them as access control on verdicts or photo sends.
```

### steps/05-pickup-called-off.md (before pass 1)

```text
- **Exit, not called off:** the call-off fails a gate, and the recovery carries on.
    Note over CA: shows success whatever the reply says
- **Customer cancels, plan ended** → the customer backend sends a message and changes nothing else; the recovery carries on.
- **Customer:** sees a cancel offer whenever the order is still created, whatever the plan state; on an ended plan the cancel moves nothing on the CSP platform.
- **Customer-side money.** A cancel on a running plan closes the order with no refund. A recharge closes the order in any status, which ends a refund owed ([step 7](07-customer-refund.md)).
| Order close on recharge | any status; code | Engineering | A recharge ends a refund owed |
- ISS-NBREC-81 · Connection Lifecycle OS stores every customer-backend start, lapse included, as a customer request, so each passes the rescue and staff cancel gates · must not rely on the stored reason or initiator, or widen either gate on it.
```

### steps/06-csp-money.md (before pass 1)

```text
- **CSP, scan match or photo approval:** hears the amount (₹50 when no amount is set) is in the wallet, before Compensation OS decides; it may decide ₹0.
- **Payout gates.** Method first: CSP pickup, customer return and warehouse return pay; internal-team and unknown methods pay ₹0. The 30-day cut-off (code default) applies only when the confirmation carries the recovery start time. Asset Custody OS clears that time before sending on the main pickup route; the custody-scan and warehouse routes keep it.
- **Carry fee.** When Asset Custody OS moves a recovered Netbox to in CSP stock, it opens a fresh carry-fee spell for any Netbox ever deployed, whatever the method ([step 8](08-after-recovery.md)).
| Recovery payout amount | no fallback; local config ₹50 | Engineering | Payout, and the reward line the CSP sees |
| States Wiom Ops can mark lost | no fallback | Engineering | Whether Wiom Ops can mark an awaiting-recovery Netbox lost at the Path A price |
- **Precedents:** `installation-payout-credit` checks the CSP's posture, and `wallet-posture-ladder` holds money on fraud; the recovery payout does neither. FPV holds and the Wiom Finance team's adjustment batch correct money by hand, outside this workflow.
- ISS-NBREC-13 · a third-party warehouse return pays the holding CSP the recovery payout · must not treat this payout as proof of a CSP recovery.
- ISS-NBREC-18 · a CSP can act on another CSP's pickup, so a false report unable charges the victim ₹200 · must not rely on a path CSP id or a confirmed recovery as proof.
- ISS-NBREC-20 · a recovery confirmation trusts the caller's CSP and method, and pays them · must not rely on either field as checked.
- ISS-NBREC-52 · exit pays out the wallet and deposit while a Netbox charge stays open · must not treat a clean exit as settled debt, or add a charge assuming exit collects it.
- ISS-NBREC-55 · an internal-team recovery opens carry fee on a CSP that never held the Netbox (latent) · must not build "Wiom collects it" on this route until charging reads the custody flag.
- ISS-NBREC-59 · Wiom Ops's recovery and loss endpoints check no identity, so payouts, charges and reversals move under any name · must not trust the recorded actor or add money-moving actions there.
- ISS-NBREC-60 · the custody-scan confirm does not check the holder and pays the caller · must not move money at confirm without rechecking the holder.
- ISS-NBREC-79 · a dropped warehouse-return signal lets a returned Netbox turn lost and charge the CSP · must not charge on timeout without checking warehouse returns.
```

### steps/07-customer-refund.md (before pass 1)

```text
- **Customer, payout asked for twice on one order:** the payments service answers the repeat as a success, so the
  customer gets a second refund-started message even when the first payout failed.
  charge and leaves the late fee as it was. A lapse re-raise sends self-drop off.
- **Closing:** any plan activation closes the open order, whatever its status. A recharge after the pickup
  therefore forfeits an owed refund.
- **Caller checks:** neither the customer profile service nor the customer backend checks who calls. The UPI
  check is format only: an "@" and 5 to 100 characters.
| Closing on recharge | Any plan activation closes the open order (code) | Code release | Whether recharge forfeits an owed refund |
- ISS-NBREC-30 · R15 and R25 re-raise with self-drop off and add the pickup charge back · must not let a lapse
  step overwrite the customer's choice or a sent amount.
- ISS-NBREC-140 · Step-ups price from the customer's current config, not the order's · must not treat the current
  config as the order's.
- ISS-NBREC-250 · Neither refund service checks the caller · must not trust a request's account or UPI ID, or
  add refund, UPI or close actions without a customer-bound caller check.
```

### steps/08-after-recovery.md (before pass 1)

```text
    ACO->>ACO: deployed to awaiting hand-back as a system return, carry fee ends
  Note over CSP: a system return offers no cancel
- **Carry-fee cap recall, accepted customer drop-off, exit retrieval** → a system return the CSP cannot cancel.
  starter type, not which CSP asks.
```

## v5 pass 2 (2026-10-06) · grader leads: replaced text, verbatim

Lines rewritten in this pass (grader round 1). Nothing was cut; each line below was replaced in place by a corrected or extended version. New register entry ISS-NBREC-257; ISS-NBREC-254's cause rewritten.

```text
steps/05 §1: The customer backend closes the customer SD order and the legacy pickup record.
steps/05 §1: backend has already closed the order and closed the legacy record as retained, and never learns the outcome:
steps/05 §2: CB->>LEG: close the legacy pickup record as retained
steps/05 action 3: The customer backend asks the legacy tickets service to close the open legacy pickup record, and any cash-collection record, as retained (RECOVERED, here: the customer kept the service).
register ISS-NBREC-254 cause: Nothing in the code read moves a connection to another CSP: the reassignment-complete event has consumers but no publisher, so a split comes from existing data (inferred: mostly migration).
```

## v5 pass 3 (2026-10-06) · grader round 2 leads: replaced text, verbatim

Lines rewritten in place in steps/03 and steps/06 (nothing cut). ISS-NBREC-41's effect extended; it stays High.

```text
steps/03 diagram: APP->>TAS: recovery confirmation with a proof image link
steps/03 diagram: else photo path: scans keep failing
steps/03 action 4: The app reads the Netbox id from the barcode or the label text, in timed attempts with no cap. A read that matches the task's Netbox passes only if enough label words also show.
steps/03 action 5: On a match, the app uploads a proof image, then sends recovery confirmation.
steps/03 action 6: A delegated Technician does the same in the Technician App.
steps/03 branch: Scans keep failing → the CSP or Technician sends two photos → step 4.
steps/03 §3: the success sheet always shows the app's built-in ₹50: for pickups the CSP gateway sends an empty commission field, and both apps build the sheet from it.
steps/03 §4 Proof: Asset Custody OS passes no proof link onward; the proof image link lives only on the TAS task.
steps/03 §5: Label-text check | a share of the label words (code default, a constant in the CSP app) | App release | ...
steps/03 §5: Scan attempts | timed, no cap on attempts (code default) | App release | How soon "try again" shows
steps/06 §5: Collection-run and loss-sweep schedulers | built-in scheduler on by code default; an outside caller UNKNOWN | ...
```

## v5 pass 4 (2026-10-06) · terminology pass (owner rulings)

A wording pass; no fact changed. Code identifiers and state meanings moved from the core and the steps into
`NETBOX-RECOVERY-TERMINOLOGY.md`, and core §6 now gives only plain names, the steps each state spans, and who moves
it. One fact moved: step 08 §8's unknown "Netbox Risk Exposure: the terminology file defines it as financial
exposure net of the deposit; code holds a count. The terminology owner settles it." is settled by the owner's
ruling. The count is now Outstanding Netbox Count, and core §6 says Netbox Risk Exposure is not computed in code
today.

## v5 pass 5 (2026-10-07) · front-end and back-end restructure

States were re-derived from each status field's definition in code (`02-lifecycles.md`). What the old folder
named as a state but the code does not store as one, and where it went:

| Old folder "state" or record | What code shows | Where it is now |
|---|---|---|
| Loss reasons (not recovered from customer, hand-back timeout, Wiom Ops loss) | A text field on the custody record, not the status field | Conditions on Netbox custody transitions; terminology §1 |
| Task cancel reasons (rescued, CSP reported unable) | A separate reason field on the task | Conditions on Pickup task transitions; terminology §1 |
| Connection deactivation reasons (customer request, pause exceeded) | A stored reason, not the state | Conditions on Connection transitions; terminology §1 |
| Return starter (CSP-started, system) | A field on the custody record | Conditions; terminology §1 |
| Legacy record "closed as picked", "closed as retained" | Resolution types; the record's status field is OPEN, RESOLVED or CLOSED, and a pickup record passes through RESOLVED to CLOSED in one update | Legacy pickup record lifecycle, with the resolution type as a condition |
| Customer status "active", "grace period" | Computed on each read from plan dates (the app's status); the day-15 lapse check also computes its own | Plain words in 01-actions.md. The stored payment status (PAID … REMOVED) is the Customer status lifecycle; this workflow writes only REMOVED |
| CSP due "disputed" | DISPUTED_PENDING_REVIEW is documented on the field; no code writes it | Listed in the CSP due states table as never written |
| "Not actionable by the CSP" (final rejection) | A flag on the task | Condition on Pickup task: VERIFICATION_PENDING → IN_PROGRESS; terminology §1 |
| Journey codes S1–S8 | Diagram node names, not code | Removed from the terminology file; the journey's node ids are now J1–J8 |
| Compensation posture (payout frozen, exit settled) | A stored field moved only in other workflows | Terminology §3 records, not a lifecycle |
| Custody episode outcome (liability disposition, physical outcome) | Written once when an episode closes; no transitions | "Also moves" on Netbox custody: … → RETURNED; terminology §3 |
| Payment Settlement OS's own Netbox custody copy (ISSUED, ACTIVE, RETURNED, LOST, DAMAGED, WRITTEN_OFF) | Defined and synced as reference data; no code in the snapshot writes it | Not a lifecycle: this workflow never moves it and no step reads it |
| Custody scan session status (OPEN, EXHAUSTED, EXPIRED, CONSUMED) | Stored, but no step's design depends on its value | Not a lifecycle; the custody scan's need for a live session is a condition |
| Inventory system's own device status | A separate ledger beside custody | Core §9 (two ledgers); not modelled |

"Reassigned" stays: REASSIGNED is a value of Asset Custody OS's custody status field, written only by the
reallocation handler, which no code triggers. PROOF_SUBMITTED is a value TAS passes through in memory and never
stores; it is listed with that meaning.

Step §3 "What each actor sees" moved, line for line, into the action rows of `01-actions.md`; the core's actor
"what they can do" column became the action tables. The core's systems table and journey table were dropped as the
template requires: what each system owns now lives in the lifecycles and in each step's "who owns the truth", and
each step's boundary holds its own entry, exit and decision points.

New fact found while re-deriving: a custody scan of a LOST or WRITTEN_OFF Netbox emits *custody reconfirmed*, on
which Connection Lifecycle OS deactivates the connection (Connection: PENDING_DEACTIVATION → DEACTIVATED). Step 8's
"connection end" rule now names it beside the warehouse return. The custody scan of a Netbox in
CUSTOMER_RECOVERY_PENDING records the recovery method CSP pickup.

## v5 pass 6 (2026-10-07) · checker leads on the restructure

Correction to pass 5's "new fact": a custody scan of a LOST or WRITTEN_OFF Netbox does not end the connection in
this workflow. *Custody reconfirmed* carries a connection only when the custody record still links a live one;
entering CUSTOMER_RECOVERY_PENDING flags the connection deactivated, so the event carries none and Connection
Lifecycle OS no-ops. The connection stays PENDING_DEACTIVATION and rescuable. Step 8's connection-end rule, the
Connection lifecycle rows and diagram, and the custody-scan action now say so.

Replaced text, verbatim:

```text
02-lifecycles Connection PENDING_DEACTIVATION meaning: A deactivation has started; stays here until a warehouse return, a custody scan of a lost Netbox, or a rescue
02-lifecycles Connection: PENDING_DEACTIVATION → DEACTIVATED | Asset Custody OS's *Netbox returned* (warehouse return) or *custody reconfirmed* (custody scan of a LOST or WRITTEN_OFF Netbox) | ... | The Netbox's current or last connection. ...
02-lifecycles Netbox custody: LOST, WRITTEN_OFF → IDLE also moves: *Custody reconfirmed* to Payment Settlement OS (CSP due: PENDING, SETTLED → REVERSED) and Connection Lifecycle OS (Connection: PENDING_DEACTIVATION → DEACTIVATED); a reversal push
02-lifecycles Customer security deposit order: FAILED → PROCESSING | A second release | ... | A new payout request
02-lifecycles Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING condition: ... a cap recall and exit retrieval record a system return
steps/08 Connection end: For a recovered connection, the readable paths that deactivate it are a warehouse return and a custody scan of a LOST or WRITTEN_OFF Netbox.
steps/03 §3 Report unable. Asset Custody OS acts only on this cancel reason. It records IDLE as the state to restore if the Netbox turns up, stops carry fee, cancels the loss timer and lowers the Outstanding Netbox Count by one.
steps/03 §3 Custody scan. Asset Custody OS needs a where-found note and a state token from its own resolve call. It pays the CSP named on the request, as a CSP pickup.
steps/05 §3 The staff cancel needs exactly one PENDING_DEACTIVATION connection for the customer, stored as a customer request, and makes up a prior customer-access state, so Customer Access Entitlement OS's own checks never run on it.
steps/07 §3 Closing: any plan activation closes the open order, whatever its status. A payout result arriving later writes SUCCESSFUL or FAILED over CLOSED, ...
steps/04 §3 Wiom Ops decision. Offered only while Photo check: PENDING. A reject needs a reason. TAS records no approver.
steps/02 §3 Blocked pickup: ... It arms no loss timer of its own, and the first loss charge stays.
steps/01 §3 Legacy record: one OPEN record per NAS ID under 50 days old; a new request closes the older one with resolution retained and opens a fresh one.
```

The restated conditions moved to their one home in 02-lifecycles.md (rows extended where a fact was only in the
step). New register entry ISS-NBREC-258 (Medium): Wiom Ops mark lost leaves the carry-fee state behind.

## v5 pass 7 (2026-10-07) · grader round 3 leads

New rows and lifecycle: CSP app: open the Connections list; Chat: ask to cancel the pickup; Wiom Hub: approve and
reject on Pickup Tickets; the Legacy photo check lifecycle (slot service: PENDING, APPROVED, REJECTED); register
ISS-NBREC-259 (High, needs data; Critical if the legacy task service is live and reports an approval as
recovered). The Hub customer-detail row now names the legacy collected flag and status; the Kapture rows name the
legacy task removal and the photo row it leaves PENDING.

Repetitions removed (fact → its one home), replaced text verbatim:

```text
Picked close side effects → 02-lifecycles Legacy pickup record OPEN → CLOSED (picked) row.
  Removed: Customer status row also-moves "Frees the Netbox in the legacy inventory, revokes autopay, schedules archival 30 minutes later, releases the refund"; steps/07 action 5 "frees the Netbox in legacy inventory, stops autopay, marks the account removed, schedules archival and releases the refund, ignoring any failure of that last call"; steps/07 diagram "free the Netbox in the Netbox remote service, stop autopay, mark the account removed, schedule archival"; steps/05 branch "the customer backend frees the Netbox, marks the whole account removed, revokes its autopay and schedules archival 30 minutes later, while the customer is live on the new connection".
Custody scan leaves the connection PENDING_DEACTIVATION → 02-lifecycles Netbox custody LOST, WRITTEN_OFF → IDLE row.
  Removed: Connection row "*Custody reconfirmed* would do the same only when the custody record still links a live connection, which never holds for a Netbox lost through this workflow"; steps/05 "the scan leaves the connection PENDING_DEACTIVATION, and the Netbox sits in IDLE where a rescue cannot restore it"; steps/08 "A custody scan of a LOST or WRITTEN_OFF Netbox leaves the connection PENDING_DEACTIVATION and rescuable ..., so a later recharge revives it with no Netbox"; 01-actions custody scan "The connection does not move: it stays PENDING_DEACTIVATION and rescuable".
Exit-retrieval stale starter → 02-lifecycles Netbox custody RETRIEVAL_PENDING → IDLE row.
  Removed: IDLE, CUSTODIED → RETRIEVAL_PENDING condition "so a stale CSP starter from an earlier cancelled return lets the exiting CSP cancel it"; steps/08 branch "Exit retrieval sets no starter, so a stale CSP starter left by an earlier cancelled return lets the exiting CSP cancel it and restore the old state before the write-off".
Supersede → 02-lifecycles Pickup task (new) → PENDING_PICKUP row.
  Removed: steps/02 "an open task for the same Netbox on an older connection means the Netbox moved on. TAS cancels it as rescued and opens a new task for the new episode"; steps/05 "→ TAS cancels the old task as rescued and opens a new one".
Carry-fee closers → 02-lifecycles Carry fee "Stays in step by" (settled from code: closed by a warehouse return, an install, an accepted self-drop, exit retrieval, a write-off, the CSP's mark as lost, the hand-back sweep, a swap and a reallocation; a cap recall leaves HARD_CAP_REACHED; a Wiom Ops mark lost leaves the value).
  Removed: steps/08 "A warehouse return, an install, a system return, a cap recall, a write-off and exit retrieval close it"; lifecycles "a system return, a write-off and most losses clear it".
Blocked by supply on a paused landing → 02-lifecycles Customer access row.
  Removed: Connection row "Customer Access Entitlement OS marks the customer blocked by supply and opens a supply obligation"; steps/05 branch "Customer Access Entitlement OS marks the customer blocked by supply and opens a supply obligation".
Steps 6 and 7 never link → steps/07 §5.
  Removed: core §4 "the CSP can be charged while the customer is refunded, or earn while the customer gets nothing."
```

## Cross-folder leads pass (2026-10-09)

Leads N1 to N8 from the cross-folder checker, all fixed from the 2026-10-08 snapshot; none rejected.
- **N1, N2, N7, N8** · core §8 rewritten: folder names with the slugs each covers; swap, restore and shifting split
  into their own rows; recharge row carries the plan-closes-order and legacy-close facts; a new Out row for ISP
  renewal work left open at a pickup start (detail in step 1 §5, defect owned by recharge-to-isp-renewal's
  register as ISS-RECHARGE-15, so no NBREC id). Step pointers in steps 3, 5, 7, 8 now name folders.
- **N3** · Netbox custody: both swap-commit rows added; step 8 entry names the swap as a road into hand-back.
- **N4** · rescue and install split into two rows; DEPLOYED → DEPLOYED added. The install signal writes the new
  connection and customer but not the current-connection link, so a deactivation start keyed on the first
  connection still recovers the Netbox, and one on the second finds none.
- **N5** · Connection: warehouse return from REQUESTED and PENDING_INSTALL, and custody reconfirmed naming a
  connection, added; *connection deactivated*'s effects (Customer access, service tasks) named.
- **N6** · Customer access: start row and pointer to recharge-to-isp-renewal for the other moves; Connection copy
  start row.
- **Snapshot difference:** the folder said a swap clears Carry fee, citing the older direct-swap handler. In the
  2026-10-08 snapshot the swap goes through the saga, which zeroes accrual and leaves the value
  (service-task-to-resolution's ISS-SERVICE-24). Fixed in Carry fee "Stays in step by".
- **For the orchestrator:** address-to-install's ISS-INSTALL-07 (Critical: one Netbox installed at a second home;
  formerly booking-to-install's ISS-BOOKING-09, a retired folder) reaches step 1 here: the pickup follows the first
  connection. The lint now accepts a sibling folder's Critical id, so step 1 cites it as a design hazard (2026-10-10);
  no NBREC entry mirrors it.

## Owner rulings pass (2026-10-14)

Rulings N1, N3, N4 and S3 from `context/_maintainer/runs/2026-10-13-terminology-pass/prompts/rulings-2026-10-14.md`.
- **N1** · "carry-fee grace", "idle threshold" and bare carry-fee "grace" now read **Carry Fee Idle Days Threshold**;
  "top-up grace deadline" and "grace deadline" now read **Top Up Deadline**. The two folder rows went (global v0.7
  rows cover them); the clash row now points to the global names.
- **N3** · ISS-NBREC-260 (Medium): the grace period has no zone input and two code defaults (15 read, 21 declared
  and read nowhere). Step 1 gained a lever row and an unknown. recharge-to-isp-renewal cites the issue.
- **N4** · UAF's `NETBOX_PICKUP` family is the home feed's pickup group as UAF reads it to build the home-screen
  task banners. New action row "CSP app: open the home screen"; step 2 rule, lever and owner line; core §3 edges
  and §8 row; Pickup badge intro. Main finding: the overdue banner counts a pickup only by its badge (passed
  through by the gateway, never promoted from the deadline), so with TAS's scheduler off pickups never raise it,
  while the group line does count them overdue from the deadline. Not raised as an issue (display divergence of
  the same kind as ISS-NBREC-101 and ISS-NBREC-207; owner may want one).
- **S3** · not applicable: the folder names only the IVR PIN the CSP app holds; the customer's PIN never appears.

## Revise 2026-10-14 (fresh author, 2026-10-08 snapshot)

**What changed in the main files.** `01-actions.md` rebuilt from the closed interface inventory (14 files): every
row ends as an action or as "not design-level" with a reason. New action rows: Customer app: open the pickup
summary; CSP app: open the pickup list; CSP app: work a pickup in the older pickup flow; CSP app: open the Netbox
tab; CSP app: open a Netbox's detail; CSP app: see the daily deduction notice; Technician App: open a named pickup
(was "see named pickups"). Removed: Technician App: report unable (the dialog never opens; ISS-NBREC-208 withdrawn,
ISS-NBREC-261 added). Two rows added to the inventory by the author: the Unified Attention Framework's task banners
(presenters) and Wiom Hub's customer exit request (wiom-hub-2). Router: history and past-work rows. Every As of now
2026-10-14.

**Code moved since the provenance refs:** see `sources.md`, "Revise 2026-10-14". Nothing in the moved code changes a
design fact here. Detail: the customer backend's archival now marks the customer record `Archive` instead of
suffixing the mobile number; ISS-NBREC-228 (suspected) still reads the same.

**Screens with no live entry or debug-only (not design-level; kept for implementation):**
- Dispute form and "dispute under review", escalation notice, the CSP's Security Deposit profile, settlement detail,
  exit settlement, loss feed and the "+₹50 recovery" screen are reachable only from the Netbox debug panel (no
  in-app caller, no deep link). Their figures are fixed text: a dispute "NB-00891 · ₹200", "15 May 2026", an
  escalation "₹15,000". The dispute form submits nothing to any server. If one of these is wired up, every figure
  must come from the server first.
- The Netbox detail's pickup-executor sheet holds a fixed sample member list and no button opens it.
- The walk-in "Accept Return" screen and the batch return (three or more) have no live entry: the older Netbox home
  has no caller, the newer home's return section is commented out, and TAS never sends the task family whose group
  card opens the batch screen. The Recovery List screen has no caller or deep link; its rows do nothing on tap.
- The earlier pickup detail (the one built around the `nbrec.banner.*` keys) is commented out; the live detail folds
  acknowledge into start and naming.
- The deposit history's Netbox-credit list is commented out ("until BE ships credit event computation").

**Older pickup flow, Netbox-detail door:** the flow runs with no view model, so it sends nothing during its steps;
its photo path lands on a success screen and a ₹50 reward screen ("for successful pickup"); its end always calls
the accept-customer-return route, whatever happened inside; that call's own failure is observed by no screen (a
sheet built for it is never shown).

**Labels:** three keys carry different English text in two label files (`drilldown.title.netbox_pickup`,
`overflow.support`, `exit.title`); two cited keys exist in no label file (`return.batch.error`, `condition.error`),
so the app shows "—" in release builds. Detail: `_maintainer/interfaces/csp-app-7.md`.

**Display defects kept as notes:** the Netbox detail's skip-setup and revert-condition sheets show the return flow's
failure text; the Agent Visit sheet's days-left line is commented out pending a server field; Wiom Hub's Order
Request list (Netbox ordering) shows no error on a failed load.

**Exit timers:** see `sources.md` ("Exit OS timers (units)"); no value is stated in the folder, so no unit claim.

## Fix pass 3 (2026-10-15) · round 1 grader leads

**The picked route (ISS-NBREC-27, ISS-NBREC-267).** Earlier entries in this file that say the customer backend's
completion route "has no caller", "only Asset Custody OS subscribes" or "the scan releases no refund" (the pre-v4
copies of ISS-NBREC-27 and the v5 card tables) are superseded: the route's request is TAS's customer-addressed
recovery event, field for field, and whether the routing registry lists the route is registry data. Implementation
notes that change no design:
- The route frees the Netbox by the id in the call (TAS's custody Netbox id); the legacy door frees it by the id the
  Netbox remote service returns for the customer's NAS ID. Whether the two ids are the same for every Netbox is
  UNKNOWN; if not, the picked route's Netbox release does nothing.
- The route ignores the call's recovery method, CSP id, task id and time; only the customer id and Netbox id are read.
- A test fixture in the Unified Attention Framework's repo (`csp-attention-framework-service/tests/test_datadog_schema_discovery.py:15-29`)
  quotes a log line of TAS dispatching this event to the route. That is not code truth; settle the routing from
  the registry's list of routes for the event.
- TAS's approval path sends the event with no proof reference and no causation id; the scan path sends the proof
  reference (a blank image, ISS-NBREC-41). The customer backend reads neither.

**Report-unable reason (ISS-NBREC-268).** The chosen reason survives only in TAS's application log and in the CSP
app's analytics event `recovery_unable_reported` (property for the reason code; the text only for "other").

**Charge lists (ISS-NBREC-269).** The gateway comment beside the pickup list's charged tab says its upcoming row
label follows a design note; the missing-Netbox list's charged tab sends no label and so reads "charged so far".
Payment Settlement OS returns each row's scheduled and collected dates; the gateway drops them.
