# Interfaces — service-task-to-resolution — presenters

Server-side code that decides what a service-task/restore interface shows. Code paths are relative to
the repo named at each row's first mention, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`.

## Rows

### Interface: CSP app — Home feed, RESTORE (service task) card
- **Reached from:** `GET /home/feed` (v1, frozen shape), `GET /home/v2/feed` (one card surface per family)
  and `GET /home/v2/archive` (cards older than the inline window), all in
  `csp-os-yaml/services/csp-gateway-service/.../feed/controller/HomeFeedController.java:36-78`, delegating to
  `HomeFeedService.buildFeed` / `buildFeedV2` / `buildArchiveV2`
  (`.../feed/service/HomeFeedService.java:73-163`). `cspId`/`role`/`cspUserId` come from the JWT
  (`HomeFeedController.java:39-43, 84-94`); a `TECHNICIAN`-role caller sees only cards whose
  `executor_id` matches their own `cspUserId` (`HomeFeedService.java:325-331`).
- **Shows, and what decides it:** for a `taskFamily="RESTORE"` card
  (`TasQueueCardUpstream.java:18`, flagged `isRestore` at `HomeFeedService.java:525`): icon `"healing"`
  and label key `"task.type.restore"` (`.../feed/service/TaskFamilyLabels.java:17,27`, applied at
  `HomeFeedService.java:606-607`); `current_state` is the raw TAS state untouched — RESTORE gets no
  state synthesis, unlike NETBOX_PICKUP/INSTALL (`HomeFeedService.java:536-544`); `timer_state`
  passes through `threshold_state`, promoted to `"overdue"` at query time if the deadline has already
  passed and upstream still reads `"normal"` (`HomeFeedService.java:487, 681-686`); `accent` is
  `accentType` lowercased, default `"default"` (`HomeFeedService.java:488-489`); `locality` is a zone
  name resolved against the capacity-coverage service on v2 (raw zone id on v1, where the lookup map is
  empty) (`HomeFeedService.java:608, 197-222`); `is_csp_actionable` is TAS `cspActionable`, null→false
  (`HomeFeedService.java:618`); `is_terminal` is TAS `isTerminal` (RESTORE never hits the
  `VERIFICATION_PENDING` exception, which is INSTALL-only) (`HomeFeedService.java:620-623`);
  `device_id` is populated only for RESTORE, ACS-resolved (`HomeFeedService.java:641`); `issue_type` is
  populated only for RESTORE = TAS `secondarySubtype`, forwarded untranslated — the app itself computes
  `typeLabelKey = "issue." + issueType` and resolves text from its own local label bundle
  (`HomeFeedService.java:648`; `TasQueueCardUpstream.java:79-84`; same rule documented at
  `.../restore/service/IssueTypeLabels.java:10-14`); `auto_resolve` is populated only for RESTORE — true
  when a Wiom call-centre agent in Kapture closed the ticket rather than the CSP in-app
  (`HomeFeedService.java:649-651`; `TasQueueCardUpstream.java:85-88`); `cta` comes from
  `pickPrimaryAction` — the action TAS names as `primaryActionId`, else the first allowed action
  (`HomeFeedService.java:616, 837-852`), with its display text from `TaskFamilyLabels.CTA_DISPLAY`
  (`TaskFamilyLabels.java:53-71`).
- **Actions: button → handler → call:** tapping the card opens the drilldown when
  `drilldown_available` is true — any allowed action is `DRILLDOWN_REQUIRED`, more than one action
  exists, or the card is passive (`HomeFeedService.java:477-485`). The `cta` button fires whichever
  action TAS marked primary (e.g. `DIAGNOSE_FAULT`/`SUBMIT_RESOLUTION`/`ESCALATE_ISSUE` — the action-id
  vocabulary itself is TAS-side, not in this candidate set). Separately from the card, the service-scoped
  passthroughs it shares with the detail screen are `POST /restore/candidates/{candidateId}/actions/{actionId}`
  (`.../restore/controller/RestoreController.java:44-53`) and
  `POST /restore/candidates/{candidateId}/ack` (`RestoreController.java:57-65`), both pure passthroughs
  to csp-tas-service (`.../restore/service/RestoreFacadeService.java:38-46`).
