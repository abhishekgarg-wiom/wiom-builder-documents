# Service Task to Resolution · Builder notes

As of 2026-10-08. Detail that changes no design, for the implementation stage. Code references are in `sources.md`.

## Step 1 · Problem raised
- The customer app has no problem-report screen: every step is a server-driven chat message with buttons; message text and buttons live in the message orchestrator's workflow table, not in code.
- The ping recheck's response body (`pingResult`, `ssid`, `isRechargeActive`) is discarded by the app; ssid and recharge flag are always null on success.
- Unused booking-service objects: `ComplaintGateRequest`, `ComplaintOpenTicketResponse`, `ComplaintResolvedTicketResponse`; commented-out pin enrichment in the open-record gate.
- Three clocks for "recently resolved": legacy fetch (resolution time, 2 days local), booking (modified time, 48 hours), reopen (resolution time, 48 hours).
- The open-record gate's turnaround time is created + 4 hours for any type; the 24-hour others value is unreachable there.
- Session record key comment says mobile; it is the account. Effective life 60 minutes; comments say 15.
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
- The health-window evaluation and still-open-at-cycle-end snapshots are triggered by an external caller of an internal route; they feed Quality OS's long-open metric.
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
