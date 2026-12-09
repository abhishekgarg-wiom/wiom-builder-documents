# Service Task to Resolution · Builder notes

As of 2026-10-14 (revise at the 2026-10-08 snapshot). Detail that changes no design, for the implementation stage. Code references are in `sources.md`.

## Step 1 · Problem raised
- The customer app has no problem-report screen: every step is a server-driven chat message with buttons; message text and buttons live in the message orchestrator's workflow table, not in code.
- The ping recheck's response body (`pingResult`, `ssid`, `isRechargeActive`) is discarded by the app; ssid and recharge flag are always null on success.
- Unused booking-service objects: `ComplaintGateRequest`, `ComplaintOpenTicketResponse`, `ComplaintResolvedTicketResponse`; commented-out pin enrichment in the open-record gate.
- Three clocks for "recently resolved": legacy fetch (resolution time, 2 days local), booking (modified time, 48 hours), reopen (resolution time, 48 hours).
- The open-record gate's turnaround time is created + 4 hours for any type; the 24-hour others value is unreachable there.
- Session record key comment says mobile; it is the account. The base config's fallback is 60 minutes (the folder's `code default`); the source literal and its comments say 15.
- The chat intent model's code default is a third-party Llama model; "engineer nahi aaya" and "call karo" go to the help intent.
- Router outage detection sends WhatsApp outage and resolution notices (templates 8006904, 8006905) to customers; thresholds: 10 devices for small portfolios, 10% for large.
- Kapture webhook create skips sub-status ROC, CO, RS; moves archived customers and some inactive-plan cases to the TECH queue; rewrites some CSP-queue titles to a CX return queue.
- The legacy create route requires mobile and customer name for the CSP task payload; it throws otherwise.

## Step 2 · Service task created
- The intake notice carries no channel, no connection, no auth header; the legacy tickets service logs the response code and never retries.
- Cash-collection and pickup records assigned to the CSP queue are also sent to intake; they redirect.
- `INCOMPLETE_INSTALLATION` / "Improper installation" is not in the title map; installation defects need a problem type sent explicitly.
- The live-task-per-record guard returns an existing live service task for the same legacy record (2026-09-14 fix comments).
- Shifting intake uses its own de-duplication window and deadlines (no code defaults).
- The health-window evaluation and its still-open-at-cycle-end messages are triggered by an external caller of an internal route. Quality OS stores what they carry (a pipeline-health flag and a still-open flag on the resolution score row), but no live metric reads either flag, so they move no score (fix pass 4, 2026-10-15; earlier this note said they fed long-open).
- TAS's exit list is per instance and lost on restart.

## Step 3 · CSP works the task
- `RestoreViewModel` in the CSP app is never injected; it holds the only diagnose, masked-call and resolve-enabled gating code.
- Gateway derived flags (`can_reassign`, `resolve_enabled`, `diagnose_available`) are ignored by the live app.
- Gateway nulls: `proof_steps` empty, `escalation_tier`, `customer_phone`, `masked_call_available`, `service_address`, `status_label`, `deadline_display`; `degraded` always true.
- The gateway's masked-call route is a 501 stub; the apps call the IVR service directly.
- The CSP notification service names the take-back push `restore_delegation_overdue`; the Technician is not told.
- The completed push fans out to every Technician-role user of the CSP.
- The Unified Attention Framework (UAF) has no restore event types; restore cards count only in two generic banners (overdue tasks, unseen updates).
- TAS's allowed-actions list is display only; the server enforces only the state map. Guards 06 and 07 are defined and never called. Escalate and diagnose skip the state map.
- Null-role tokens make TAS throw on Resolve (`fromJwtRole(null).name()`).
- Urgency buffers (sweep 2026-10-14): TAS's base config binds `urgent-buffer-hours: ${URGENT_BUFFER_HOURS}` and `overdue-grace-hours: ${OVERDUE_GRACE_HOURS}` with no fallback, so the `code default` is the field literal, `Duration.ofHours(1)` and `Duration.ZERO`. Both fields are `Duration` with no `@DurationUnit`: a bare number in either variable is read as milliseconds (2 is 2 ms), whatever the "hours" in the name; a unit-bearing value (`PT2H`, `2h`) is read as given. The reason codes the urgent mark writes are named for one hour (`PENDING_ACCEPTANCE_PRE_DEADLINE_1HR`, `WORKING_PRE_DEADLINE_1HR`) whatever the buffer.

## Step 4 · Resolve and close
- `customer_verification_result` database check allows four values while the enum has six.
- Kapture closure path: when the service task is already terminal, Support Resolution OS emits a card-retirement request that TAS does not subscribe to.
- The legacy `CloseTicket` persists only for some resolution types (possible bug), but still sends Kapture completed.
- High-priority internet-down records get Kapture auto-closed after a ping check (2 hours, then 24 hours); only Kapture status changes.
- The call-centre queue auto-closes at 2 hours for some dispositions (Kapture completed and legacy CLOSED).
- Quality OS's `tat_window_hours` is informational (24 for installation defect, else 4).
- The customer-rating pass mark (sweep 2026-10-14): the base config binds `ce-rating-threshold: ${CE_RATING_THRESHOLD}` with no fallback; the `code default` is the field literal 4.3.