- **Defaults and ranges:** the inline-feed/archive split point is `gateway.feed.inline-window`, code
  default 7 days (`HomeFeedService.java:233-241`); NETBOX_PICKUP/RECHARGE are exempt from ever
  archiving — RESTORE is not, and ages into the archive normally (`HomeFeedService.java:263`).
- **Messages:** `type_label_key` `"task.type.restore"` (`TaskFamilyLabels.java:27`); the issue label is
  computed app-side as `"issue." + issueType`, text not in this snapshot
  (`IssueTypeLabels.java:10-14`); CTA display text is Hindi, e.g. `SUBMIT_RESOLUTION` →
  "हल भेजें" (`TaskFamilyLabels.java:60`); no RESTORE-specific `ESCALATE_ISSUE` display string is in
  this map.
- **Failure and status screens; polling:** none coded in this file for RESTORE specifically — a
  zone-name lookup failure for a card's `locality` silently keeps the raw zone id
  (`HomeFeedService.java:216-221`); a banner-resolution failure defaults to an empty banner
  (`HomeFeedService.java:148-150, 310-311`); no client polling interval is set server-side.
- **Ends as:** action: CSP app: open the restore task; action: CSP app: see older work

### Interface: CSP app — Service task detail (drilldown)
- **Reached from:** tapping a RESTORE card whose `drilldown_available` is true (row above);
  `GET /service-resolution/{taskId}/detail`
  (`csp-os-yaml/services/csp-gateway-service/.../restore/controller/ServiceResolutionController.java:31-38`),
  `cspId` from the JWT (`ServiceResolutionController.java:35, 59-61`).
- **Shows, and what decides it:** resolved from the CSP's active-candidates list by
  `execution_candidate_id` when the task is live; if absent (closed, or aged past the retention window)
  the gateway falls back to a by-id detail fetch, which carries no `allowed_actions` and so renders
  read-only (`.../restore/service/RestoreFacadeService.java:97-121`, doc comment at lines 83-96). State,
  `is_csp_actionable`, `assigned_technician_id`, `secondary_subtype` (→ `issueType`), `device_id`, the
  system/customer verification results and the unresolved-reasons vocabulary are passed through from the
  candidate (`RestoreFacadeService.java:168-184, 220-253`). 23 of the `TaskDetail` record's fields have
  no upstream source today and return `null`, named in `unavailableFields` with `degraded=true`
  (`RestoreFacadeService.java:154-166, 253`; the field list and the "Gateway never owns data" rule are
  documented at `.../restore/dto/response/TaskDetail.java:12-22`). `kitRequired`/`planInactiveNotice`
  come from the static `IssueTypeLabels` map keyed by `issueType` — e.g. an `ADAPTER` issue requires
  `kit.adapter` + `kit.netbox`; a `RECHARGE_EXPIRED` issue carries `notice.plan_inactive`
  (`IssueTypeLabels.java:25-31`; called at `RestoreFacadeService.java:185-186`). Executor name is
  resolved by matching `assigned_technician_id` against the gateway's own `CspUser` table by id, phone
  or email, else the raw technician id is returned unresolved (`RestoreFacadeService.java:234-243`).
  `canReassign` is true only when state is `IN_PROGRESS` or `ASSIGNED_TECHNICIAN`
  (`RestoreFacadeService.java:298-301`); `resolveEnabled` is true only when state is `IN_PROGRESS` and
  the candidate is CSP-actionable (`RestoreFacadeService.java:303-305`); `diagnoseAvailable` is true
  only when state is `IN_PROGRESS` (`RestoreFacadeService.java:307-309`). Timeline entries forward
  csp-tas-service's already-resolved display copy verbatim (`titleHi/En`, `subtitleHi/En`, `category`,
  `icon`) so a newly-added reason code renders without an app release
  (`RestoreFacadeService.java:277-289`; shape at `TaskDetail.java:97-99`); a timeline-fetch failure
  returns an empty timeline rather than failing the whole detail (`RestoreFacadeService.java:107-110`).
