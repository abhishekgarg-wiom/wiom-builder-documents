# Round 2 grade: service-task-to-resolution

Grader run 2026-10-15. Rubric: `skills/product/workflow-context/RUBRIC.md`. Folder graded:
`context/04-workflow-context/service-task-to-resolution/` (core, actions, lifecycles, steps, terminology; not
`_maintainer/`). Sibling folders: the frozen copies at commit 9fe759d. Ground truth: code snapshots under
`~/Claude/.workflow-context-runs/2026-10-08/src/`.

Path prefixes used below (all under `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `COMP` = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`
- `CSPA` = `wiom-csp-app/`; `TECH` = `Technician-App/`; `CJ` = `customer-java/src/main/java/com/wiom/`;
  `TSN` = `tickets-service-net/`

Verdicts: **Right**, **Partly**, **False**. "r1-checked" means the round 1 grader read that code; the condition it
was checked under is named, and the fact is not re-opened unless said. Facts the solver took from OS specs or global
files (not the folder) are not graded.

N1 (graded here as P1) is round 1's failing problem (its N3) re-asked word for word. Round 1's critical lead
(P3-L1: the folder said an ended-unresolved task costs the CSP nothing without a breach signal) is the fix under
test.

---

## P1 · Ops: late service tasks the customer caused; can a correction reach this cycle's Bonus (regression)

### Premise

Holds in code, as in round 1: a late or long-open service task can fail resolution timeliness or long-open, and any
failing metric makes the verdict AT_RISK or worse, which sets the tier band to NONE (`Q/application/impl/
CompositeStateDerivationServiceImpl.java` `deriveComposite`; `Q/application/impl/TierEligibilityServiceImpl.java:19-28`)
and Compensation OS pays nothing (`COMP/application/impl/CompensationEventProcessingServiceImpl.java:687-718`). A
"shrunk" (not zeroed) Bonus cannot come from service tasks: the amount is recharges × the rate for the tier band, and
the band among BASIC / GOOD / VERY_GOOD comes from telemetry (`EvaluationCycleServiceImpl.java:290-310`;
`COMP/.../CompensationEventProcessingServiceImpl.java:744-757`). The solver flagged this as unchecked rather than
asserting it, which is right.

### Regression check (round 1's P3-L1)

Fixed. The folder now says an unresolvable end writes a row with no resolution time and long-open counts it as a
breach 48 hours after classification (lifecycles Service task `→ UNRESOLVABLE` row; Measures and clocks; steps 4
§3, §6; steps 5 §3, §6; core §2 CSP owner and §8). Code: sender `SRS/application/impl/InboundEventProcessingServiceImpl.java:826-866`
(unresolved close, `resolvedAt` null) and the deactivation path (r1-checked, `:180-207`); receiver
`Q/application/impl/InboundEventProcessingServiceImpl.java:119-159` (row upserted with the signal's null resolution
time) and `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:96-109` (`resolved_at IS NULL OR …`).
Both sides read. The solver used the fixed fact correctly: its recommended end is paired with a Quality OS change
that keeps such ends out of long-open. The fix slightly overshoots for the unresolved close (P1-L2, minor).

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. Deadline = classification + subtype window; the no-internet windows have no `code default` | Right | `csp-support-resolution-service/src/main/resources/application.yml:157-180` (`SR_SLA_NO_INTERNET` etc., bare placeholders) | lifecycles Measures and clocks, Deadline |
| 2. Resolution timeliness counts resolved rows plus open rows a breach signal stamped; passes at 80% with at least 10 due | Right | `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:55-73` (denominator), `:76-89` (numerator); `Q/application/impl/DailyMetricSnapshotServiceImpl.java:373-400`; `csp-quality-service/.../application.yml:195, 203` | lifecycles Measures and clocks, Resolution timeliness |
| 3. Long-open: 48 hours from classification on Quality OS's own clock; reads only the resolution time; an unresolvable row counts as a breach; a later resolution never removes one | Right for deactivation ends and for every service-issue row; Partly for the unresolved close, whose three subtypes Quality OS excludes from scoring (P1-L2) | `ComplaintResolutionLedgerRepository.java:91-109`; `DailyMetricSnapshotServiceImpl.java:402-433`; `Q/application/impl/InboundEventProcessingServiceImpl.java:150-151, 167-173` (exclusion by subtype); `application.yml:241, 249` | lifecycles Measures and clocks, Long-open; Service task `→ UNRESOLVABLE` row; steps 4 §3, §6 |
| 4. Any verdict other than compliant or in recovery sets the tier band to none; Compensation OS pays no Bonus on none | Right | `Q/.../TierEligibilityServiceImpl.java:19-28`; `Q/.../EvaluationCycleServiceImpl.java:283-310`; receiver `COMP/domain/service/QualityDerivationHelper.java` `mapTierBandToBonusTier`, `COMP/infrastructure/config/CompensationParameters.java:364-371` (NONE → 0), `CompensationEventProcessingServiceImpl.java:687-718` (eligible-verdict gate). Both sides read | lifecycles Measures and clocks, Quality verdict |
| 5. Daily snapshot from a run called from outside Quality OS; verdict from the verdict-day snapshot; a row rewritten before then counts; nothing locks a row; no route rewrites a row on request; verdict days have no `code default` | Right as far as it goes; it stops short of the reporter's question (P1-L1) | `Q/api/DailyWindowController.java:38-93` (an internal route; one run per date, lock at `:52`; verdicts only on decider days `:64`); `Q/infrastructure/config/QualityParameters.java:237-254`; `application.yml:274` (`${QU_CYCLE_BOUNDARY_DAYS}`, no default); `Q/api/InboundEventController.java` (event intake only, each behind `@CheckPermission`) | lifecycles Measures and clocks, "When the verdict reads the rows"; core §8 quality row |
| 6. Rows rewritten only by a later signal for the same task (late swap commit; a recompute event nothing sends) | Right | `Q/.../InboundEventProcessingServiceImpl.java:119-159` (upsert by task); the reclassification event also edits a row (P1-L3), but nothing calls reclassify | lifecycles Measures and clocks, Resolution score row |
| 7. TAT breach timer on the callback scheduler, off by `code default`; under it open tasks have no row | Right | `SRS/application/impl/ComplaintServiceImpl.java:501-512` (armed only for CSP executor and the cohort); `SRS/infrastructure/config/SupportResolutionParameters.java:134-146` (seven pairs); `csp-support-resolution-service/.../application.yml:273` (`CALLBACK_SCHEDULER_ENABLED:false`) | steps 5 §3; lifecycles Measures and clocks |
| 8. TAS's unresolved close (ten reasons, including customer unreachable) applies only to three direct-close subtypes; no live app sends it | Right | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:169-172, 880-901` (`enforceDirectResolveEligibleSubtype`); app side r1-checked (apps send `SUBMIT_RESOLUTION` only for shifting) | lifecycles Restore task direct-close row |
| 9. IVR connection flag off by `code default`; on the main path both apps dial the customer's own number | Right (IVR side r1-checked; CSP app re-opened: the call button fetches the customer's own number unless IVR is enabled and an IVR PIN is held, else a masked number) | `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1140-1186`; `CSPA/feature/home/.../ui/TaskDrilldownScreen.kt:1162-1165`. The tap also sends an analytics event marked "direct"; that is analytics, not a record the platform reads, so the folder's "nothing records a contact attempt" stands | steps 3 §3 Calls |
| 10. Who allocates IVR PINs for restore tasks is UNKNOWN | Correctly marked UNKNOWN (not a gap) | — | steps 3 §7 |
| 11. The customer is never told who is coming or when; the contact card carries the CSP Admin's or owner's real number | Right (r1-checked for the resolve message; contact card not re-opened) | — | core §7.10; actions Customer, report and call the executor rows |
| 12. The CSP sees no earnings or quality impact, and gets no push on a TAT breach | Partly. Right for the restore task screen and pushes. The solver widened it to "the CSP can't see what the breach costs": the CSP app's home strip has a quality drilldown that shows the verdict and, per metric, the counts behind resolution timeliness and long-open (P1-L4) | `CSPA/feature/home/.../ui/strip/drilldowns/QualityDrilldown.kt:119` (details on), `CSPA/core/common/.../composables/ImpactedConnectionsSheet.kt:224-257, 290-310` (summary tiles: total / within time / late; long-open total / breached / closed in time) | actions CSP owner, open the restore task ("No earnings or quality impact is shown"); Pushes row |
| 13. A Kapture closure resolves at the caller-supplied closing time | Right (r1-checked, `SRS/application/impl/ResolutionFinalizer.java:74-99`) | — | lifecycles Service task Kapture row; steps 4 §6 |
| 14. An unresolvable end moves the assignment to CLOSED_BY_ESCALATION and cancels the restore task; the CSP app shows a cancelled task as "Issue resolved" | Right | `SRS/.../InboundEventProcessingServiceImpl.java:818-821`; `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:886`; app banner r1-checked (`RestoreModels.kt:36`) | lifecycles `→ UNRESOLVABLE` row; actions CSP owner |
| 15. No service task end moves the legacy service record | Right (r1-checked: no consumer of the resolved event in `tickets-service-net`) | — | steps 4 §1 |
| 16. Wiom Hub has no service-task page; Kapture shows nothing of the service task | Right (r1-checked) | — | actions, Wiom CX team intro |
| 17. Support Resolution OS routes accept any caller | Not re-opened (design hazard ISS-SERVICE-02, cited, not used as a fact the design rests on) | — | steps 4 §6 |
| Q2.3 "Under the code default, resolving late costs more than never resolving" | Right | follows from facts 2, 3 and 7; a task never resolved and never deactivated has no row | steps 5 §3; lifecycles Measures and clocks |
| Q1 / Q9 "Whether a later snapshot ever re-takes a past cycle's verdict is not in the folder" | Folder silent; code settles it (P1-L1) | see P1-L1 | lifecycles "When the verdict reads the rows" |

