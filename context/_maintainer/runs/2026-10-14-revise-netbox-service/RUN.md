# Run: revise netbox-recovery and service-task-to-resolution (2026-10-14)

Owner, 2026-10-14: revise both folders (D1), at the 2026-10-08 snapshot (D2) — "then we start point 1". Modes:
`MODES.md#revise` and `#several-folders-at-once`. Branch `context/revise-netbox-service`, in the **worktree**
`/Users/dmw/Claude/wiom-builder-documents-revise` (the main checkout stays on the owner's branch
`context/csp-os-version-bump`). Every prompt uses the worktree path as the repo.

- Skill commit: `f90b8c9` (main after PR #76). Skill read from the worktree.
- Snapshot: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (pins in
  `context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`; all 22 repos present). CSP app at
  `development` (7c2a78e3f), as for the other three folders under D2 (one code base for all five).
- Duration list: `context/_maintainer/runs/2026-10-14-sweep/duration-bindings.txt`.
- Rulings: `context/_maintainer/RULINGS.md` (incl. SW-SV1, SW-NB1 to apply here).
- Cost (SKILL.md): about 8–12M tokens per folder.

## Resume protocol
1. Read this file; `git -C /Users/dmw/Claude/wiom-builder-documents-revise log --oneline -10`; `git status`.
2. Snapshot: every repo in the snapshot has files (`find <repo> -type f | wc -l`).
3. A step marked running with no output file: relaunch it fresh from its saved prompt in `prompts/`.
4. Continue from **Next action**.

## State
| Step | netbox-recovery | service-task-to-resolution |
|---|---|---|
| 2 clean `_maintainer/` (D9, stale paths) | done | done (nothing to clean) |
| 3b candidates (`inventory/candidates-*.md`) | 283 candidates, 11 readers | 406 candidates, 15 readers |
| 3b readers | done (14 files, closed) | done (16 files, closed) |
| 4 author (revise) | done (01cfc8a; lint 0 with inventory) | done (691d233; lint 0 with inventory) |
| 5 checker | done: 0 critical, 2 major, 15 minor | done: 1 critical, 3 major, 12 minor (`leads/checker-service-task-to-resolution.md`) |
| 6 fixes | done (0a5d809; lint 0) | done (342b57e; all 16 leads; lint 0) |
| 6b cross-folder | done; fixes in (b24a801, 7c0050c) | done; fixes in |
| 7 round 1 / round 2 | r1 PASS (0/1/2); r2 PASS (0/0/4) → PASSED; fix 4 done (c0d9f9e) | r1 FAIL; r2 PASS; r3 FAIL; r4 PASS; r5 PASS → PASSED; fix 7 done |
| 8 record | done | done |

## Log
- 2026-10-14: worktree and run set up; netbox provenance paths fixed (02- → 04-workflow-context); candidates built
  with `--min-hits 2 --expand-modules` and presenter servers (CSP gateway, UAF, customer backend, message
  orchestrator); 26 reader prompts filled (`tools/fill_reader.py`).

## Next action
Launch readers in batches of 12 (agent budget); check each has a row or reason for every candidate.
- 2026-10-14: readers done: service customer-app-1, -2 (0 rows each: module expansion pulled in booking, login and
  payment screens; every candidate given a reason). Lead for the service author: `AppRemoteConfig`
  `supportChatAvailableScreens` (`SUPPORT_CHAT_AVAILABILITY`) decides which customer app screens show the support
  chat entry; trace it into chat-raised problems.
- 2026-10-14: service customer-app-3 (1 row: rate ticket screen; both calls fail silently) and customer-app-4 (1 row:
  the chat surface, `ChatViewModel.onCtaClick` is the home of the customer's complaint actions; two different reopen
  endpoints; "create new ticket" only opens the dialer) done. Lead for the netbox author: the chat CTAs
  `dropPickupSelectionPage`, `netboxReturnMethodPage`, `mapScreen`, `enterUPIID`, `CancelPUT` belong to netbox (passed
  to the netbox customer-app readers).
- 2026-10-14: service csp-app-5 done (9 rows: home feed, task drilldown, restore and shifting drilldowns, Netbox swap
  steps; 2 debug-only). Its "Not read": the Netbox swap host's ~10 child screens and `NetBoxSwapViewModel`, and the
  label files → follow-up reader after the batch (step 3b.3). Swap entry `swapEnabled`: code default false (D7: main
  path has no swap entry; the live value is out of scope).
- 2026-10-14: service technician-app-2 done (5 rows: restore drilldown with resolve and proof steps, three Netbox swap
  screens, the celebration after Resolve). Readers disagree on shifting: csp-app-5 wrote a shifting drilldown row,
  technician-app-2 filed shifting as "not this workflow". The folder's core §8 has shifting as a shared hand-off
  (`shifting-flow`, no folder): the author decides. Restore view model's diagnosis sheet is dead code.
- 2026-10-14: service csp-app-1 (3 rows: home archive, banner tasks, banner sheets; "Not read": 7 label files no
  screen in its batch reads), csp-app-2 (1 row: swap device picker; a failed search shows as "no Netbox found"),
  csp-app-3 (2 rows: incident card never populated by the server; manual ID-entry sheet never mounted), csp-app-6
  (13 rows: diagnose fault sheet and the 12 swap screens, which covers csp-app-5's "Not read" swap children),
  wiom-hub (1 row: welcome-call disposition screen, its route and menu removed in code — evidence for UNKNOWNS U11),
  presenters (2 rows: CSP gateway's restore card and task detail; the masked-call action returns 501 in code) done.
  Open for the author: is `RestoreViewModel` (the only caller of diagnose-fault) reachable; `SwapStep.SCAN_NEW_SUCCESS`
  never assigned; swap resume banner and abandon unreachable.
- 2026-10-14: service csp-app-4 (2 rows: restore executor sheet; swap new-device scanner) and technician-app-1 (3 rows:
  swap device picker, manual ID sheet, home feed's restore slice) done. Seam: the Netbox swap screens are claimed by
  both folders' candidate lists; code shows the swap's only entry is the restore drilldown (service). Netbox author:
  link to service for the swap, don't redescribe it. All 26 readers launched.
- 2026-10-14: netbox customer-app-1 done (7 rows: Manage menu return entry, return method, pickup summary, where to
  submit (possibly unreachable), UPI ID entry, the chat banner and seven netbox chat CTAs). The candidate list missed
  `RouterRecovery*`, `RouterPickupSummary`, `WhereToSubmitRouter` (each holds one seed, under --min-hits 2); the reader
  found them by following the chat lead. Skill note: seed "router" for netbox; a reader should follow navigation out of
  a kept screen (S-candidate for the next skill review).
- 2026-10-14: netbox customer-app-2 done (4 rows, overlapping customer-app-1's: return method, where to submit (no live
  sender), pickup summary, UPI entry; the author merges). Pass-2 candidate search (`inventory/candidates-netbox-recovery-
  pass2.md`, seeds incl. router, refund, return): 156 new, mostly noise ("router" and "return" match React Router and
  JavaScript `return`). Real gaps it shows in Wiom Hub: `pickup-tickets/*` (the older Pickup Tickets screen),
  `cx-module/refund-requests/*`, `customer-exit/RaiseExitRequest`, customer Plan and Billing, `csp-asset/order-request`.
  After the netbox Wiom Hub reader reports, launch one follow-up reader for whatever it didn't cover. Skill note:
  interfaces.py should ignore seeds that are programming keywords (router, return).
- 2026-10-14: all 15 service readers done (61 rows across 15 files). technician-app-3: 18 rows (the swap step machine;
  dead code: swap bridge screen, resume banner, diagnosis sheet; the back button never calls the abandon endpoint; the
  manual-entry photo is never used). Follow-up reader `csp-app-7` launched for the CSP app's unread label files, the
  swap view model, the restore drilldown sections, and whether `RestoreViewModel` is reachable.
- 2026-10-14: netbox wiom-hub (8 rows: newer and older pickup ticket screens on different backends, blocked-pickup
  recovery, asset ledger, mark lost, return requests tab), technician-app-1 (0 rows: all swap; several label sets with
  no callers), technician-app-2 (7 rows: pickup drilldown, scan, photos) done. Follow-up reader `wiom-hub-2` launched
  for pass-2 Hub screens (refund requests, raise exit, order request). Netbox code moved since its refs:
  `inventory/netbox-changed-since-provenance.txt` (csp-os-yaml 38 files, customer app 91, CSP app 42, customer backend
  61, booking 23, IVR 11, polygon 1). Author prompts filled (`tools/fill_author.py`); service author waits for the
  `csp-app-7` follow-up.
- 2026-10-14: netbox presenters (7 rows; possible defect: the home feed's install-proof status block doesn't check the
  task family, so a pickup card can take install copy) and csp-app-2 (9 rows: pickup help steps, deposit history and
  detail, depreciation sheet, dispute form and pending (mostly hard-coded), escalation notice (debug entry only),
  missing-Netbox list; the deposit history's Netbox credit tab switcher is commented out) done. Note for the author: a
  reader quoted "404s on QA" from a code comment: an environment fact, out of scope (rule (4)).
- 2026-10-14: netbox csp-app-3 done (5 rows from the pickup flow: OTP (code generated on the phone, never by the
  server), verification pending (no polling; label says "pickup completed" at proof submitted), success, reward (₹50
  default per a backend TODO); submit errors never rendered).
- 2026-10-14: netbox csp-app-5 done (20 rows: home card, action sheet, accept return (hard-coded off at both call
  sites), pickup ticket and steps, scanner, executor sheet, cohort list, agent visit, mark lost, deduction card, four
  custody screens, settlement, carry fee, the CSP's own Security Deposit profile and top-up, exit settlement). Its "Not
  read": NetBox, custody and pickup view models, device detail, Netbox home, pickup drilldown, task drilldown, label
  files → one netbox follow-up reader after csp-app-1 and -4 report (whatever they don't cover).
- 2026-10-14: netbox csp-app-1 done (13 rows: connections drilldown pickup row, batch return, device condition, four
  custody confirm rows, missing and pickup cohort lists, pickup group list, the live pickup/return drilldown, earnings
  pickup and carry-fee blocks). The NBREC drilldown is dead (call site commented out); the live one is
  `PickupDrilldownContent`, which folds acknowledge into assigning an executor. Its "Not read" (photo wizard,
  `feature/pickup` device pickup flow, `BatchBlockCard`, Netbox home V2, device detail, inventory, carry-fee detail,
  wallet ledger, earnings drilldown rest, `RecoveryListScreen`) joins csp-app-5's for the netbox follow-up.
- 2026-10-14: service csp-app-7 follow-up done (20 sections: English text for every cited message key, swap view model
  handlers (three dead), restore drilldown sections; settled: `RestoreViewModel` is never instantiated (dead), and
  `SwapStep.SCAN_NEW_SUCCESS` is never set). Service inventory closed: 16 files, about 80 rows. Service author launched.
- 2026-10-14: netbox csp-app-4 done (26 rows: Netbox home V2, custody confirm, device detail, the NBREC photo flow,
  pickup drilldown and shell, deductions, recovery list (deep link only), batch block card, home feed scoping, earnings;
  dead: the NBREC drilldown and Netbox home V1; the attempts-remaining footnote's call site is commented out). It
  covers most of csp-app-1's and -5's "Not read". Two follow-up readers launched: `csp-app-6` (the Netbox, custody and
  pickup view models, inventory screen, the rest of earnings) and `csp-app-7` (English text for every cited key).
- 2026-10-14: netbox csp-app-6 follow-up done (4 handler rows: device detail return/cancel, pickup confirm and condition
  and mark-lost (a mark-lost failure is silent end to end; the pickup flow's result is ignored), the older scan path's
  OCR confirm (no error branching, unlike the newer path), the earnings history card). Custody view model matches its
  rows; inventory screen confirmed not this workflow. Netbox author waits for the label-text reader (csp-app-7).
- 2026-10-14: netbox csp-app-7 label reader done (551 key references resolved to English text; 2 keys in no label file;
  3 keys with different text in two label files: `drilldown.title.netbox_pickup`, `overflow.support`, `exit.title`).
  Netbox inventory closed: 14 files, about 115 rows. Netbox author launched.
- 2026-10-14: service author done: 01-actions rebuilt (82 rows ended); main path per D6/D7; new ISS-SERVICE-55..60.
  Orchestrator checks: scope clean; lint 0 with --require-inventory; spot-checked shadow mode (no fallback, field
  false → refused) and the IVR connection switch (no fallback) in code. Owner questions (not blocking): calls on real
  numbers as the main path; the swap's dead end under its defaults stated as code behaviour; shifting drilldowns left
  out (shared hand-off, no folder). Checker launched.
- 2026-10-14: service checker done (1 critical: the rating route trusts the body's account and forwards to Quality OS even when the save failed — confirmed in code by the orchestrator; 3 major: breach scheduler off so stuck tasks never reach Quality OS, no main-path route to the platform executor, the legacy compensation path has no caller; 12 minor incl. two uninventoried screens and Wiom Hub's diagnostics and chat tabs). Fix 1 launched with a fresh author.
- 2026-10-14: netbox author done: 01-actions rebuilt (about 190 rows ended); moved code changes no design fact; ISS-NBREC-208 withdrawn by the author (owner to confirm), new 261 (Medium: a Technician can't hand a pickup back), 262, 263 (Low). Orchestrator: scope clean, lint 0 with inventory, spot-checked report unable (dialog never opened). Owner questions (not blocking): Technician hand-back options; confirm 208's withdrawal; the daily deduction notice off on the main path. Checker launched.
- 2026-10-14: service fix 1 done: ISS-SERVICE-61 (Critical, rating), 62 (High), 63 (Medium), 64 (High); platform executor has no sender today; Help, add-member, Wiom Hub diagnostics and chat added. Owner questions (not blocking): a name for Quality OS's per-task score rows ("resolution score row" for now; the code's "ledger" clashes); should a case that stays open count against the CSP; which team uses Wiom Hub's diagnostics and chat tabs. Service waits for step 6b (after the netbox checker leads are fixed).
- 2026-10-15: netbox checker done (2 major: the failed-pickup Netbox screen never shows because the app waits for a reason no service writes; a failed payout request leaves no FAILED order (rollback) — contradicting the folder's own ISS-NBREC-24; 15 minor). Author's settled doubts all hold. Netbox fix 1 launched. Cross-folder prompt ready (`prompts/cross-folder.md`), to run once netbox fix 1 is in.
- 2026-10-15: netbox fix 1 done: ISS-NBREC-264 (High: the CSP sees "money will be refunded" with no amount on a failed-pickup loss; the right copy never shows), 265, 266 (Low); payout request failure rolls back (ISS-NBREC-24 now cited); non-integrity CSP exits raise no pickup. Owner questions (not blocking): fix the failed-pickup reason on the app and gateway side or in Asset Custody OS (recommend app and gateway); non-integrity exits keeping service as the main path. Cross-folder checker launched.
- 2026-10-15: cross-folder checker done (`leads/cross-folder.md`): major — Wiom Hub's "Swap NAS" is a second swap path that never reaches Asset Custody OS (service); recharge says the day-15 check follows a zone-configurable grace period, but the code uses literal days. Minor: three defects registered in two folders, DAMAGED's end-state flag, INTERNET_STOPPED, the staff free outage plan, the restore scheduler term, hand-off row mismatches. lint-terms misses splits inside multi-identifier cells and clash tables (skill note). Owner questions: grace period vs the day-15 check (TP-N3), the name of the post-expiry status, the home of "rescue", the home of the staff free outage plan. Three fixers launched (service, netbox, the three swept folders).
- 2026-10-15: cross-folder fixes in for all five folders (swept three e9e61b2; netbox b24a801; service fix 2). Service found the Wiom Hub swap's route open to any caller: ISS-SERVICE-65 (Critical); orchestrator withdrew ISS-NBREC-195 in its favour and repointed netbox's citations. ISS-RECHARGE-39 withdrawn for ISS-NBREC-81; ISS-NBREC-196 for ISS-SERVICE-42; ISS-NBREC-147 for ISS-RECHARGE-29. System Terminology: the inventory service calls the Netbox remote service. Owner questions added: which staff swap is the main path; name for the inventory system (System §8 lists it as dormant); which team does the Hub swap. Next: round 1 for both folders.
- 2026-10-15: round 1. Netbox PASS (0 critical, 1 major, 2 minor; 55 facts checked, none false). Major: a second refund-release route (`/RouterPickup/ProcessRouterPicked`, fed by TAS's recovery-confirmed event; registry routing UNKNOWN) — confirmed in code by the orchestrator; critical if the registry routes it (an unchecked CSP confirmation would pay the refund and remove the account). Fix 3 launched. Service grader running.
- 2026-10-15: service round 1 FAIL (1 critical, 0 major, 5 minor). Critical: every task ending UNRESOLVABLE counts as a long-open breach (empty resolution time; the long-open query counts `resolved_at IS NULL`) — confirmed in code by the orchestrator. Fix 3 launched; round 2 carries the failing problem as a regression.
- 2026-10-15: netbox round 2 PASS (0 critical, 0 major, 4 minor; regression fixed; 55 facts, none false) → two passing rounds in a row with lint 0: PASSED. Fix 4 launched for the minor leads.
- 2026-10-15: service round 2 PASS (0/0/4; regression fixed). Needs round 3 (two passes in a row). Fix 4 launched for the minor leads.
- 2026-10-15: netbox fix 4 done: ISS-NBREC-270 (Medium: a departed CSP is chased by collection runs), 271 (High: Exit OS drops the exit's financial status, every exit records WRITTEN_OFF, the re-entry liability check never refuses), 37 extended (half-built exit retrieval). Owner question: stop chasing a departed CSP (option 1, recommended) or show the debt. Netbox waits for step 8 (record) with service.
- 2026-10-15: service fix 4 done: the quality cycle-closed emission switch is off by code default (spot-checked: no fallback), so no verdict reaches Compensation OS on the main path; owner question: is sending the verdict the main path (recommended) or not. Round 3 launched (three new problems).
- 2026-10-15: service round 3 FAIL (1 critical: a Wiom Hub swap with an idle ever-installed Netbox from stock charges the CSP carry fee daily for a Netbox at a home, recalled at the cap, possibly a Path A loss — confirmed in code by the orchestrator (carry fee opens for IDLE ever-deployed); 4 minor). Under RUBRIC "Stop" (4 rounds), round 4 can't make two passes in a row: owner decision needed. Fix 5 launched.
- 2026-10-15: owner allowed up to 5 rounds for service (RULINGS RV-1). Service fix 5 done (ISS-SERVICE-65 confirmed: carry fee charges the CSP for a Hub-swapped Netbox at a home). Netbox follow-up (narrow): cite ISS-SERVICE-65 in its carry-fee flow; CARRY_FEE_ACTIVE wording (charges daily once active); home for the free-allowance and custodied-switch terms. Round 4 for service launched.
- 2026-10-15: netbox narrow fix done (ISS-SERVICE-65 cited in carry fee; daily charging once active; cap recall clears the value; home rows for two carry-fee terms). Service's two duplicate rows to repoint in fix 6 (not during round 4).
- 2026-10-15: service round 4 PASS (0/0/5; round 3's critical fixed and confirmed). Fix 6 launched (5 minor + repoint two carry-fee terms to netbox). Round 5 next: a pass makes service PASSED.
- 2026-10-15: service fix 6 done (new ISS-SERVICE-68 Medium). Round 5 launched (three new problems). Owner questions: which team answers the IVR's high-pain stages; whether the IVR's unregistered fallback on a failed lookup is intended.
- 2026-10-15: service round 5 PASS (0/0/4) → two passing rounds in a row (4, 5) with lint 0: PASSED (within the owner's 5-round exception, RV-1). Fix 7 launched for the minor leads. Then step 8 records and the PR.
- 2026-10-15: service fix 7 done. Both folders PASSED; records written; all five folders lint 0 (inventory required on the two revised); lint-terms 0. PR opened.