- **Actions: button → handler → call:** diagnose fault → `POST /service-resolution/{taskId}/diagnose-fault`,
  body `{deviceId, faultCode}` mapped onto the upstream `DIAGNOSE_FAULT` action
  (`ServiceResolutionController.java:40-48`; `RestoreFacadeService.java:76-84`; body shape
  `.../restore/dto/request/DiagnoseFaultRequest.java:9-13`). Masked call →
  `POST /service-resolution/{taskId}/initiate-masked-call` always returns `501 Not Implemented` — no
  telephony upstream exists yet, so this button cannot succeed in any environment
  (`ServiceResolutionController.java:50-57`; `RestoreFacadeService.java:63-70`). Resolve/escalate/ack/
  reassign go through the `/restore/...` endpoints named in the home-feed row above, with
  `technicianId`, `resolutionType`, `notes`, `reason`, `escalationNote`, and — `SUBMIT_RESOLUTION` on an
  `ADAPTER` issue only — `replacementRecorded`/`replacementDeviceId`, as the body fields a CSP action
  can set (`.../restore/dto/request/ActionRequest.java:18-30`). The ack body additionally requires
  `candidateId` and `ackedAttentionVersion` (`.../restore/dto/request/RestoreAckRequest.java:11`).
- **Defaults and ranges:** none coded in this file beyond the state gates above (`canReassign`,
  `resolveEnabled`, `diagnoseAvailable`).
- **Messages:** `unresolvedReasons` forward TAS's static reason-code vocabulary as `{code, labelKey}`
  pairs, text not in this snapshot (`RestoreFacadeService.java:198-205`); `kitRequired`/
  `planInactiveNotice` are label keys only — by design: "the app computes `typeLabelKey`/text itself ...
  from its own local label bundle (`home_labels_hi_en.json`/`restore_labels_v1.0_hi_en.json`)", per this
  file's own doc comment (`IssueTypeLabels.java:10-14`).
- **Failure and status screens; polling:** a task absent from both the live list and the by-id lookup
  surfaces as `404 "Candidate not found"` (`RestoreFacadeService.java:117-120, 126-127`); a
  timeline-fetch failure is swallowed into an empty timeline, not surfaced as an error
  (`RestoreFacadeService.java:107-110`); the masked-call action always 501s until a telephony service is
  wired in (`RestoreFacadeService.java:63-70`).
- **Ends as:** action: CSP app: open the restore task; action: CSP app: Resolved

## Not this workflow

- `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java` — a queue-message
  dispatcher (RabbitMQ/SQS) that switches on `message.getKey()` and calls a handler method; it presents
  nothing itself. Its "swap" and "ticket" seed hits route to `CUSTOMER_DEVICE_SWAPPED` and
  `CUSTOMER_CLOSE_TICKET` (`UniversalMessageHandler.java:60-74`); both resolve, in
  `CustomerFunctions.java:778-792, 901-927`, to silent record updates (closing a pickup-ticket row,
  updating a stored device id) with no screen, no message and no customer-visible effect — not an
  interface.
- `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/dao/MessageNotificationDao.java`
  — writes a generic `MESSAGE_CREATED` ping to a Firestore `message_notifications` collection so a
  chat UI knows to refresh; it fires for every workflow trigger alike and carries no text or
  workflow-specific content. Its "restore"/"resolve" seed hits are incidental prose ("**Resolves** the
  Firestore user identifier from mobile, accountId, or userId", `MessageNotificationDao.java:71`) —
  not this workflow's restore/resolve actions.

## Not read

None — every listed candidate was opened in full, along with its calling controller/service
(`RestoreController.java`, `ServiceResolutionController.java`, `RestoreFacadeService.java`,
`TaskFamilyLabels.java`, `HomeFeedController.java`, `CustomerFunctions.java`'s two called methods, and
the three request DTOs `ActionRequest.java`/`RestoreAckRequest.java`/`DiagnoseFaultRequest.java`).

## Experiment arms and remote config

- `gateway.feed.inline-window` — csp-gateway-service config key setting the v2 home-feed/archive split
  point for the RESTORE card along with every other family; code default 7 days, mirroring a previously
  hardcoded value (`HomeFeedService.java:233-241`).
- `tas.parameters.wrapper-batch-families` / `tas.parameters.terminal-retention` — named as the switches
  deciding which task families group into a batch card and how long a closed card is retained before
  archiving, but both live in csp-tas-service, outside this candidate set; referenced only, at
  `HomeFeedService.java:89, 228-237`. Neither applies to RESTORE today — RESTORE is not a grouped
  family (`TaskFamilyLabels.java:35-39` lists only RECHARGE/NETBOX_PICKUP/NETBOX_RETURN).
