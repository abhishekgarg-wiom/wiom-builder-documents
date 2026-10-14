# Interface reading: csp-app-7 (service-task-to-resolution) — follow-up

Candidates from `_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-7.md`:
`restore_labels_v1.0_hi_en.json`, `netbox_swap_labels_hi_en.json`, `NetBoxSwapViewModel.kt` (every `on*`
handler), `RestoreDrilldownContent.kt`'s `ConnectionDetailsSection`/`ScheduleSection`/`ExecutorSection`/
`ContactSection`, and `RestoreViewModel.kt`. Code read from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

Per the orchestrator's follow-up note, this file does not add new screens — `csp-app-1.md` … `csp-app-6.md`
already hold the rows for the Restore Drilldown and NetBox Swap screens. Each section below is named after
the sibling row it supplements and gives: (a) the English text + label-file `path:line` for message keys that
sibling row cited by key only, and (b) handler/call/failure facts the full `NetBoxSwapViewModel.kt` and
section-composable reads add that the sibling row flagged as "not opened." **Ends as** is left for the author.

## Rows

### Interface: CSP app — Diagnose Router Fault sheet (supplement to `csp-app-6.md`)
- **Reached from:** no change to `csp-app-6.md`'s finding.
- **Shows, and what decides it:** no change.
- **Actions: button → handler → call:** **Settled from code** — `RestoreViewModel` is not dead-by-omission
  from this candidate batch alone; a full read of `RestoreViewModel.kt` (324 lines) plus a repo-wide
  `grep -rn "RestoreViewModel"` confirms it is a complete, independently-wired alternative implementation
  of the whole Restore drilldown (its own card list, drilldown-open, accept+start-work chain, resolve,
  executor-assign, diagnose-fault — `RestoreViewModel.kt:40-324`) that nothing in the shipped app
  instantiates. The grep's only hits outside the file itself are its own unit test
  (`feature/home/src/test/java/.../RestoreViewModelTest.kt`) and one mention each in
  `RestoreRepository.kt` (a doc comment), `TODO.md:125` (a mock-delay note) and
  `MANUAL_INTERVENTION_LOGS.md:97` (a prior agent-session log entry recording "`InstallViewModel`/
  `RestoreViewModel` exist but never instantiated" as a known defect from an earlier restructure) — the
  log entry is cited only as corroboration, not as the basis for this finding; the finding itself rests on
  the code grep. No `hiltViewModel()` call site, no NavGraph destination, and no DI module reference
  `RestoreViewModel` anywhere in `app/`, `feature/home/src/main/`, or any other module read. The real,
  live wiring for diagnose-fault, resolve and executor-assign is `HomeViewModel` (via `TaskDrilldownScreen`),
  already rowed in `csp-app-6.md`'s own row for this sheet and in `csp-app-4.md`'s Executor Assignment Sheet
  row — those are two different implementations of the same features, not two views of one.
- **Defaults and ranges:** no change.
- **Messages:** English text + `path:line` for keys `csp-app-6.md` cited by key only (`restore_labels_v1.0_hi_en.json`):

  | Key | English | `path:line` |
  |---|---|---|
  | `diagnose.title` | "Diagnose device issue" | `restore_labels_v1.0_hi_en.json:230-233` |
  | `diagnose.device_label` | "Device:" | `restore_labels_v1.0_hi_en.json:510-513` |
  | `diagnose.device_placeholder` | "Enter device ID" | `restore_labels_v1.0_hi_en.json:386-389` |
  | `fault.DEVICE_MALFUNCTION` | "Device malfunction" | `restore_labels_v1.0_hi_en.json:234-237` |
  | `fault.POWER_FAILURE` | "Power failure" | `restore_labels_v1.0_hi_en.json:238-241` |
  | `fault.PHYSICAL_DAMAGE` | "Physical damage" | `restore_labels_v1.0_hi_en.json:242-245` |
  | `fault.FIRMWARE_ISSUE` | "Firmware issue" | `restore_labels_v1.0_hi_en.json:246-249` |
  | `diagnose.system_will_verify` | "System will verify" | `restore_labels_v1.0_hi_en.json:250-253` |
  | `cta.submit_diagnosis` | "Submit diagnosis" | `restore_labels_v1.0_hi_en.json:198-201` |

  On the dead `RestoreViewModel.onDiagnosisSubmitted` path (unreachable, see above), success emits
  `toast.diagnosis_confirmed` — whose text is, unexpectedly, not a diagnosis-confirmation sentence but the
  *reclassified* copy "Router fault — platform handling" (`restore_labels_v1.0_hi_en.json:362-365`) — and
  failure emits `toast.diagnosis_denied`, "Diagnosis not confirmed" (`:358-361`). Both are moot while the
  ViewModel is unreachable.
- **Failure and status screens; polling:** no change.
- **Ends as:** not design-level: label text for a sheet no live control opens; the view model with the real diagnose call is never created

### Interface: CSP app — Restore Drilldown (supplement to `csp-app-5.md`)
- **Reached from:** no change.
- **Shows, and what decides it:** full reads of the four section composables add detail `csp-app-5.md`
  reported only as "§4c … device/plan/ISP-identifier details" / "§6 … executor" without opening the
  composables:
  - **§4c `ConnectionDetailsSection`** (`feature/home/.../drilldowns/restore/ConnectionDetailsSection.kt:30-64`,
    restore-package-local, not a `core.common` import) renders three fixed rows: Device ID
    (`task.deviceId`), masked Phone, and one ISP-identifier row whose label switches on
    `task.ispIdentifierType.uppercase()` — `"USERNAME"` → `connection.label.username`, `"MAC_ID"` →
    `connection.label.macId`, `"IP_ADDRESS"` → `connection.label.ipAddress`, anything else →
    `connection.label.ispId` with an empty value (`:36-41`). Phone masking (`maskPhone`,
    `ConnectionDetailsSection.kt:100-105`) keeps only the last 5 digits, masking everything before them
    with `*`; a 5-digit-or-shorter number is masked in full. A blank value on any row shows
    `connection.value.pending` ("Not available yet — refreshing") instead of the row's own value
    (`:82-96`). Rendered in every state, including closure — no gating.
  - **§5 `ScheduleSection`** (shared `core.common` composable): the Restore drilldown always passes
    `scheduleDisplay=""` and `fixByText`/`installByDateDisplay` unset, so — outside closure — it renders
    only the deadline-countdown branch (`section != null` from `IstFormatter.formatDeadlineSection`) or,
    with no `deadlineAt`, the `unavailableHintKey="schedule.not_decided"` hint
    (`RestoreDrilldownContent.kt:346-352`, `ScheduleSection.kt:55,95-100`). In closure
    (`isCompleted=true`) it shows the fixed `schedule.deadline.completed` line instead and returns early —
    no countdown pill (`ScheduleSection.kt:63-70`).
  - **§6 `ExecutorSection`** (shared `core.common` composable): three renderable states driven entirely by
    the flags `RestoreDrilldownContent` computes (`:390-423`) — assigned-with-name, unassigned-with-prompt
    (`chooseTeamMemberPromptKey`, pink bold clickable, no separate hint/link), and unassigned-with-hint
    (`unavailableHintKey`, optional `cta.assign_technician` link, not used by Restore since
    `showAssignLink=false` always). The assigned branch's "बदलें"/add-member link and the call-executor
    row (icon + phone number, shown only when `executorPhone` resolved) are both inside this one composable
    (`ExecutorSection.kt:71-138`).
  - **§4b `ContactSection`** (shared `core.common` composable): the IVR-code hint is built by splitting the
    `contact.ivr_code_hint` template string on the literal `"{code}"` and inserting the bold code in between
    (`ContactSection.kt:60-72`) — not a `WiomLabels.format(..., mapOf(...))` call like other templated
    strings in this pack, so a future label edit that drops the `{code}` placeholder would silently stop
    showing the code at all rather than erroring.
- **Actions: button → handler → call:** no change from `csp-app-5.md`.
- **Defaults and ranges:** no change.
- **Messages:** English text + `path:line` for every key `csp-app-5.md` cited by key only ("label-file
  path:line not opened"):

  | Key | English | `path:line` |
  |---|---|---|
  | `restore.banner.respond_now.title` | "Needs immediate attention" | `restore_labels_v1.0_hi_en.json:2-5` |
  | `restore.banner.respond_now.subtitle` | "Connection is having trouble" | `restore_labels_v1.0_hi_en.json:18-21` |
  | `restore.banner.accepted.title` | "Start work" | `restore_labels_v1.0_hi_en.json:22-25` |
  | `restore.banner.accepted.subtitle` | "You have accepted this task" | `restore_labels_v1.0_hi_en.json:26-29` |
  | `restore.banner.working.title` | "Work in progress" | `restore_labels_v1.0_hi_en.json:30-33` |
  | `restore.banner.working.subtitle` | "Fix the issue and resolve" | `restore_labels_v1.0_hi_en.json:34-37` |
  | `restore.banner.assigned.title` | "Team member assigned" | `restore_labels_v1.0_hi_en.json:38-41` |
  | `restore.banner.assigned.subtitle` | "Team member will start work" | `restore_labels_v1.0_hi_en.json:42-45` |
  | `restore.banner.escalated.title` | "Escalated — your action needed" | `restore_labels_v1.0_hi_en.json:46-49` |
  | `restore.banner.escalated.subtitle` | "Not resolved in time" | `restore_labels_v1.0_hi_en.json:50-53` |
  | `restore.banner.platform_takeover.title` | "Wiom has taken over" | `restore_labels_v1.0_hi_en.json:54-57` |
  | `restore.banner.platform_takeover.subtitle` | "Wiom team will handle this now" | `restore_labels_v1.0_hi_en.json:58-61` |
  | `restore.banner.denied.title` | "Customer denied" | `restore_labels_v1.0_hi_en.json:62-65` |
  | `restore.banner.denied.subtitle` | "Customer did not provide access" | `restore_labels_v1.0_hi_en.json:66-69` |
  | `restore.banner.delegated_not_started.title` | "Delegated — not started" | `restore_labels_v1.0_hi_en.json:70-73` |
  | `restore.banner.delegated_not_started.subtitle` | "Team member has not started yet" | `restore_labels_v1.0_hi_en.json:74-77` |
  | `restore.banner.delegated_in_progress.title` | "Team member working" | `restore_labels_v1.0_hi_en.json:78-81` |
  | `restore.banner.delegated_in_progress.subtitle` | "Work in progress" | `restore_labels_v1.0_hi_en.json:82-85` |
  | `restore.banner.delegated_overdue.title` | "Time is up" | `restore_labels_v1.0_hi_en.json:86-89` |
  | `restore.banner.delegated_overdue.subtitle` | "Resolve the issue as soon as possible" | `restore_labels_v1.0_hi_en.json:90-93` |
  | `restore.banner.verification.title` | "Verification in progress" | `restore_labels_v1.0_hi_en.json:94-97` |
  | `restore.banner.verification.subtitle` | "System is verifying" | `restore_labels_v1.0_hi_en.json:98-101` |
  | `restore.banner.resolved.title` | "Issue resolved" | `restore_labels_v1.0_hi_en.json:102-105` |
  | `restore.banner.resolved.subtitle` | "Connection is back online" | `restore_labels_v1.0_hi_en.json:106-109` |
  | `restore.banner.reclassified.title` | "Reclassified" | `restore_labels_v1.0_hi_en.json:110-113` |
  | `restore.banner.reclassified.subtitle` | "Issue type has been changed" | `restore_labels_v1.0_hi_en.json:114-117` |
  | `cta.resolve` | "Resolved" (CTA label, not a past-tense status) | `restore_labels_v1.0_hi_en.json:166-169` |
  | `cta.send_to_team` | "Send to team" | `restore_labels_v1.0_hi_en.json:162-165` |
  | `cta.continue_swap` | "Continue NetBox swap" | `restore_labels_v1.0_hi_en.json:170-173` |
  | `executor.choose_team_member_prompt` | "Choose team member" | `restore_labels_v1.0_hi_en.json:210-213` |
  | `executor.no_member_chosen` | "You haven't chosen any team member yet" | `restore_labels_v1.0_hi_en.json:214-217` |
  | `executor.add_member_inline` | "Add member" | `restore_labels_v1.0_hi_en.json:218-221` |

  Additional keys found while opening the section composables, not cited by `csp-app-5.md` at all (none
  found in `restore_labels_v1.0_hi_en.json` — all resolve through `install_labels_v1.4_hi_en.json` or
  `netbox_recovery_labels_hi_en.json`, i.e. the Restore drilldown reuses the Install drilldown's generic
  section-heading/error vocabulary rather than owning its own):

  | Key | English | `path:line` |
  |---|---|---|
  | `drilldown.briefing_question` (§3 heading) | "Important information" | `install_labels_v1.4_hi_en.json:2-5` |
  | `drilldown.location_question` (§4 heading) | "Where to go?" | `install_labels_v1.4_hi_en.json:6-9` |
  | `drilldown.contact_question` (§4b heading) | "How to reach?" | `install_labels_v1.4_hi_en.json:10-13` |
  | `contact.call_action` | "You can call" | `install_labels_v1.4_hi_en.json:14-17` |
  | `contact.ivr_code_hint` | "When asked during the call, enter this code - {code}" | `install_labels_v1.4_hi_en.json:18-21` |
  | `drilldown.schedule_question` (§5 heading) | "By when?" | `install_labels_v1.4_hi_en.json:34-37` |
  | `drilldown.executor_question` (§6 heading) | "Who will do it?" | `install_labels_v1.4_hi_en.json:38-41` |
  | `timeline.empty` | "No updates yet" | `install_labels_v1.4_hi_en.json:58-61` |
  | `location.not_available` | "Address not available yet" | `install_labels_v1.4_hi_en.json:62-65` |
  | `schedule.not_decided` | "Not scheduled yet" | `install_labels_v1.4_hi_en.json:66-69` |
  | `schedule.deadline.completed` | "Your work is complete" | `install_labels_v1.4_hi_en.json:118-121` |
  | `executor.call_action` | "Call" | `install_labels_v1.4_hi_en.json:146-149` |
  | `drilldown.timeline_see_more` | "See more ({count} more)" | `install_labels_v1.4_hi_en.json:214-217` |
  | `drilldown.view_map` | "View location on map" | `install_labels_v1.4_hi_en.json:706-709` |
  | `error.load_failed` (Error load-state) | "Failed to load details" | `netbox_recovery_labels_hi_en.json:90-93` |
  | `error.retry` | "Retry" | `netbox_recovery_labels_hi_en.json:94-97` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: open the restore task; action: CSP app: call the executor

### Interface: CSP app — Task Drilldown host (supplement to `csp-app-5.md`, swap/resolve keys only)
- **Reached from / Shows / Actions / Defaults:** no change. (`pickup.overflow.resolve` and
  `shifting.cta.completed`, also cited by key in this sibling row, belong to the NETBOX_PICKUP and
  SHIFTING families respectively — out of this follow-up's scope.)
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `overflow.swap_netbox` | "Swap NetBox" (Hindi differs from, but English matches, `device.action.swapBox` below) | `home_labels_hi_en.json:6-9` |
  | `cta.resolve` | "Resolved" | `restore_labels_v1.0_hi_en.json:166-169` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: Resolved; action: CSP app: start a Netbox swap

### Interface: CSP app — NetBox Swap, Intro / dashboard (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.intro.heading` | "Swap NetBox" | `netbox_swap_labels_hi_en.json:10-13` |
  | `swap.intro.subtitle` | "Complete this process step by step" | `netbox_swap_labels_hi_en.json:14-17` |
  | `swap.intro.cta` | "Start NetBox swap" | `netbox_swap_labels_hi_en.json:18-21` |
  | `swap.help` | "Help" | `netbox_swap_labels_hi_en.json:6-9` |
  | `swap.scan.cancel` | "Cancel" (close-icon content description, reused on every swap screen) | `netbox_swap_labels_hi_en.json:146-149` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap; action: CSP app: ask for help during a swap

### Interface: CSP app — NetBox Swap, reason sheet (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.reason.sheetTitle` | "Choose a reason for the swap" | `netbox_swap_labels_hi_en.json:22-25` |
  | `swap.reason.sheetSubtitle` | "Pick one so we can start the process" | `netbox_swap_labels_hi_en.json:26-29` |
  | `swap.reason.deviceHardware` | "Device hardware fault" | `netbox_swap_labels_hi_en.json:30-33` |
  | `swap.reason.deviceSoftware` | "Device software issue" | `netbox_swap_labels_hi_en.json:34-37` |
  | `swap.reason.deviceConnectivity` | "Device connectivity issue" | `netbox_swap_labels_hi_en.json:38-41` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap

### Interface: CSP app — Netbox Swap — Scan the new NetBox (supplement to `csp-app-4.md`)
- **Reached from / Shows / Actions / Defaults:** no change (`swap.scanner.title`/`.instruction` already
  had full text+path in the sibling row).
- **Messages:** the sibling row's remaining keys all come from the **Pickup** module's label namespace
  (shared scanner UI), not located by that reader:

  | Key | English | `path:line` |
  |---|---|---|
  | `pickup.legacy.scanner.scanning` | "Scanning..." | `pickup_labels_v1.0_hi_en.json:530-533` |
  | `pickup.legacy.scanner.scanFailed` | "Scan failed" | `pickup_labels_v1.0_hi_en.json:534-537` |
  | `pickup.legacy.scanner.placeInCenter` (the placeholder actually shown, in place of the unused `swap.scanner.placeInCenter`) | "Place NetBox ID in the center of the scanner" | `pickup_labels_v1.0_hi_en.json:538-541` |
  | `pickup.legacy.common.proceed` | "Proceed" | `pickup_labels_v1.0_hi_en.json:386-389` |
  | `pickup.scan.scanAgain` | "Scan Again" | `pickup_labels_v1.0_hi_en.json:94-97` |
  | `pickup.scan.startScanning` | "Start Scanning" | `pickup_labels_v1.0_hi_en.json:78-81` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap

### Interface: CSP app — NetBox Swap, Physical Setup step (supplement to `csp-app-5.md`)
- **Reached from:** no change.
- **Shows, and what decides it:** no change.
- **Actions: button → handler → call:** `onAcknowledge`/`NetBoxSwapViewModel.onPhysicalSetupAcknowledged`
  is now opened — its effect (track, advance to `PROCESSING`, call `performGateCheck()`) is given in full
  under the "physical-setup acknowledgement bridge" row below (`NetBoxSwapViewModel.kt:358-363`), not
  repeated here. One button this sibling row did not mention at all: the label key
  `swap.physicalSetup.portalCta` ("Open web portal") exists in the label file
  (`netbox_swap_labels_hi_en.json:286-289`) and `NetBoxSwapViewModel.onPortalOpened()` exists as its
  presumed handler — but `onPortalOpened` is "reserved for analytics; intentionally a no-op for now"
  (`NetBoxSwapViewModel.kt:353-355`), and a repo-wide `grep` finds **no call site for `onPortalOpened`
  anywhere** and **no other reference to `portalCta` anywhere** outside the label file itself. Whether
  `NetBoxSwapPhysicalSetupScreen.kt` (outside every candidate batch so far) even renders this button is
  unsettled; if it does, tapping it does nothing beyond whatever default behavior Compose gives an
  unwired click.
- **Defaults and ranges:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.physicalSetup.heading` | "Now install the new NetBox" | `netbox_swap_labels_hi_en.json:266-269` |
  | `swap.physicalSetup.subtitle` | "Complete the steps below, then come back and confirm" | `netbox_swap_labels_hi_en.json:270-273` |
  | `swap.physicalSetup.step1` | "Plug the new NetBox into power" | `netbox_swap_labels_hi_en.json:274-277` |
  | `swap.physicalSetup.step2` | "Move the LAN cable from the old NetBox to the new one" | `netbox_swap_labels_hi_en.json:278-281` |
  | `swap.physicalSetup.step3` | "Open the web portal and complete the process there" | `netbox_swap_labels_hi_en.json:282-285` |
  | `swap.physicalSetup.portalCta` | "Open web portal" (unwired — see Actions) | `netbox_swap_labels_hi_en.json:286-289` |
  | `swap.physicalSetup.step4` | "Once done, come back here and confirm below" | `netbox_swap_labels_hi_en.json:290-293` |
  | `swap.physicalSetup.diagnosisOutcome` | "Diagnosis notes (optional)" | `netbox_swap_labels_hi_en.json:294-297` |
  | `swap.physicalSetup.ackCta` | "I've swapped the NetBox" | `netbox_swap_labels_hi_en.json:298-301` |
  | `swap.help` | "Help" | `netbox_swap_labels_hi_en.json:6-9` |
  | `swap.scan.cancel` | "Cancel" | `netbox_swap_labels_hi_en.json:146-149` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap, Error screen (supplement to `csp-app-5.md`)
- **Reached from:** no change.
- **Shows, and what decides it:** no change.
- **Actions: button → handler → call:** `onRetry`/`NetBoxSwapViewModel.onErrorRetry` is now opened
  (`NetBoxSwapViewModel.kt:573-580`) — the sibling row only had the file's own doc comment ("returns to
  whichever step failed"). The real logic: reads `errorReturnStep` (defaults to `SwapStep.INTRO` if null),
  sets `step` to that target and clears both `error` and `errorReturnStep`; if the target is `PROCESSING`
  it re-runs `performGateCheck()` (re-does the S1 gate check, not just a screen change); if the target is
  `NOT_VERIFIED` it calls `startEscalationTimer()` (restarts the 20-minute self-confirm countdown from
  "now" rather than resuming the original countdown, since `firstNotVerifiedAtMs` is untouched by this
  path — it is read, not reset, so the actual escalation deadline does not move, only the timer job is
  recreated against the same deadline).
- **Defaults and ranges:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.error.newInvalid.title` | "This NetBox cannot be used" | `netbox_swap_labels_hi_en.json:158-161` |
  | `swap.error.newInvalid.body` | "This device is either already mapped to another customer or is not in your inventory." | `netbox_swap_labels_hi_en.json:162-165` |
  | `swap.error.ticketNotActionable.title` | "Ticket not actionable" | `netbox_swap_labels_hi_en.json:166-169` |
  | `swap.error.ticketNotActionable.body` | "This service ticket is not in ASSIGNED or ESCALATED state. Please check the ticket status." | `netbox_swap_labels_hi_en.json:170-173` |
  | `swap.error.invalidFaultType.title` | "Invalid fault type" | `netbox_swap_labels_hi_en.json:174-177` |
  | `swap.error.invalidFaultType.body` | "The selected reason is not valid for a device swap. Please choose a valid reason." | `netbox_swap_labels_hi_en.json:178-181` |
  | `swap.error.replacementInvalid.title` | "Replacement invalid" | `netbox_swap_labels_hi_en.json:182-185` |
  | `swap.error.replacementInvalid.body` | "The new device is either not in the right state or does not belong to your CSP account." | `netbox_swap_labels_hi_en.json:186-189` |
  | `swap.error.deviceNotLinked.title` | "Device not linked to this connection" | `netbox_swap_labels_hi_en.json:190-193` |
  | `swap.error.deviceNotLinked.body` | "The old device does not match the connection on this service ticket. Scan the correct device." | `netbox_swap_labels_hi_en.json:194-197` |
  | `swap.error.swapInProgress.title` | "Swap in progress" | `netbox_swap_labels_hi_en.json:198-201` |
  | `swap.error.swapInProgress.body` | "A swap is already being processed for this ticket. Please wait for it to complete." | `netbox_swap_labels_hi_en.json:202-205` |
  | `swap.error.generic.title` (`SwapFailed` reuses this) | "Something went wrong" | `netbox_swap_labels_hi_en.json:310-313` |
  | `swap.error.generic.body` | "Couldn't swap the device right now. Try again in a bit." | `netbox_swap_labels_hi_en.json:314-317` |
  | `swap.error.retryCta` | "Try again" | `netbox_swap_labels_hi_en.json:318-321` |

  Note: the label file also defines a seventh, unused-by-name pair — `swap.error.oldInvalid.title`/`.body`
  ("This NetBox is not assigned to this customer" / explanatory body,
  `netbox_swap_labels_hi_en.json:150-157`) — not among the `SwapError` values `mapException`
  (`NetBoxSwapViewModel.kt:662-670`) ever produces; `mapException`'s six exception branches plus the
  `else -> SwapError.Generic` fallback account for every value this screen can actually show.
- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap, Failed screen (supplement to `csp-app-5.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.failed.title` | "Something went wrong" | `netbox_swap_labels_hi_en.json:254-257` |
  | `swap.failed.body` | "The swap could not be completed. It has been escalated to the Wiom ops team." | `netbox_swap_labels_hi_en.json:258-261` |
  | `swap.failed.closeCta` | "Close" | `netbox_swap_labels_hi_en.json:262-265` |
  | `swap.scan.cancel` | "Cancel" | `netbox_swap_labels_hi_en.json:146-149` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap — new-device photo / manual-entry fallback camera (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:** text for the two pickup-namespace keys that sibling row said were "not located in the
  files read here":

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.camera.instruction` | "Keep the NetBox centered in the frame — the number must be clear" | `netbox_swap_labels_hi_en.json:390-393` |
  | `pickup.scan.cameraPermissionRequired` | "Camera permission is required to scan" | `pickup_labels_v1.0_hi_en.json:574-577` |
  | `pickup.scan.grantPermission` | "Grant Permission" | `pickup_labels_v1.0_hi_en.json:298-301` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap

### Interface: CSP app — NetBox Swap — review captured photo (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.photoConfirm.heading` | "Is this photo OK?" | `netbox_swap_labels_hi_en.json:394-397` |
  | `swap.photoConfirm.subtitle` | "Check that the NetBox ID and QR are clearly visible" | `netbox_swap_labels_hi_en.json:398-401` |
  | `swap.photoConfirm.retake` | "Retake photo" | `netbox_swap_labels_hi_en.json:406-409` |
  | `swap.photoConfirm.submit` | "Submit" | `netbox_swap_labels_hi_en.json:402-405` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap

### Interface: CSP app — NetBox Swap — photo-taking education (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.photoEdu.heading` | "Verify the NetBox ID and QR with a photo" | `netbox_swap_labels_hi_en.json:374-377` |
  | `swap.photoEdu.goodCaption` | "Show the NetBox ID and QR clearly" | `netbox_swap_labels_hi_en.json:378-381` |
  | `swap.photoEdu.badCaption` | "The NetBox ID and QR shouldn't be cut off or blurry" | `netbox_swap_labels_hi_en.json:382-385` |
  | `swap.photoEdu.cta` | "Take a clear NetBox photo" | `netbox_swap_labels_hi_en.json:386-389` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: start a Netbox swap

### Interface: CSP app — NetBox Swap — scan-success acknowledgement (supplement to `csp-app-6.md`)
- **Reached from:** **Settled from code.** A full read of `NetBoxSwapViewModel.kt` (all 690 lines) plus a
  repo-wide `grep -rn "SCAN_NEW_SUCCESS"` confirms the sibling row's suspicion: `SwapStep.SCAN_NEW_SUCCESS`
  is declared in the enum (`SwapModels.kt:16`) and mapped by `activeCellIndex()` to progress-cell index 1
  alongside `PHYSICAL_SETUP` (`SwapModels.kt:86-87`), and `NetBoxSwapHostScreen.kt:102` has a live `when`
  branch for it — but **no line in `NetBoxSwapViewModel.kt` ever assigns `step = SwapStep.SCAN_NEW_SUCCESS`**.
  Every path that could plausibly land here goes straight from `SCAN_NEW` to `PHYSICAL_SETUP` instead:
  `onNewDeviceScanned` (the real-scanner success path, `NetBoxSwapViewModel.kt:339-349`) and
  `onPhotoSubmit` (the manual-entry-fallback path, which itself calls `onNewDeviceScanned`,
  `:280-284`). The repo-wide grep's only three hits are the enum declaration, the cell-mapping, and the
  host screen's dead rendering branch — no fourth file sets it. This screen and its branch are unreachable
  dead code, the same category as the resume banner below.
- **Shows, and what decides it:** no change.
- **Actions / Defaults:** no change.
- **Messages:** no change — the sibling row already established `"swap.scanSuccess.new"` is not a real
  key in `netbox_swap_labels_hi_en.json`'s `swap.*` lines. Correction to that finding: the key **does**
  exist, as `swap.scanSuccess.new` ("New NetBox is ready for swap", `netbox_swap_labels_hi_en.json:62-65`)
  — the sibling reader's grep evidently missed it (it sits between `swap.reason.deviceConnectivity` and
  `swap.bridge.toNew.label`, not near the other `swap.scanSuccess.*`-adjacent keys). This does not change
  the reachability finding above — the screen still never renders in any path read — but if it ever did,
  it would show real text, not a missing-key fallback. (A near-identical `swap.scanSuccess.old`, "Old
  NetBox scan complete", also exists at `:66-69`, for the old-device-scan step the PRD note at the top of
  `SwapModels.kt` says was removed — "the old device is already known from the ticket context" — so that
  key is orphaned too.)
- **Failure and status screens; polling:** no change.
- **Ends as:** not design-level: no code sets this step, so the screen never shows

### Interface: CSP app — NetBox Swap — physical-setup acknowledgement bridge (supplement to `csp-app-6.md`)
- **Reached from / Shows:** no change.
- **Actions: button → handler → call:** no change — this sibling row already had the full
  `onPhysicalSetupAcknowledged` → `performGateCheck()` → `confirmPhysicalSwap()` chain with line citations.
  One addition: `performGateCheck()`'s failure branch (`NetBoxSwapViewModel.kt:379-388`) calls
  `trackSwapFailureReported("error")` before routing to the Error screen, and a *successful* gate check
  falls straight through into `confirmPhysicalSwap()` in the same coroutine — there is no separate loading
  frame between S1 passing and S2 firing; the "Processing" screen (next row) is what the CSP sees for the
  whole S1+S2 duration, not just S2.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.bridge.cta` | "OK" | `netbox_swap_labels_hi_en.json:82-85` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap, gate-check / initiation wait ("Processing", supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.processing.title` | "Initiating swap" | `netbox_swap_labels_hi_en.json:302-305` |
  | `swap.processing.subtitle` | "Running gate checks and device validation. Don't close the app." | `netbox_swap_labels_hi_en.json:306-309` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap — VL verification countdown ("Verifying", supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.verifying.title` | "Verifying swap…" | `netbox_swap_labels_hi_en.json:206-209` |
  | `swap.confirm.oldLabel` | "Old NetBox:" | `netbox_swap_labels_hi_en.json:90-93` |
  | `swap.confirm.newLabel` | "New NetBox:" | `netbox_swap_labels_hi_en.json:86-89` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap — not verified (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.notVerified.title` | "Swap not verified" | `netbox_swap_labels_hi_en.json:234-237` |
  | `swap.notVerified.body.notConfirmed` | "The new NetBox isn't online yet, or the old one is still on." | `netbox_swap_labels_hi_en.json:238-241` |
  | `swap.notVerified.body.noData` | "Couldn't get device data. Check the network and both devices." | `netbox_swap_labels_hi_en.json:242-245` |
  | `swap.notVerified.retryCta` | "Try again" | `netbox_swap_labels_hi_en.json:246-249` |
  | `swap.notVerified.selfConfirmCta` | "Done from my side" | `netbox_swap_labels_hi_en.json:250-253` |

  Note: an identically-worded `swap.reversed.*` key family exists one block earlier in the same file
  (`netbox_swap_labels_hi_en.json:214-233` — same title/body/CTA text under a `reversed` rather than
  `notVerified` prefix). No code read in this or any sibling candidate batch references `swap.reversed.*`;
  it reads as a renamed-and-abandoned duplicate of `swap.notVerified.*`, not a second live surface.
- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: retry the check; action: CSP app: self-attest

### Interface: CSP app — NetBox Swap — success (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.success.title` | "NetBox swapped!" | `netbox_swap_labels_hi_en.json:438-441` |
  | `swap.success.subtitle` | "The new NetBox is live. Now resolve the service ticket." | `netbox_swap_labels_hi_en.json:442-445` |
  | `swap.success.returnReminder` | "Don't forget to return the old NetBox to the office" | `netbox_swap_labels_hi_en.json:446-449` |
  | `swap.success.cta` | "Open service ticket" | `netbox_swap_labels_hi_en.json:450-453` |

- **Failure and status screens; polling:** no change.
- **Ends as:** action: CSP app: self-attest

### Interface: CSP app — NetBox Swap — resume banner, dead code (supplement to `csp-app-6.md`)
- **Reached from / Shows / Actions / Defaults:** no change — confirmed still unreachable; the component's
  own doc comment's claimed call site does not exist anywhere in the app.
- **Messages:**

  | Key | English | `path:line` |
  |---|---|---|
  | `swap.resumeBanner.title` | "NetBox swap in progress" | `netbox_swap_labels_hi_en.json:410-413` |
  | `swap.resumeBanner.subtitle` | "Tap here to finish the process" | `netbox_swap_labels_hi_en.json:414-417` |
  | `swap.resumeBanner.timer` | "48 hrs" (unused per the retired-badge comment) | `netbox_swap_labels_hi_en.json:418-421` |

- **Failure and status screens; polling:** no change.
- **Ends as:** not design-level: no caller

### Interface: CSP app — NetBox Swap, step host/controller — `NetBoxSwapViewModel` handler map (supplement to `csp-app-5.md`)
- **Reached from:** no change — this is the handler-level detail `csp-app-5.md` flagged as "none of that
  view-model logic was opened."
- **Shows, and what decides it:** every `on*`/public method in the 690-line `NetBoxSwapViewModel.kt`,
  grouped by what it does. Per-screen call chains for most of these are already given in the per-screen
  rows above or in `csp-app-2.md`/`csp-app-3.md`/`csp-app-6.md`; this row adds the handlers those rows
  did not individually cover, and flags which handlers are never called by anything:
  - **Step transitions (all local state, no network):** `openReasonSheet`/`dismissReasonSheet`/
    `onReasonSelected` (`:106-138`), `onManualEntryConfirmed` → `PHOTO_EDU` (`:254-260`),
    `onPhotoEducationContinue` → `PHOTO_CAPTURE` (`:262-266`), `onPhotoCaptured` → `PHOTO_CONFIRM`
    (`:268-272`), `onPhotoRetake` → `PHOTO_CAPTURE` (`:274-278`), `onNewDeviceScanned` → `PHYSICAL_SETUP`
    (`:339-349`), `onDevicePickedFromList` → `PHYSICAL_SETUP` (`:238-241`).
  - **Device-picker search (network, swallows failure to an empty page):** `onScanFailed` — on the 3rd
    failed attempt (`MAX_SCAN_ATTEMPTS = 3`, `SwapModels.kt:48`), sets `isBusy=true` and calls
    `repository.searchReplacementDevices()`, replacing a failure with an empty
    `ReplacementDevicePage` (`:156-177`); `onDeviceSearchQueryChanged`/`loadMoreDevices`/
    `executeDeviceSearch` — same swallow-to-empty pattern (`:194-236`).
  - **No-ops / dead handlers, confirmed by a repo-wide grep finding no call site outside this file:**
    `onPortalOpened` (`:353-355`, see the Physical Setup row above), `dismissError` (`:490-492`, clears
    `_state.value.error` — defined but never invoked from any screen or handler read in any candidate
    batch, so the `error` field it clears is only ever cleared by `onErrorRetry` instead), `onAbandonSwap`
    (`:615-620`, the S7 `DELETE netbox/swap/{taskId}` abandon call — already flagged as unreachable by
    `csp-app-6.md`'s Intro-screen row; confirmed again here with the full-file read).
  - **One handler that *is* wired but easy to miss:** `onScanFailModalRetry` (`:179-181`) just clears
    `scanFailModalVisible` — it does not retry anything itself; the actual next scan attempt is the
    camera resuming once the modal closes. Wired from `NetBoxSwapHostScreen.kt:87`
    (`ScanFailModal(onRetry = viewModel::onScanFailModalRetry)`).
  - **Tracking-only (analytics, no state change, no network):** `trackCallInitiated`,
    `trackSwapDeviceSelected`, `trackDevicePhotoCaptured`, `trackSwapPhysicalAcknowledged`,
    `trackSwapCompleted`, `trackSwapFailureReported` (`:624-660`) — all funnel through one private
    `trackSwap()` helper that tags every event with `Module.NETBOX` and the `taskId` as
    `EventProps.EXECUTION_ID` (`:624-633`).
  - **Session persistence:** a `viewModelScope` collector (`:82-90`) saves the whole `SwapUiState` to
    `NetBoxSwapSession` on every state change while `step.isInProgress()`, and clears the saved snapshot
    the moment the step leaves that set — this is what makes `init` able to resume mid-`VERIFYING` or
    mid-`NOT_VERIFIED` after process death (`:92-101`), already noted per-screen above.
- **Actions, Defaults, Failure and status screens; polling:** see the individual screen rows above and in
  `csp-app-2.md`/`csp-app-3.md`/`csp-app-6.md` — this row's purpose is the handler inventory, not a new
  screen.
- **Messages:** none owned by this file directly (unchanged from the sibling row).
- **Ends as:** action: CSP app: leave or continue the swap; action: CSP app: ask for help during a swap

## Not this workflow
No candidate in this batch falls outside the workflow — all five (`restore_labels_v1.0_hi_en.json`,
`netbox_swap_labels_hi_en.json`, `NetBoxSwapViewModel.kt`, the four `RestoreDrilldownContent.kt` section
composables, `RestoreViewModel.kt`) are Restore-drilldown/NetBox-swap material. Two label files opened only
to source a handful of specific keys (`pickup_labels_v1.0_hi_en.json`, `install_labels_v1.4_hi_en.json`,
`home_labels_hi_en.json`, `netbox_recovery_labels_hi_en.json`) were not themselves candidates and were not
read cover-to-cover — only the specific keys cited above were looked up by key, by design (this is a
message-key supplement, not a fresh interface read of those files).

## Not read
- `RestoreRepository.kt`, `RestoreApiService.kt` — opened only far enough to confirm the one doc-comment
  mention of `RestoreViewModel` (settling its reachability); their own endpoints are already rowed by
  `csp-app-6.md`'s Diagnose Router Fault sheet row.
- `NetBoxSwapPhysicalSetupScreen.kt`, `NetBoxSwapHostScreen.kt`'s other off-candidate child screens — still
  not opened (same gap `csp-app-6.md` already listed); this batch only grepped them for specific call
  sites (`onPortalOpened`, `onAbandonSwap`, `dismissError`, `onScanFailModalRetry`, `portalCta`,
  `SCAN_NEW_SUCCESS`, `RestoreViewModel`), which is enough to settle reachability but not enough to row
  those screens themselves.
- `install_labels_v1.4_hi_en.json`, `pickup_labels_v1.0_hi_en.json`, `home_labels_hi_en.json`,
  `netbox_recovery_labels_hi_en.json` — not read cover-to-cover (see "Not this workflow" above); only
  specific keys were looked up.

## Experiment arms and remote config
No new experiment arm or remote-config value beyond the two already recorded by sibling rows
(`netbox_swap_enabled`, default `false`, gates the swap entry point; `ivr_enable`, default `true`, gates
the masked-call path). `NetBoxSwapViewModel.kt` itself reads no remote-config flag directly — the gate
lives entirely upstream, in `HomeViewModel.isSwapEnabled`/`AppNavGraph.kt:497`, already cited by
`csp-app-1.md`/`csp-app-2.md`/`csp-app-6.md`.
