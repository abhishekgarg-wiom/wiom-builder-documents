# Netbox Recovery (NBREC) — Provenance

**Maintainer-only.** Not loaded by the solving agent (`serve/publish.txt` excludes `_maintainer/`). Records
where this folder's facts came from, what could not be checked, and the evaluation history that justifies (or
does not yet justify) handing it to a solving agent. See `skills/product/workflow-context/_archive/PLAN-v2.md` for the run this file closes out.

| | |
|---|---|
| **Run** | Workflow-context v2 **restructure** of `netbox-recovery`, launched 2026-10-01 against the v1 evidence base (`skills/product/workflow-context/_archive/PLAN-v2.md` D10). |
| **Status** | DRAFT · **PASSED** 2026-10-15 (revise run, two passing rounds in a row, lint 0; see "Revise, 2026-10-14/15" below). Earlier history follows. |
| **Intent sources** | **Code only**, for both the v1 evidence base and this restructure. No OS doc, PRD YAML or other spec file was used to decide `deliberate` / `accidental` / `intent unknown` anywhere in this folder (`skills/product/workflow-context/_archive/PLAN-v2.md` D3; `catalog.md`'s scope note repeats this). A spec is cited only to label a place where it diverges from code, never as a source of intent. |
| **Code read at** | Since 2026-10-15: the 2026-10-08 snapshot (`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`, pins in `context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`; CSP app `development@7c2a78e3f`). Earlier refs below are history. |

---

## 1. Code refs

The refs below are the ones this folder's claims are checked against — unchanged from the v1 evidence base,
because the restructure re-read code for intent/experience/exceptions/ownership and to verify new or changed
claims (`skills/product/workflow-context/_archive/PLAN-v2.md` §4), not to re-snapshot the estate. A refresh that re-snapshots must update this table and
`evidence-base.md`'s header together.

| Repo | Branch | SHA |
|---|---|---|
| csp-os-yaml | main | `13c9695a6` |
| CustomerApp-KOTLIN | main | `6905e1155` |
| CSP app (wiom-csp-app) | development | `8b27cdebe` |
| booking-service-java | main | `0aa6793b9` |
| customer-java | main | `6799ce2fc` |
| customer-profile-service | main | `a4643b840` |
| inventory-service | main | `bc0b020c9` |
| ivr-service | main | `37723bf7b` |
| wiom-hub | main | `3b7a4ec84` |
| Technician-App | main | `da3d45530` |
| partner-slot | main | `c525cef31` |
| payments-service | main | `6fdd43387` |
| polygon | main | `68e848c08` |
| message-orchestrator-service | main | `630c1cad1` |
| tickets-service-net | main | `abd00372c` |

## 2. What could not be read

Taken verbatim from `evidence-base.md`'s header (**Not readable** row); nothing in the restructure added or
closed a gap here, since no new repo was read.

> ticket-service-java, the legacy task service, csp-attention-framework-service, customer-gateway-service
> (seen only through the customer app's routing config), the installation (.NET) service, partner-service (the
> legacy partner record behind the self-drop address), internal-user-service (the internal-hub proxy in front
> of every Wiom Hub call) and Kapture (the third-party CX tool). `es-netbox-recovery-service` is not a separate
> repo: it is the self-declared name of TAS's `netbox_recovery` module, which was read. Also not readable:
> values held in AWS Parameter Store, Secrets Manager or ECS task environments (prod SSM/env); routing-registry
> subscription rows; CleverTap campaign copy and campaign channels; message orchestrator workflow template
> rows; polygon config rows; the Kapture flags `ENABLE_KAPTURE` / `ENABLE_KAPTURE_WEBHOOK`;
> `IVR_USER_CONNECTION_ENABLED`; external schedulers that call internal task endpoints.

These gaps are carried into the folder as `UNKNOWN` (never filled) and, where they bear on a design question,
as Open Questions in `issues.md`. They are not re-litigated per stage card.

## 3. Verification history

### 3.1 v1 (the evidence base this restructure is built from)

`_maintainer/evidence-base.md` is the 2026-10-01 **verify**-mode run, kept whole as `skills/product/workflow-context/_archive/PLAN-v2.md` D10's primary
input. Its own Appendix B record, summarised:

| | |
|---|---|
| Claims checked | 642 |
| Corrections | 150 applied, each confirmed by two independent code checks · 1 rejected on second opinion |
| Issue candidates | 173 raised · 167 kept (142 CONFIRMED-IN-CODE, 25 NEEDS-PROD-DATA) · 6 rejected (listed in evidence-base.md B.2) |
| Issues after evaluation revisions | 194 (167 + 27 added while fixing eval defects) |
| Evaluation (v1 rubric, dimensions D1–D7) | 5 rounds, **NOT PASSED**. Mean 2.55 → 2.36 → 2.61 → 2.57 → 2.46 (no trend). **D7 (no document-caused false belief) scored 1 in every round** — at least one designer formed a material false belief the file caused, in all 5 rounds. Round 5 (the last) still left 32 open file defects (11 major, 21 minor, 0 critical), 2 closable only with production data. |

The restructure did **not** re-run this verification; it treats the 642 checked claims as sound and re-reads
code only where a stage card makes a new claim (intent, actor experience, exceptions, cross-system ownership)
or where a verifier flagged a claim as changed since `13c9695a6` etc. (`skills/product/workflow-context/_archive/PLAN-v2.md` §4: Compose stage cards →
Verify cards → Apply corrections, each phase pipelined against the refs in §1).

### 3.2 This restructure run (2026-10-01)

Per `skills/product/workflow-context/_archive/PLAN-v2.md` §4 (one dynamic Workflow, script `generate-workflow-context.js` v2, mode `restructure`):

| Phase | What happened |
|---|---|
| Stage map | Built (§4 below) — 8 stages, each mapped to evidence-base sections and ISS ids. |
| Compose stage cards | `stages/*.md` written (8 files), code re-read per card for intent, actor experience, exceptions and ownership. |
| Verify / Apply corrections | Run against the refs in §1; new or changed claims corrected in place, default-refute. |
| Reframe / Assemble issues | `issues.md` written in the v2 format (fact-framed: symptom → mechanism → consequence → interaction risk), S3 table included. |
| Catalog | `_maintainer/catalog.md` built — §12/§13/§15/Appendix A copied verbatim from the evidence base (not re-verified: the evidence base is authoritative for those sections), plus a hand-compiled API endpoint index. Logged in `skills/product/workflow-context/_archive/PLAN-v2.md` run log 2026-10-01. |
| Compose core / Lint | `00-core.md` composed from the cards, issues and evidence base; budgets and code-ref-leak checks applied to all agent-facing files. |
| Evaluate (loop) | 4 rounds against `RUBRIC.md` v2 (R1–R9). **NOT PASSED** — see §5. |
| Record | This file. |

No code was re-snapshotted for this run (§1's SHAs are the evidence base's). The next phase per `skills/product/workflow-context/_archive/PLAN-v2.md` §6
is owner review, **before** `_maintainer/` content moves anywhere or the skill itself is updated — the owner's
instruction for this run is explicit on both points (header, above).

## 4. Stage map

The 8 stage cards under `stages/`, each a slice of the evidence base's end-to-end flow with an explicit entry
and exit state so a designer can tell which card covers a given problem without reading the others.

| Stage | File | Starts when / covers | Entry | Exit |
|---|---|---|---|---|
| 01 | `01-start.md` | **How a recovery starts and crosses into the CSP platform.** Starts when something decides a Netbox must come back: a customer return request (customer app Manage/recovery screen, chat CTA, deeplink), the automatic R15 lapse event (and the dormant R25/P76/U2 paths), a legacy ticket, a Hub customer exit, or a CSP exit (Exit OS S5 retrieval). Covers customer-side order/pickup initiation in customer-java and the customer profile service, the legacy record, the customer-keyed deactivation request into Connection Lifecycle, and Asset Custody's deactivation entry, including swap and shifting interactions and deduplication. | Connection ACTIVE or PAUSED, Netbox DEPLOYED at the customer. | Connection PENDING_DEACTIVATION, Netbox CUSTOMER_RECOVERY_PENDING (or RETRIEVAL_PENDING on CSP exit) and the handoff to TAS that creates the pickup task; or the start failing silently (no task, no order, archived customer). |
| 02 | `02-pickup-assignment.md` | **Pickup task creation, home feed and assignment.** Starts when TAS creates the NBREC pickup task for the CSP holding the connection (customer snapshot, deadline, reward window, URGENT/OVERDUE timers) and the CSP is told by push and home feed. Covers the home feed group card and card lines, the pickup detail screen, assignment to self or to a Technician (and removal), badges and deadlines, escalation and the absence of reassignment to another CSP, managers vs members, permissions, and the Hub list view. | Task PENDING_PICKUP, threshold state normal, unassigned. | Task owned by the CSP or a delegated Technician and ready for field work (acknowledged → IN_PROGRESS on start), or aged out of the feed after closure. |
| 03 | `03-field-recovery.md` | **Field recovery: contact, visit, scan or report-unable.** Starts when the CSP or Technician begins work on an owned pickup ("Start pickup" acknowledge, PENDING_PICKUP → IN_PROGRESS). Covers contacting the customer (masked calling and its fallback, alternate numbers), the visit, the barcode/OCR scan and recovery-confirmed command from both apps, the other CSP entry points (Netbox-tab custody scan, accept-customer-return, confirm-custody, report-condition/loss declaration), and report-unable with its reasons including "Wiom will handle it". | Task PENDING_PICKUP or IN_PROGRESS, Netbox CUSTOMER_RECOVERY_PENDING. | A recovery-confirmed signal (task COMPLETED, Netbox IDLE with the CSP), a handoff to the photo-proof path, or report-unable (task CANCELLED, Netbox LOST). |
| 04 | `04-proof-verification.md` | **Photo proof and verification.** Starts when the CSP takes the photo path instead of a scan (photo wizard or the older pickup flow) and submits proof: task IN_PROGRESS → VERIFICATION_PENDING with verification PENDING. Covers the external photo verifier and its timeout, Wiom Ops approve/reject on the Hub Netbox Pickup Tickets screen (and the separate legacy Pickup Tickets screen), rejection attempts and the final rejection, and what the CSP app shows in each verification state. | (continues from 03) | Approval (Hub approval completes the task; automated approval leaves it stuck VERIFIED), a rejection back to IN_PROGRESS with an attempt used, a final rejection (VERIFICATION_REJECTED_FINAL), or the timeout. |
| 05 | `05-reversal.md` | **Reversal: recharge, cancel, rescue and supersede.** Starts at any point while a recovery is open (connection PENDING_DEACTIVATION, Netbox CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF) when the customer recharges, cancels the return, or another event supersedes the pickup (Technician bind, CAEO rescue intent, activation). Covers the recharge chain through csp-bridge, CRV and CAEO, customer cancel processed as rescue, rescue target state, Technician bind, supersede, and what the customer is shown. | Recovery open (see above). | Connection ACTIVE or PAUSED again, Netbox restored to DEPLOYED, task CANCELLED (RESCUED / DEVICE_RESCUED), liability reversal requested; or the reversal silently failing and the recovery continuing. |
| 06 | `06-csp-money.md` | **CSP money: payout, non-recovery charge and reversals.** Starts when a custody outcome produces a CSP money event: recovery confirmed (₹50 payout via Compensation to the Payment Settlement wallet), LOST after the 30-day sweep or report-unable (₹200 CUSTOMER_NONRECOVERY, Path B), a CSP or Hub loss declaration or retrieval timeout (Path A pricing), damage, carry fee on recovered IDLE Netboxes, and the Hub Blocked-pickup correction. Covers pricing, due creation, collection from the Security Deposit and wallet, top-up requests, TDS, exit-time dues, later reversals when a LOST Netbox is found or rescued, and every CSP-facing money display and push. | A custody state change with money consequences. | Due collected, reversed, written off or rolling forward; payout credited or skipped. |
| 07 | `07-customer-refund.md` | **Customer security deposit refund.** Starts when the customer SD order is created (app submit or R15/R25 via customer-java and the customer profile service): amounts, pickup charge or self-drop, late-fee slabs and waiver, and the customer's UPI ID. Covers the order lifecycle, the trigger that marks the Netbox picked (legacy record resolution, Kapture, the uncalled NBREC completion route), the payments-service UPI payout and its guards, failures, re-runs, recharge closing the order, customer messages and app displays, and the Hub Net Box Return Requests tab. | Order CREATED. | Order SUCCESSFUL (paid), FAILED, CLOSED, ROUTER_PICKED_BUT_NO_UPI waiting for a UPI ID, or stranded with no row or a ₹0 amount. |
| 08 | `08-after-recovery.md` | **After recovery: custody, warehouse return and end states.** Starts once the Netbox has left the customer (IDLE with the CSP, LOST, WRITTEN_OFF or RETRIEVAL_PENDING). Covers custody after recovery (reuse as free stock for device ordering, initiate-return and report-condition, retrieval by a visiting Wiom agent), the warehouse return through inventory-service and the bridge, the write-off and retrieval-timeout sweeps, exit S5/S6 custody gates, the separate inventory-service ledger, legacy record reconciliation, and the end state of the connection and the customer record. | Recovery leg closed in TAS. | Netbox RETURNED to the warehouse or redeployed, connection DEACTIVATED (or left PENDING_DEACTIVATION), customer archived or not, legacy and NBREC records left consistent or diverged. |

`00-core.md` carries the journey model that stitches these 8 together and is the authority if a stage boundary
looks wrong; `issues.md` cites stages by this table's numbering.

## 5. Evaluation rounds (RUBRIC.md v2)

Dimensions R1–R9 are defined in `RUBRIC.md`. The figure per dimension below is the **lowest** score across that
round's 6 scenarios (0–3, pass threshold effectively ≥2); a round passes only when every dimension is ≥2 in at
least 5 of 6 scenarios, no R7/R9 below 2 is folder-caused, zero critical file defects, and budgets hold. The
loop stopped after **round 4**, the rubric's hard cap (`RUBRIC.md` §Stop) — the mean score never trended up
(2.67 → 2.46 → 2.52 → 2.48) and two dimensions (R7, R9) never once cleared 2.

| Round | Mean | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | Critical | Major | Minor | Scenarios all-≥2 | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.67 | 2 | 2 | 3 | 3 | 2 | 3 | **1** | 2 | **1** | 0 | 7 | 19 | 2 / 6 | NOT PASSED |
| 2 | 2.46 | **1** | **1** | 3 | 3 | 3 | 2 | **0** | 3 | **1** | 0 | 14 | 26 | 1 / 6 | NOT PASSED |
| 3 | 2.52 | 2 | 2 | 3 | 3 | 3 | 3 | **1** | 2 | **1** | 0 | 11 | 18 | 2 / 6 | NOT PASSED |
| 4 | 2.48 | 2 | **1** | 3 | 2 | 2 | 2 | **1** | 2 | **1** | **1** | 13 | 11 | 2 / 6 | NOT PASSED |

One over-constraint case (R8 "an option wrongly ruled out" or worse) was flagged in every round.

### Round 1 — scenarios (6, author had not seen the folder)

1. **CSP, field.** Scanned the router, app said done, then also demanded photos; can't tell if the scan counted or the task is still open, and fears being wrong if he tells the customer it's recovered.
2. **Churned customer, via support.** CSP keeps calling to collect a router the customer already said is packed and ready; shows up when nobody's home, calls again as if never told — does the system not relay what the customer said?
3. **Product/Wiom Ops, triaging a bug.** A new NBREC task screen shipped then reverted behind a flag; unclear whether the fallback screen covers the same states, and the spec still says the feature "hasn't been built" against a newer backend — which document to trust.
4. **Finance/Ops, payout review.** CSPs were paid different amounts than the flat ₹50 the app showed before proof submission; unknown how long this has been live or how many CSPs saw a mismatched number.
5. **Support lead, recurring pattern.** CSPs resubmit rejected photos, get rejected again with no clearer reason, then have no third attempt; support can only repeat the rejection text.
6. **Wiom Ops, cross-workflow.** A CSP says the app told him "recovered" while the exit/connection side still shows the device outstanding and won't let the connection close — which system is authoritative, and who reconciles a disagreement?

Cards loaded (one set per scenario, in order): `02,03,04,06` · `01,02,03,07` · `00-core,02,03,04,05(§3 l.78-95),issues` · `00-core,02,03,04,06,issues` · `00-core,03,04,06,01(grep),02(grep),issues` · `00-core,01,03,04,05,06,08,issues`.

### Round 2 — scenarios

1. **CSP, Android app.** No ping before a pickup goes overdue; only discoverable by opening the app and scrolling to the card.
2. **Ex-customer who returned the device.** CSP scanned something, said "done, you're clear," left — no SMS/email with name and date; customer has nothing to show the return happened if it's ever disputed.
3. **Wiom Ops/analytics.** Report-unable tickets vanish from the CSP's list with no visible tracking of volume, reasons, or later lookup.
4. **Finance/payout audit.** Same commission for a camera-scan auto-close as for a reviewed photo submission, but only the photo route leaves an audit trail; was the scan route ever meant to carry the same evidence bar?
5. **CSP support/ops lead.** Recurring complaint: CSP insists he acknowledged and started a pickup, backend still shows it unacknowledged; support must manually reconcile each time.
6. **CSP/field ops.** Two "go collect the router" cards behave completely differently (a full guided flow vs. a bare collection screen) with no way to tell which one a tap will open.

Cards loaded: `00-core,02,06,03(§3,6,7,8),01(§8),issues(stage2/6)` · `00-core,issues,03,07,01,08,05,04(§1-3)` · `00-core,02,03,06,08,05(§3),01(grep),04(grep),07(grep),issues` · `03,04,06,08` · `00-core,02,03,issues` · `00-core,01,02,03,04,06,08,05(keyword),07(keyword),issues(S3+listed ISS)`.

### Round 3 — scenarios

1. **Customer-facing.** Never had anyone collect the router, box still in the cupboard, but told on a support call that it "shows as recovered already" — who reported it recovered if nobody collected it?
2. **CSP, owner-operator.** Had a scheduled pickup with the customer, then it dropped off his list on its own (lost or closed, unclear which) with no warning before the clock ran out.
3. **Wiom Ops/support.** CSPs report the pickup card's address doesn't match where the customer actually lives; support can't say how widespread this is or size it.
4. **Money, CSP owner-operator.** A Technician does the physical recovery on the owner's behalf — does the commission land with the owner or the Technician? Neither screen says.
5. **Reliability, Wiom Ops/support.** "I submitted photos two days ago, is it approved?" — app shows no change during the review window, so every case becomes a manual-check support ticket.
6. **Cross-workflow (Earnings), CSP owner-operator.** The task promises a payout amount, but nothing in earnings/wallet matches it or ties back to the device — unclear whether the task-screen number is to be trusted.

Cards loaded: `01,03,04,05,06,07,08` · `USING-WORKFLOW-CONTEXT,00-core,02,03,05,06,08(partial),issues(partial)` · `USING-WORKFLOW-CONTEXT,00-core,01,02,03,issues(14 named ISS + register lines)` · `00-core,02,03,06,issues` · `00-core,issues,04,03,02,06` · `02,03,04,06`.

### Round 4 — scenarios

1. **CSP admin, delegated pickups.** A job shows an unexplained red "overdue, assigned to [name]" banner while another delegated job sits plain with no colour and no explanation of either state.
2. **Wiom Ops, recovery operations lead.** A recovery sits "overdue" a week, then nothing happens for three more weeks until it's auto-declared lost — nobody is flagged to intervene, and there's no visibility into how many recoveries go stale monthly.
3. **CSP owner.** A pickup resolved itself with no scan or photo from him; he can't tell whether Wiom's office closed it through another channel, or whether he's still owed the payout.
4. **CSP owner.** The router scan fails far more often than it works, dropping him into the photo flow with no explanation — recurring across routers and days, with no guidance from Wiom on what's wrong.
5. **Customer.** CSP inspected the router, called it damaged, left without taking it; connection shows cancelled; customer was never asked their side before "damaged" became the record.
6. **Growth/lifecycle messaging.** Wanted a WhatsApp deep link to an about-to-expire pickup; links open the wrong screen or nothing, and there's no push to fall back on — whose job is it to make a task reliably openable from outside the app?

Cards loaded: `USING-WORKFLOW-CONTEXT,00-core,02,06(§3,4,params),issues(stage2/3/6)` · `00-core,01,02,03,05,06,issues(S1/S2 bulk + selected)` · `02,03,05,06,08,01,04(l.1-90)` · `00-core,03,04,01(partial),02(partial),06(partial),08(partial),issues(matching)` · `00-core,01,03,05,06,07,08,issues(21 named ISS + summary rows)` · `00-core,02,03,issues(24 named ISS)`.

## 6. What still fails

- **R7 — no file-caused false beliefs — never cleared 2, in any of the 4 rounds** (scores 1, 0, 1, 1). In every
  round a designer formed at least one material false belief the folder caused, not a belief it merely failed
  to prevent. This is the same failure the v1 evidence base's rubric (D7, its closest analogue) showed in all
  5 of its rounds too (§3.1) — restructuring the file into stages has not removed this failure mode.
- **R9 — loading sufficiency — scored 1 in every round, flat.** Across all 4 rounds, `00-core.md` plus the
  cards a designer chose were not enough at least once per round: either a needed fact lived on a card the
  designer did not load and the core gave no pointer to it, or the core itself misdirected the choice. The
  per-round "cards loaded" lists above show designers converging on similar but not identical subsets
  (`02/03/06` recur heavily; `05` and `07` are under-loaded relative to how often reversal and refund facts
  were needed) — consistent with the core not pointing clearly enough at when to pull `05-reversal.md` or
  `07-customer-refund.md`.
- **Round 4 introduced the run's only critical file defect** and its only R2 (mechanism) and R4 (edge-case)
  dip to 1/2 — the first round to combine a critical defect with a below-2 dimension, which the rubric's
  pass condition independently forbids regardless of the mean.
- **No monotonic improvement.** Mean: 2.67 → 2.46 → 2.52 → 2.48. Scenarios scoring all-dimensions-≥2 stayed at
  1–2 of 6 every round. Major-defect counts (7, 14, 11, 13) and minor-defect counts (19, 26, 18, 11) moved
  without a clear downward trend across the 4 rounds, unlike a converging revise loop.
- **An over-constraint flag (R8) recurred every round** — at least one case per round where a designer read
  today's behaviour as fixed because of how a card or the core framed it, short of the "harmless" floor each
  time (R8 itself stayed ≥2), but present in all 4 rounds rather than being designed out.
- The loop stopped at the **round cap** (`RUBRIC.md` §Stop: "after 4 rounds"), not on a pass and not because
  only production-data unknowns remained — R7 and R9 are folder defects a revision could in principle fix, not
  prod-data gaps.

**Result: NOT PASSED.** 4 of 4 evaluation rounds failed the `RUBRIC.md` v2 pass condition. The folder is not
yet in a state to hand to a solving agent: §6's R7 and R9 failures, carried in every round, are the two to fix
first, followed by the round-4 critical defect. Per the owner's standing instruction, this file and the rest of
`netbox-recovery/` stay under `context/04-workflow-context/` — not moved to V1 — until the owner has reviewed
the output, and the workflow-context skill itself (`TEMPLATE.md`, `RUBRIC.md`, the generator script, `SKILL.md`)
is updated only after that review (`skills/product/workflow-context/_archive/PLAN-v2.md` §7).

## 7. Root-cause synthesis (scoped evaluation, `skills/product/workflow-context/_archive/PLAN-v2.md` §5a, 2026-10-01)

Done without a fresh 126-defect agent pass: a desk analysis against this file's own round tables (§5), the
PLAN-v2 run log, and the fixes already applied to `00-core.md`, the stage cards and the evidence base in this
pass (re-verified against code, not merely re-worded). Four root causes, each with the generator/template/
rubric change it drives.

**1. The rubric scored implementation-level detail as decision-relevant, and that was the main R7/R9 driver.**
The run log's own read of round 1–4 called the R7/R9 blocker "mostly CSP-app client detail" — push page names,
deep-link routes, row wording. Under the un-scoped v1 rubric (`R7`/`R9` with no decision-relevant carve-out),
every such slip counted the same as a fact that would change where a solution lands. **Fix applied:** `RUBRIC.md`'s
"Decision-relevant vs implementation-level" section and the scoped R7/R9 rows; the generator's `GRADE` schema now
carries `decisionRelevant` + `whyDecisive` per defect, and the grading prompt states the rule. This is the fix
`skills/product/workflow-context/_archive/PLAN-v2.md` §5a called for and it is in place, not yet re-evaluated (see §6 above still records the un-scoped
round data; a fresh `evaluate`-mode run is needed to confirm the scoped rubric actually clears R7/R9).

**2. A handful of the "file-error" defects were precise-mechanism distortions, not missing facts** — the
compose/verify stages collapsed "a capability exists but is misnamed or mis-targeted" into "no such capability".
Two confirmed examples fixed in this pass: the evidence base said `CALLBACK_SCHEDULER_ENABLED` "gates only swap
and recheck callbacks" when it is a generic reusable dispatcher those two are merely the first users of, and that
restore timers share NBREC's scheduler flag when restore has its own, independent gate; and ISS-NBREC-192 said the
CSP app's deep-link handler "has no pickup route" when it has one that targets a page name the handler does not
recognise (two different unrecognised names, not an absent route). Both read as plausible "absent" claims until
re-checked line-by-line against the dispatcher's config and the router's route table. **Proposed fix (for `SKILL.md`
step 2 Scout / the verify-stage prompt):** when a claim asserts a capability is absent (no route, no reconciliation,
no shared gate), the checking agent greps for a same-purpose implementation under a different name or key before
accepting "absent" — the near-miss, not the clean absence, is where this register's defects actually lived.

**3. R9 (loading sufficiency) failed on a predictable pair of cards, not randomly.** The per-round "cards loaded"
lists (§5) show `02`/`03`/`06` loaded almost every scenario regardless of topic, while `05-reversal.md` and
`07-customer-refund.md` were loaded only when the scenario's own wording already said "recharge", "cancel" or
"refund" — i.e. designers found them by keyword luck, not because the core pointed there. Money and reliability
scenarios that depended on a reversal or refund fact without naming one in those words under-loaded both cards
across all 4 rounds. **Proposed fix (for `TEMPLATE.md` §00-core.md, journey table):** each journey-table row names
the 2–3 trigger words (synonyms a problem statement would use, not just the stage's own title) that should pull
that card, the way `catalog/services.yaml`-style responsibility lines carry `[synonyms: …]` in the platform map.
The core's own problem map already does this for issues; the journey table does not yet do it for cards.

**4. The evaluate loop's stop rule has no re-check step for a defect introduced on the capped-out round.** Round 4
added this run's only critical defect and its only sub-2 R2/R4 dip — on the same round the loop hit the
4-round cap (`RUBRIC.md` §Stop) and stopped. Because stopping "after 4 rounds" and stopping "on a pass" are the
only two paths the loop takes to a revise, a regression introduced by round 4's own reviser was recorded in the
report but never re-graded or re-fixed. **Proposed fix (for `RUBRIC.md` §Stop / the generator's evaluate loop):**
if the round that hits the cap is also the round with the run's highest critical-defect count, run one more
apply-and-spot-check pass (not a full 6-scenario round) against just that round's new critical and R2/R4 defects
before closing the loop, and say in the record whether it held.

**5. The Record phase's roll-up total drifted from the round tables it should be derived from.** `skills/product/workflow-context/_archive/PLAN-v2.md`'s
run-log entry for this run states "126 folder defects (1 critical, 45 major, 80 minor)"; summing this file's own
per-round table (§5) gives 1 critical and 45 major (both match) but only 74 minor, not 80 — a 6-item gap between
a hand-kept running count and the table it is supposedly drawn from. Not large enough to change any conclusion
here, but exactly the kind of small, silent drift a design decision could rest on next time. **Proposed fix (for
the generator's Record phase):** compute the summary line by re-tallying the per-round defect tables at write
time rather than carrying a separately incremented counter through the loop.

Items 1–5 are now applied to `RUBRIC.md`, `TEMPLATE.md`, `SKILL.md` and the generator, on the owner's go-ahead
(`skills/product/workflow-context/_archive/PLAN-v2.md` §7 run log, 2026-10-01). None of them required or used a fresh multi-agent defect-by-defect pass —
they come from re-reading the evidence this run already produced. This file's own §5–§6 round tables still
report the pre-fix, un-scoped numbers (R7/R9 never ≥2 across 4 rounds) — they are the record of the run that
drove this synthesis, not yet superseded by a re-run under the scoped rubric. A fresh `evaluate`-mode run is
needed to confirm the applied changes actually clear R7/R9 before this folder is proposed for promotion out of
DRAFT.

## 8. Scoped round 2 revision (2026-10-01)

Applied 23 evaluator defects (5 decision-relevant: R15-independent post-expiry messages; never-installed
connections in pending deactivation; existing CSP-money correction tools; per-CSP/phone scan data already in TAS
log lines; lapse customers archived out of reach of their refund) and added ISS-NBREC-228 to -231. Each fix was
re-checked against code at the pinned snapshot first. Adjusted, not applied as written: the evaluator's "no
recovery-payout program reference exists" (references are registered at runtime, so UNKNOWN); the chat "don't
return" button's NEEDS-PROD-DATA candidate (folded into ISS-NBREC-149 as UNKNOWN; not in the confirmed list).

**Root causes of this round's folder errors** (for the next `workflow-context` skill update):
1. **Compression dropped evidence-base facts** (scan-log device fields, post-expiry messages, never-installed
   entries into pending deactivation, reminder precedents were all in `evidence-base.md` and lost in cards/core).
   Generation change: after compose, diff decision-relevant evidence-base claims against core+cards and list any
   not carried; a budget cut must not remove one without moving it.
2. **Scout stayed inside the workflow's own code paths.** Adjacent mechanisms a solution would reuse or collide
   with (customer message schedules on the R-timeline, Finance adjustment batch, FPV holds, notification-side
   timers, Hub mark-lost actor record) were never searched. Generation change: an "adjacent capability sweep" per
   likely option class (notify, remind, reverse money, record an actor, hold a customer) across the estate.
3. **Shared states were treated as owned by this workflow.** Pending deactivation has pre-install entries that
   are not recoveries. Generation change: for each cross-stage state, enumerate every entry transition in its
   owning service and name the non-workflow populations.
4. **Discriminator and parity claims were written by contrast, not by value** ("empty"/"absent" proof; the task's
   CSP "from custody" in one card and "from the connection" in another; Technician app behaviour "not stated";
   one analytics event assumed to fire once). Generation change: state stored values literally per route; check
   both apps for any app claim; count emission sites for any analytics event a query might use; run a cross-card
   consistency pass on facts stated in two cards.
5. **Readability was lumped** ("legacy system" covered both the readable legacy ticket service and the unreadable
   legacy task side), turning knowable costs into UNKNOWN. Generation change: core §7 names readability per system.

## Round 3 revision (2026-10-01)

Applied the round-3 evaluation's 28 defects after re-reading each in code (Appendix C of `evidence-base.md`);
none was skipped as unsupported. Added ISS-NBREC-232 (S1 LANDMINE: post-S4 payouts stranded), -233, -234, -235
(S3). Every card and the core stayed within budget by moving UI copy and client detail out; they still sit at
99–100% of budget (the 85–90% target in root cause 1 is not yet applied to this folder). issues.md format kept
mixed; a "Finding an issue" note tells readers to search by bare id.

**Root causes of this round's folder errors** (for the next `workflow-context` skill update):
1. **Budgets run at 99.9%, so every revision squeezes.** The core sat at 4,999/5,000 words and every card at
   2,990–3,000; qualifiers went first (report-condition reachability and its product-decision label; the exit
   stage table in evidence-base §3.4). Change: compose to 85–90% of budget; keep UI copy, event names and
   analytics fields in issues.md or the evidence base; a compression must keep each action claim's
   reachability triple and intent label.
2. **Absence claims checked one tier only.** "Only an edge log line" ignored client crash telemetry; "the
   override is refused by one check" ignored the Hub's matching button gate. Change: for every "only X" or
   "nothing records Y" claim, sweep server, edge and every client (logging trees, crash reporters, UI gates).
3. **A flag's effect was written from its name, not its call sites.** The TAS scheduler flag was described as
   gating all reminders; the cron-driven daily scan bypasses it. Change: for any gate, list each trigger path
   that schedules work and which gate (if any) it passes.
4. **Money was traced to the credit, not to the receiving account's lifecycle.** Exit S4/S5 wallet states
   (sweep, freeze, close) were left as coupling, hiding ISS-NBREC-232. Change: for every credit or debit, trace
   the target account's state machine across coupled workflows: which states accept it, which pay it out.
5. **"Inferred" used where code was simply not read.** Admin-delegate CTA and terminal immutability were
   settled in app and state-machine code. Change: an `inferred` label must name what was checked; a screen claim
   requires reading the app's gate for that state.
6. **Client-held state was described against the wrong API version** (v1 feed copy vs the shipped v2 feed).
   Change: pin the shipped client→edge API version and read client logic against it.
7. **Severity of evaluation findings.** Per the owner's direction, client-side detail (which copy, toast or
   cache the app consults) is minor; only facts that change an option's viability, cost, money or ownership
   count as decision-relevant.

## Round 4: scoping alone did not clear R7/R9 — full root-cause pass and generator changes (2026-10-02)

A fresh `evaluate`-mode run of `generate-workflow-context.js` against the scoped `RUBRIC.md` (R7/R9 count only
decision-relevant facts, per §7 item 1 above) **still did not pass**: 3 rounds, mean 2.67 / 2.63 / 2.67, R7
min 2/1/2, R9 min 1/1/1, result NOT PASSED each round (`fixesApplied: true` each round — the loop's own
revise step ran, per its usual behaviour, and did not clear the loop). The owner's instruction for this pass was
to scope R7/R9 to facts a solution decision actually depends on (so client detail counts as minor) and to find
the root cause of the defects driving the generated folder's errors, rather than writing a provenance record of
the un-fixed state.

A 126-defect root-cause pass (one Opus pass per batch of major/critical defects, Sonnet for minor; each
defect re-checked against code for origin, catching stage, decision relevance under the scoped rubric, and
whether it is still present in the folder) found:

- **The scoping is correct and should stay** — of 38 CSP-app client defects, 31 remain decision-relevant because
  an option's viability or cost genuinely hinges on what the client does, not merely on what a careful design
  could mention. Scoping R7/R9 narrows what counts, it does not make the underlying defects disappear.
- **59 of 126 defects (47%) originated in the evidence base**, not in composition. This `restructure` run never
  re-entered the Evidence phase, so a gap the evidence base never captured passed every later check unseen.
- The remaining defects trace to eight root causes (full ranking, examples and generator-level fixes in
  `_maintainer/rca-2026-10-02/rca-report.md`): client apps read as the server's mirror rather than their own
  source of truth (25); card composition dropping evidence-base facts with no omission check (25); paraphrase
  and compression distortion (15); the evidence base holding no structured per-transition/per-flag/per-gate
  attributes (14); sibling modules and parallel writers never swept (8); `issues.md` reframed once and never
  verified (7); the core composed once and never re-verified against revised cards (5); and the reviser trusting
  grader text and cutting facts for budget (5).

**Generator, template and rubric changes applied** (all now in `skills/product/workflow-context/`, pending the
owner's review before this run is re-evaluated):
- `RUBRIC.md`: the hinge clause now requires the grader to name the specific option/recommendation a fact would
  change (`whyDecisive`) before counting it decision-relevant through the hinge; a decision-relevant fact that
  did not actually change a scenario's recommendation is graded `minor`; the Attribution section adds
  `truthScope`/`truthEvidence` and a grep-for-`UNKNOWN`-before-filing-a-gap rule.
- `generate-workflow-context.js`: mandatory client-app/routing/precedent read slices in `generate` mode and a
  new gap-sweep phase in `restructure` mode (closes the 59-defect evidence-base gap); a fixed cross-layer
  evidence-verify group; structured per-transition/flag/gate/routine/screen attributes required in the evidence
  draft; `ownedTables`/`precedents` added to the stage-map schema; an omission pass added to card-verify; a
  fixed vocabulary added to `RULES`; a new `verify:issues` step after `issues.md` is assembled; a new
  `verify:core` step after `00-core.md` is composed; a pre-revise confirm-and-merge step for every critical/major
  defect; the reviser split one agent per touched file; a post-revise, diff-scoped verification step; and the
  mechanical half of `lint` moved into `scripts/lint-folder.sh` (budgets, code references, headings, ISS-id and
  landmine parity, unlinked cards) so the LLM lint pass fixes only what the script flags instead of re-deriving
  the checklist from attention.
- `TEMPLATE.md`: a compulsory Doors table for a multi-entry stage; a Precedents requirement in stage cards §8
  and core §5; the fixed vocabulary, client-source-of-truth and absence-scope rules folded into "Rules for every
  agent-facing file"; a 85–90%-of-budget compose target with a fixed compression order; the checklist now opens
  with `lint-folder.sh`.
- Full write-up: `SKILL.md` "Round 2: scoping R7/R9 alone did not clear them"; per-defect detail and the
  round-by-round apply/revise logs: `_maintainer/rca-2026-10-02/`.

**What this pass did NOT do:** it did not re-run the `evaluate` loop against the new generator (that is the next
step, and the folder's §5/§6 above still record the un-fixed 3-round numbers); it did not re-run the 126-defect
grading against the *already-applied* round 1–3 fixes already present in this folder, so some of the 126 may
already be stale; and it did not touch anything outside `generate-workflow-context.js`, `TEMPLATE.md`,
`RUBRIC.md`, the new `scripts/lint-folder.sh`, `SKILL.md` and this file. Per the owner's standing instruction,
`netbox-recovery/` stays DRAFT and under `context/04-workflow-context/` — not promoted — until reviewed.

## Round 5: Migrate evaluation run (2026-10-02)

Post-generator-update re-evaluation cycle. Applied to the revised folder with root-cause fixes in place
(evidence-base gap-sweep phase added to generator; omission checks on cards; core and issues re-verify steps).

| Round | Mean | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | Critical | Major | Minor | Scenarios all-≥2 | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.13 | 2 | 1 | 2 | 2 | 2 | 2 | **1** | 2 | **1** | 0 | 3 | 19 | 2 / 3 | NOT PASSED |
| 2 | 2.50 | 2 | 3 | 3 | 2 | 3 | 2 | **1** | 2 | **1** | 0 | 5 | 15 | 1 / 3 | NOT PASSED |
| 3 | 2.67 | 2 | 2 | 3 | 3 | 3 | 3 | **1** | 2 | **1** | 0 | 2 | 11 | 2 / 3 | NOT PASSED |
| 4 | 2.48 | 2 | 2 | 3 | 2 | 2 | 2 | **1** | 2 | **1** | **1** | 6 | 9 | 2 / 3 | NOT PASSED |

### Round 5.1–5.4 Scenarios

**Round 1** (3 scenarios, CSP-perspective tests):
1. **CSP owner-operator, mid field round**: Scanned router, app said recovered, but then demanded photos. Couldn't tell if scan counted or task still open; feared telling customer it was done.
2. **Wiom Ops / fielding CSP calls**: CSPs calling about pickups that just disappeared from their list with no record of why; can't show CSPs why ticket is gone.
3. **Ops/product auditing recovered-device integrity**: Batch of "recovered" devices, some with two photos, some with nothing — can't tell if that's one sanctioned shortcut or two different bars deciding which get checked.

**Round 2** (3 scenarios, app/notification tests):
1. **CSP business admin, running delegated pickups**: Assign option greyed out until he acknowledges first; clock doesn't wait. If he misses a card for hours, team is already behind before they see it; can't tell if delay was his or the app's head start.
2. **CSP owner-operator, day or two after submitting photos**: Submitted photos, card now blank with no message on review status. Opened app multiple times that day because last submission went quiet, came back days later asking for redo. Needs to know while standing there if this is normal waiting or something to fix.
3. **Wiom staffer running CSP onboarding**: Fastest way to close recovery (scan) is the one I spend least time explaining, because nothing written says what that scan screen does at each step or on each failure. Teach whatever app shows, training material becomes wrong when flow changes.

**Round 3** (3 scenarios, money/refund tests):
1. **Churned customer being asked for router return**: Paid security deposit when connection started. Doesn't know if deposit comes back on its own after pickup or if he has to ask, and doesn't want to look like he wouldn't just hand over the device. Needs to know before CSP arrives what he gets back and when.
2. **Wiom refunds/reconciliation staffer closing deposit cases**: Case sits open until device flips to recovered in custody; nothing routes this to refund queue automatically, so must hunt case by case while customer calls asking where money is — customer has sat eligible-to-close for days with no connection.
3. **CSP admin whose team's recovery got verification-rejected twice**: Second rejection came back, banner just says "attempt 2 of 2", then screen goes quiet with nothing after. Doesn't know if job and earning are gone for good or still sitting somewhere, nothing to tell owner except "I don't know." Needs to know right when rejection lands what this job is worth now.

**Round 4** (3 scenarios, downstream/state-transition tests):
1. **CSP admin, delegated pickups**: Fresh pickup card with no address or phone number — just customer name he half-remembers from months ago. If he guesses the house wrong, trip is wasted and clock doesn't pause. Needs card to tell him where customer actually is before he leaves.
2. **CSP owner-operator juggling recovery cards open for weeks**: No day-boundary telling him when Wiom gives up and writes device off as lost. One disappeared with no warning; can't check how close any of his other open ones are to that wall right now. Needs to see countdown before it runs out, not find out it's gone after it is.
3. **CSP owner-operator whose photos were waiting on review when card suddenly closed**: Submitted two photos and card was waiting same as always, then next time he opened app it had already gone green and closed, before he got a verdict. Doesn't know if his photos closed it or if something on Wiom's side settled it without his proof at all, and doesn't know which action decides what he gets paid. Needs to know whose action actually finished it before he counts it as his.

### Round 5 key findings

**Still failing R7 and R9 in all rounds.** R7 (no file-caused false beliefs) scored 1 in rounds 1–4, and R9 (loading sufficiency) also scored 1 in rounds 1–4. Scoped rubric and generator root-cause fixes did not clear either failure mode. The evidence base re-verify and gap-sweep phases now in place are not yet sufficient to eliminate file-caused designer false beliefs or card-loading prediction failures across all three test problems per round.

**Round 4 critical defect persists in critical-defect scoring.** First critical defect appeared in original round 4; re-evaluated run shows critical issue remains.

**No clear convergence.** Mean scores: 2.13 → 2.50 → 2.67 → 2.48. Scenarios with all dimensions ≥2 stayed at 1–2 of 3. Major defect counts (3, 5, 2, 6) showed variability without clear trend downward.

**R7/R9 remain the core blockers.** Both dimensions stayed at 1 in every single round, indicating the generator and template changes alone have not resolved the underlying structural issues driving file-caused false beliefs and insufficient card-loading guidance.

### Proposed next steps

Given that post-generator-fix re-evaluation still shows NOT PASSED with persistent R7/R9 failures:

1. **Extend evidence base review scope.** The 59-defect origin-in-evidence-base finding (§7 item 1) indicates the evidence base itself carries gaps not caught by `verify` phases. A dedicated pre-generate evidence base audit phase (reading code systematically for missing transitions, conditions, and decision gates) may be needed before card composition.

2. **R9 card-loading prediction needs structured linking.** The generator now has responsibility-line synonyms for issues; core's journey table needs equivalent triggering-term annotations so designers can predict which cards to load by reading the core alone, not by trial-and-error across rounds.

3. **R7 false-belief detection scope.** Current R7 grading checks whether a designer misread a file; the revised rubric's `decisionRelevant` hinge may still be too narrow. A sample of round 4–5 false-belief cases should be analyzed for whether they involved omitted context (a fact lived on card X, designer didn't load it), mis-stated scope (a feature exists but only in one app, written as if in both), or genuine file-level errors (wrong state name, wrong actor, chronology error).

4. **Evaluate loop depth.** The current 4-round cap was set for the v2 rubric's first run; with generator changes in place, a 5–6 round window for the new generator may be needed to achieve convergence.

**Recommendation:** Before promoting the folder out of DRAFT, conduct a targeted depth pass on one representative R7 false-belief case from round 4–5 (walk backward from the designer's stated false belief to what they read, what they skipped, and what the file actually said) and one R9 under-loading case (why did designer load cards X and Y but not Z when both Z and Y were relevant?). Use those case studies to identify whether fixes go into `RUBRIC.md` (grading definition), `TEMPLATE.md` (composition rules), or the generator's phase sequencing, rather than implementing round-6 across all cases blindly.

No proposed terms raised by this run.

## Lean test, 2026-10-02 (orchestrator)

Code refs: as in the 2026-10-02 migrate entry (snapshots of 2026-10-01). Method: Agent tool, role-based (one Opus author with four passes; one Opus checker; per round one Sonnet problem author, one isolated Opus solver for all three problems, one Opus grader). About 3.5M tokens.

| Round | P1 | P2 | P3 | Pass | Leads (critical / major / minor) |
|---|---|---|---|---|---|
| 1 | Admin, overdue delegated pickup: Q2 = 1, accuracy fail | Finance, payout paper trail: pass | CSP, recharge at the door: pass | no (2/3) | 0 / 1 / 10 |
| 2 | Customer self-drop: pass | CSP charged after "damaged": pass | Wiom Ops, scan failures: Q7 = 1 | no (2/3) | 0 / 1 / 10 |

All leads from both rounds and the checker's 25 leads were fixed by the author; round 2's fixes were not re-tested. Problems, answers and grades: session scratchpad `lean/r1-*.md`, `lean/r2-*.md`.

## v4 restructure and test, 2026-10-03 (orchestrator)

Layout moved to v4 (core with problem router, `steps/`, `issues/` per workflow step, `observables.md`) by the same lean author. Code refs unchanged (snapshots of 2026-10-01). About 3.3M tokens for the restructure, two test rounds and three author passes.

| Round | P1 | P2 | P3 | Leads (critical / major / minor) | Result |
|---|---|---|---|---|---|
| v4-1 | Technician, photos "submitted" but never arrived: Q2 = 1, Q10 = 1, accuracy fail | Customer, Netbox never collected, deposit undecided: pass | Exiting CSP, pickup vanished: pass | 0 / 2 / 13 | not passed |
| v4-2 | Wiom Ops, is "recoveries completed" real: pass | CSP owner, did exposure come down: pass | CSP owner, reuse a photo-completed Netbox at a new install: Q2 = 1, accuracy fail | 0 / 1 / 4 | **PASS** (rule V13: no critical, at most one major; lint 0 errors) |

All leads from both rounds were fixed afterwards (ISS-NBREC-253 added). The fixes after v4-2 were not re-tested. Problems, answers and grades: session scratchpad `lean/v4-*.md`, `lean/v4b-*.md`.

Proposed terms: none. Open terminology mismatch for the owner: "Netbox Risk Exposure" is defined in the terminology file as financial exposure net of the deposit; code holds a count of Netboxes in six custody states (step 08 §8, §10).


## v5 restructure and test, 2026-10-06 (orchestrator)

Layout moved to v5 (core with actors, systems map, journey with business branches and problem router; `steps/` each led by a sequence diagram; design hazards list Critical issues only; `_maintainer/issues-register.md` replaces `issues/` and `observables.md`). Same lean author. Code refs: csp-os-yaml main@13c9695a6, CustomerApp-KOTLIN main@6905e1155, wiom-csp-app development@8b27cdebe, booking-service-java main@0aa6793b9, customer-java main@6799ce2fc, customer-profile-service main@a4643b840, inventory-service main@bc0b020c9, ivr-service main@37723bf7b, wiom-hub main@3b7a4ec84, Technician-App main@da3d45530, partner-slot main@c525cef31, payments-service main@6fdd43387, polygon main@68e848c08, message-orchestrator-service main@630c1cad1, tickets-service-net main@abd00372c, router-outage-detection e3c124982, msg-intent-classifier c698c00f5. Three snapshots (booking-service-java, router-outage-detection, msg-intent-classifier) were empty at the start of the restructure and were rebuilt from these commits before the checker ran. About 3.1M tokens.

| Pass or round | What | Leads (critical / major / minor) | Result |
|---|---|---|---|
| Checker | Every claim and diagram against code | 1 / 10 / 16 | 23 fixed, 4 partly; ISS-254 (Critical), 255, 256 added; ISS-140 to High |
| v5r1 | CSP Admin, whose deposit after a reassignment: Q4 = 1, Q10 = 1 · Wiom Ops, refunds stuck behind failed pickups: 3/3/3/3 · Customer reinstalled while a pickup was open: Q2 = 1 | 0 / 2 / 1 | not passed; fixed, ISS-257 (Critical, needs prod data) added |
| v5r2 | Technician, scan drop to photos: Q10 = 1 · Finance, payout ignores pace: 3/2/3/3 · Churned customer keeps the Netbox: 3/3/2/3 | 0 / 1 / 4 | **PASS** (no critical, at most one major; lint 0 errors); leads fixed afterwards, not re-tested |

Orchestrator spot-checks against code, all held: a verifier approval leaves the task under review; the task's CSP vs the charged holder (ISS-254); a close as picked removes the account, revokes autopay and schedules archival (ISS-257); the scan proof is a blank 1×1 image (ISS-41).

Proposed terms: none. Open for the owner: "Netbox Risk Exposure" (terminology: rupees net of deposit; code: a count of Netboxes in six custody states); "ISP renewal" (terminology file) vs "ISP Plan Renewal" (earlier ruling).

## Owner review and terminology pass, 2026-10-06 (orchestrator)

Owner rulings applied: Netbox Risk Exposure keeps the terminology file's meaning (rupees, net of the Security Deposit) and is not computed in code today; the code's count is **Outstanding Netbox Count**; "ISP renewal" (the terminology file wins); no abbreviations beyond never-expand names and canonical terms. The author added `NETBOX-RECOVERY-TERMINOLOGY.md` (99 rows), moved every identifier into it, and spelled out every other abbreviation in the core, the steps and the register. No fact changed, so no test round was run. Lint 0 errors.

Proposed terms: **Outstanding Netbox Count** (ruled by the owner; to add to Wiom-Operational-Terminology.md).

Questions for the owner from this pass: the CAEO expansion; names for the CSP exit stages; "IVR service" as an allowed system name; the "RA" returner type (written as third party); `CUSTOMER_RETURN` vs the banned "customer return" (written as self-drop); System Terminology entries for the bridge service and the CSP notification service; "UPI ID" as a canonical term.

Owner answers to the terminology questions, 2026-10-06: CAEO is **Customer Access Entitlement OS**; the exit stage names stand for now (canonical names pending); the masked-calling system is **IVR**, never expanded; "RA" is written "third party"; "self-drop" stands; System Terminology entries are needed for the bridge service and the CSP notification service; **UPI ID** is a canonical term. Applied to the folder and the skill's writing rules and lint by the orchestrator (wording only; lint 0 errors). The global terminology updates are listed in `context/_maintainer/NEXT-STEPS.md` §10.

## Two views: actions and lifecycles, 2026-10-07 (orchestrator)

Owner review asked for a front-end view (who does what on which interface) and a back-end view (entity state lifecycles), with states as the exact values the code stores and nothing invented. Same author, same code refs. About 5M tokens.

| Pass or round | What | Leads (critical / major / minor) | Result |
|---|---|---|---|
| Restructure | `01-actions.md` (9 actors) and `02-lifecycles.md` (12 lifecycles) written from code; reasons, resolution types and computed conditions taken out of state lists | — | Lint 0 |
| Checker | States, transitions and actions against code | 0 / 6 / 13 | 18 fixed, 1 partly; corrected the restructure's claim that a custody scan of a LOST Netbox ends the connection (orchestrator confirmed in code); 14 lifecycles |
| v5r3 | CSP sees "pending deactivation" but no pickup: Q1 = 1 · Wiom CX told the customer the refund was coming: Q1 = 1 · Customer changed their mind after photos: pass | 0 / 2 / 4 | not passed: the CSP app's Connections list and Wiom Hub's older Pickup Tickets approval were missing (orchestrator confirmed the latter); five facts had two homes. Fixed; Legacy photo check lifecycle and ISS-NBREC-259 added |
| v5r4 | Admin re-names a pickup mid-job: 3/2/3/3 · CSP's Security Deposit drops after a late recovery: Q2 = 1 · Finance: recovered Netboxes ahead of refunds: 3/2/3/3 | 0 / 1 / 4 | **PASS**; leads fixed afterwards (deduction breakdown screen, damage chain), not re-tested |

Orchestrator spot-checks against code, all held: REASSIGNED is a custody value; the badge is stored; PROOF_SUBMITTED is defined but never stored; Customer Access Entitlement OS's state values; the slot service's status values; Wiom Hub's Pickup Tickets wiring; Connection Lifecycle OS ignores custody reconfirmed with no connection.

Proposed terms: "slot service" and "legacy task service" as system names (no System Terminology entry).

## Cross-folder pass, 2026-10-09 (orchestrator)

Three sibling folders were built on 2026-10-08 (`service-task-to-resolution`, `booking-to-install`,
`recharge-to-isp-renewal`). A cross-folder checker compared all four (run folder
`context/_maintainer/runs/2026-10-08-three-workflows/leads/cross-folder-checker.md`): 2 major and 6 minor leads for this
folder. A fresh Opus author fixed all 8 against the **2026-10-08 snapshot** (csp-os-yaml main@15ca74fcf and the run's
other repos; newer than this folder's original refs), so the changed rows now rest on that snapshot:
- core §8 split into swap, restore and shifting rows; the hand-offs name the new folders;
- Netbox custody gains the swap-commit transitions (old Netbox DEPLOYED → RETRIEVAL_PENDING; new IDLE or CUSTODIED →
  DEPLOYED) and DEPLOYED → DEPLOYED; Connection gains the warehouse-return and custody-reconfirmed deactivation moves;
  Customer access gains its start row;
- the newer snapshot contradicted one claim: a swap zeroes the carry fee's accrual but leaves its value (Carry fee
  "Stays in step by" corrected).
Not re-tested. The rest of the folder still rests on its original refs; a refresh against the new snapshot is logged in
the next steps.

## Sweep, 2026-10-14

Mode `MODES.md#sweep` (run `context/_maintainer/runs/2026-10-14-sweep/`, change table `prompts/change-table.md`,
K1–K9), skill at `95d534a`, code `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Author commit `472bb3f`.
Words and issue format only, plus the duration-unit facts (K5); no test round (no ruling changed a design hazard, state, transition or hand-off; MODES.md
step 8). Status unchanged.
Terminology: v0.7

## Revise, 2026-10-14/15

- **Mode:** revise (`MODES.md#revise`; owner D1, D2, 2026-10-14), run `context/_maintainer/runs/2026-10-14-revise-netbox-service/`,
  branch `context/revise-netbox-service` (worktree). Skill at `f90b8c9` (main after PR #76).
- **Inventory slugs:** `netbox-recovery` (and the pickup and custody screens of `netbox-warehouse-return` it touches).
- **Code:** the 2026-10-08 snapshot (all five folders on one code base). CSP app at `development` (7c2a78e3f), as for the
  other folders (the owner's 2026-10-08 ruling; production builds from `master`). Changes since the 2026-10-01 refs:
  `inventory/netbox-changed-since-provenance.txt` in the run; none changed a design fact.
- **Before the author:** the old evidence files deleted (D9); provenance paths fixed (02- → 04-workflow-context).
- **Interface inventory:** `interfaces.py` (`--min-hits 2 --expand-modules`, presenter servers) 283 candidates, plus a
  second pass with router and refund seeds; 15 Sonnet readers (11 first-pass, 4 follow-up); 14 files, about 190 rows,
  closed and ended.
- **Agents and passes:** revise author (Opus); checker (0 critical, 2 major, 15 minor); fix 1; cross-folder checker
  (all five folders: 2 major, 21 minor) and fix 2; round 1 (problem author Sonnet, solver and grader Opus): **PASS**
  0 critical, 1 major, 2 minor; fix 3; round 2 (N1 the round-1 failing problem re-asked): **PASS** 0 critical, 0 major,
  4 minor; fix 4. **PASSED** (two passing rounds in a row, lint 0 with `--require-inventory`).
- **Orchestrator spot-checks in code:** Technician report unable never opened; the failed-pickup reason value
  (`PICKUP_FAILED` read by the app, not written by Asset Custody OS); the second refund-release route
  (`/RouterPickup/ProcessRouterPicked` and TAS's recovery-confirmed event; registry routing UNKNOWN); the inventory
  service's change-device call.
- **Issues:** new ISS-NBREC-261 to 271; 27 raised to Critical (suspected); withdrawn 208 (author), 196, 147, 195 (one
  home in service-task-to-resolution or recharge-to-isp-renewal).
- **Questions for the owner (none blocking):** a Technician's way to hand a pickup back (recommend "send back to owner",
  no charge); confirm 208's withdrawal by the author; the daily deduction notice off on the main path; the failed-pickup
  reason fixed on the app and gateway side (recommended); non-integrity CSP exits keeping service; whether the routing
  registry's subscriptions are in scope (recommend keeping them as UNKNOWN); ISS-NBREC-27 Critical while suspected;
  stop chasing a departed CSP after exit (recommended).
- **Tokens:** about 8M (readers about 3.6M; author, checker, three fixes and the cross-folder share about 2.6M; two rounds
  about 1.6M).

Terminology: v0.7

