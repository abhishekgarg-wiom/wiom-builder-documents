# Control comparison · service-task-to-resolution · CSP app interface inventory

**As of:** 2026-10-10 · **Inputs:** `csp-app-1.md`, `csp-app-2.md` (this folder) against the passing folder
`context/02-workflow-context/service-task-to-resolution/` (00-core, 01-actions, 02-lifecycles, terminology, steps/;
`_maintainer/` not read). **Test:** `skills/product/workflow-context/TEMPLATE.md` "What goes in", with exceptions
(1) a message saying what the system did or will do, (2) what each actor is told on failure and who holds the case
after, (3) a race that drops or corrupts a record. **Code spot checks:** snapshot
`.workflow-context-runs/2026-10-08/src/` (paths below are relative to it).

Scope: the CSP app only. The Technician's app, customer app and Kapture were not inventoried for this control.

## Row table

One row per inventory row; where an inventory row mixes classes, the minority sub-fact gets its own line
(suffix letter). The two inventories overlap on the swap host and remote config; overlapping facts are counted once.

| # | Inventory row (source) | Fact | Class | Where the folder states it, or what is missing |
|---|---|---|---|---|
| A1 | Restore drilldown (1) | Sections shown: issue type, plan-inactive notice, address and map, contact hidden in closure states, deadline, executor, timeline; loads once, no refresh | COVERED | 01-actions §CSP owner, "CSP app: open the restore task" |
| A2 | Restore drilldown (1) | Banner per display state; a cancelled task reads "Issue resolved"; escalation never shows; closed-task contact hint reads "Installation complete" | COVERED | 01-actions §CSP owner, "open the restore task", difference column |
| A3 | Restore drilldown (1) | Primary button dispatch: solo CSP accepts and resolves in one tap; team CSP gets "Send to team"; "Continue NetBox swap" replaces Resolve while a swap is live | COVERED | 01-actions "send to team", "Resolved", "abandon the swap"; step 3 §4 lever "One-tap accept and resolve"; step 4 §2 branch "A swap is in progress" |
| A4 | Restore drilldown (1) | "What to carry" kit list, static per issue type | MISSING-DETAIL | Absent; a fixed label list from the gateway, changes no design |
| A5 | Restore drilldown (1) | Proof section and past-issues block | MISSING-DETAIL | Absent, correctly: the gateway sends an empty proof-step list (`csp-os-yaml/services/csp-gateway-service/.../restore/service/RestoreFacadeService.java:219`, "proofSteps — v2") and no past-issues field, so neither renders. Watch item: the CSP app's "customer_confirm" proof step calls customer verification (`wiom-csp-app/.../HomeViewModel.kt:2977-2999`); if the gateway ever fills proof steps, step 4's "the route that waits for the customer has no caller" stops being true |
| A6 | Restore drilldown (1) | "Diagnose" opens the fault sheet | COVERED (inventory wrong) | csp-app-1 lists Diagnose as a live action; it is not: `onDiagnoseClick` is declared but never invoked (`wiom-csp-app/.../restore/RestoreDrilldownContent.kt:90` is the only hit). csp-app-2 has it right. The folder has it right: step 3 §3 "Not live in the apps" |
| A7 | Restore drilldown (1) | Call the customer (masked through IVR, "Connecting call..."); call the executor ("Technician call coming soon") | COVERED | 01-actions "call the customer", "call the executor" |
| A8 | Restore drilldown (1) | Menu "Help" opens the app-wide support screen | MISSING-DETAIL | Absent; generic help route (`AppNavGraph.kt:481` → `support_graph`), carries no task context and moves no record |
| A9 | Restore drilldown (1) | "Add member" opens the add-technician sheet | NOT-WORKFLOW | Team roster management (task-delegation), not this workflow's records |
| A10 | Restore drilldown (1) | Load-failure screen with Retry; push route into the drilldown | MISSING-DETAIL | Load failure moves no case; push routing is left out by TEMPLATE ("Push mechanics, links, routing"). Entry by push is in 01-actions "open the restore task" |
| A11 | Resolve-confirm dialog (1) | "Have you fixed it?"; accept or take-back chained first; "Resolution submitted — verifying"; verification banner | COVERED | 01-actions "CSP app: Resolved" |
| A12 | Resolve-confirm dialog (1) | On failure the CSP sees only "Action failed — try again". On a task named to a Technician the take-back runs first, so a resolve that then fails leaves the task taken back to the CSP, the Technician removed, nothing resolved | MISSING-DESIGN (low) | Exception (2). Spot-checked: `wiom-csp-app/.../HomeViewModel.kt:3028-3069`. The folder's Resolved row gives no failure message and no holder after failure (it does so for "send to team"). A solver working "CSP says it resolved but the task is still open" would not know the CSP was told it failed, nor that a failed resolve silently un-names the Technician |
| A13 | NetBox swap host (1) | Swap reached from the menu item behind the swap flag, or by "continue swap"; success returns to the home feed | COVERED | step 6 §1, §4; 01-actions "start a Netbox swap", "self-attest" |
| A14 | Physical setup (1) | Four set-up instructions, one says "open the web portal", with a button wired to nothing | COVERED (scope gap) | 01-actions §Technician "Netbox swap steps" ("open the web portal… no portal or button exists"). The CSP owner rows omit it though the CSP app shows the same step |
| A15 | Physical setup (1); Processing (2) | One tap, "I've swapped the NetBox", runs the gate check and, if it passes, the swap request at once; there is no separate confirm. The gate runs only after the CSP has changed the hardware | MISSING-DESIGN (contradicted) | Spot-checked: `wiom-csp-app/feature/netbox/.../swap/NetBoxSwapViewModel.kt:358-421` (`onPhysicalSetupAcknowledged` → `performGateCheck` → `confirmPhysicalSwap`). The folder shows a second actor action: step 6 §2 "alt passed → ACT->>APP: confirm the swap", and 01-actions has separate rows "start a Netbox swap (gate check)" and "confirm the swap". A solver would place a "show eligibility, then let the CSP commit" step at a decision point that does not exist, and would read step 6's "Gate rejected → the CSP can resolve normally" without seeing that rejection arrives after the old Netbox is unplugged and the new one installed (what the home is then on is not stated; UNKNOWN in code read) |
| A16 | Physical setup (1) | Optional diagnosis notes sent with the gate check | COVERED | step 6 §2 action 2 ("saves the diagnosis") |
| A17 | Swap failed (1) | "Something went wrong / … escalated to the Wiom ops team", Close only, no retry | COVERED | ISS-SERVICE-46 in step 6 §6; 01-actions "confirm the swap"; core §7 item 10 |
| A18 | Home feed card (1) | Card line, urgent or overdue; after an agent closure "completed by agent" with a count badge on a terminal card; card carries no action | COVERED | 01-actions "open the restore task" ("Customer says internet is working" with an unread badge) |
| A19 | Remote config (1, 2) | `netbox_swap_enabled`, off when unfetched, gates the whole swap path | COVERED | step 6 §4 "Swap flag", §7 |
| B1 | Diagnose sheet (2) | Sheet unreachable; its submit discards the device and fault code; the full server handler has no caller | COVERED | step 3 §3 "Not live in the apps" (diagnose, four fault codes, no live app sends it) |
| B2 | Swap intro (2) | Entry, flag gating, resume by "continue swap" | COVERED | As A13 |
| B3 | Swap intro, physical setup, photo education, verifying, success (2; also 1) | "Help" on every swap screen only logs an analytics event; it places no call and opens no support. The error and failed screens have no help at all | MISSING-DESIGN (low) | Spot-checked: `NetBoxSwapHostScreen.kt:53,110` → `NetBoxSwapViewModel.kt:639-641` (`trackCallInitiated` logs only). Same class as facts the folder already records ("tap a proof step: Nothing useful", the dead web-portal step). The problem router's "A Netbox swap stuck in progress" and ISS-SERVICE-46 rows leave a solver free to assume the CSP can already ask for help mid-swap, or to reuse that button as an existing channel |
| B4 | Swap reason picker (2) | Three reasons (hardware, software, connectivity); the reason is the fault type sent to the gate | COVERED | step 6 §2 action 1 |
| B4a | Swap reason picker (2) | If the reason list fails to load, the sheet is empty with no message | MISSING-DETAIL | Transient fetch failure; no case moves |
| B5 | Swap bridge screen (2) | Composable with no caller | MISSING-DETAIL | Unreached: no actor meets it |
| B6 | Swap camera (2) | Manual-entry fallback after three failed scans opens a camera | MISSING-DETAIL | The folder says "scans or picks the new Netbox"; the fallback is a route detail |
| B7 | Swap photo review (2) | Submit sends the typed device ID; the photo is never parsed or uploaded | MISSING-DETAIL | Spot-checked: `NetBoxSwapViewModel.kt:280-284`. Not a trust gap: the gate still checks the typed Netbox is in the CSP's stock and on the same CSP (02-lifecycles "Netbox swap" (new) → REQUESTED). Issues-register candidate |
| B8 | Swap photo education (2) | Good and bad example photos | MISSING-DETAIL | Wording and layout |
| B9 | Swap processing (2) | Wait screen; gate failure → error screen with retry to physical setup; swap-request failure → failed screen | COVERED | 01-actions "start a Netbox swap", "confirm the swap". The one-tap fact is A15 |
| B10 | Swap verifying (2) | Countdown from the first-check delay (10 minutes), then status every 5 seconds until the first result; resumes after a restart | COVERED | 01-actions "confirm the swap"; step 6 §2 action 4; 02-lifecycles clocks |
| B11 | Swap scan success (2) | Composable whose step nothing sets | MISSING-DETAIL | Unreached |
| B12 | Swap not verified (2) | Retry; "Done from my side" after three retries or 20 minutes; the fixed attestation sentence; a refused retry flips the button | COVERED | 01-actions "retry the check", "self-attest"; step 6 §2 branches |
| B13 | Swap error (2) | Per-reason rejection titles; "Try again" back to physical setup; a refused self-attest loops back to "not verified" | COVERED | 01-actions "start a Netbox swap" ("Some rejection texts name the wrong Netbox or task"), "self-attest" (the refusal loop) |
| B14 | Swap success (2) | "NetBox swapped! … Now resolve the service ticket", return reminder, "Open service ticket" that goes to the home feed | COVERED | 01-actions "self-attest" |
| B15 | Swap resume banner (2) | Composable with no caller | MISSING-DETAIL | Unreached; the live resume path ("continue swap") is covered (A3) |