## Step 5 · Escalation
- Escalation idempotency keys are per tier; hand-off keys per tier.
- The reassignment replacement in TAS (if an executor type were sent) would carry a null task identifier; a failure inside the nested transaction may roll back the outer one (framework inference).
- SLA warning push can fire on a finished task (no state check at firing).

## Step 6 · Netbox swap
- Swap retry: Asset Custody OS answers 422 at the retry cap; Support Resolution OS catches only 409.
- The legacy one-step swap route in Asset Custody OS still exists; subscription now points to the saga route.
- `SWAP_PROVISIONAL` has no subscriber. `P_VL_PING_LOOKBACK` is bound but unused.
- The app's swap flow: reason sheet (hardware, software, connectivity), new Netbox by scan, stock list or manual entry with a photo, countdown from the first-check delay, polling every 5 seconds; a confirm failure goes to a failed screen with no retry.
- The app does not chain Resolve after a swap; the backend resolves on commit.

## Step 7 · Reopen and after close
- The legacy reopen controller returns success with null data on failure; booking treats null as failure.
- Reopen sends a REOPEN_TASK to the legacy task queue (no-op) and Kapture open with high priority.
- Rating goes to a legacy rating service whose code is not in the snapshot, fires a rated workflow, and forwards to Quality OS without the record.
- Compensation buckets are cached at customer-java start-up; a read route exists with no known caller.

## Not-states noted
- Display enums: CSP app and Technician App `RestoreState` (14 values), `FaultCode` (4), swap `DiagnosisFaultType` (3).
- Conditions: `primary_class`, `secondary_subtype`, `executor_type`, `intake_channel`, `resolution_outcome`, `unresolvable_reason` (10), `verification_method`, `customer_verification_outcome`, `commit_reason`, `within_tat`, `task_family`, `resolved_by_actor_type`, `reason_code`, `latest_attention_type`, legacy `resolution_type`, `assigned_to`, `priority`.
- Log records with values: `verification_logs` (`cvs_verdict` YES, NO, UNAVAILABLE; method incl. `TELEMETRY_INCONCLUSIVE`, `CVS_SHIFTING`), `escalation_logs`.
- IVR status fields outside this workflow: partner call log, inbound call log, user-connection call log, outbound call log, campaign, device call log.
- Legacy installation task statuses (DELETED −2 … CANCELLED 3) exist only on the disabled path.

## Moved out in fix pass 1 (2026-10-08): failure handling
- Customer rating: a failed rating call shows nothing; a failed close after a saved rating shows nothing and the legacy record stays RESOLVED.
- Technician App Resolve: the celebration screen shows even when TAS refuses the action (the error is only logged); register ISS-SERVICE-19.
- A restore task reaches AWAITING_VERIFICATION with the service task still open only when TAS's synchronous system-check call fails (the error is logged and dropped); any escalation below tier 2 then returns it to IN_PROGRESS.

## Fix pass 3 sweep (2026-10-08): app copy, unreachable labels
- Both apps carry unreachable restore banners (escalated, platform takeover, customer denied, reclassified, delegated) and unused push labels; TAS sends only seven states.
- The CSP app's change-member comment says the state machine has no direct rename; it has one (self-loop), unused.
- "Change" stays offered until a delegated state the server never sends.
- The CSP app's restore timeline gets no row on completion (except a Wiom CX closure) or cancellation.
- The connection-details "Not available yet — refreshing" line never refreshes.
- Technician labels from several files merge into one map; duplicate keys depend on asset listing order.
- The swap countdown uses Support Resolution OS's first-check setting (code default 10 minutes); Asset Custody OS uses its own (no code default).
- Swap polling ignores network errors and continues indefinitely while the swap reads requested or provisional.
- Swap resume hydration runs once at launch and only adds sessions; a not-verified session is never cleared.

