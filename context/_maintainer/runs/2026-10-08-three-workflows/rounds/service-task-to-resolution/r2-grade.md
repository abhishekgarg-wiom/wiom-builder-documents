# service-task-to-resolution · round 2 · grade

Grader: 2026-10-08. Folder graded: `context/02-workflow-context/service-task-to-resolution/` (`00-core.md`,
`01-actions.md`, `02-lifecycles.md`, terminology, `steps/`). Ground truth: code snapshots under
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (paths below are relative to that root). Only Q1, Q2, Q4
and Q10 are graded, and only for what the folder contributed.

Lead format: `question | file | section (or diagram) | what the folder says or lacks | what the code shows | code
location | what was searched | severity | why it does or doesn't change the design`.

---

## P1 · Technician waiting on a swap with no verdict

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| First liveness check 10 min after PROVISIONAL, then every 5 min; override at 20 min; 3 retries (prod config) | Right: `csp-asset-custody-service/.../application-prod.yml` (`SWAP_VL_FIRST_CHECK_DELAY PT10M`, `SWAP_VL_PING_CADENCE PT5M`, `SWAP_EXHAUST_CAP PT20M`, `SWAP_MAX_RETRIES 3`); armed in `DeviceSwapSagaServiceImpl.initiateSwap` |
| Check reads the connection's ping, not the new Netbox | Right: `ValidationLayerClient.checkNewDeviceUp` posts the connection id to the connection-validation service; YES → CONFIRMED, high-confidence NO → NOT_CONFIRMED, anything else or an error → NO_DATA |
| Automatic override commits with no check; self-attest stores the caller's CSP and never compares it | Right: `DeviceSwapSagaServiceImpl.autoConfirm`, `selfAttest`, `commit` |
| Commit resolves the service task with no status guard, as "system verified" with result PASS; quality signal sent | Right: `DeviceSwapServiceImpl.handleSwapCommitted` → `ResolutionFinalizer.finalizeResolvedSystemVerified(..., "PASS", ...)` (resolution instant = processing time) |
| Custody moves only at commit (old → RETRIEVAL_PENDING, new → DEPLOYED) | Right: `DeviceSwapSagaServiceImpl.commit` |
| Checks after commit or failure do nothing | Right: `runVlCheck` and `autoConfirm` return when not PROVISIONAL |
| No push for a swap; no customer message | Right: only Support Resolution OS and Quality OS subscribe to `SWAP_COMMITTED`; nothing subscribes for pushes or customer messages |
| The app shows a 10-minute countdown, then a status checked every 5 s; "not verified" on any value but a yes | Partly right, and the missing part matters: see lead P1-1 |
| Self-attest offered after three retries or 20 minutes since the swap | Slightly off: see lead P1-3 |
| Technician gains or loses nothing recorded; accountability lands on the CSP through quality | Right (no Technician field in the quality ledger or compensation) |
| Support Resolution OS's connection check runs only for two no-internet subtypes; no resolution message to the legacy system | Consistent with code read; not contradicted |

### Leads

1. `Q2 | 01-actions.md | CSP owner: "CSP app: confirm the swap" and "CSP app: retry the check" (Technician: "Netbox swap steps", as for the CSP owner); step 6 §2 action 4 | Says the app shows a countdown, "then a status checked every 5 seconds", and that a retry shows "Verifying, then the result". It lacks that both apps stop polling for good on the first miss | The polling loop ends (return) the moment the status carries NOT_CONFIRMED or NO_DATA and moves to the "Swap not verified" screen; nothing on that screen polls again. The server keeps checking at 15 and 20 minutes and auto-commits at 20 minutes, so a swap that verifies at 15 minutes, or commits by the automatic override, still shows "Swap not verified" to the Technician. If they then tap retry, the server refuses (swap no longer PROVISIONAL), the app flips to the "Done from my side" self-attest button, and the self-attest call is refused too (only a CSP-override commit is idempotent), giving an error screen, while the task is already resolved | wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt (`startPollingLoop`, the NOT_CONFIRMED/NO_DATA branch → `enterNotVerified`; `onNotVerifiedRetry` failure branch sets `canSelfConfirm = true`); Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/NetBoxSwapViewModel.kt (same loop); csp-os-yaml/services/csp-asset-custody-service/.../DeviceSwapSagaServiceImpl.java (`retryVlCheck` "Retry requires PROVISIONAL", `selfAttest` "Self-attest requires PROVISIONAL") | Searched the folder for "poll", "every 5 seconds", "not verified", "Success", "retry"; read 01-actions CSP owner and Technician rows, step 6 §2, 02-lifecycles Swap check result | major | It is the direct mechanism of the reporter's complaint ("the app has me waiting without telling me"): after the first miss the app is blind to every later result, including a real verification. It changes Q2 (the cause is a front-end dead end, not only the 10-minute timer and the ping proxy), it changes Q10 (a cheap fix, keep reading the swap's result, sits beside the solver's rule change), and it corrupts the solver's planned evidence: commit reasons VL_VALIDATED and AUTO_OVERRIDE occur while the Technician is being pushed toward self-attest, so the "override share" query reads Technician behaviour wrongly |`