## Counts

| Class | Rows |
|---|---|
| COVERED | 21 (A1–A3, A6, A7, A11, A13, A14, A16–A19, B1, B2, B4, B9, B10, B12–B14; A19 also stands for csp-app-2's remote-config row) |
| MISSING-DESIGN | 3 (A12 resolve failure and silent un-naming; A15 one tap runs gate and swap request after the physical swap, contradicting step 6 and 01-actions; B3 swap "Help" does nothing) |
| MISSING-DETAIL | 11 (A4, A5, A8, A10, B4a, B5–B8, B11, B15) |
| NOT-WORKFLOW | 1 (A9) |
| Total | 36 |

Of the 36, 5 describe screens or sections no CSP ever reaches (A5, B1, B5, B11, B15). One inventory fact was wrong
(A6: csp-app-1 calls Diagnose live; it is not), where the folder was right. Both inventories' "Not this workflow"
lists were checked against their own reasons and agree with the folder's scope (shifting, install, pickup, custody,
wallet, quality and debug screens).

## Verdict

1. **Yes, the passing folder already carried the inventory's design-level facts:** 21 of 24 design-level rows are covered, including every message that says what the system did (the false "escalated to Wiom ops", "Customer says internet is working", "Installation complete", the dead web portal, "Open service ticket" going home); the 3 gaps are low weight, and only A15 is a contradiction a solver could act on.
2. **The inventory is over-inclusive as a source of folder content but not as a checklist:** 12 of 36 rows are below design level or out of workflow, 5 describe unreachable screens, and one row was wrong. It is safe only if the author filters each row through TEMPLATE's test and checks reachability in code.
3. **The pass was not luck:** the folder quotes the same screens' messages and traps, so its builders read the interfaces deliberately. The inventory adds a modest completeness check: 3 small fixes, worth applying (A15 in step 6 §2 and 01-actions; A12 and B3 in 01-actions §CSP owner).