Solver faults (do not count): fact 12's widening (the folder line is scoped to the restore task screen). Neither it
nor anything else changed the recommendation.

### Leads

**P1-L1** | Q4 | `02-lifecycles.md`; `00-core.md` | Measures and clocks, "When the verdict reads the rows"; core §8 `quality-compliance-ladder` row | Says a row rewritten before a verdict day's snapshot counts in that cycle and nothing locks a row. Does not say which cycle a verdict day judges, that a cycle's verdict and Bonus are taken once and are then final, or that the metric windows are not the cycle | A verdict day judges the cycle that ended the day before. Quality OS runs once per date (a day lock) and once per CSP per date (the cycle id is the date and CSP; a repeat is skipped), so a past cycle's verdict is never re-taken. Compensation OS keeps one Bonus per CSP per earning period, ignores a re-sent verdict for it, and records the entitlement as FINAL. Resolution timeliness and long-open are computed over a lookback from the moment of each snapshot (its length configured, no `code default`), not over the cycle, so one row can count in more than one cycle's verdict, and a correction after a verdict day can still reach the next verdict while the row is inside the lookback | `Q/api/DailyWindowController.java:52-56, 64, 82-87`; `Q/application/impl/EvaluationCycleServiceImpl.java:120-131, 676-699`; `Q/application/impl/DailyMetricSnapshotServiceImpl.java:377, 407`; `csp-quality-service/src/main/resources/application.yml:237-238`. Receiver: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:633-660, 714, 779`. Both sides read | Searched the folder for "verdict", "cycle", "snapshot", "lookback", "window", "final", "FINAL" in core, lifecycles and steps 4, 5, 7 | minor (edge of scope: the timing belongs to `quality-compliance-ladder`, which has no folder; the lead is on this folder's hand-off row) | Same recommendation (B with D). The answer to the Ops user becomes definite instead of partly open: before the verdict-day snapshot a row change reaches this cycle; after it, this cycle's Bonus is final and a change can only reach later verdicts, for as long as the row stays inside the lookback. The solver's implementation-stage item "whether a past cycle's verdict is ever re-taken" would drop.

**P1-L2** | Q2 | `00-core.md`; `02-lifecycles.md` | core §8 `quality-compliance-ladder` row ("an unresolvable end always, as a long-open breach"); lifecycles Service task `ASSIGNED, ESCALATED → UNRESOLVABLE` row and Measures and clocks, Resolution score row ("The unresolvable signal (connection deactivated, or an unresolved close) writes the row with no resolution time") | Says every unresolvable end, the unresolved close included, becomes a long-open breach | TAS allows the unresolved close only for the television-camera, adapter and recharge-expired subtypes, and Quality OS marks rows of exactly those subtypes excluded from scoring (`code default` list), so under the code default an unresolved close never counts; only a connection deactivation does. The folder's separate line "the three direct-close subtypes are excluded from the first two" makes this recoverable, but the core and the lifecycle row state the opposite | Sender: `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:880-901`; `SRS/application/impl/InboundEventProcessingServiceImpl.java:837-866` (carries the subtype). Receiver: `Q/application/impl/InboundEventProcessingServiceImpl.java:162-173`; `csp-quality-service/src/main/resources/application.yml:249`; `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:96-109` (`excluded_from_scoring = false`). Both sides read | Searched the folder for "unresolved close", "excluded", "direct-close" in core, lifecycles, steps 4 and 5 | minor | Same recommendation: the solver's new end is for service-issue subtypes, which Quality OS does not exclude, so it still needs the long-open change. Q5 would read "deactivation ends are the live long-open hazard today", not "every unresolvable end".

**P1-L3** | Q4 | `02-lifecycles.md` | Service task `ASSIGNED, ESCALATED → RECLASSIFIED_TO_PLATFORM` row, "Also moves" | Lists the assignment and the TAT breach timer; says nothing of what Quality OS does with the reclassification | Quality OS subscribes to the reclassification event and, when a row exists, clears its turnaround flag and an unused flag, but not the resolution time. The task's later resolution by the platform is skipped as a platform-executor signal, so the row stays with no resolution time: if a breach signal had made it, it stays in resolution timeliness as a miss and counts as a long-open breach. The "correction" helps only a task that has no row yet | Sender: `SRS/application/impl/ComplaintTaskServiceImpl.java:170-240` (open tasks only, inside the window from assignment; emits the event). Receiver: `Q/application/impl/InboundEventProcessingServiceImpl.java:221-257`, `:97-103` (platform signal skipped); `ComplaintResolutionLedgerRepository.java:55-73, 96-109`. Both sides read. The route has no caller in the code read | Searched the folder for "reclassif" (terminology, lifecycles, actions, step 5) | minor (precedent: the only coded correction does not do what the OS spec says) | Same recommendation (B). The solver's question for a person ("apply the OS's forward-effective treatment to this cycle's cases?") would add that the coded reclassification works only on open tasks and does not remove a breach already recorded, so it is no route for this cycle's closed cases.

**P1-L4** | Q2 | `00-core.md` | §2 CSP owner ("Uses": the restore screens, team sheet, swap screens, Help page); §8 `quality-compliance-ladder` row | Names no place where the CSP sees its quality verdict | The CSP app's home strip has a quality drilldown: the verdict, the failing metrics, and per metric a summary of the counts (resolution timeliness: due / within time / late; long-open: tasks / breached / closed in time), with the data date; no list of the tasks behind them | `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt:119, 357, 470-490, 646-650`; `CSPA/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt:224-257, 290-310`. App side read; its data source not traced: one side read | Searched the folder for "quality", "strip", "verdict", "assurance" in core and actions | minor (precedent missed; the screen belongs to `quality-compliance-ladder`) | Same recommendation. Option E ("show the CSP which tasks are counting against it") would be noted as partly built (counts shown, tasks not), and Q2.4 would read "the CSP sees the counts move but not which task moved them".

---
## P2 · Technician: the same dead connection, three visits in a month, nobody connects them

### Premise

Holds. Each return is a new service task and restore task; nothing shown to the Technician or the CSP ties them
together. The reporter's worry that "the CSP thinks I did a bad job" has no system basis either way: nothing tells the
CSP these are repeats.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. A new intake is a reopen, linked, only when a resolved or closed task for the same connection, class and subtype has a resolution time inside the reopen window (48 hours) | Right (the 48 hours is the Java field's value; the base config binds the key with no fallback, a production-configuration question not graded) | `SRS/application/impl/ComplaintServiceImpl.java:230-250, 879-893`; `SRS/infrastructure/config/SupportResolutionParameters.java:98` | lifecycles Service task `(new) → INTAKE`; Measures and clocks |
| 2. De-duplication covers field intake only; legacy notices are call-centre intake | Right | `ComplaintServiceImpl.java:213-225` (call centre skips de-duplication) | step 2 §3 |
| 3. A reopen keeps its own deadline; its minutes count from the first intake; Quality OS ignores the reopen flag, lineage and minutes, so a recurrence scores as a new fault | Right | `SRS/application/impl/InboundEventProcessingServiceImpl.java:826-835` (lineage root for minutes); `Q/application/impl/InboundEventProcessingServiceImpl.java:119-159` (no reopen or lineage field written) | lifecycles Measures and clocks, Deadline; step 7 §3 |
| 4. The drilldowns' earlier-problems block stays empty because the CSP gateway sends no entries | Right | App renders it only when non-empty (`CSPA/feature/home/.../restore/RestoreDrilldownContent.kt:299-300`; DTO field `CSPA/core/network/.../HomeApiService.kt:1284, 1483`); no producer in `csp-gateway-service`, `csp-tas-service` (searched `past_issues`, `pastIssues`) | lifecycles Restore task intro |
| 5. The Technician App lists only tasks named to the member, live or recently closed, with no archive | Not re-opened | — | actions Technician intro |
| 6. CSP older-work archive: cards past 7 days; closed restore tasks listed 30 days (`code default`) | Right | `csp-gateway-service/src/main/resources/application.yml:360-361` | actions CSP owner, see older work; terminology |
| 7. Resolve resolves whatever the connection check says; the check runs only for two no-internet subtypes; Resolve allowed from PENDING_ACCEPTANCE; every close labelled system verified | Right (r1-checked: `TAS/restore/domain/service/RestoreCandidateStateMachine.java:106-130`; SRS system check) | — | step 4 §3; core §7.2 |
| 8. Diagnose exists in TAS (Netbox fault codes, from IN_PROGRESS only); no live app sends it | Right. The CSP app's diagnose sheet has no control that opens it, and its submit only closes the sheet | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:152-155`; `CSPA/feature/home/.../restore/RestoreDrilldownContent.kt:90` (parameter never used); `CSPA/feature/home/.../ui/TaskDrilldownScreen.kt:1387-1392` | step 3 §3 "Not live in the apps" |
| 9. After a CSP's Resolve the legacy record stays OPEN; a new chat report shows the open record and creates nothing | Right for the first half (no consumer of the resolved event in `tickets-service-net`, r1-checked; the gateway's restore path makes no legacy call, `csp-gateway-service/.../restore/service/RestoreFacadeService.java`); the chat gate not re-opened | — | step 7 §2 business branches; step 1 |
| 10. App Netbox swap behind a flag off by `code default`; a Wiom Hub swap resolves nothing and leaves custody on the removed Netbox | Not re-opened (cited as context; the recommendation offers the swap only "where enabled") | — | core §7.8; actions Wiom CX team |
| 11. Kapture and Wiom Hub show nothing of the service task | Right (r1-checked) | — | lifecycles Service task intro; actions Wiom CX team |
| 12. The customer backend's per-plan-cycle count of service-type records is the only repeat count, and only picks the apology buckets (and whether another coupon is given) | Right | `CJ/service/impl/TicketService.java:96-145, 236-251` | step 7 §3, §5 |
| 13. A connection PAUSED after a missed ISP renewal becomes a restore task for the same CSP, beside the open ISP renewal task, unlinked | Right as far as checked: the ISP renewal window's expiry pauses the connection whether or not the customer has days (`csp-rv-service/.../application/impl/RechargeSweepServiceImpl.java:66-80, 109-138`; `csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:531-590`); intake reads the latest connection in any state (lifecycles Connection intro). The sibling's "no known effect on service" is the sibling's own UNKNOWN; the solver treated the link as an assumption, which is right | — | core §8 recharge-to-isp-renewal row; step 2 §3 |
| 14. No gate reads an outage; each customer in an area outage raises a record | Not re-opened | — | core §8 `outage-flow` |
| 15. The gateway's restore reads take the CSP from the path (or no token); TAS checks the CSP, not the named member | Right for the list reads (`csp-gateway-service/.../restore/controller/RestoreController.java:24-38`, path `cspId`); the detail read takes the CSP from the token (`ServiceResolutionController.java:31-36`); the TAS side not re-opened | — | step 3 §6 (ISS-SERVICE-08) |
| 16. The Technician App promises ₹20 per task on time, which nothing pays | Right (the promise: `TECH/core/common/.../composables/LotterySunsetScreen.kt:224-225`; "nothing pays" not re-opened) | — | actions Technician |
| 17. The customer is never told who is coming or that the CSP resolved | Right (r1-checked) | — | core §7.10 |