2. `Q2 | 01-actions.md | CSP owner: "CSP app: self-attest", column "What the actor sees next" ("Success") | Lacks what the success screen says | After any commit the app reached (a yes, or the Technician's own self-attest), the success screen reads "NetBox swapped! / The new NetBox is live. Now resolve the service ticket." The verifying screen says "The system is checking that the new device is working and the old one is off." So after a self-attest with no proof, the app tells the Technician the new Netbox is live, and tells them to resolve a task the commit has already resolved | wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json (`swap.success.subtitle`, `swap.verifying.subtitle`); Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json (`swap.success.subtitle`); labels load only from bundled assets (wiom-csp-app/core/common/.../labels/WiomLabels.kt) | Searched the folder for "live", "Success", "verifying", "Now resolve" | minor | The solver already knew self-attest records "verified" (ISS-SERVICE-07) and its recommendation rewrites the app copy, so the design survives. It still matters for "whether to tell him yes": the app itself tells the Technician yes |`

3. `Q2 | 01-actions.md | CSP owner: "CSP app: self-attest", column "Offered when" ("Three retries used, or 20 minutes since the swap") | States the offer as either condition, timed from the swap | The server allows self-attest only when the retry count has reached 3; the 20-minute route does not exist server-side. The app's own 20-minute timer counts from the first "not verified" screen (about 10 minutes after the swap), not from the swap | csp-os-yaml/services/csp-asset-custody-service/.../DeviceSwapSagaServiceImpl.java (`selfAttest` → `DeviceSwapGuards.checkSelfConfirmAllowed(retryCount, maxRetries)`); wiom-csp-app/.../NetBoxSwapViewModel.kt (`enterNotVerified`: `count >= maxRetries || (now - firstNotVerifiedAt) >= exhaustMs`) | Read 02-lifecycles Netbox swap PROVISIONAL → COMMITTED (CSP override): "At least three checks missed", which is right; the actions row disagrees with it | minor | Timing detail; no design in the answers depends on it |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 1 | 3 | 2 |

Q1: step, actors, actions and records all right. Q2: the timer, the ping proxy, the escape routes and the information
gaps are right, but the main front-end cause (lead 1) is missing. Q4: custody, quality signal, TAS completion and
the absent legacy link all check out. Q10: the solver's move (verification becomes the system's job) is sound, but
the folder hid a cheaper, nearer lever and gave the evidence plan a confounder.

---

## P2 · CSP scored on turnaround time it says it never had

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| Deadline = classification + subtype window; no internet and recharge done but no internet 4 working hours (11:00–21:00 India time), slow speed, frequent disconnection, optical 24 calendar hours | Right: csp-support-resolution-service `application-prod.yml` (`SR_SLA_*` with `_BASIS`), `application.yml` working window 11:00–21:00 Asia/Kolkata |
| CLASSIFIED → ASSIGNED in the same request; no pause or "waiting on customer" state; PENDING_VERIFICATION has no caller | Consistent with code read; no pause condition exists in Support Resolution OS |
| TAT breach signal once at the deadline, callback scheduler on in prod; task scheduler off | Right: `CALLBACK_SCHEDULER_ENABLED: true`, `AWS_SCHEDULER_ENABLED: false` (prod config) |
| Resolution timeliness = resolved within turnaround time over resolved + open tasks breached in the window; 80% with at least 10 due; long-open 48 h, at most 2; Quality OS takes the within-turnaround flag as given | Right: csp-quality-service `ComplaintResolutionLedgerRepository` (`countResolutionTimelinessDenominator`, `countResolvedWithinTatNotExcluded`, `countBreachedNotExcluded`), `QualityParameters` defaults, `InboundEventProcessingServiceImpl.upsertComplaintLedger` (trusts `signal.withinTat`) |
| Platform-executor tasks and the three direct-close subtypes excluded | Right: same service, PLATFORM early return and `applyScoringExclusion` |
| No per-task payout or charge; Compensation OS has no complaint input | Right: nothing in csp-compensation-service reads complaint or breach events |
| Customer compensation follows the legacy record; plan-extension call commented out | Right: customer-java `TicketService.processTicketBenefits` (`extendPlanIfEligible` commented out) |
| Unresolved close with ten reasons only for three direct-close subtypes; no live app sends it | Right as stated: TAS `AllowedActionsResolver` offers it only for the three subtypes. The reason list itself is not in the folder: see lead P2-1 |
| Masked calls only when the IVR flag is on; raw number reaches the apps | Not re-checked beyond the folder's prod-config citation; not contradicted |

### Leads

1. `Q10 | steps/04-resolve-and-close.md | §2 business branch "Direct-close subtypes" and §5 Precedents; 02-lifecycles.md Restore task row "direct close as unresolved, with one of ten reasons" | Says an unresolved close takes "one of ten reasons" but never names them | The ten reasons, shared by TAS and Support Resolution OS, include CUSTOMER_UNREACHABLE ("Customer unreachable"), CUSTOMER_NOT_HOME and NOT_TODAY ("Customer requested another day"); the same enum carries the shifting flow's not-serviceable reasons. So a built, CSP-declared "customer could not be reached" ending already exists, ending the task UNRESOLVABLE, wired only for three subtypes | csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/model/UnresolvedReasonCode.java; csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/domain/model/UnresolvableReason.java; csp-tas-service/src/main/resources/db/migration/V090__restore_add_ref_unresolved_reason.sql | Searched the folder for "unreachable", "not home", "reason", "ten reasons" | minor | The solver found the path and its limit from the folder and asked the implementation stage to confirm the reason list; its recommendation rejects a CSP-declared pause on principle (C4), so the design survives. Naming the reasons would have given Q10 a concrete precedent to compare against |`