## Revise 2026-10-14
- Chat: the enhanced pipeline's repetition breaker sends a help workflow instead when the same workflow would run a fourth time in a row (`RepetitionBreakerService`, threshold 4); its window takes the first three history entries, whatever the comment says. Angry sentiment is ignored for internet problems.
- Chat: the customer app reads a `status` field the booking service's create response does not carry, so it defaults to success (ISS-SERVICE-60). The booking service's reopen response is not read by the app at all.
- Chat CTA names that only trigger message-orchestrator workflows (no server code): problem choice, Netbox-off steps, "is it working", "works now", "still facing issue". Workflow content is database data.
- Customer app: `createNewTicket` opens the dialler on the helpline number; the call icon and `callRohit` resolve through `resolveDialNumber`.
- Customer rating: the customer backend sends the record identifier to the CSP gateway; the gateway drops it before Quality OS (ISS-SERVICE-41).
- CSP app: `toast.action_failed` and `toast.resolve_submitted` each have two English texts in two label files; the merge order of label files decides which shows.
- CSP app: the executor sheet's optimistic morph and toast fire before the calls; on failure only the feed is refreshed.
- CSP app: the device picker's row label is the device's raw state code; a failed search becomes an empty page. The pickup flow's scanner labels are reused on the swap.
- CSP app: the incident card is never populated by the server; two of its class labels are missing from the label files.
- CSP app: archive paging parameters are not read by the gateway (one page, no more).
- CSP app: the diagnose sheet's open handler is a parameter `RestoreDrilldownContent` never calls; its submit only closes the sheet. `RestoreViewModel` (with the real diagnose call) is never created. Technician App: its diagnose sheet and `submitDiagnosis` have no caller.
- Technician App: the swap success pops to the pickup drilldown route, which is not on the stack, so it falls back to one pop (the stale restore drilldown). Swap screens are missing from the analytics route map. `IvrFeatureFlag` is declared twice, in two packages.
- Technician App: the drilldown's load step is named "auto-accept" but only acknowledges attention.
- Gateway: `/home/tasks/{id}` refuses a Technician a task not named to them; the restore detail and action routes check only the CSP.
- IVR PIN reads for a hidden pair return an empty string, which both apps treat as no PIN. No code in the snapshot calls the allocate route.
- Wiom Hub: the welcome-call disposition screen's route, menu and route constant are removed in code; its submit would call the customer backend's outbound disposition route.
- Swap gate check returns silently, leaving "Initiating swap", when the old or new Netbox ID or the reason is missing (both apps; ISS-SERVICE-58).

## Fix pass 1 of the revise (2026-10-14)
- CSP app Help page: the trust-line number is a constant in the app (`PTL_SUPPORT_PHONE`); "Report a problem" opens a hosted page at a fixed URL with a TODO to move it to remote config. The menu label reads "Help" in the home label file and "Support" in the netbox label file.
- Wiom Hub Network Diagnostics: the live speed test shows the last result when under 6 hours old, else checks the ping first; it waits a fixed 2 minutes before re-reading. Band steering and channel optimisation switches are optimistic and revert on failure.
- Wiom Hub Customer Chat: buttons on each message render disabled; a language toggle switches the message text.
- Customer backend rating forward: the comment at the save call names a fallback for "when the old rating service goes down" (commented out); the forward to the CSP gateway runs in a try/catch that only logs.
- Escalation: the tier-1 timer returns early, doing nothing, when it fires before the stored deadline.

## Fix pass 5 of the revise (2026-10-15)
- CSP gateway: the incident block is sent with a null title key and a null primary class (marked as gaps in code); the CSP app's wire defaults turn missing values into empty strings. The card's "Details" tap only records an analytics event (named for the CSP intervention module). All latent while nothing feeds incident cards.
- Router outage detection: the device-status route that Wiom Hub and the legacy tickets service call (`/api/v1/incidents/device-status`) has no mapping in the repo at the snapshot ref; its recovery-status test route is `/api/v1/recovery/device/{deviceId}/status`.
- Legacy ping completion: the scheduled check compares the last ping with "now minus the schedule duration", not with the record's creation time as the at-resolve check does.
- Carry fee: Compensation OS's per-day rate has no fallback in its base config.

## Fix pass 6 of the revise (2026-10-15)
- IVR helpline call flow: the queue config picks its row by exact call count, else falls back to its last row. The same-day and lookback counts read the IVR service's own call log by calling number; the call being routed is not yet logged, so each threshold is compared against threshold minus one. The lookback window runs from the start of today minus 7 days (so up to 8 calendar dates). The CSP block status is cached for a configured number of minutes. The record fetch and the device-status route hosts are environment values.
- IVR helpline call flow: a booking status other than install completed goes to its own flow (booking created, booked, cancelled, not verified, unregistered); only the install-completed flow is this workflow's.
- Legacy reopen count: the intake notice to Support Resolution OS uses the record id plus this count as its idempotency key; Support Resolution OS decides reopen against fresh itself.

## Fix pass 7 (2026-10-15)
- Support Resolution OS's list route loads the whole service-task table into memory for a status filter (with or without a connection); only the connection-only filter is a database query.
- The internet-down conversion takes the internet-supply-down row's first entry whatever the call count, sends none of the call's Netbox, CSP or plan details, and finds the call by the provider's call id field `crtId`, which must match the call id the helpline call log stores.
- The call-centre auto-close is scheduled as a delayed Service Bus message at webhook create; the 2 hours are a literal in the legacy tickets service.