Solver faults: none that matter. The solver's guess that the repeats "most likely came through the helpline or the
Wiom CX team in Kapture" is its own inference and is labelled as such.

### Leads

None. Searched for a missed precedent the design could reuse: a per-connection repeat count in Quality OS (its
old repeat-complaint metric is commented out, `Q/application/impl/DailyMetricSnapshotServiceImpl.java:122, 264-280`),
an existing history producer for the earlier-problems block (none), and a live diagnose path (none). The folder
holds what the design turned on.

---
## P3 · Customer: six days without internet, now fixed; do those days count against what I paid

### Premise

Holds. Nothing in the code read gives back days for a fault on one connection. "Marked resolved" is what the
customer sees only when the legacy record resolves (a Kapture closure or another legacy resolve path); a CSP's
Resolve never reaches the customer.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. On the code-default ladder tier 0 fires at the first-response window (4 hours); auto-reassignment cancels the restore task and names nobody; the CSP's drilldown shows "Issue resolved" | Right. Re-opened the cause: TAS publishes the first-response event but its event sender has no listener for it, so it never enters the outbox | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:210-224`; `TAS/restore/infrastructure/messaging/EventSender.java:19-99` (no first-response listener); receiver `SRS/application/impl/InboundEventProcessingServiceImpl.java:465-499` (would stamp it). Both sides read. Reassignment and banner r1-checked (`EscalationServiceImpl.java:98-176, 415-450`; `RestoreModels.kt:36`) | step 5 §1-3; core §7.4; actions CSP owner |
| 2. An exiting CSP gets no restore task; an unknown title gets no service task; the duplicate check can divert a Wiom CX team record | Partly re-opened: TAS marks a CSP exiting from the exit-stage event (`TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:301-307`); the rest not re-opened | — | step 2 §1-2; lifecycles Legacy service record |
| 3. A CSP's Resolve doesn't move the legacy record; the customer isn't told | Right (r1-checked; the gateway's restore path makes no legacy call) | — | step 4 §1-2; actions Customer |
| 4. A Kapture closure resolves the legacy record; the customer gets "resolved"; for a service-type record an apology quoting extra internet hours | Right | Sender `TSN/i2e1-tickets/Tickets/Services/TicketService.cs:1146, 1193-1196` (`CUSTOMER_TICKET_NOTIF`, `TICKET_RESOLVED`). Receiver `CJ/service/handler/CustomerFunctions.java:978-984` (service type → benefits, then the resolved push). Both sides read | step 7 §2; lifecycles Legacy service record |
| 5. The buckets map creation-to-resolution hours to extra hours and a coupon; values UNKNOWN; the extension call is commented out; no path applies the hours | Right. The coupon is really assigned when the rule allows; the hours are only quoted | `CJ/service/impl/TicketService.java:86-160` (extension commented out at `:148-151`), `:207-251` (`AssignCoupon`); `ExtendPlanOnNas` has no other caller (`CJ/service/impl/CustomerService.java:1141`) | step 7 §3, §4, §7 |
| 6. The only route that gives days back is staff's bulk outage-compensation plan: days for a list, tied to no record | Right | `CJ/service/impl/PayGMigrationOrchestrationService.java:258-330` (plan code `outage_free_plan`, payable 0, plan activation, legacy close) | step 7 §5; core §8 |
| 7-11. That route's side effects (recharge paid, deposit order closes, timeline moves, rescue), reward plan stacking, plan end = latest plan row, ISP renewal asks while the customer has days | Sibling folder (recharge-to-isp-renewal, netbox-recovery). Spot-checked the deposit-order close: `CJ/service/impl/InternetPlanProcessor.java:594` (`closeSecurityDeposit` on plan activation). Right as far as checked; not counted either way | — | recharge-to-isp-renewal 02-lifecycles, steps/02; core §8 hand-off rows (present and correct) |
| 12. What stops or restores internet is UNKNOWN; daily data use visible in Wiom Hub | Sibling folder; correctly marked UNKNOWN there | — | recharge-to-isp-renewal core §9 |
| 13. The customer app has no list of past records and no claim action; the customer is never told who is coming or that the CSP resolved | Right (r1-checked for the resolve message; the past-records claim not re-opened) | — | actions Customer; core §7.10 |
| 14. The customer-facing turnaround time is 4 or 24 hours, checked once | Not re-opened | — | step 1 §3; lifecycles Measures and clocks |
| 15. Service task `RESOLVED → CLOSED` on quality signal delivery; no record holds anything owed to the customer after | Right: no service-task code calls an entitlement extension; the customer access service has no extension route (searched `extend`, `extension`) | `csp-customer-access-service/src/main/java` (searched) | lifecycles Service task; step 7 §1 |
| 16. Resolve on the CSP's word; a Kapture closure carries a caller-supplied time | Right (r1-checked) | — | step 4 §3, §6 |
| 17. Wiom Hub network diagnostics show device data, ping status and last speed test, tied to no record | Not re-opened | — | actions Wiom CX team |

Solver faults: none that matter.

### Leads

None. Searched for a missed day-giving or claim path: the customer backend (`ExtendPlanOnNas`, `extendPlanIfEligible`,
the outage plan), the customer access service, Support Resolution OS (`compensat`, `extend`) and the legacy
tickets service's resolve notices. The folder holds what the design turned on.

---

## Summary

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 4 | P1-L1, P1-L2, P1-L3, P1-L4 |

- **Regression (round 1's P3-L1, critical):** fixed. The folder now says an unresolvable end becomes a long-open
  breach, and the solver paired its new end with the Quality OS change. The fix overshoots slightly: the unresolved
  close's three subtypes are excluded from scoring, so in code only deactivation ends count (P1-L2, minor).
- **P1-L1 (minor):** the folder does not say a cycle's verdict and Bonus are final once taken, or that the metric
  windows are lookbacks, not the cycle. That is the Ops user's direct question; the recommendation is unchanged.

**Pass rule (lint condition ignored):** the round **passes**: no critical leads and no major leads (at most one is
allowed).