2. `Q4 | 00-core.md | §8 hand-offs, row quality-compliance-ladder ("Quality and breach signals feed resolution timeliness and long-open"); repeated in step 5 §3 Money | Implies both metrics follow Support Resolution OS's deadline and breach signal | Long-open is computed inside Quality OS from the ledger's opened_at (classification time) plus a 48-hour wall clock, "independent of SRS's breached_open_at"; only resolution timeliness uses Support Resolution OS's within-turnaround flag and breach stamp. A pause or re-based deadline in Support Resolution OS would change timeliness but not long-open | csp-os-yaml/services/csp-quality-service/.../ComplaintResolutionLedgerRepository.java (`countBreachedNotExcluded`, comment "removes M3's SLA-clock dependency entirely"); DailyMetricSnapshotServiceImpl.applyNewM3Ce | Read 02-lifecycles Measures and clocks, which does say "tasks still unresolved 48 hours after opening" (so the fact is there, but the core and step 5 wording points the other way) | minor | The solver's recommended pause would have to change Quality OS's long-open rule too; it listed "Changing the clock changes every CSP's verdict inputs" but not that long-open has its own clock. The implementation stage would find it; the design direction survives |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 3 | 2 | 2 |

Q1 and Q2: the single unpausable clock, the absence of any contact record, the breach mechanics and the absent
per-task money all check out. Q4: one imprecision about which clock drives long-open. Q10: the upstream framing (no
one establishes when the customer can be visited) is supported; the folder left out a built precedent.

---

## P3 · "Swap failed, handed to Wiom" tasks pile up with no holder

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| A failed swap hands nothing over: Netbox swap → FAILED, Swap mirror → FAILED, device pair cleared, task stays ASSIGNED with the same CSP | Right on the back end: `DeviceSwapServiceImpl.handleSwapFailed` sets the mirror FAILED, clears the pair and resolution type, and only logs "flagged for ops" plus a metric; nothing else subscribes to `SWAP_FAILED` |
| No push for a swap | Right (no swap event reaches the CSP notification service) |
| "The CSP app sends nothing to the customer" | Right literally, but the folder's picture of what the CSP and Technician are told is wrong: see lead P3-1 |
| A cancelled restore task shows "Issue resolved" with card line "Platform takeover"/"Reassigned" | Right: wiom-csp-app `RestoreModels.kt` maps CANCELLED → RESOLVED banner; labels `task.restore.cancelled.reassigned` / `platform_takeover` |
| Tier 0 fires on any unresolved task when the scheduler runs, because first response never leaves TAS | Right: TAS publishes `EsRestoreFirstResponseRecorded` and declares it, but its restore `EventSender` has no listener for it; Support Resolution OS subscribes |
| Task scheduler off in prod config; callback scheduler on | Right (Support Resolution OS `application-prod.yml`) |
| Asset Custody refusal leaves the mirror REQUESTED; swap cannot restart | Consistent with code (`initiateSwap` guards throw before any record; `confirmPhysical` returns the stuck request) |
| Platform executor has no interface; Wiom Hub has no service-task page; Kapture shows none of the CSP-side state | Not contradicted by the code read |

### Leads

1. `Q1, Q2 | 01-actions.md | CSP owner: "CSP app: confirm the swap" (and Technician: "Netbox swap steps"); steps/06-netbox-swap.md §1 exit "Remote swap failed or the connection ended → back to step 3", §2 branch "Remote swap fails → FAILED; the task returns to step 3"; 00-core.md §7.10 | Lacks the screen both apps show on a failed swap. The folder presents the failure as silent (no push, task quietly back with the CSP) | Both apps route a failed swap to a non-retryable "Something went wrong" screen whose body reads "The swap could not be completed. It has been escalated to the Wiom ops team." (Hindi: "Wiom ops टीम को भेज दिया गया है"), with only a Close button; the code comment says "The swap is escalated to Wiom ops; the ticket stays unresolved." The same screen shows when the confirm call itself fails. Nothing escalates: Support Resolution OS's handler only logs "flagged for ops" and counts a metric, the restore task is untouched, and the drilldown afterwards shows the ordinary Resolve state with no mention of the failure. So the apps tell the CSP and the Technician that Wiom ops now hold the case, while the back end leaves it with them | wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt; wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json (`swap.failed.title`, `swap.failed.body`); wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt (`confirmPhysicalSwap` failure and `status.state == "FAILED"` → `SwapStep.FAILED`); Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapFailedScreen.kt and Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json (same text); csp-os-yaml/services/csp-support-resolution-service/.../DeviceSwapServiceImpl.java (`handleSwapFailed`); labels load only from bundled assets (WiomLabels.kt) | Searched the folder for "ops", "Wiom ops", "escalated to", "went wrong", "failed screen", "swap failed"; read 01-actions CSP owner, Technician and Platform executor rows, step 6 §1–§3 and §6, 02-lifecycles Swap mirror and Netbox swap | critical | This is the reporter's exact observation and the root of the pile. Because the folder described the failure as silent, the solver judged the reporter's claim "False as a system fact" and blamed a cancelled-task card line, built Q2 on "a swap failure is silent", and made "tell the truth on swap failure" one option among four rather than the cause. The real mechanism is a trust hazard the folder should carry: the apps assert a hand-off that does not exist, so a CSP who obeys the app stops work, the customer is told Wiom has it, and the case reaches nobody. Q1 (it lives in the apps' swap-failure screen, not only in the ladder), Q2 and Q10 (the nearest lever is the false claim plus the missing hand-off it promises) all move |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 0 | 3 | 1 |

