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