Q1: the back-end records are right, but the folder hid where the "handed to Wiom" message comes from. Q2: misled;
the cause the solver ranked first ("silent failure") is the opposite of what the apps do. Q4: the ladder, quality
exclusions and TAS cards check out. Q10: the solver's invariant (one live holder) is still a sound design, but its
reading of which source feeds the pile, and which fix comes first, rests on the wrong premise.

---

## Summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 3 | 1 | 3 | 2 |
| P2 | 3 | 3 | 2 | 2 |
| P3 | 1 | 0 | 3 | 1 |

Leads by severity across the three problems: **critical 1, major 1, minor 4.**

- Critical (P3-1): both apps' swap-failure screen tells the CSP and Technician the case "has been escalated to the
  Wiom ops team"; nothing escalates, and the folder describes the failure as silent.
- Major (P1-1): both apps stop polling after the first missed check, so a later verification or the automatic
  override never reaches the Technician, and retry/self-attest then fail; the folder says the app keeps checking.
- Minor: P1-2 (success screen claims "The new NetBox is live" after a self-attest), P1-3 (self-attest offer rule),
  P2-1 (unresolved-close reasons, including customer unreachable, not named), P2-2 (long-open runs on Quality OS's
  own 48-hour clock).

**Pass rule:** fails. There is one critical lead (the rule allows none); the major count (1) is within the limit.
The lint condition was not checked by the grader.
