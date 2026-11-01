# Wiom Workflow Inventory — v0.1 DRAFT

**Status:** v0.1 DRAFT — NOT LOCKED, and **nothing here is a rule.** This is the *map*: every workflow a CSP partner, customer or technician moves through, with its real states, its terminal and its gaps — built from code so that per-workflow rules have something concrete to attach to.

**Companion:** `workflow-funnel-doctrine.md` holds the CROSS-CUTTING rules (true of every flow). **Per-workflow rules attach here**, to a named slug and a named state. Full un-truncated profiles live in `workflow-inventory-profiles.json` beside this file.

**Date:** 2026-09-08 · **Lock authority:** Ashish Agrawal (Solution Design)

> **Shape RULED 8 Sep 2026.** The eleven questions in §10 were answered and every proposal in §7 disposed of — see the SITTING RECORD at the end of this file. §9's doctrine breaches remain live findings. **The document itself is still unlocked** (D-11): it locks once every ruling is applied, citations re-verified, and the diff reviewed.

## §1 How this was built

Three workflow runs, 101 agents, no human curation of the list.

1. **Discover — 8 parallel angles, each blind to the others:** task-type enums and state machines · the `docs/features/` spec set · money flows · account lifecycle and support · the analytics registry (to find which funnels are *actually* instrumented) · the customer journey from doctrine · technician · attention and escalation overlays. **126 candidates → 65 workflows** (8 rejected as surfaces).
2. **Profile — 46 agents:** all 65 profiled for entries, full state space with **server-owned vs client-derived marked per state**, terminal, funnel, spec home, attention surfaces, escalation class, gaps.
3. **Verify — 25 adversarial agents**, told to default to *false* and hunt fabricated citations. **15 entries refuted** as modes, branches or surfaces (§6).
4. **Cross-app correction — 13 workflows re-profiled (marked ↻).** See the provenance note below.

**Provenance correction (important).** The first two runs were told — wrongly, by the operator — that no customer app and no technician app existed on this machine. Both exist, and the profiling agents found and cited them anyway, which is how the error surfaced. All three repos were then read properly and the 13 affected workflows re-profiled:

| Repo | Location | Read at |
|---|---|---|
| CSP app | `csp app for review (14th Apr)/wiom-csp-app-jul28` | `origin/main` @ `151729f4` |
| Customer app (`in.wiom.chatx`) | `~/Desktop/Wiom Claude Work/zerobase-customerapp` (repo `wiom-tech/zerobase-customerapp`) | HEAD `46fda75` |
| Technician app | `~/wiom-technician-lottery-sunset` (repo `wiom-tech/Technician-App`) | branch `lottery-sunset` @ `1a3e56a` |

The re-profile changed real conclusions — see §8 F12–F14. Any claim about customer or technician workflows from before that correction should be distrusted; the ↻ rows are the corrected ones.

**Honest limits.**
- **Citation quality differs by file type.** Verifiers reported ~95% line accuracy on `.kt` files, with errors clustering in JSON and Markdown citations (off-by-one, wrong file). Treat code citations as solid and data/doc citations as approximate.
- **A repo's own docs overstate completeness** in all three apps, consistently in one direction. Where a profile sourced "what is built" from docs rather than code, it inherits that optimism — the ⚠️ markers show where.
- **Mock-as-truth** is a systemic risk: several CSP state machines were derived partly from `app/src/mock/` fixtures, which the repo itself calls "the install state machine".
- Confidence is **high only where code backs both the state list and the terminal**: **34 high · 21 medium · 10 low.**

## §2 The inventory at a glance

**65 workflows · 51 built · 38 with a reachable terminal · 24 instrumented · 15 refuted.**

**Tiers.** **PRIMARY (27)** owns an entry, a surface and a reason to exist — deserves its own rules. **SUB-FLOW (25)** is reached only from inside a primary — a section, not a document. **OVERLAY (13)** has no journey of its own — rides a host, entered by system events.

Legend — `(S)` server-owned · `(C)` client-derived · `(M)` mixed · `(?)` unknown · `†` terminal · **T** reachable terminal · **F** funnel instrumented · **REF** refuted (§6) · **↻** re-profiled against the cross-app repos.

| Slug | Name | Tier | Aud | Kind | Built | States | T | F | Conf | |
|---|---|---|---|---|---|---|---|---|---|---|
| `install-task-lifecycle` | Install task lifecycle (new connection, CSP-facing | PRI | CSP | core-task | ✓ | 25 | ✗ | ✓ | high |  |
| `netbox-recovery` | NetBox recovery (NBREC) — device recovery from a c | PRI | CSP | core-task | ✓ | 10 | ✓ | ✓ | medi |  |
| `netbox-stock-order` | NetBox stock order — request devices through to co | PRI | CSP | core-task | ✓ | 18 | ✓ | ✗ | medi |  |
| `netbox-warehouse-return` | NetBox return to Wiom (single + batch + condition  | PRI | CSP | core-task | ✓ | 12 | ✗ | ✓ | medi |  |
| `outage-flow` | OUTAGE / area incident response | PRI | CSP | core-task | ✗ | 7 | ✗ | ✗ | low | REF |
| `restore-flow` | Restore — service ticket (customer fault) resoluti | PRI | CSP  | core-task | ✓ | 14 | ✗ | ✓ | high |  |
| `shifting-flow` | SHIFTING — connection relocation request | PRI | mixe | core-task | ✓ | 9 | ✗ | ✗ | high |  |
| `carry-fee-accrual` | Carry fee accrual on idle NetBoxes | OVE | CSP | money | ✓ | 14 | ✓ | ✓ | high |  |
| `csp-wallet-withdrawal` | Wallet withdrawal to bank | PRI | CSP  | money | ✓ | 11 | ✓ | ✓ | high |  |
| `device-loss-liability` | Device loss liability and recovery reward (W3 / W4 | PRI | CSP | money | ✓ | 10 | ✗ | ✓ | medi |  |
| `earnings-cycle-payout` | Earnings cycle → net payable payout | PRI | CSP | money | ✓ | 20 | ✗ | ✗ | medi |  |
| `reconciliation-settlement` | Scheduled reconciliation settlement (W6) | PRI | CSP | money | ✓ | 8 | ✗ | ✗ | low |  |
| `sd-top-up` | Standalone security-deposit top-up (W9) | PRI | CSP | money | ✓ | 8 | ✓ | ✗ | high |  |
| `capability-intervention` | Capability Intervention (सुधार कार्यक्रम) | PRI | CSP | account-lifecycle | ✓ | 10 | ✓ | ✓ | medi |  |
| `csp-exit-journey` | CSP voluntary exit / offboarding (Exit OS S0–S6) | PRI | CSP | account-lifecycle | ✓ | 12 | ✓ | ✗ | high |  |
| `csp-login-otp` | CSP phone login (OTP session start) | PRI | CSP | account-lifecycle | ✓ | 7 | ✓ | ✓ | high |  |
| `kyc-verification` | KYC / document verification | PRI | CSP | account-lifecycle | ✗ | 2 | ✗ | ✗ | high | REF |
| `pathshala-agreement-onboarding` | Partner agreement onboarding — first-time PayG con | PRI | CSP | account-lifecycle | ✓ | 11 | ✓ | ✗ | high |  |
| `work-status-growth` | Work Status / Naya Kaam growth journey | PRI | CSP | account-lifecycle | ✓ | 14 | ✗ | ✗ | medi |  |
| `task-delegation` | Task delegation to a team member (executor assignm | PRI | mixe | overlay | ✓ | 10 | ✗ | ✓ | medi |  |
| `customer-acquisition-booking` ↻ | Customer acquisition & booking (splash → auth → pr | PRI | Cust | customer-journey workflow, single-app with a server-owned state machine behind it | ✓ | 18 | ✓ | ✗ | high |  |
| `install-security-fee-payment` ↻ | Install Security Fee Payment (₹300 NetBox deposit) | PRI | Cust | cross-app money-gate inside the installation wizard | ✓ | 13 | ✓ | ✓ | high |  |
| `lead-allocation` ↻ | Lead allocation (booking → CSP install candidate) | PRI | Cust | cross-app handoff; state-machine step on the customer side, push+feed arrival on the CSP side. Not a state machine on the CSP side. | ✓ | 5 | ✓ | ✓ | low | REF |
| `my-team-roster` ↻ | My Team — CSP technician & manager roster | PRI | CSP  | CSP-app configuration register (standing roster), not a task workflow | ✓ | 12 | ✓ | ✓ | high |  |
| `renewal-recharge-habit` ↻ | Renewal / Recharge Habit | PRI | Acti | recurring lifecycle loop with a terminal decay path; two independent rails for the same money | ✓ | 10 | ✓ | ✓ | high |  |
| `technician-job-execution` ↻ | Technician Job Execution | PRI | tech | multi-family execution workflow, single app, server-driven state | ✓ | 22 | ✓ | ✗ | medi |  |
| `welcome-internet-first-recharge` ↻ | Welcome Internet → First Recharge | PRI | Newl | doctrine-named journey stage; in code, a free customer_plans row plus one unmarked pass through the generic recharge path | ✗ | 4 | ✓ | ✗ | low | REF |
| `device-pickup-return` | NETBOX_RETURN — device collection from the custome | SUB | CSP | core-task | ✓ | 16 | ✗ | ✓ | medi |  |
| `install-execution-wizard` | On-site install execution wizard (s3–s33) | SUB | CSP  | core-task | ✓ | 18 | ✓ | ✓ | high |  |
| `netbox-swap` | NetBox swap — replace a faulty device at a live co | SUB | CSP | core-task | ✓ | 14 | ✓ | ✗ | high |  |
| `bank-account-management` | Bank account add / replace / deactivate | SUB | CSP  | money | ✓ | 14 | ✗ | ✓ | high |  |
| `bonus-qualification-window` | Bonus qualification window (half-monthly) | SUB | CSP | money | ✓ | 20 | ✓ | ✗ | high |  |
| `exit-settlement` | Exit settlement — deposit release and final wallet | PRI | CSP | money | ✓ | 13 | ✓ | ✗ | medi |  |
| `installation-payout-credit` | Installation payout credit issuance | SUB | CSP | money | ✓ | 11 | ✓ | ✗ | medi |  |
| `negative-balance-payoff` | Negative-balance liability payoff | SUB | CSP | money | ✓ | 12 | ✗ | ✗ | low | REF |
| `netbox-order-payment` | NetBox order payment (wallet debit for device orde | SUB | CSP | money | ✗ | 10 | ✗ | ✗ | medi | REF |
| `recharge-automation` | Agentic ISP recharge (AUTO_RECHARGE_FLOW) | SUB | CSP | money | ✓ | 15 | ✗ | ✗ | high |  |
| `recharge-batch-claim` | ISP recharge batch — collect, claim and release co | SUB | CSP | money | ✓ | 19 | ✗ | ✓ | high |  |
| `sd-onboarding-deposit` | Security-deposit onboarding (₹20,000 partnership d | SUB | CSP | money | ✗ | 4 | ✗ | ✗ | medi |  |
| `wallet-add-funds` | Wallet top-up (Add Funds) | SUB | CSP | money | ✓ | 7 | ✗ | ✗ | high |  |
| `wallet-to-deposit-transfer` | Wallet → security-deposit cross-ledger transfer | SUB | CSP | money | ✓ | 9 | ✓ | ✓ | medi |  |
| `id-password-login` | User-ID + password login (dark fallback path) | SUB | CSP | account-lifecycle | ✗ | 6 | ✓ | ✓ | high | REF |
| `platform-initiated-exit` | Platform-initiated exit — B1 viability / B2 integr | SUB | CSP | account-lifecycle | ✓ | 7 | ✓ | ✗ | low | REF |
| `delegated-actor-bridging` | Delegated-actor bridging (G8) — stalled-delegate n | SUB | CSP | overlay | ✗ | 4 | ✗ | ✗ | low | REF |
| `enforcement-standing-ladder` | Enforcement / account-standing ladder | SUB | CSP | overlay | ✗ | 12 | ✗ | ✗ | low |  |
| `install-decline-exit` | Install decline / exit ("काम छोड़ें") | SUB | CSP | overlay | ✓ | 10 | ✓ | ✓ | high |  |
| `swap-self-attestation-escape` | Stuck-executor escape in NetBox swap (retry → exha | SUB | CSP | overlay | ✓ | 12 | ✓ | ✗ | medi |  |
| `threshold-attention-ladder` | Threshold / deadline urgency ladder (NORMAL → URGE | SUB | CSP | overlay | ✓ | 6 | ✗ | ✗ | high |  |
| `delegated-automation` ↻ | Delegated Automation (CSP-configured standing inst | SUB | Conf | Doctrine-mandated CSP-app configuration programme — NOT BUILT in any of the three repositories | ✗ | 0 | ✓ | ✗ | low | REF |
| `execution-blocker-reporting` ↻ | Execution Blocker Reporting | SUB | tech | exit / send-back sub-flow attached to technician-job-execution; partially built (NetBox pickup only) | ✓ | 5 | ✓ | ✗ | high | REF |
| `install-slot-scheduling` ↻ | Install slot scheduling (CSP proposes, customer co | SUB | CSP  | two-actor cross-app handshake with a server-owned state machine on each side and a client-rendered deadline on the CSP side | ✓ | 11 | ✓ | ✓ | medi |  |
| `serviceability-waitlist` ↻ | Serviceability waitlist (not a distinct workflow — | SUB | Cust | NOT a distinct workflow — a branch of customer-acquisition-booking, plus a Phase-3 doctrine capability that is unbuilt | ✗ | 4 | ✗ | ✗ | medi | REF |
| `technician-work-delivery` ↻ | Technician Work Delivery | SUB | tech | delivery mode / entry channel of technician-job-execution — not a distinct workflow | ✗ | 6 | ✗ | ✗ | high | REF |
| `liability-dispute` | Liability dispute / correction (W10) | OVE | CSP | money | ✓ | 5 | ✓ | ✗ | medi |  |
| `post-login-permission-gauntlet` | Device permission gauntlet (cold-start, five steps | OVE | CSP | account-lifecycle | ✓ | 8 | ✓ | ✗ | high |  |
| `app-update-gate` | App update gate (in-app APK download and install) | OVE | CSP | support | ✓ | 8 | ✓ | ✗ | high |  |
| `attention-ack` | Unseen-update attention acknowledgement | OVE | CSP | overlay | ✓ | 10 | ✓ | ✗ | medi |  |
| `bell-inbox` | Bell — cross-surface attention inbox | OVE | CSP | overlay | ✓ | 10 | ✓ | ✗ | high |  |
| `dues-escalation-w7` | Risk-triggered dues escalation (W7) | OVE | CSP | overlay | ✗ | 5 | ✗ | ✗ | high | REF |
| `es-escalation-ladder` | ES0–ES5 escalation ladder (per policy class) | OVE | CSP | overlay | ✗ | 7 | ✗ | ✗ | low | REF |
| `fpn-overlay` | Full-page push notification (FPN) interrupt | OVE | CSP | overlay | ✓ | 14 | ✓ | ✓ | high |  |
| `quality-compliance-ladder` | Quality compliance & recovery ladder (P15 correcti | OVE | CSP | overlay | ✓ | 12 | ✗ | ✓ | medi |  |
| `restore-escalation-ladder` | Complaint escalation / authority transfer (Tier 0/ | OVE | CSP | overlay | ✓ | 7 | ✓ | ✗ | high |  |
| `wallet-posture-ladder` | Wallet posture ladder (ACTIVE → HOLD → FROZEN → SE | OVE | CSP | overlay | ✓ | 10 | ✓ | ✗ | high |  |
| `belief-break` ↻ | Belief Break (inform → mandatory quiz interrupt) | OVE | CSP  | Interrupt / attention workflow (Tier-3 surface of the Unified Attention Framework, Lifetime class A — 'Belief Break — once, with mandatory verification', UAF v1.5:113) | ✗ | 8 | ✓ | ✗ | high |  |

## §3 PRIMARY workflows (27)

*Each owns an entry, a surface and a reason to exist. Per-workflow rules attach here.*

### `exit-settlement` — Exit settlement — deposit release and final wallet tail (W8)
**Parent: `—` · CSP · built yes · confidence medium · funnel **none****

"I am leaving — what do I get back, and when is my money actually finished?" — the one moment in a CSP's whole tenure when security-deposit money flows back to their bank, and the wallet closes on a final clean / still…

**States (13).** `wallet.state = ACTIVE`(S) · `wallet.state = SETTLING`(S) · `wallet.state = CLOSED`(S†) · `exit_financial_status = CLEAN`(S†) · `exit_financial_status = RESIDUAL_DUE`(S†) · `exit_financial_status = WRITTEN_OFF`(S†) · `exit_financial_status = null`(S†) · `exit_financial_status = <unrecognise`(M†) · `deposit entry cash_status = PENDING_`(S) · `DepositEntryType.SETTLEMENT_RELEASE`(S†) · `WalletEntryType.EXIT_TRANCHE_1_PAYOU`(S) · `ExitStatusData.finalStatus (S6 only)`(S†) · `netbox_exit_settlement screen state`(C)
**Terminal.** The workflow genuinely terminates — on the WALLET side. EXIT_COMPLETED flips wallet.state to CLOSED, the surface contract asserts CLOSED as the terminal read-only end state with no auto-dismiss, and…
**Gaps.** THE ITEMISED MONEY SCREEN IS UNREACHABLE AND STATELESS. netbox_exit_settlement is registered (NetBoxNavGraph.kt:250) bu… · TWO DISCONNECTED EXIT-MONEY SURFACES. The Exit OS status screen (S0–S6, final_status) and the netbox W8 settlement scre… · GAP-W-02 IS LIVE: when the backend omits exit_financial_status, the CLOSED wallet shows no money verdict at all (Wallet… · PC-UX-01 IS AN UNRESOLVED S1 BLOCKER on the locked wallet spec: the label keys wallet.exit.clean / residualDue / writte…

_Verified: 3 correction(s), 3 missed._

### `install-task-lifecycle` — Install task lifecycle (new connection, CSP-facing)
**CSP · core-task · built yes · confidence high**

"A new connection came to me — I get a date agreed with the customer, decide whether I or a teammate goes, do the setup at the house, and get it confirmed so I'm paid."

**Wire.** task_family / task_type = "INSTALL" on the A1 /home/tasks feed and GET /home/tasks/{id}/detail; renderer dispatch `when (task.taskFamily) { "INSTALL" -> InstallDrilldownContent(...) }` (feature/home/.../ui/TaskDrilldownScreen.kt:540-542)…
**Entries.** **Home task-feed card (task_type INSTALL)** (Server returns the candidate in the /home/tasks feed; the CSP ta…) · **FPN full-page overlay (rohit_new_install / ES_INSTALL_…** (New-install lead assignment push arrives; WiomFirebaseMessagingS…) · **CleverTap push → page_name INSTALL_TASK_DRILLDOWN** (A CT push carrying page_name=INSTALL_TASK_DRILLDOWN + execution_…) · **Deep link /task/install/{taskId}** (An external or in-app link of the form /task/install/{taskId} re…) · **Resume into the install wizard from the drilldown CTA** (Re-entry mid-job: the drilldown's primary CTA opens the 33-scree…)
**States (25).** `AWAITING_SLOT_PROPOSAL`(S) · `AWAITING_CUSTOMER_SLOT_CONFIRMATION`(S) · `AWAITING_CUSTOMER_SELECTION`(S) · `AWAITING_TECHNICIAN_ASSIGNMENT`(S) · `TECHNICIAN_ASSIGNED`(S) · `ARRIVED_AT_SITE`(S) · `SLOT_CONFIRMED`(S) · `SCHEDULED`(S) · `NEEDS_RESCHEDULING`(S) · `SCHEDULING_FAILED`(S) · `IN_PROGRESS`(M) · `INSTALLATION_IN_PROGRESS_PRE_FEE`(S) · `FEE_COLLECTION_PENDING`(S) · `INSTALLATION_IN_PROGRESS_POST_FEE`(S) · `AWAITING_CUSTOMER_OTP`(S) · `RATING_PENDING`(S) · `INSTALL_SUBMITTED`(S) · `DELEGATED_NOT_STARTED`(S) · `DELEGATED_IN_PROGRESS`(S) · `DELEGATED_OVERDUE`(S) · `VERIFICATION_PENDING`(S) · `RESOLVED`(S†) · `INSTALLATION_REPORTED_FAILED`(S†) · `UNKNOWN (client sentinel)`(C) · `IN_PROGRESS_POST_FEE (undeclared wir`(?)
**Terminal.** Two code-backed terminals, plus a disputed third. (1) SUCCESS — server sets current_state=RESOLVED; the drilldown shows the positive completion banner, the card does NOT auto-dismiss, and it is removed from the feed only when the CSP opens and then exits the drilldown (HomeViewModel.kt:2987-2990 re…
**Funnel.** instrumented — install_candidate_opened, slot_proposed, technician_assigned, arrival_marked, payg_acknowledged, selfie_submitted, aadhaar_submitted, payment_checklist_confirmed, power_up_timer_s…
**Spec home.** docs/features/install-flow/Install_Flow_Visual_Spec_v1.5.1.md — the CSP-facing drilldown spec (assignment → scheduling → dispatch → delegation → work module → verificati… · **Escalation class.** Install policy class. It is one of the four declared policy classes (Install · Complaint · Recovery · Renewal…
**Cross-cutting rules touching it.** `ST-21`, `ES-09`, `AT-16`, `GT-41`, `GT-44`, `WF-36`, `WF-41`, `ES-16`
**Gaps.** NO SURFACE CONTRACT. Install is the largest CSP workflow in the app and has no sc_*.md / surface-contract.md on origin/main, while Home, Restore, Net… · SPEC LAGS CODE ON STATE COUNT. The v1.5.1 drilldown spec enumerates ~13 banner variants and does not name AWAITING_CUSTOMER_SLOT_CONFIRMATION, AWAITI… · UNENUMERATED WIRE STATE. "IN_PROGRESS_POST_FEE" is handled as a live string in TaskDrilldownScreen.kt:576 and InstallationViewModelNew.kt:995 but is… · INSTALLATION_REPORTED_FAILED HAS NO CLIENT DISMISSAL. It is treated as terminal for exit availability (CachingTaskRepository.kt:1447-1455) but is mis… · P74 TIMEOUT HAS NO TERMINAL AND NO OVERDUE STATE. The countdown silently disappears at zero (TaskCard.kt:299-302) with no OVERDUE render and no visib…

> ⚠️ **5 corrections, 4 missed on adversarial re-read — profile still shaky.** FALSE: 'AWAITING_SLOT_PROPOSAL … Only state where the exit link is inline Tertiary rather than in the overflow menu.' The tertiary allowlist holds NINE states — feature/home/src/main/java/c…

### `netbox-recovery` — NetBox recovery (NBREC) — device recovery from a churned customer
**CSP · core-task · built yes · confidence medium**

"वो राउटर वापस लाना है" — the CSP gets the Wiom device back from a customer who has left, proves it with a scan or two photos, and gets paid the recovery commission.

**Wire.** task_family="NETBOX_PICKUP" (NBREC rides this family); wire field `state` (PENDING_PICKUP → IN_PROGRESS → PROOF_SUBMITTED → VERIFICATION_PENDING → COMPLETED/CANCELLED/FAILED) + `reason_code` (PICKUP_ACKNOWLEDGED / VERIFICATION_REJECTED_RET…
**Entries.** **Home task-feed card (individual, one card per device)…** (NBREC candidate created from the ACS DEVICE_ENTERED_CUSTOMER_REC…) · **NBREC group card on Home → nbrec_list screen (list of…** (More than one NETBOX_PICKUP task in the feed; tap the grouped ro…) · **Deep link /task/netbox-recovery/{taskId}** (External URL / notification payload resolving to page NETBOX_REC…) · **Connections drilldown → pending_deactivation row → NBR…** (CSP taps a pending-deactivation connection row; app calls GET /n…) · **NetBox module → Device detail → "पिकअप टिकट देखें"** (A custodied device carries pickupTicketId; opens taskDrilldown(t…)
**States (10).** `PENDING_PICKUP`(S) · `IN_PROGRESS + reason_code=PICKUP_ACK`(M) · `PROOF_SUBMITTED`(M) · `VERIFICATION_PENDING`(S) · `IN_PROGRESS + reason_code=VERIFICATI`(S) · `DELEGATED_NOT_STARTED / DELEGATED_IN`(S) · `COMPLETED (wire: RESOLVED / reason_c`(S†) · `CANCELLED`(S†) · `FAILED`(S†) · `OCR scan client sub-states (Ready / `(C)
**Terminal.** Terminal is server-owned and ACS-authoritative, not verification-authoritative. Success ends only on DEVICE_RECOVERY_CONFIRMED from csp-asset-custody-service (ACS §4.4 T_REC_2) → COMPLETED; the v1.5 amendment explicitly demoted the verification-APPROVED callback to "advisory only" and it may arrive…
**Funnel.** instrumented — pickup_candidate_opened / nbrec_candidate_opened — HomeViewModel.kt:2480-2495 (entry_source=home_card) and :2386-2400 (re-fired per screen with a `screen` prop for the drop-off cu…
**Spec home.** docs/features/pickup-module/sc_netbox_recovery.md — surface contract v0.1 DRAFT (10 surfaces S01–S10, 6 endpoints P1–P6, field-level mapping table, GAP/DECISION markers)… · **Escalation class.** Recovery class. The Escalation Policy Spec v0.2 lists Install · Complaint · Recovery · Renewal as the four po…
**Cross-cutting rules touching it.** `GT-44 — names NBREC's 120h/168h explicitly as one of the shipped time budgets any locked escalation curve must derive from or deliberately supersede (DRAFT)`, `WF-36 — names "NBREC FAILED/CANCELLED" as a case where a task leaves the CSP's control: requires card-state truth + one bell closure record + a read-only terminal task view (E0.11). Directly unmet here — report-unable removes the card locally (HomeViewModel.kt:2112) with no bell record and no terminal view to land on (DRAFT)`, `RD-01 — state-driven renderer law; names the client-side NetBox 48h ladder as a violation to move server-side. NBREC is largely compliant (threshold_state and accent_type are server-sent and never re-derived) but the optimistic morphs that are deliberately *kept* on API failure (HomeViewModel.kt:1956-1960) are client-decided state (DRAFT)`, `WF-41 — renderer-not-screen; explicitly rejects `NetboxScreen.kt`-shaped per-type screens. NBREC's OCR/photo wizards are Tier-3 dedicated screens (guided multi-step recovery), which the rule's own tier table permits (PROCESS-GATE)`, `FN-20 — cross-session funnel joins via deep link require a server-issued key echoed in the response; the /task/netbox-recovery/{taskId} re-entry leg has no such contracted key today (PRECEDENT)`, `FN-23 / FN-24 — measurement framing for escalation and funnel metrics; bind once a Recovery ladder is written`, `GT-10 — instrument-before-ship: every funnel leg defined in the spec before it ships. Directly unmet — the CANCELLED (report-unable) leg shipped with a declared-but-never-fired event (PROCESS-GATE)`, `Open thread (not a rule): workflow-funnel-doctrine.md:411 records that the CSP funnels including "NetBox pickup/return" have no stage list or success-event spine in any source read, and asks whether each needs one or inherits from its Surface Contract`
**Gaps.** THE BIG ONE — the NBREC drilldown renderer is DORMANT on origin/main. NbrecDrilldownContent (all eight S02–S06 surfaces, the acknowledge CTA, the rep… · DOC/CODE CONFLICT confirmed: docs/features/pickup-module/sc_netbox_recovery.md line 7 still says "`feature/netbox_recovery/` (proposed — feature not… · No spec for the shipped OCR fast-path. The ES PRD and the nav graph both reference VS v1.1 §4.12 S11 / §4.13 S12, but no v1.1 visual spec exists in d… · Funnel hole on the CANCELLED leg: recovery_unable_reported is declared (AnalyticsTracker.kt:77) but never fired; onNbrecReportUnable (HomeViewModel.k… · Funnel event-name split: live NBREC cards carry taskFamily="NETBOX_PICKUP" and therefore fire pickup_candidate_opened, while the purpose-built nbrec_…

_Verified: 4 correction(s), 4 missed._

### `netbox-stock-order` — NetBox stock order — request devices through to confirmed receipt
**CSP · core-task · built yes · confidence medium**

"I need more NetBoxes to install — order them, watch them come, and tell Wiom they arrived so the stock is mine to deploy."

**Wire.** Order placement: POST /netbox/request-devices {quantity, idempotency_token} → {request_id, state, quantity_requested, requested_at} (core/network/.../NetBoxApiService.kt:41-42, 94-98, 389-395). Order read: GET /netbox/home → order_banner{v…
**Entries.** **NetBox Home → ⋮ bottom sheet → "नया ऑर्डर करें" → Requ…** (CSP taps the request-new tile/sheet entry; suppressed entirely w…) · **Home dashboard → काम की स्थिति / Exposure drilldown →…** (Server-offered capacity (GET /netbox/capacity-offer) shows order…) · **NetBox Home order-tracker card at stage 3 → "डिलीवरी क…** (Tracker stage reaches 3 (server DELIVERED, or DISPATCHED with co…) · **Home dashboard PendingConfirmationBanner (48-hour coun…** (OrderTrackerPrefs.pending_reminder_started_at is non-null. NO PR…) · **Home dashboard PendingConfirmationBlockerDialog (non-d…** (OrderTrackerPrefs.blocker_active = true. NO PRODUCTION WRITER…)
**States (18).** `REQUESTED`(S) · `PLACED`(?) · `APPROVED`(S) · `CONFIRMED`(?) · `DISPATCHED`(S) · `logistic_tracking_status: PICKED_UP `(S) · `DELIVERED`(S) · `REJECTED`(S†) · `COMPLETED`(S†) · `CONFIRMED_RECEIPT`(?†) · `CANCELLED`(?†) · `order_banner.visible = false / eligi`(S†) · `confirm_receipt_unlocked (boolean ga`(S) · `tracker stage 0/1/2/3 (Ordered · Pac`(C) · `pending_reminder_started_at (48-hour`(C) · `blocker_active (post-48h hard blocke`(C) · `auto_confirmed_dialog (lot auto-conf`(C†) · `device.state = PENDING_CSP_RECEIPT`(S)
**Terminal.** Happy path: the CSP taps the acknowledge row on netbox_delivery_confirm → POST /netbox/confirm-receipt → server returns order_state = COMPLETED → the app plays the fill animation, routes to netbox_delivery_confirmed, and clears the local tracker (which also clears the reminder, blocker and auto-con…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/netbox-module/NetBox_Visual_Spec_v2.2_FROZEN.md — partial and STALE for this workflow. §1.2 Order Banner (:196-200) specifies a blue state.info SystemBanne… · **Escalation class.** None. This workflow rolls up to no policy class. ESCALATION_POLICY_SPEC_v0.2_DRAFT.md:48 enumerates the rende…
**Cross-cutting rules touching it.** `WF-41`, `RD-01`, `GT-44`
**Gaps.** NO FUNNEL. One event (netbox_order_placed, AnalyticsTracker.kt:137 / NetBoxViewModel.kt:799) covers placement only, and it carries no request_id — so… · The Home-drilldown ordering path is completely untracked — HomeViewModel.placeNetboxOrder (:131-158) calls submitRequest directly and never fires net… · The 48-hour reminder, the hard blocker and the auto-confirmed dialog have NO production trigger. The only writers of pending_reminder_started_at, blo… · The 48-hour window is client-invented and contradicts the server. PendingConfirmationBanner.kt:49 hardcodes 48h and computes the countdown off System… · The blocker never arms itself. Nothing watches the countdown reaching zero and flips blocker_active — it is an independent flag (OrderTrackerPrefs.kt…

> ⚠️ **5 corrections, 3 missed on adversarial re-read — profile still shaky.** THE LEAD ENTRY IS DEAD. Entry #1 ('NetBox Home → ⋮ bottom sheet → नया ऑर्डर करें → RequestNewSheet quantity stepper → submit', cited to NetBoxHomeScreen.kt:144-153, :193) cannot be reached…

### `netbox-warehouse-return` — NetBox return to Wiom (single + batch + condition report)
**CSP · core-task · built yes · confidence medium**

"ये नेट बॉक्स मेरे पास पड़े हैं और रोज़ पैसे कट रहे हैं — इन्हें व्योम को वापस भेज दो" — the CSP hands idle/custodied stock back to Wiom to stop the carry-fee bleed, and gets back a promise ("रिक्वेस्ट भेज दिया गया · 3 दिन में पिकअप हो जाएगा"), not a confirma…

**Wire.** Device-lifecycle workflow keyed on NetBoxDevice.stateRaw + allowedActions, NOT on a task-family string. Live wire surface: POST netbox/initiate-return (single) and POST netbox/batch-return (batch), both with idempotencyToken; POST netbox/r…
**Entries.** **Drawer → "NetBox / Devices" → NetBox Home V2 → "एक से…** (CSP self-initiated; no attention device pushes them here) · **Device Detail → "वापस करें" primary CTA → return botto…** (device.allowedActions contains RETURN or INITIATE_RETURN and sta…) · **Carry Fee Detail → device row tap → Device Detail → re…** (CSP taps the carry-fee strip on NetBox Home to answer "कहाँ कट र…) · **Inventory (मेरे पास bucket / search) → device row → De…** (CSP auditing stock) · **Home feed batch block card with taskFamily == "NETBOX_…** (server emits a batch block with that family in /home/feed)
**States (12).** `CUSTODIED`(S) · `IDLE`(S) · `DEPLOYED`(S) · `RETRIEVAL_PENDING`(M) · `RETURNED`(S†) · `DAMAGED`(S) · `LOST`(S) · `WRITTEN_OFF`(S†) · `PENDING_CSP_RECEIPT`(S) · `CUSTOMER_RECOVERY_PENDING / RECOVERY`(S) · `RETURN_INITIATED`(?) · `UI action states (client-only): Idle`(C)
**Terminal.** DISPUTED / split. The device-lifecycle terminal is RETURNED — server-owned, entered by a Wiom warehouse-receipt event that has no app surface, no client transition, and no analytics event (evidence: mocks/netbox/device_returned.json timeline "Device received by Wiom"; RealNetBoxRepository.kt:422; D…
**Funnel.** instrumented — screen_viewed, sheet_opened, device_return_initiated, device_return_submitted, condition_report_submitted
**Spec home.** docs/features/netbox-module/NetBox_Visual_Spec_v2.2_FROZEN.md — the module spec, but §3–8 is a DANGLING REFERENCE: lines 561-564 say "All unchanged from v1.2 LOCKED §3–§… · **Escalation class.** None. NETBOX_RETURN appears in the escalation spec's wire pull as a rendered task family and a batch family (…
**Cross-cutting rules touching it.** `RD-01 — names NetBox explicitly ("the client-side NetBox 48h ladder" cited as a violation of the state-driven renderer law). This workflow breaks it twice over: hard-coded RETRIEVAL_PENDING (NetBoxViewModel.kt:621, :1257) and the client-side MIN_BATCH_SIZE = 3 (BatchSelectScreen.kt:71). Status DRAFT, and workflow-funnel-doctrine.md:184 explains the row is held at DRAFT precisely because of the NetBox example.`, `WF-41 — names NetBox explicitly ("NetboxScreen.kt" listed as the rejected per-type-screen anti-pattern; renderer, not screen). PROCESS-GATE. The NetBox module is a dedicated Tier 3 screen set, so the exemption question is live for this workflow.`, `GT-44 — names NetBox explicitly (48h NetBox among the shipped time budgets any locked curve must derive from or supersede). DRAFT. Relevant if a return-side deadline is ever specified.`, `ST-30 — does not name NetBox but is the rule this workflow most directly violates: "After a task action the resulting state comes from the server's action response (new_state); the client never computes the post-action state." NetBoxViewModel.kt:618-624 computes it; NetBoxModels.kt:165 shows new_state is parsed and discarded. DRAFT.`, `ST-05 — every modeled state must be one the server contract can actually emit. RETURN_INITIATED (batch_return.json:5) is emitted but not modeled; RETRIEVAL_PENDING is modeled client-side without checking what was emitted. ADVISORY.`, `OT-04 — DTO @SerialName must match verified wire output, not the spec. The RETURN_INITIATED vs RETRIEVAL_PENDING divergence is exactly this check's failure mode. PROCESS-GATE.`, `RD-05 — server-owned order and composition of lists; relevant to the batch selection list and the action window (VS invariant #4 "Server decides membership and order"). ADVISORY.`, `RD-06 — offline-first render path; the return submit is guarded by an offlineGuard toast rather than a cached-state path (NetBoxViewModel.kt:609, :656, :738). ADVISORY.`
**Gaps.** Spec home is a dead link. NetBox_Visual_Spec_v2.2_FROZEN.md:561-564 defers all three return surfaces to "v1.2 LOCKED §3–§8", and v1.2 is absent from… · Spec-vs-code drift, four confirmed breaks: (1) Surfaces 3 and 5 are no longer full screens — they are bottom sheets on Device Detail (DeviceDetailScr… · Client owns a state the server owns. NetBoxViewModel.kt:618-624 and :1250-1262 hard-code newState = "RETRIEVAL_PENDING" and write it to an in-memory… · Wire-truth mismatch on the batch path. The batch mock returns new_state "RETURN_INITIATED" (mocks/netbox/batch_return.json:5), a string that appears… · The live batch entry has no funnel event. executeBatchReturn (NetBoxViewModel.kt:655-694) and retryBatchSubset (:702-725) fire nothing. Since the sin…

_Verified: 3 correction(s), 3 missed._

### `outage-flow` — OUTAGE / area incident response
**CSP · core-task · built **NO** · confidence low**

"Many of my connections in this area are down at once — one problem, not twelve — so tell me what broke, how many of mine it hits, and whether anyone is on it, instead of making me work twelve separate tickets." Nothing in the shipped app delivers this: the C…

**Wire.** Three separate, unjoined wire identities exist, none of them live: (1) task_family = "OUTAGE" — sixth value of the INV-H-20 enum, declared in TaskDetail.kt:12 and docs/features/home-shell/sc_home.md:569, label task.type.outage (app/src/mai…
**Entries.** **Feed incident block card (the intended primary entry)…** (Server returns a non-empty incidents[] in GET /home/feed; client…) · **Feed task card with task_family = OUTAGE** (TAS emits a queue card whose task_family is the sixth enum value…) · **Home banner — ACTIVE_OUTAGE_MAJOR (P3, non-dismissible…** (queue_projection.outage_affected_count > 10 (MAJOR) or > 0 && ≤…) · **Reason chip on another family's card (the ONLY outage…** (Server attaches an outage-flavoured reason key to an INSTALL or…) · **Restore drilldown incident context (declared, never su…** (Would arrive on a RESTORE candidate as incident_affected_count /…)
**States (7).** `(no OUTAGE lifecycle state enum exis`(?) · `IncidentBlock.primary_class ∈ SERVIC`(S) · `Label-implied incident lifecycle: OP`(?) · `Mock-only incident dispositions: 'op`(C) · `Banner ACTIVE_OUTAGE_MAJOR (affected`(S) · `Banner ACTIVE_OUTAGE_MINOR (affected`(M) · `Acknowledge (A5 attention-ack) — NOT`(S)
**Terminal.** MISSING AND DISPUTED — this workflow has no terminal the app can observe, and two documents disagree about who owns the one that exists. (a) The only written terminal is banner-level and source-system-owned: ACTIVE_OUTAGE_MAJOR clears when 'Outage resolves' (docs/Banner_System_Spec_v1_1_LOCKED.md:2…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/outage-flow/FEATURE_STATUS.md — the feature's own folder holds ONE file, a placeholder front-matter block and a single line: feature: PLACEHOLDER / current… · **Escalation class.** NONE ASSIGNED — and that is itself the finding. The Escalation Policy Spec v0.2's §3 'Task classes (wire trut…
**Cross-cutting rules touching it.** `ST-06 — every state of a flow including waits, OUTAGES and errors must answer what is happening / what happens next / what you must do, with what changed, why and since when, told proactively; 'Communicate an outage rather than hide it. Show an honest ETA over a false any-minute-now.' BINDING, journey-agent lane (workflow-funnel-doctrine.md:132). This is the only doctrine rule that names outage as a first-class subject, and the shipped app fails every clause of it: no ETA field exists on IncidentBlock (HomeApiService.kt:792-799), no 'since when', and the CSP is told nothing proactively because there is no push or bell row.`, `ST-14 — permanent-guidance / non-dismissible banners including MAJOR OUTAGES are visible exactly while the source state is true, with no dismiss control, no manual clear path, and clear automatically and silently on source-state change with no completion celebration. LOCKED, attention-agent lane (workflow-funnel-doctrine.md:249), citing Banner_System_Spec_v1_1_LOCKED.md §6.1 line 205 directly. This is the rule that supplies what little terminal semantics the workflow has, and it is a banner rule, not a task rule.`, `(Only these two rule IDs name this workflow explicitly. `grep -inE 'outage|incident'` over /Users/wiom/.claude/skills/wiom-design-ux/workflow-funnel-doctrine.md returns lines 132 and 249 and nothing else; `grep -inE 'task_family|OUTAGE|family enum'` returns the same two. Cross-cutting rules that WOULD bind it once built but do not name it — FN-01 measurement ownership (:199), FN-05 dual-tracker property contracts (:201), FN-19 an analytics event is not a control signal (:86) — are listed here as context, not as matches.)`
**Gaps.** NO SPEC. docs/features/outage-flow/ contains exactly one file, FEATURE_STATUS.md, reading PLACEHOLDER / not started / Awaiting spec / code_path TBD /… · NO FUNNEL, AND NO PLACE TO PUT ONE. Zero analytics constants mention outage or incident across all nine analytics files; no OUTAGE Module constant (A… · NO STATE SPACE. No OUTAGE current_state values are enumerated in any spec, DTO or renderer. IncidentBlock carries no status field at all (HomeApiServ… · NO TERMINAL THE APP CAN SEE. The single written terminal ('Outage resolves', Banner_System_Spec_v1_1_LOCKED.md:200) lives on the banner, is owned ent… · DEAD CTA — BOTH ENDS. The incident block's only CTA does nothing (HomeScreen.kt:488, '/* GAP G-13: DRILLDOWN_REQUIRED — wired when incidents ship */'…

> ⚠️ **REFUTED — not a distinct workflow.** wire_identity: 'task_family = "OUTAGE" — sixth value of the INV-H-20 enum, declared in TaskDetail.kt:12'. It is not declared anywhere — core/model/src/main/java/com/wiom/csp/core/model/Task…

### `restore-flow` — Restore — service ticket (customer fault) resolution
**CSP (partner) — sole actor in the app. The customer appears only as the confirming party in the proof step (Restore_Flow_Visual_Spec_v1.1.md:384) and the technician only as a delegation target (no technician app surface on this machine). · core-task · built yes · confidence high**

"ग्राहक का नेट बंद है — मैं अभी जाकर ठीक करूँ या टीम को भेजूँ, और साबित करूँ कि ठीक हो गया": the CSP takes a customer-raised connection fault, does or delegates the repair, and gets the system/customer to confirm the fix so the ticket closes and his SLA is in…

**Wire.** taskFamily = "RESTORE" on the home feed (RestoreViewModel.kt:69; TaskDrilldownScreen.kt:176,743). Backend truth is CandidateState (7 values) on CandidateResponse.state, remapped to a 14-value app RestoreState by RestoreModels.kt:28-49. Det…
**Entries.** **Home task feed card (primary entry)** (Backend emits a RESTORE candidate in PENDING_ACCEPTANCE (ReasonC…) · **Deep link /task/service/{taskId}** (Any wiom-host link (bell item, SMS, ops link) whose path is /tas…) · **CleverTap push tapped from the tray → page_name routing** (CT payload carries page_name=RESTORE_TASK_DRILLDOWN + execution_…) · **Plain FCM task push (TASK_NEW / TASK_UPDATE / ESCALATI…** (Server sends a non-FPN data push with type + task_id; app refres…) · **NOT an FPN full-screen entry** (Restore has no full-screen assignment overlay — FpnPayload.Type…)
**States (14).** `PENDING_ACCEPTANCE (VS name RESPOND_`(S) · `ACCEPTED`(S) · `WORKING (backend IN_PROGRESS)`(S) · `ASSIGNED_TECHNICIAN`(S) · `ESCALATED_CSP_ACTIVE`(M) · `ESCALATED_PLATFORM_TAKEOVER`(M) · `VERIFICATION_PENDING (backend AWAITI`(S) · `CUSTOMER_DENIED`(M) · `RESOLVED`(S†) · `RECLASSIFIED`(M†) · `DELEGATED_NOT_STARTED`(M) · `DELEGATED_IN_PROGRESS`(M) · `DELEGATED_OVERDUE`(M) · `RESPOND_NOW (legacy alias)`(C)
**Terminal.** Split between backend truth and CSP-visible truth, and partly disputed. (1) Backend: COMPLETED and CANCELLED are the only terminal CandidateStates — writes to them are rejected 409 TERMINAL_STATE_WRITE and they carry isCspActionable=false with empty allowedActions (docs/features/restore-flow/sc_res…
**Funnel.** instrumented — restore_candidate_opened, technician_assigned, call_initiated, overflow_menu_opened, overflow_menu_item_selected
**Spec home.** docs/features/restore-flow/sc_restore_v2.md — Surface Contract v2.0 (authoritative wire contract: endpoints, actions, state machine transitions §1.3, 59 label keys §2, i… · **Escalation class.** Complaint policy class (Policy Spec v0.1 §3 classes: Install · Complaint · Recovery · Renewal; restore render…
**Cross-cutting rules touching it.** `WF-09 (no dead ends — cites the restore DELEGATED_OVERDUE no-recall-CTA dead end)`, `WF-14 (Technician Positioning v1.2 — install/restore delegation changes execution, never accountability; no Wiom-originated push to the technician)`, `WF-41 (generic task renderer — RestoreScreen.kt is a named rejection case)`, `ST-24 (unknown backend states must render as visible UNKNOWN — cites RestoreState.fromString mapping unknowns to VERIFICATION_PENDING; E0.9)`, `AT-17 (G7 quiet hours 9AM-9PM — New Restore, customer denial and delegated SLA breach are the Priority-1 bypass list)`, `AT-20 (one push per escalation step, no repeat — the single sanctioned T-15 repeat belongs to the restore/service SLA row alone)`, `ES-10 (CSP-initiated escalation is doctrine-positive — give ESCALATE_ISSUE its button in the restore drilldown)`, `ES-16 (the shipped Install_and_Service_communication.xlsx Service-journey state→message matrix is the baseline; contradicting a live row is CM-MATRIX)`
**Gaps.** NO FUNNEL SPINE. The resolution arc is dark: no event fires for accept, start-work, proof-step, diagnose, resolve/SUBMIT_RESOLUTION, verification out… · PUSH DELIVERY IS UNMEASURED. Restore pushes take the non-FPN path (WiomFirebaseMessagingService.kt:443-470), which tracks nothing; fpn_delivered / fp… · STATE-SPACE CONTRACT MISMATCH. The Surface Contract says one backend CandidateState fans out to several app RestoreStates by reasonCode / threshold /… · SILENT UNKNOWN LAUNDERING. RestoreModels.kt:49 maps every unrecognised state to VERIFICATION_PENDING — a state whose whole meaning is 'Wiom is checki… · DEAD ESCALATION SKELETON. EscalationBadge.kt:31 has no caller; escalation_tier is parsed (RestoreApiService.kt:248) and rendered only for SHIFTING (S…

> ⚠️ **8 corrections, 7 missed on adversarial re-read — profile still shaky.** APP STATE ENUM has 14 values, not the 11 the surface contract claims: PENDING_ACCEPTANCE, ACCEPTED, WORKING, ASSIGNED_TECHNICIAN, ESCALATED_CSP_ACTIVE, ESCALATED_PLATFORM_TAKEOVER, VERIFICA…

### `shifting-flow` — SHIFTING — connection relocation request
**mixed · core-task · built yes · confidence high**

"Customer wants the connection moved — either to another room or to a new address. I go, move it, and mark it done; if it can't be done I say why."

**Wire.** task_type (wire) / task_family (SC v3.0 name) = "SHIFTING" — core/network/.../HomeApiService.kt:717-718; shifting_details.secondary_subtype ∈ {WITHIN_PREMISES, NEW_PREMISES} — HomeApiService.kt:1094-1110, TaskDetail.kt:226-235, CachingTask…
**Entries.** **Home task-feed card (the ONLY real entry)** (Server emits a feed card with task_type="SHIFTING"; CSP taps the…) · **Drilldown render + routing by family** (TaskDrilldownScreen switches on task.taskFamily == "SHIFTING" →…) · **In-app attention badge on the card (unseen_count / lat…** (Server bumps shifting_details.latest_attention_version; card sho…) · **Overflow (3-dot) menu completion path when a team memb…** (Non-self executor assigned + task still CSP-actionable → primary…) · **Debug/mock entry (non-production)** (Home Debug Panel scenario "SHIFTING → Shifting Feed" serves feed…)
**States (9).** `OPEN`(S) · `PENDING_VERIFICATION`(S) · `RESOLVED`(S†) · `ESCALATED`(S) · `CLOSED`(S†) · `UNRESOLVABLE`(S†) · `UNKNOWN`(C) · `ASSIGNED_TECHNICIAN (delegated)`(M) · `isDeclined (transient)`(C)
**Terminal.** Two CSP-side terminals and one that is disputed. (1) SUBMIT_RESOLUTION — POST /home/tasks/{id}/actions/submit-resolution with {"action_id":"SUBMIT_RESOLUTION"}; on success the client shows toast.resolve_submitted, calls repository.removeTask(cardId) and dismisses the drilldown — the card vanishes f…
**Funnel.** **none — uninstrumented**
**Spec home.** none — no spec. `git ls-tree origin/main -- docs/features/` has no shifting-flow directory, no FEATURE_STATUS.md, no surface contract and no visual spec; `git grep -li s… · **Escalation class.** none declared. SHIFTING does not roll up to any of Install / Complaint / Recovery / Renewal — the four classe…
**Cross-cutting rules touching it.** `NONE name it. grep -n -i "shifting|relocat|SHIFT" over /Users/wiom/.claude/skills/wiom-design-ux/workflow-funnel-doctrine.md (586 lines) returns zero hits — no doctrine rule mentions this workflow, unlike renewal/install/NetBox which are named repeatedly. That is itself the finding.`, `Generic rules that clearly bind it but do not name it (listed for the spine, flagged as non-explicit): WF-09 (no dead ends; explicitly governs the not-serviceable branch and dead deep-links) — doctrine line 91`, `WF-36 (nothing disappears silently: card-state truth + one bell closure record + a read-only terminal view when a task leaves the CSP's control) — doctrine line 308; directly violated by the local removeTask on both shifting terminals`, `WF-35 (every escalation must end in a real terminal authority) — doctrine line 307`, `GT-41 (terminal-authority gate: no escalation path before §1 is truthfully complete) — doctrine line 303`, `GT-40 (escalation §0 first) — doctrine line 369`, `FN-13 (every funnel step maps to a journey state; one initiated event yields exactly one terminal event) — doctrine line 211; unsatisfiable here since no events exist`, `FN-21 (attention/escalation instrumentation does not exist; anything relying on it must be flagged unmeasurable) — doctrine line 218`
**Gaps.** No spec of any kind in the repo — no surface contract, no visual spec, no FEATURE_STATUS, no labels file under docs/features/. Copy lives only in app… · The governing PRD ("CSP Shifting PRD" §B2/§B6/§A8.1, BR-07, SH-03/SH-04, INV-05) is cited in six code files but does not exist on this machine — ever… · Spec/code contradiction: the LOCKED Home spec's INV-H-20 (Home_Visual_Spec_v3_3.md:167) says task_family has exactly six values and "no other values"… · Zero funnel instrumentation: drilldown open, executor assignment, resolution submit and not-serviceable report all fire no analytics event. The workf… · No attention surface owns it: no CleverTap page_name (CtPageName.kt:22-31), so no push or FPN can ever route to a shifting task; no bell record; no b…

> ⚠️ **8 corrections, 6 missed on adversarial re-read — profile still shaky.** NOT A WIZARD — there is no shifting nav route, screen stack or ViewModel. The whole family lives in the Home task drilldown: dispatch at feature/home/src/main/java/com/wiom/csp/feature/home…


### `csp-wallet-withdrawal` — Wallet withdrawal to bank
**CSP (Owner role only — Admin is blocked client-side and server-side) · money · built yes · confidence high**

"Mujhe kamaye hue paise abhi apne bank me chahiye" — the CSP owner moves wallet balance into their own bank account in one sitting, and leaves knowing the money has already landed (or has definitely not left the wallet).

**Wire.** POST /wallet/withdraw {amount_paise, idempotency_key} → {withdrawal:{outcome: COMPLETED\|FAILED, ...}}; gate read from GET /wallet/home → withdrawal_eligibility + ctas.withdraw{available, blocked_reasons[]}
**Entries.** **Wallet Home primary CTA "निकालें" — the ONLY door into…** (walletState == ACTIVE AND actorRole == OWNER AND ctas.withdraw.a…) · **Drawer menu → Wallet Home (entry to the gating surface…** (CSP opens the app drawer and taps "menu.wallet" (item present on…) · **Deep link /wallet** (External/in-app deep link whose first path segment is "wallet" →…) · **CleverTap push with page_name = WALLET_HOME** (Installation-credit push (#398) tapped from the tray while backg…) · **CleverTap push with page_name = BELIEF_BREAK_WITHDRAWA…** (A withdrawal belief-break push exists in the routing enum but is…)
**States (11).** `GATE_ELIGIBLE (ctas.withdraw.availab`(S) · `GATE_BLOCKED (available == false + b`(S) · `INPUT`(C) · `CONFIRM`(C) · `PROCESSING`(M) · `Server outcome COMPLETED`(S†) · `Server outcome FAILED (bank-side, 20`(S†) · `SUCCESS`(M†) · `FAILURE`(M) · `GUARD_REJECT → back to INPUT (HTTP 4`(M) · `PENDING / QUEUED / INITIATED`(S)
**Terminal.** Terminal = the server's single atomic outcome on POST /wallet/withdraw, which is COMPLETED or FAILED and nothing else — there is no INITIATED, queued or pending state anywhere in the contract or the code. COMPLETED is the success terminal: the client enters WithdrawStep.SUCCESS only when `resp.outc…
**Funnel.** instrumented — screen_viewed, withdraw_initiated, sheet_opened, withdraw_confirmed
**Spec home.** docs/features/wallet/surface-contract.md — §1.5 POST /wallet/withdraw at :530-644 (request/response, both failure shapes, gates G1–G9 with canonical evaluation order at… · **Escalation class.** None — this is not a task-class workflow and no ES ladder applies. The Escalation Policy Spec's classes are I…
**Cross-cutting rules touching it.** `GT-50 — the only rule ID whose text names the wallet explicitly ("no hardcoded wallet line-item types" among the six non-negotiable build rules); workflow-funnel-doctrine.md:370`, `WF-13 — class-level, not name-level: money and irreversible actions gated by explicit confirmation, cancel edge returns to prior state with selections kept, no surprise deduction; workflow-funnel-doctrine.md:75 (satisfied by the CONFIRM sheet + dismissWithdrawConfirm)`, `WF-08 — class-level: back never silently abandons an in-flight irreversible action, the processing state is uninterruptible by back; workflow-funnel-doctrine.md:88 (satisfied literally by WithdrawFlowScreen.kt:80)`, `WF-10 — class-level: interruption/retry/re-entry, never blind-retry after an unknown outcome, any retry must be server-idempotent; workflow-funnel-doctrine.md:93 (this is the rule the fresh-UUID idempotency key breaks — see gaps)`, `WF-09 — class-level: no dead ends, every screen has a forward path and an escape path; workflow-funnel-doctrine.md:91`, `NOTE: no rule in workflow-funnel-doctrine.md names "withdrawal" or "payout" at all — a full grep for withdraw|wallet returns only line 54 (an audience-scope row, not a rule) and line 370 (GT-50). The money lane is governed only by class-level rules today.`
**Gaps.** IDEMPOTENCY IS DECORATIVE AS BUILT (highest-value finding). INV-W11 promises "replay returns prior outcome" and G8 promises no double-debit, but the… · NO RECEIPT REFERENCE REACHES THE CSP. The server returns `withdrawal_id` (surface-contract.md:552) but the client model drops it — WithdrawResponse h… · THE FAILURE PATH IS UNTESTABLE IN ANY BUILD ON THIS MACHINE. MockWalletRepository.kt is a 0-byte file on origin/main and the DI module binds RealWall… · FUNNEL CANNOT SEPARATE ABANDON FROM REFUSAL. Four moments emit nothing: FAILURE (WalletViewModel.kt:638-647), the 422 guard reject (:649-663), confir… · withdraw_initiated IS MISNAMED FOR ITS POSITION. It fires on showWithdrawConfirm (WalletViewModel.kt:585) — i.e. at INPUT→CONFIRM, after the amount i…

> ⚠️ **8 corrections, 7 missed on adversarial re-read — profile still shaky.** THE STEP MACHINE IS PURELY CLIENT-SIDE. WithdrawStep { INPUT, CONFIRM, PROCESSING, SUCCESS, FAILURE } lives in in-memory WithdrawFlowState (feature/wallet/src/main/java/com/wiom/csp/feature…

### `device-loss-liability` — Device loss liability and recovery reward (W3 / W4 / W12)
**CSP · money · built yes · confidence medium**

When a NetBox is lost — from the partner's own custody, or never recovered from a churned customer — the partner learns what it costs them, and if it comes back in time is paid a reward instead.

**Wire.** TWO DISCONNECTED HALVES. (a) REAL: POST netbox/report-condition {netbox_id, condition, circumstances, idempotency_token} flips the device to LOST/DAMAGED; the server-computed charge arrives as device outcomes (device.outcome.lossRecovery /…
**Entries.** **Device detail → "स्थिति रिपोर्ट करें" → condition repo…** (partner declares a device lost from their own inventory; the onl…) · **Loss/recovery wallet feed (netbox_loss_feed)** (debug panel row "F2/F9 · Loss feed" — the ONLY navigate() to LOS…) · **Recovery success +₹50 (netbox_recovery_success)** (debug panel row "F3 · Recovery +₹50" — likewise the only navigat…) · **Device detail §3 Financial Impact — the real, server-s…** (open a LOST / DAMAGED / WRITTEN_OFF device; outcomes[] render wi…) · **Deposit ledger (GET /wallet/deposit) — where the liabi…** (the "Pay deposit" link on the NetBox request screen — the sole l…)
**States (10).** `CUSTODIED / DEPLOYED / IDLE / CUSTOM`(S) · `LOST / DAMAGED immediately after a c`(M) · `LOST · reversible (allowed_actions [`(S) · `LOST · settled (allowed_actions [], `(S) · `WRITTEN_OFF`(S†) · `Deposit ledger LOSS_RECOVERY / DAMAG`(S) · `cash_status PENDING_SETTLEMENT \| SE`(S) · `lossPath CUSTODY_AGE_BAND \| NON_REC`(C) · `recoveryReward WITHIN_SLA \| SLA_EXP`(C) · `liability disputed / under review`(?)
**Terminal.** SPLIT AND, on the money side, MISSING. Device side: WRITTEN_OFF is genuinely terminal — the server sends empty allowed_actions and ctas, so nothing remains to do. Money side: the designed terminal is settlement at the next reconciliation (wallet first, then SD), and no shipped surface in this workf…
**Funnel.** instrumented — condition_report_submitted
**Spec home.** docs/features/netbox-module/NetBox_Visual_Spec_v2.2_FROZEN.md — device states only, and only as an inventory bucket: line 525 maps DAMAGED + LOST + WRITTEN_OFF to one "ख… · **Escalation class.** Recovery is a named escalation policy class (ESCALATION_POLICY_SPEC_v0.2_DRAFT.md §3 line 48), but it covers…
**Cross-cutting rules touching it.** `WF-13`, `ST-06`, `ST-32`, `ST-21`, `ST-26`, `WF-41`, `FN-01`, `FN-03`
**Gaps.** NO doctrine rule names this workflow — grepping workflow-funnel-doctrine.md for loss / liability / recovery reward returns no rule-level hit. Listed… · LEAD CORRECTION: the deposit ledger types are LOSS_RECOVERY and DAMAGE_CLAIM, not "LOSS_*" — core/model/.../WalletModels.kt:273-277 · LEAD CORRECTION: recoveryReward WITHIN_SLA does not drive anything; it is a dead debug knob with no reader anywhere in the repo · LEAD CORRECTION: the liability card does NOT appear on the wallet feed. netbox_loss_feed is a separate NetBox route that only the debug panel opens… · NUMBERS CONFLICT: the loss-feed cards hardcode ₹600 (custody, "28 months · 40% slab") and ₹200 (non-recovery) as labels — netbox_labels_v1.2_hi_en.js…

_Verified: 4 correction(s), 6 missed._

### `earnings-cycle-payout` — Earnings cycle → net payable payout
**CSP · money · built yes · confidence medium**

"Is mahine mera kitna bana, kya kata, aur wallet mein kitna aayega" — the CSP watches a cycle's earnings accumulate (base, installation, recharge, bonus, pickup), sees what was deducted (carry fee, liability, TDS), and expects a net credit to land; when payou…

**Wire.** _not recorded_
**Entries.** **Home assurance strip → कमाई chip → EarningsDrilldown (…** (CSP taps the earnings chip on the Home assurance strip; chip als…) · **Drawer / in-app nav → wallet_home (wallet_graph)** (CSP opens Wallet from the drawer; lands on the balance hero, rec…) · **Deep link /wallet (or https://csp.wiom.in/wallet) → wa…** (External link / SMS / bell tap resolving to the wallet path) · **CleverTap push with page_name = WALLET_HOME** (Any CT campaign carrying page_name=WALLET_HOME; tap routes into…) · **Install-credit push (pn_type = COMP_CONNECTION_CREDIT_…** (Compensation OS fires the CT push AFTER the install incentive is…)
**States (20).** `comp_state: COMP_STATE_FULL`(S) · `comp_state: COMP_STATE_BONUS_AT_RISK`(S) · `comp_state: COMP_STATE_BONUS_SUSPEND`(S) · `comp_state: COMP_STATE_FINANCIAL_HOL`(S) · `comp_state: COMP_STATE_PAYOUT_FROZEN`(S) · `wallet.state: ACTIVE`(S) · `wallet.state: HOLD`(S) · `wallet.state: FROZEN`(S) · `wallet.state: SETTLING`(S) · `wallet.state: CLOSED`(S†) · `bonus_status: PROVISIONAL`(S) · `bonus_status: FINAL`(S) · `bonus_status: NOT_ELIGIBLE`(S) · `bonus_status: NOT_EVALUABLE`(S) · `cycle gate: is_below_threshold = tru`(S) · `closed-cycle withholding outcome: Td`(S†) · `ledger entry status: PROCESSING / SU`(S†) · `TdsScenario: NO_PAN / BELOW_THRESHOL`(C) · `Earnings drilldown render states: LO`(M) · `payout_summary object (cycle closed `(?†)
**Terminal.** DISPUTED / effectively missing in the shipped app. There is no state that says "this cycle is done and the money landed." What the code actually offers as an ending: (a) individual ledger rows reaching TransactionStatus.SUCCESSFUL — a BASE_PAYOUT / INSTALLATION_PAYOUT / BONUS_CREDIT credit or a TDS…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/wallet/surface-contract.md — v1.2 LOCKED. §1.1 GET /wallet/home current_cycle_summary at :141-160 (cycle label, base, bonus, bonus_status enum + _meta refr… · **Escalation class.** none. The Escalation Policy Spec v0.2 DRAFT enumerates policy classes Install · Complaint · Recovery · Renewa…
**Cross-cutting rules touching it.** `WF-13 (line 75) — money and irreversible actions gated by explicit confirmation; no deduction is ever a surprise. Directly names money; the operational_adjustments / TDS deductions in this cycle are exactly "deductions", and today they land unexplained because the payout-summary breakdown does not render.`, `ST-32 (line 134) — a definite failure of a money action surfaces as a NAMED state with retry/dismiss/help exits; silent collapse is a violation. Applies to no_payout_reason_key and to below-threshold, neither of which reaches a named surfaced state.`, `ES-11 (line 304) — a human help path must be visible without scrolling on money screens; a payment screen without help/contact is a trust violation. The earnings drilldown and wallet home carry no हमसे बात करें on the PAYOUT_FROZEN banner.`, `RD-07 (line 177) — One Truth: every value comes from exactly one authoritative source; two screens disagreeing is a top-severity bug. Directly implicated: confirmed_net_display (assurance /earnings) vs net_payable_display (wallet /home) are two different "net" numbers for the same cycle.`, `RD-01 (line 169) — state-driven renderer law; no client business logic or locally re-derived thresholds. Violated by TdsComponents.kt:46-52 (client re-derives the tax scenario by substring-matching tds_section) and by EarningsDrilldown.kt:1756-1791 (client parses ₹ display strings back to numbers and multiplies rate × count).`, `RD-04 (line 167) — API _display/_label fields are the source of truth and are rendered directly; no hardcoded display rules in renderer files. Same two call sites.`, `RD-12 (line 158) — dormant contract half: a field/key prepared but slot not admitted renders nothing and counts nothing. This is the precise description of payout_summary + the wallet.payout.* label family + CycleCard + TDS_HISTORY.`, `FN-13 (line 211) — every drop in the money step maps to a named state; one initiated event yields exactly one terminal event. Unsatisfiable here — the workflow has zero events.`
**Gaps.** ZERO instrumentation. No event exists for cycle open, cycle close, credit landed, net payable viewed, below-threshold gate hit, TDS deducted, or any… · SHIPPED DEFECT — the PAYOUT_FROZEN banner never renders. feature/home/.../EarningsDrilldown.kt:153 gates on the PREFIXED form (`data.compState != "CO… · The payout-summary surface is a dormant contract half. payout_summary (gross → base/bonus/recovery → carry fee/liability/FPV → operational_adjustment… · net_payable_display and operational_adjustments_display are parsed all the way into the domain model (core/data/.../RealWalletRepository.kt:436-439)… · NO SPEC for the payout half. net_payable, operational_adjustments, is_below_threshold and threshold_message_key appear in zero files under docs/ on o…

_Verified: 3 correction(s), 3 missed._

### `reconciliation-settlement` — Scheduled reconciliation settlement (W6)
**CSP · money · built yes · confidence low**

"What did I owe this quarter, where did the money come from, and is my deposit still intact?" — a periodic settlement moment where accumulated dues are cleared by a wallet-first, deposit-second waterfall, itemised, with a window to contest it.

**Wire.** NO API. Route netbox_settlement_detail (NetBoxRoutes.kt:33) registered at NetBoxNavGraph.kt:187. The screen reads ONLY AmendmentDebugStore's client-side snapshot — sdWaterfall ∈ {WALLET_FIRST, SD_TOUCHED, SD_AT_MIN} and lossPath ∈ {NONE, C…
**Entries.** **NO REACHABLE ENTRY EXISTS ON origin/main** (n/a — all three in-app callers are themselves unreachable (see b…) · **NetBox debug panel chip "F6 · Settlement Detail" — UNR…** (Tap the chip in the netbox_debug screen. But netbox_debug itself…) · **SD Profile → outstanding-dues row — UNREACHABLE** (Design intent: throughout the quarter the CSP sees "बकाया देय: ₹…) · **Escalation Notice (W7) → settlement CTA — UNREACHABLE** (Dues breach the risk threshold, the escalation notice opens and…) · **Push "Settlement पूरा हुआ" — DESIGN INTENT ONLY, NOT B…** (Reconciliation fires server-side and pushes the CSP into the ite…)
**States (8).** `sdWaterfall = WALLET_FIRST`(C) · `sdWaterfall = SD_TOUCHED`(C) · `sdWaterfall = SD_AT_MIN`(C) · `lossPath = CUSTODY_AGE_BAND \| NON_R`(C) · `7-day dispute window`(?) · `WalletEntryType.SETTLEMENT_CREDIT / `(S) · `DepositEntryType.SETTLEMENT_RELEASE `(S) · `SettlementCycleFired (debug event)`(C)
**Terminal.** NO TERMINAL EXISTS IN CODE. The screen's only exit is a Tertiary "raise a dispute" CTA into netbox_dispute_form and the header back arrow — there is no acknowledge, no "settlement closed", no state that records the CSP having seen or accepted the settlement, and no field that says the dispute windo…
**Funnel.** **none — uninstrumented**
**Spec home.** none — no spec. There is no docs/features/... document for W6. The only in-repo definition is the interactive prototype: docs/inventory-end2end/assets/workflows.js:195-2… · **Escalation class.** none of the four policy classes (Install / Complaint / Recovery / Renewal, ESCALATION_POLICY_SPEC_v0.2_DRAFT…
**Cross-cutting rules touching it.** `No rule ID in /Users/wiom/.claude/skills/wiom-design-ux/workflow-funnel-doctrine.md names settlement or reconciliation — the single "reconciliation" hit (line 383, GT-49) is unrelated. The rules below apply by class.`, `GT-49 — build starts only on locked, validated, complete contracts: every CSP-app feature carries VS + SC + FEATURE_STATUS under docs/features/ (line 383). This workflow fails it outright.`, `GT-10 — instrument-before-ship (line 359)`, `WF-09 — no dead ends; every state reaches at least one exit (line 91)`, `ST-28 — review/reject states carry the reason, not just the verdict (line 140)`, `WF-13 — money actions gated by explicit confirmation (line 75)`, `FN-13 — every drop in a money funnel step attributable to one design element (line 211)`
**Gaps.** UNREACHABLE ROUTE. netbox_settlement_detail is registered but has zero reachable entries on origin/main: its three callers are the debug panel (itsel… · NO API AND NO SERVER STATE. Every number, device id, period and date on the screen is a hardcoded literal — "Apr–Jun 2026" (:86), "1 Jul 2026" (:151… · THE STATE SPACE IS A DEBUG STORE. sdWaterfall and lossPath live in AmendmentDebugStore, an in-memory singleton written by a debug panel (AmendmentDeb… · NO TERMINAL. No acknowledge, no close-out, no dispute-window clock, no state recording that the CSP saw the settlement. · NO FUNNEL AT ALL. Not one settlement or dispute event in AnalyticsTracker.kt.

_Verified: 4 correction(s), 3 missed._

### `sd-top-up` — Standalone security-deposit top-up (W9)
**CSP · money · built yes · confidence high**

The partner adds money to the security deposit — capacity, not spendable cash — to clear a shortfall or unlock a bigger batch of NetBoxes.

**Wire.** POST /sd/top-up {amount_paise, source: WALLET\|UPI, idempotency_token} → SdTopUpApiResponse {success, sd_balance_after_*, wallet_balance_after_*, topup_amount_*, source, transaction_id} — BACKEND-TODO, mock-served (app/src/mock/assets/mock…
**Entries.** **Growth Intent STATE_C when the wallet does not cover t…** (tap the State C primary CTA with capacityOffer.wallet_balance.co…) · **SD Profile top-up CTA** (tap "Top-up करें" (Tertiary on AT_MIN) or "₹8,000 top-up करें" (…) · **Escalation Notice (W7) "अभी top-up करें"** (tap the primary CTA on netbox_escalation_notice) · **NetBox debug panel row "F5 · SD Top-Up"** (tap in the DEBUG-build panel) · **HEADLESS #1 — काम की स्थिति order-confirm silently fir…** (tap confirm on the exposure-drilldown NetBox order screen; the c…)
**States (8).** `OFFER_AVAILABLE`(S) · `SD_TOPUP_REQUIRED`(S) · `WALLET_REFILL_REQUIRED`(S) · `NO_CAPACITY / BLOCKED`(S) · `device_verdict HARD_BLOCKED + block_`(S) · `sdFloor ABOVE_MIN / AT_MIN / BELOW_M`(C) · `top-up succeeded (success=true, sd_b`(S) · `submitting / failed / receipt`(?)
**Terminal.** Contractually terminal = POST /sd/top-up returns success with a mutated sd_balance_after, after which the next GET /netbox/capacity-offer must reflect the unblocked state. In the shipped client the flow terminates on NAVIGATION ALONE and never observes that result: onPayClick fires confirmCapacityS…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/F1_BACKEND_INTEGRATIONS.md — §Endpoint 2 POST /sd/top-up (request/response, source enum, UPI chaining, required state mutation); the only spec on origin/main that g… · **Escalation class.** none of the four ES policy classes (Install · Complaint · Recovery · Renewal — ESCALATION_POLICY_SPEC_v0.2_DR…
**Cross-cutting rules touching it.** `WF-13`, `WF-03`, `ST-06`, `ST-32`, `ST-26`, `WF-41`, `FN-01`, `FN-03`
**Gaps.** NO doctrine rule names this workflow — verified by grepping workflow-funnel-doctrine.md for deposit / SD / top-up / सुरक्षा (zero hits). Listed IDs a… · LEAD CORRECTION: sdFloor AT_MIN/BELOW_MIN is a client debug field (AmendmentDebugStore.kt:67), not a wire field. The real server gate is capacity-off… · WF-13 VIOLATION (money without explicit confirmation): HomeViewModel.placeNetboxOrder() debits the partner through POST /sd/top-up with no top-up sur… · ST-32 VIOLATION (silent collapse of a money action): the top-up failure path is a log line in the ViewModel and a bare `return@launch` in HomeViewMod… · NO SUCCESS/RECEIPT SURFACE for W9: the screen pops back to a profile whose balance is a hardcoded label (SdProfileScreen.kt:155-162), so a successful…

> ⚠️ **6 corrections, 5 missed on adversarial re-read — profile still shaky.** WRONG: "SdTopUpScreen.kt:71-85 (no state collection, no result branch)". The screen DOES collect state — SdTopUpScreen.kt:67 `val snapshot by viewModel.amendmentSnapshot.collectAsStateWithL…

### `capability-intervention` — Capability Intervention (सुधार कार्यक्रम)
**CSP · account-lifecycle · built yes · confidence medium**

A partner whose service quality slipped is put into a support-first improvement programme: they see why, what Wiom is doing to help, what money support they get per recharge, what they must do, and what happens if it works or doesn't.

**Wire.** GET /home/feed → ci_intervention {ci_state, intervention_id, ci_detail_deeplink} (HomeApiService.kt:662, 667-672); banner event_type_id CI_ACTIVE with deep_link ci_detail/{id}; route ci_detail/{interventionId} (AppRoutes.kt:72-73). SPEC'D…
**Entries.** **Home banner CI_ACTIVE → ci_detail/{id} (BROKEN DEEP LI…** (Server sets ci_state = INTERVENTION_ACTIVE and emits the non-dis…) · **Quality (सेवा स्थिति) drilldown → CI link** (CSP opens the quality chip while ciDetail != null) · **Earnings drilldown → CI link** (CSP opens the earnings chip while ciDetail != null) · **CI detail → Quality drilldown (cross-link back)** (CSP taps the trigger-reason text on the CI detail screen) · **CI detail → Support** (CSP taps "Wiom सपोर्ट से बात करें")
**States (10).** `ci_intervention == null (no CI)`(S) · `INTERVENTION_ACTIVE`(S) · `RECOVERY_CONFIRMED`(S†) · `CI_EXIT_RECOMMENDED`(S†) · `CI_TERMINATED_BY_EXIT`(S†) · `is_relapse / relapse_display`(S) · `financial_support.eligible true/fals`(S) · `intervention_types[].status (assigne`(S) · `trigger_reason (SERVICE_RESOLUTION_P`(S) · `CiDetailData display fields as actua`(C)
**Terminal.** Any of RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED or CI_TERMINATED_BY_EXIT — at which point the backend sets ci_intervention to null, drops the banner, stops INTERVENTION_CREDIT ledger entries and sets ci_support_active false. The termination is deliberately SILENT: no completion screen, no confirmati…
**Funnel.** instrumented — ci_opened, (auto) screen_view: ci_detail
**Spec home.** docs/BACKEND_CI_SPEC.md · **Escalation class.** none of Install / Complaint / Recovery / Renewal — CI is a partner-level programme, not a task class. It IS i…
**Cross-cutting rules touching it.** `ST-13`, `ST-14`, `ST-15`, `WF-29`, `WF-41`, `AT-22`, `ES-02`, `WF-42`
**Gaps.** THE DETAIL ENDPOINT DOES NOT EXIST IN THE APP. docs/BACKEND_CI_SPEC.md:93 specifies GET /ci/detail/{intervention_id} as the one new endpoint, and the… · CONSEQUENTLY THE CI DETAIL SCREEN RENDERS EMPTY. CachingTaskRepository.kt:753-763 is the only place CiDetailData is built and it hardcodes startDateD… · THE SURFACE IS UNREACHABLE IN EVERY MOCK. Every one of the ~40 feed fixtures sets "ci_intervention": null (git grep -c ci_intervention over app/src/m… · THE BANNER DEEP LINK IS DEAD. DeepLinkRouter.kt:97-155 has no "ci_detail" case, so the documented primary entry (banner tap) resolves to Fallback → H… · NO OUTCOME INSTRUMENTATION. One event (ci_opened) covers the entire programme. There is no CI-entry, CI-recovery or CI-failure event, so the question…

_Verified: 4 correction(s), 4 missed._

### `csp-exit-journey` — CSP voluntary exit / offboarding (Exit OS S0–S6)
**CSP · account-lifecycle · built yes · confidence high**

The partner decides to stop working with Wiom, sees exactly where they are in the leaving process and by when, and can still take the request back until customer migration starts.

**Wire.** GET /exit/status?lang= → ExitStatusDto {exit_id, current_state, exit_class, class_display, headline_display, timeline_display, steps[]{state,label_display,status,timer_display,affects_display}, abortable, abort_deadline_display, point_of_n…
**Entries.** **CI detail surface → "voluntary exit" text link (CI·6…** (CSP is inside an active Capability Intervention detail screen an…) · **Settings → Account → "Wiom के साथ काम बंद करें" (menu…** (CSP opens Settings and taps the leave-Wiom row) · **Home banner "बाहर निकलने की प्रक्रिया चल रही है" → exi…** (An exit is active; /feed/banners or /home/feed returns the exit…) · **Post-declare auto-navigation** (POST /exit/declare succeeds) · **Re-entry guard: exit already in progress** (CSP re-enters exit_initiate while /exit/status returns 200)
**States (12).** `(no active exit) — /exit/status 404`(S) · `ACTIVE (S0)`(S) · `EXIT_DECLARED (S1)`(S) · `NOTICE_PERIOD (S2)`(S) · `ROUTING_RESTRICTED (S3)`(S) · `EXECUTION (S4)`(S) · `OFFBOARDING (S5)`(S) · `EXIT_COMPLETE (S6)`(S†) · `aborted (client confirmation flag)`(C†) · `notFound (client)`(C) · `step status DONE / CURRENT / UPCOMIN`(S) · `abortable (server flag)`(S)
**Terminal.** EXIT_COMPLETE (S6) with final_status ∈ {CLEAN, RESIDUAL_DUE, WRITTEN_OFF}, or a successful POST /exit/abort which returns the CSP to no-active-exit. BOTH terminals are weak in the shipped client: S6 has no completion surface, no dismissal, and no code path that clears the exit banner — the client r…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/exit-experience/index.html · docs/features/exit-experience/index-updated.html · **Escalation class.** none of the four task policy classes (Install / Complaint / Recovery / Renewal) — those are task-family class…
**Cross-cutting rules touching it.** `WF-27`, `WF-13`, `WF-42`, `WF-09`, `ST-01`, `ES-13`, `GT-42`, `WF-35`
**Gaps.** ZERO ANALYTICS. No declare / abort / state-advance / complete event exists in AnalyticsTracker.kt, and neither exit route is in RouteScreenMapper.kt… · THE PRIMARY ENTRY IS COMMENTED OUT. SettingsHomeScreen.kt:161-168 disables the Settings → Account → menu.leaveWiom row that the design portal (docs/f… · THE BANNER DEEP LINK IS DEAD. DeepLinkRouter.kt:97-155 has no "exit_status" case, so tapping the exit banner resolves to Fallback → Home (DeepLinkRou… · TWO INCOMPATIBLE BANNER SHAPES. feed__exit_active.json uses the legacy /home/feed shape (text_key + tap_target.route, no deep_link, no title_display)… · NO TERMINAL SURFACE AT S6. The client has no EXIT_COMPLETE branch; final_status (CLEAN / RESIDUAL_DUE / WRITTEN_OFF) is carried in the model (ExitSta…

> ⚠️ **6 corrections, 5 missed on adversarial re-read — profile still shaky.** MOCK LINE CITATIONS ARE OFF. status__routing_restricted.json is 21 lines long — the cited ':21-22' does not exist; abortable/abort_deadline/PONR are at app/src/mock/assets/mocks/exit/status…

### `csp-login-otp` — CSP phone login (OTP session start)
**CSP · account-lifecycle · built yes · confidence high**

A partner types their 10-digit phone number, receives an SMS OTP, and is inside the app as a named CSP with a role — or is told this number belongs on the Technician app instead.

**Wire.** POST api/auth/send-otp {phone_number} → ResponseBody (no body contract); POST api/auth/verify-otp {phone_number, otp} → VerifyOtpResponse {access_token, expires_in?, token_type?, user{id, phone_number, first_name, last_name, role}}. NOTE…
**Entries.** **Cold start with no session — AppNavGraph picks the aut…** (sessionManager.authToken == null at MainActivity composition) · **Server-forced re-login on 401 — any authenticated API…** (HTTP 401 on any non-/auth/ endpoint) · **Explicit logout from Settings → confirmation sheet on…** (Settings 'logout' row sets savedStateHandle key `trigger_logout`…) · **Encrypted-prefs migration wipe — devices holding the l…** (first launch after the EncryptedSharedPreferences move) · **DEBUG/mock bypass — a 🐛 button bottom-left on the logi…** (tap, gated on BuildConfig.IS_MOCK (the code comment claims Build…)
**States (7).** `Idle`(C) · `Loading`(C) · `OtpSent(phoneNumber)`(M) · `Verified`(M†) · `Error(message)`(M) · `TechnicianRole`(M) · `session-present (post-terminal)`(C)
**Terminal.** AuthUiState.Verified — reached only when verify-otp returns 200, the role is not TECHNICIAN, and a userId claim is decodable from the JWT; the navigation terminal is onAuthenticated() popping the auth graph inclusively so login cannot be back-navigated into.
**Funnel.** instrumented — screen_viewed, login_attempted, otp_verified, pn_ignored_logged_out, logout_initiated, logout_confirmed
**Spec home.** none — no spec. There is no docs/features/auth (or login/otp) directory on origin/main; `git ls-tree -r origin/main -- docs/features/` lists no auth feature folder, so t… · **Escalation class.** none — no policy class and no ladder. Login failure has no escalation path: no OTP resend, no cooldown, no at…
**Cross-cutting rules touching it.** `AT-10`, `WF-32`, `GT-10`, `GT-49`, `FN-04`, `FN-17`, `FN-03`, `FN-15`
**Gaps.** No spec home at all — no docs/features/auth VS/SC/FEATURE_STATUS, in direct breach of GT-49 (workflow-funnel-doctrine.md:383). · No OTP resend and no expiry/countdown anywhere in the UI — a CSP whose SMS never arrives can only change number and start over (OtpScreen.kt:214-229). · Send-otp success is inferred from HTTP status with the body closed unread (AuthRepository.kt:41-43) — the client cannot surface a server-side reason… · Error copy lies: every failure renders 'गलत OTP। सही OTP दर्ज करें' (OtpScreen.kt:152-160 with auth_labels_hi_en.json `auth.otp.wrong`), including ne… · expires_in is on the wire and never consumed — no proactive refresh, no expiry warning; session death is discovered only as a 401 mid-action, which y…

> ⚠️ **5 corrections, 6 missed on adversarial re-read — profile still shaky.** ENTRY 3 IS WRONG ABOUT WHERE THE CONFIRMATION HAPPENS. The profile says 'Settings → confirmation sheet on Home → auth graph'. The sheet is in SETTINGS: feature/settings/src/main/java/com/wi…

### `kyc-verification` — KYC / document verification
**CSP · account-lifecycle · built **NO** · confidence high**

A CSP proves their identity to Wiom so identity-blocked money (payout) can move — but today the app can only tell them it is not here yet.

**Wire.** None. No endpoint, no DTO, no field, no mock fixture. `git grep -in kyc origin/main -- '*.kt'` returns only the route constant (feature/settings/src/main/java/com/wiom/csp/feature/settings/navigation/SettingsRoutes.kt:6), the Maestro id (c…
**Entries.** **Settings → 'केवाईसी' row (Profile section)** (CSP taps the Badge-icon row in the Settings Profile section) · **Drawer → Profile/Settings (the only path to that Setti…** (CSP opens the hamburger drawer and taps the gear 'menu.profile'…) · **Deep link /profile (lands on Settings home, one tap sh…** (External http(s) or relative deep link with first path segment '…) · **Route settings_kyc registered in the settings nav graph** (navController.safeNavigate("settings_kyc")) · **Bell item 'आपका payout KYC की वजह से रुका है' — DESIGN…** (Ops sends a HUMAN_CONVERSATION / OPS_MESSAGE bell item about a K…)
**States (2).** `PLACEHOLDER (coming soon)`(C) · `KYC status change / re-submission ne`(?)
**Terminal.** There is no terminal condition, because there is no workflow body. The only exit from settings_kyc is the back arrow to Settings home. There is no capture step, no submission, no SUBMITTED / UNDER_REVIEW / VERIFIED / REJECTED state, and no server call of any kind. This is a labelled dead end, not a…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/settings/FEATURE_STATUS.md — v0 stub, 'Awaiting spec — placeholder screen active', spec_path: TBD, repository: TBD (lines 1-14). This is the module's statu… · **Escalation class.** none — no policy class. KYC rolls up to no Install / Complaint / Recovery / Renewal ladder, and no escalation…
**Cross-cutting rules touching it.** `WF-09 — no dead ends: every screen has a forward path and an escape path; every state reaches at least one exit (workflow-funnel-doctrine.md:91). The placeholder violates this directly.`, `GT-49 — build starts only on locked, validated, complete contracts: each CSP-app feature carries VS + SC + FEATURE_STATUS under docs/features/ (workflow-funnel-doctrine.md:383). KYC has FEATURE_STATUS only.`, `GT-26 — code truth: an 'existing feature' must be shown to actually run, not be a skeleton (CONFIRMED / REFUTED / DORMANT / UNVERIFIED) (workflow-funnel-doctrine.md:377). KYC is DORMANT by this test.`, `WF-41 — dedicated Tier 3 screens are reserved for genuinely new interaction patterns (guided multi-step recovery, one-time onboarding/auth, static settings) on a 2-3/year app-release budget (workflow-funnel-doctrine.md:165). Document capture is exactly such a Tier 3 claim and must be budgeted.`, `WF-28 — Unified Attention Framework: each attention item has exactly ONE owning surface; every other surface may only link to it (workflow-funnel-doctrine.md:263). The KYC bell item currently links to the wallet because no owning surface exists.`, `FN-03 — event truth before use: no funnel step is built on an event not verified to fire on the exact screen/action (workflow-funnel-doctrine.md:207).`, `WF-02 — every Persona Brief §5 fear is a structural obligation on the flow (workflow-funnel-doctrine.md:87). 'My payout is stuck and I cannot do anything about it' is the fear this stub leaves unanswered.`
**Gaps.** ZERO doctrine rules name KYC. `grep -n 'kyc\\|KYC' /Users/wiom/.claude/skills/wiom-design-ux/workflow-funnel-doctrine.md` returns nothing — the rules… · No spec: docs/features/settings/FEATURE_STATUS.md:7 says spec_path: TBD and :9 repository: TBD. No Visual Spec, no Surface Contract, no state contrac… · No wire identity at all — not even a BACKEND-TODO stub. Unlike sd-top-up or work-status-growth (which at least have a declared endpoint shape), KYC h… · No terminal, no states, no funnel — the workflow does not exist beyond a route and a string. · Contradiction to resolve for Ashish: the app already ships bell copy telling a CSP their payout is blocked by KYC (app/src/mock/assets/mocks/bell/ite…

> ⚠️ **REFUTED — not a distinct workflow.** exists=false. This is not a multi-step stateful workflow — it is a single labelled surface. On origin/main KYC consists of exactly four artefacts: a route constant (feature/settings/src/mai…

### `pathshala-agreement-onboarding` — Partner agreement onboarding — first-time PayG consent gate + rate-card handover (Pathshala/Agreement)
**CSP · account-lifecycle · built yes · confidence high**

A partner is told once that the commercial rules changed to Pay-As-You-Go, taps 'मैं सहमत हूँ', and walks away with their own city rate-card PDF in their chosen language — the only mandatory consent gate in the CSP app.

**Wire.** GET /rate-card?language=hi\|en → RateCardResponse {city, version, effective_date, pdf_url (short-lived presigned S3), expires_in_seconds} — core/network/src/main/java/com/wiom/csp/core/network/service/RateCardApiService.kt:14-33, wired at…
**Entries.** **First Home landing after login while first_time_flow_c…** (HomeViewModel init reads RemoteUserStore.getBool(UserFlags.FIRST…) · **Settings → 'नियम व दस्तावेज़' (settings.policies) → ag…** (CSP taps the Description-icon row in the Settings Documents sect…) · **Settings → 'पाठशाला' (menu.pathshala) → pathshala_grap…** (CSP taps the MenuBook row in the Settings Learn section) · **Second registration of the same Pathshala screen at to…** (Any caller navigating to AppRoutes.PATHSHALA) · **UNREACHABLE — faq_graph (सामान्य सवाल). Registered in…** (none — no drawer item, no Settings row, no deep link, no bell ro…)
**States (11).** `BlockerStep.UPDATE — 'जरूरी अपडेट' /`(C) · `BlockerStep.THANKS — 'सहमति के लिए ध`(C) · `BlockerStep.RATE_CARD_READY — 'आपका `(C) · `BlockerStep.LANGUAGE_PICK — 'किस लैं`(C) · `HomeDownloadBannerState.InProgress —`(C) · `HomeDownloadBannerState.Completed — `(M†) · `HomeDownloadBannerState.Failed — 'डा`(C) · `HomeDownloadBannerState.Hidden`(C) · `first_time_flow_completed = true \| `(M†) · `RateCardDownloadViewModel.State — Id`(C) · `Agreement signed / signature capture`(?)
**Terminal.** Terminal is first_time_flow_completed = true on csp_users/{cspId} — and it is written ONLY when RateCardDownloader.download() returns Result.success, which means DownloadManager ACCEPTED THE ENQUEUE, not that the PDF ever reached the phone. Two consequences Ashish should rule on. (1) The happy-path…
**Funnel.** **none — uninstrumented**
**Spec home.** none — no spec. `git ls-tree --name-only -r origin/main -- docs/features/` contains no pathshala, agreement, onboarding or consent directory. · docs/features/settings/FE… · **Escalation class.** none — no policy class and no ladder. The gate has no escalation_tier, no timer_state/threshold_state, no dea…
**Cross-cutting rules touching it.** `WF-30 — belief breaks fire proactively at the rule-relevant trigger event, before the first consequence, 'never as a gate at app open or before work starts' (workflow-funnel-doctrine.md:243). The shipped blocker is precisely a gate at app open. Direct conflict.`, `WF-31 — when /home/feed returns a non-null pending_belief_break, the app must run inform → quiz before anything else, mandatory, no skip (workflow-funnel-doctrine.md:160). The blocker is a mandatory inform with no comprehension check and no server trigger — the same shape, built off-contract.`, `ST-11 — the belief-break state machine is inform → ठीक है → inline mandatory one-question quiz → complete, with no Skipped or Deferred state (workflow-funnel-doctrine.md:126). The blocker's UPDATE → THANKS → RATE_CARD_READY → LANGUAGE_PICK is a fourth, undocumented one-time-inform machine.`, `GT-38 — which events are belief-break-eligible is a product-locked list; adding one requires product lock (workflow-funnel-doctrine.md:239). 'PayG rate-card handover' was never put on that list.`, `ST-14 — non-dismissible surfaces are visible exactly while the source state is true, with no dismiss control and no manual clear path (workflow-funnel-doctrine.md:249). Here the source state is a client-written Firestore flag, so 'while true' is decided by the app, not the server.`, `WF-09 — no dead ends: every state reaches at least one exit; every error state gives a forward path (workflow-funnel-doctrine.md:91). The Failed branch has no forward path — it just repeats the gate next launch.`, `WF-10 — abandon or interruption loses nothing structurally; re-entry after abandon is covered (workflow-funnel-doctrine.md:93). Re-entry here restarts all four steps from UPDATE with no memory of the agree tap.`, `FN-03 — event truth before use: no funnel step is built on an event not verified to fire on the exact screen/action claimed (workflow-funnel-doctrine.md:207). agreement_signed is the textbook case — declared, named in the discovery lead, never called.`
**Gaps.** LEAD CORRECTED — built is TRUE, not false. The discovery descriptor ('analytics scaffolding only; the shipped Agreement screen just lists a…', wire '… · No spec anywhere. The only design source cited is a Figma node id in a code comment (FirstTimeAgreementBlocker.kt:59). No Visual Spec, no Surface Con… · ZERO doctrine rules name this workflow. `grep -ni 'agreement\\|pathshala\\|rate card\\|consent'` over workflow-funnel-doctrine.md returns nothing; th… · No funnel on the one gate the whole install base must pass. Five drop-off points (agree, download, language pick, API result, flag write) produce zer… · agreement_signed is a dead event — declared at AnalyticsTracker.kt:164, implemented at PathshalaAnalyticsViewModel.kt:46-51, zero call sites. Any das…

> ⚠️ **7 corrections, 5 missed on adversarial re-read — profile still shaky.** REFUTED — 'Second registration of the same Pathshala screen at top-level route "pathshala"' / 'Two routes render one screen'. The two routes render TWO DIFFERENT SCREENS. app/src/main/java/…

### `work-status-growth` — Work Status / Naya Kaam growth journey
**CSP · account-lifecycle · built yes · confidence medium**

The partner answers two questions in one place — "will I get new work?" and "do I have NetBoxes to serve it and can I pay for them?" — and, when the answer is yes-but-no-stock, orders NetBoxes right there.

**Wire.** Two independent endpoints, contrary to the discovery lead. ELIGIBILITY: GET /assurance/exposure → ExposureApiResponse {eligibility, eligibility_label_key, zones[], cap_explanation_label_key} (HomeApiService.kt:87-88, 617-622; mapper Cachin…
**Entries.** **Assurance strip "नया काम" (exposure) chip → full-page…** (CSP taps the fourth chip on the home assurance strip) · **Deep link /assurance/exposure (the one CI/exit-class d…** (A banner, bell item or push carrying /assurance/exposure) · **Work Status card CTA "order NetBox" → in-drilldown ord…** (eligibility AUTHORIZED but ship_new_devices > 0 (ROUTER_NOT_AVAI…) · **F1 opportunity card at the top of the drilldown → NetB…** (capacity-offer state is neither BLOCKED nor NO_CAPACITY and the…) · **Quality cross-link out (FROZEN_QUALITY) and support di…** (CSP taps the CTA on a blocked Work Status card)
**States (14).** `eligibility = AUTHORIZED`(S) · `eligibility = FROZEN_QUALITY`(S) · `eligibility = FROZEN_DEMAND`(S) · `eligibility = DEACTIVATED`(S) · `ROUTER_NOT_AVAILABLE`(C) · `MAX_CAPACITY`(C) · `device_verdict = ELIGIBLE \| HARD_BL`(S) · `block_reason = QUALITY \| ENFORCEMEN`(S) · `device_ordering_visible`(S) · `capacity-offer state = OFFER_AVAILAB`(S) · `netbox_credit_balance sign (positive`(S) · `wallet charge / billable routers`(C) · `showRequestNetbox / showConfirm sub-`(C) · `eligibility = SUSPENDED \| REVOKED \`(?)
**Terminal.** There is no terminal — this is a standing posture surface, not a bounded journey. Its only completable sub-flow is the NetBox order, which ends when POST /netbox/request-devices succeeds and the OrderTrackerCard on NetBox Home takes over; even that has no success screen in this flow. Eligibility it…
**Funnel.** **none — uninstrumented**
**Spec home.** docs/features/assurance-strip/BACKEND_REQUIREMENTS_KAAM_KI_STHITI.md · docs/features/assurance-strip/sc_assurance_strip_v2.md · docs/features/assurance-strip/Exposure_Dr… · **Escalation class.** none of Install / Complaint / Recovery / Renewal. This is the read-out surface for two other ladders rather t…
**Cross-cutting rules touching it.** `WF-42`, `WF-41`, `ST-01`, `WF-09`, `FN-08`, `FN-18`, `AT-06`, `ES-02`
**Gaps.** THREE MUTUALLY INCOMPATIBLE eligibility ENUMS FOR ONE FIELD. Code + Kaam-ki-Sthiti doc: AUTHORIZED / FROZEN_QUALITY / FROZEN_DEMAND / DEACTIVATED (Ex… · CLIENT-SIDE ELIGIBILITY DERIVATION, IN DIRECT BREACH OF WF-42 AND OF THE SPEC'S OWN INSTRUCTION. ExposureDrilldown.kt:145-168 computes MAX_CAPACITY a… · THE WORK STATUS CARD IS HIDDEN BY DEFAULT — AND THE CODE COMMENT SAYS THE OPPOSITE. NetBoxApiService.kt:438 says "Absent (old backend / mock) → defau… · THE PR#375 CREDIT FIELDS ARE IN NO MOCK EITHER. capacity_offer.json and its seven variants carry no netbox_credit_balance / netbox_unit_price_paise /… · QUANTITY MISMATCH BETWEEN WHAT IS SHOWN AND WHAT IS ORDERED. The confirm screen is passed netboxToSend = orderableB when device_verdict is present (H…

> ⚠️ **6 corrections, 5 missed on adversarial re-read — profile still shaky.** THE 'PR#375 CREDIT FIELDS ARE IN NO MOCK' GAP IS FALSE. Five of the eight capacity-offer fixtures carry them: app/src/mock/assets/mocks/netbox/capacity_offer__max_limit.json:18-20 (netbox_c…

### `task-delegation` — Task delegation to a team member (executor assignment ladder)
**mixed · overlay · built yes · confidence medium**

The CSP decides who actually does a job — himself or a named team member — and keeps watching it from his feed, because handing over the work never hands over the accountability.

**Wire.** FOUR different wires for one pattern. Roster: GET /home/executors?skill={INSTALL\|RESTORE} (skill-filtered — HomeApiService.kt:98,101; CachingTaskRepository.kt:674-682; RestoreRepository.kt:78-93). Assign: INSTALL → POST /install/candidate…
**Entries.** **Install: primary CTA "व्यक्ति चुनें" (cta.assign_execu…** (currentState == AWAITING_TECHNICIAN_ASSIGNMENT (client forces th…) · **Install: "बदलें" (change) inline link in the drilldown…** (Any state once an executor is assigned — deliberately ungated ("…) · **Restore: primary CTA routes to the executor sheet inst…** (restoreState in {PENDING_ACCEPTANCE, RESPOND_NOW, ACCEPTED, ASSI…) · **Restore: "टीम मेम्बर चुनें" sub-CTA on the auto-ACCEPT…** (Team mode where the CSP was auto-self-assigned and hasn't really…) · **NBREC/pickup: ExecutorSection assign link (S03_IN_PROG…** (Surface in the assignable/changeable sets; preferSelf=false so t…)
**States (10).** `UNASSIGNED / AWAITING_TECHNICIAN_ASS`(S) · `SELF-ASSIGNED → SCHEDULED (install) `(M) · `DELEGATED_NOT_STARTED`(M) · `DELEGATED_IN_PROGRESS`(S) · `DELEGATED_OVERDUE`(S) · `ASSIGNED_TECHNICIAN (restore, shifti`(M) · `TECHNICIAN_ASSIGNED / ARRIVED_AT_SIT`(S) · `canReassign (BE-owned permission fla`(S) · `RECALLED (restore only)`(S) · `UNKNOWN handling — install vs restor`(C)
**Terminal.** The delegation overlay has NO terminal of its own — by design and by doctrine. It ends only when the host task ends (install RESOLVED / INSTALLATION_REPORTED_FAILED, restore RESOLVED, NBREC S06_RESOLVED), or when the CSP reassigns/takes back, which just restarts the same overlay with a new executor…
**Funnel.** instrumented — install_candidate_opened, restore_candidate_opened, technician_assigned, member_add_initiated, member_added
**Spec home.** docs/features/_old_pre_amendment_v1/SPEC_AMENDMENT_v1_Card_Delegation_Closure.md — Amendment 7 ("Delegation lifecycle — new card states", lines 194-235) and Amendment 10… · **Escalation class.** None of its own — it is cross-cutting and rolls up to whichever host class owns the task (Install / Complaint…
**Cross-cutting rules touching it.** `WF-14`, `WF-15`, `WF-09`, `WF-10`, `WF-35`, `WF-36`, `ES-06`, `ES-07`
**Gaps.** FOUR INSTANTIATIONS, FOUR DIFFERENT CONTRACTS. Install POSTs a dedicated assign-technician with self_assigned; restore and shifting POST the generic… · SHIFTING BORROWS RESTORE'S PLUMBING WHOLESALE. onShiftingAssignClick calls restoreRepository.getExecutors() — i.e. GET /home/executors?skill=RESTORE… · NBREC AND SHIFTING ASSIGNMENTS ARE ANALYTICALLY INVISIBLE — no technician_assigned event fires on either path (HomeViewModel.kt:1371-1439, :2186-2218… · NO SHEET-OPEN EVENT ANYWHERE. SheetNames.EXECUTOR_ASSIGNMENT is declared and never used (AnalyticsTracker.kt:381); InstallationViewModelNew.trackTech… · NO REASSIGN / RECALL EVENT. technician_assigned carries only assignee_type=self\|other, so a take-back is indistinguishable from a first self-assignm…

> ⚠️ **6 corrections, 5 missed on adversarial re-read — profile still shaky.** FABRICATED WIRE PATH. "RESTORE + SHIFTING → POST /api/candidates/{id}/actions/ASSIGN_TECHNICIAN" does not exist. The Retrofit declaration is `@POST("restore/candidates/{id}/actions/{actionI…

### `customer-acquisition-booking` ↻ — Customer acquisition & booking (splash → auth → pre-chat → payment → booking confirmed)
**Customer (prospect / re-booking former customer) · customer-journey workflow, single-app with a server-owned state machine behind it · built yes · confidence high**

Take a prospective Wiom customer from first app open to a confirmed installation booking: reassure (offering), check serviceability by GPS, explain the commercial model and price, collect phone+name, authenticate by OTP, take the refundable ₹100 booking depos…

**Wire.** Two identities, joined at OTP verify. Pre-auth the journey is anonymous and client-only — no server record exists (customer:android/app/src/main/java/in/wiom/chatx/ui/prechat/LocationCheckViewModel.kt:118 fires GET /api/serviceability/loca…
**Entries.** **Cold open, new/logged-out user → splash with CTA** (App launch with no valid token; SplashViewModel sets isNewUser=t…) · **Cold open, returning authenticated user → skips the wh…** (tokenManager.isLoggedIn && userId != null → 1.5 s welcome flash…) · **OTP verify of an already-known phone → bypasses bookin…** (verify-otp returns is_new_user=false, so AppNavigation routes to…) · **Re-book from a terminal lifecycle state (cancelled or…** (A booking_deposit payment succeeding while user.state ∈ {netbox_…) · **Debug-only user picker (long-press logo)** (SplashViewModel.goToDevSelect → `userSelect` route, jumps into c…)
**States (18).** `splash (new user, awaiting CTA)`(C) · `offering`(C) · `locationCheck / permission sub-machi`(C) · `locationCheck / serviceability query`(S) · `locationAvailable`(C) · `notServiceable (pre-chat)`(C) · `howItWorks`(C) · `pricing`(C) · `phoneName`(C) · `auth: otp requested`(M) · `auth: verified / session created`(S) · `payment(booking_deposit): READY / PR`(M) · `ssid_input_pending (BOOKING_INCOMPLE`(S) · `address_submission_pending (BOOKING_`(S) · `latlong_submission_pending (BOOKING_`(S) · `unserviceable (BOOKING_INCOMPLETE)`(S) · `lead_allocated (SETUP_PENDING)`(S†) · `cancel_refund_initiated → cancelled_`(S†)
**Terminal.** The booking is complete when the server-side users row reaches workflow step `lead_allocated` — i.e. the `latlong_serviceable` event fires with IVRcontactName + IVRcontactNumber and customer_state derives to SETUP_PENDING. It is NOT the ₹100 payment: booking_deposit SUCCESS only moves the user to s…
**Funnel.** **none — uninstrumented**
**Spec home.** customer:context/modules/M2_PRE_CHAT.md (pre-chat flow — STALE, see gaps) · customer:context/modules/M1_AUTH.md (OTP/JWT) · customer:context/modules/M3_PAYMENTS.md (orde… · **Escalation class.** None as a graded ladder. There is no ES0–ES5 equivalent in the customer app or its backend. The only escalati…
**Cross-app boundary.** Boundary exists in the model but is UNBRIDGED in code. The customer journey leaves the customer app's control at lead_allocated → slot_proposed → tech_assigned: from there the work is a CSP/technician INSTALL task (csp:core/model/src/main/java/com/wiom/csp/co…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** The in-chat serviceability gate — the one that actually decides the booking — is CLIENT-STUBBED to always pass. ChatViewModel hardcodes g2Check → ("l… · The backend serviceability oracle is a stub too: /api/serviceability/location returns {serviceable:true, city:'Demo City'} for any valid coordinate… · The pre-chat GPS result is never persisted. lat/lng and the serviceable verdict live only in LocationCheckUiState and are discarded on navigation (cu… · Serviceability is checked twice against different sources — GPS pre-auth, then address-derived lat/long post-payment (customer:context/CUSTOMER_JOURN… · The name collected on PhoneNameScreen is never sent to the server: VerifyOtpRequest carries only phone + otp (customer:android/app/src/main/java/in/w…

> ⚠️ **8 corrections, 4 missed on adversarial re-read — profile still shaky.** MIS-CITED LINE: `rebook_payment_success` is at customer:backend/data/event_registry.json:190 (block 189-195), NOT :157. Line 157 is `"to_state": "slot_breached"` belonging to the `slot_date…

### `install-security-fee-payment` ↻ — Install Security Fee Payment (₹300 NetBox deposit)
**Customer pays (customer app chat + payment screen). CSP partner and delegated technician watch and are gated by it (install wizard s8c/s12 + task drilldown). · cross-app money-gate inside the installation wizard · built yes · confidence high**

Collect the refundable ₹300 NetBox security deposit from the customer at the moment the installer is on site, so the install wizard can unblock and the NetBox can be powered up. The money is the customer's; the surfaces that wait on it are CSP-side and techni…

**Wire.** purpose="security_deposit" on POST /api/payments/create-order (customer:backend/src/routes/payments.js:16 VALID_PURPOSES; customer:android/app/src/main/java/in/wiom/chatx/data/remote/PaymentApiService.kt:30-34) ↔ drilldown.install_details…
**Entries.** **Chat CTA "भुगतान करें" on install state rohit_arrived…** (Server transitions the customer to rohit_arrived (event tech_arr…) · **chatPayment nav route with purpose=security_deposit, a…** (CtaActionHandler routes the CTA; PaymentViewModel reads purpose/…) · **Re-entry after process death — saved orderId resumes i…** (PaymentViewModel init finds savedStateHandle["orderId"]) · **CSP/technician install wizard reaches s8c PayG System…** (closeStep(AADHAR) returns and the drilldown re-fetch reports cur…) · **Aadhaar-submit pre-paid bypass — wizard skips the wait…** (Post-submit drilldown returns state=INSTALLATION_IN_PROGRESS_POS…)
**States (13).** `READY (customer payment screen, pre-`(C) · `CREATED (payment order)`(S) · `PROCESSING`(M) · `PENDING`(M) · `SUCCESS (order)`(S) · `FAILED / timeout`(M) · `409 re-check`(S) · `rohit_arrived (customer chat lifecyc`(S) · `installation_payment_completed (cust`(M†) · `FEE_COLLECTION_PENDING (CSP/technici`(S) · `security_fee_status = PENDING`(S) · `security_fee_status = PAID`(S†) · `INSTALLATION_IN_PROGRESS_POST_FEE`(S†)
**Terminal.** Two terminals, one per app, and they are not the same signal. Customer side: PaymentPhase.SUCCESS followed by a client-issued POST /chat/event payment_completed landing the chat lifecycle in installation_payment_completed. CSP/technician side: drilldown.install_details.security_fee_status == "PAID"…
**Funnel.** instrumented — payg_acknowledged (csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsTracker.kt:91) — reused across 5 surfaces s3/s8c/s15/s30/recharge_education, so it cannot…
**Spec home.** customer:context/modules/M3_PAYMENTS.md (order lifecycle, 5 PaymentViewModel phases, purpose→Hindi string table incl. सिक्योरिटी डिपॉज़िट / ₹300 जमा करें, Juspay migrati… · **Escalation class.** None in code for the customer. No escalation ladder, timer, or reminder fires on an unpaid ₹300 — the custome…
**Cross-app boundary.** Customer app → CSP gateway. The customer's payment leaves the customer app entirely and re-enters the CSP/technician world only as a boolean: drilldown.install_details.security_fee_status ∈ {PENDING, PAID}, read by GET /home/tasks/{id} (csp:core/network/.../H…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** The two apps never touch the same money. The CSP/technician wizard waits on drilldown.install_details.security_fee_status from the CSP gateway (csp:c… · Server does not close the loop on the customer side. handlePaymentSuccess handles recharge and booking_deposit and returns null for security_deposit… · Customer-side poll gives up; CSP-side poll never does. The customer screen fails the payment at 120s (customer:.../PaymentViewModel.kt:174, :201-205)… · FEE_COLLECTION_PENDING has no bespoke attention surface — it falls into the generic in-progress banner alongside IN_PROGRESS, PRE_FEE, POST_FEE, AWAI… · ₹300 is a presentation-layer default in three places, not one config: sdAmount ?: 300 in the CSP wizard (csp:feature/installation/.../PaygSystemInfoS…

> ⚠️ **7 corrections, 4 missed on adversarial re-read — profile still shaky.** FALSE CLAIM — "the only hardcoded '₹300' acknowledgement string in any repo (technician:...PaygAcceptanceScreen.kt:174)". The CSP app carries the identical string: csp:feature/installation/…

### `lead-allocation` ↻ — Lead allocation (booking → CSP install candidate)
**Customer (booking confirmation + IVR contact) and CSP partner (lead arrival). Technician is not an actor at this stage. · cross-app handoff; state-machine step on the customer side, push+feed arrival on the CSP side. Not a state machine on the CSP side. · built yes · confidence low**

Turn a paid, address-confirmed customer booking into an install candidate owned by a specific CSP partner, and tell that CSP it exists. The customer app's job ends at 'your booking is confirmed, expect a call'; the CSP app's job begins at a candidate already…

**Wire.** CUSTOMER: workflow step `lead_allocated` (customer state SETUP_PENDING), entered by event `latlong_serviceable` requiring context vars IVRcontactName + IVRcontactNumber — customer:backend/data/event_registry.json:10-16, customer:context/CU…
**Entries.** **Customer taps the serviceability-check CTA (`g2Check`)…** (CTA tap in chat, state latlong_submission_pending) · **Backend accepts the event and transitions the user, th…** (POST /api/chat/event validated against the event registry) · **CSP receives a full-screen FPN overlay for a new nearb…** (FCM data push, pn_type=ES_INSTALL_CANDIDATE_CREATED (or legacy F…) · **CSP opens the app with no push and simply finds the ca…** (GET /home/feed returns an INSTALL task in AWAITING_SLOT_PROPOSAL) · **Debug-only: force the FPN overlay, or seed a candidate…** (HomeDebugScreen scenario / debugShowFpnOverlay)
**States (5).** `latlong_submission_pending (customer`(S) · `lead_allocated (customer)`(M) · `unserviceable (customer, failure bra`(M) · `AWAITING_SLOT_PROPOSAL (CSP arrival `(S) · `assignmentSource NEW / RETRY / REALL`(?)
**Terminal.** On the customer side, lead_allocated ends only when `slot_proposed` fires (into the slot-scheduling workflow) or when `cancel_initiated` fires; there is no timeout out of lead_allocated. On the CSP side there is no terminal state for allocation at all — the candidate arrives already allocated in AW…
**Funnel.** instrumented — fpn_delivered — csp:app/src/main/java/com/wiom/csp/WiomFirebaseMessagingService.kt:276, fpn_render_failed — csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsT…
**Spec home.** customer:context/CUSTOMER_JOURNEY.md (lines 45-52, 99-101, 122-146, 163-183) — the customer lifecycle reference, two-tier state/step model · customer:backend/data/event_… · **Escalation class.** None. This is the one link in the install chain with no deadline on either side. The CSP has no accept/declin…
**Cross-app boundary.** The journey leaves the customer app at the `latlong_serviceable` → `lead_allocated` transition, carried by POST /api/chat/event (customer:backend/src/routes/chat.js:161) and echoed back over SSE. It re-enters the world at the CSP app as a CleverTap FCM push w…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Serviceability is never actually checked. The client fires latlong_serviceable unconditionally with a TODO admitting it (customer:android/app/src/mai… · The IVR contact the customer is told to save is hardcoded in the Android client: 'Wiom Support' / '9876543210' (customer:android/app/src/main/java/in… · No allocation logic is observable in any of the three repos. 'Demand Allocation OS' / demand-allocation-service is referenced by name only. · assignmentSource (NEW/RETRY/REALLOCATION) — the sole model of allocation provenance in the CSP app — has no backend field and always reads 'NEW' (csp… · The customer app has no analytics of any kind, so the lead funnel cannot be measured before the CSP push.

> ⚠️ **REFUTED — not a distinct workflow.** NOT A WORKFLOW — fails the group's own test. The profile concedes it: 'Allocation is therefore a transition, not a workflow with its own closure', 'Not a state machine on the CSP side', 'CS…

### `my-team-roster` ↻ — My Team — CSP technician & manager roster
**CSP partner (owner of the login number). Manager and Technician records are created *about* other people; those people never see this surface. · CSP-app configuration register (standing roster), not a task workflow · built yes · confidence high**

Lets a CSP partner register, edit, and deactivate the people who can execute work on his behalf: a Manager tier (delegated app permissions) and Team Member / technician tier (executors the CSP can assign install, restore and NBREC tasks to). It is the registe…

**Wire.** Nav graph `myteam_graph` (myteam_home → myteam_add). Wire: GET /api/csp-users?size&page&role&sort&status=ACTIVE · GET /api/csp-users/{id} (id = alphanumeric csp_id for OWNER/ADMIN or numeric executor_id for TECHNICIAN) · POST /api/csp-user…
**Entries.** **Drawer item "menu.team"** (CSP opens the app drawer and taps the Team row) · **Deep link segment `team`** (Push/notification or external link whose first path segment is `…) · **Slot tap on My Team home (Main Phone / Manager / Team…** (CSP taps one of the three role slot cards; sets pendingSlotRole…) · **Edit pencil on an existing member** (CSP taps the edit affordance on a filled slot; beginEdit prefill…) · **Inline "+ Add new" inside the Install / NBREC executor…** (CSP is assigning an install or NBREC task, has no suitable techn…)
**States (12).** `Loading`(C) · `Success(members)`(M) · `Error(team.error.loadFailed)`(C) · `Member role = TECHNICIAN (client TEA`(S) · `Member role = MANAGER`(S) · `Member role = MANAGER_PLUS`(S) · `Member role = OWNER (client MAIN_PHO`(M) · `Member status = ACTIVE`(S) · `Member status = INACTIVE`(S†) · `Add/Edit form submitting`(C) · `CannotBeManager`(C) · `Conflict (HTTP 409)`(S)
**Terminal.** Per-member: the record reaches status=INACTIVE. There is no DELETE endpoint — removal is a status PATCH, and because the list query hardcodes status="ACTIVE" the member simply stops appearing. The roster itself has no terminal state: it is a standing register re-fetched by load() on every mutation…
**Funnel.** instrumented — screen_viewed — fired automatically per nav destination; myteam_* routes are mapped to Module.MYTEAM (csp:app/src/main/java/com/wiom/csp/MainActivity.kt:165,188 · csp:core/data/sr…
**Spec home.** csp:docs/features/my-team/FEATURE_STATUS.md — the only feature doc, and it is stale: it declares `current_version: v0 (stub)`, `status: Awaiting spec — placeholder scree… · **Escalation class.** None (ES0). No escalation ladder, timer, or nudge attaches to a roster row anywhere in the code. Correct per…
**Cross-app boundary.** REAL, and it is a one-way identity handoff into the Technician App. The CSP creates a person with POST /api/csp-users role=TECHNICIAN (csp:core/data/src/main/java/com/wiom/csp/core/data/repository/RealTeamRepository.kt:40-52,166). That person then authenticat…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Feature doc is a lie by omission: csp:docs/features/my-team/FEATURE_STATUS.md:3-9,13 still says "v0 (stub) — Awaiting spec — placeholder screen activ… · Pagination is hardcoded: getTeam() always requests size=50, page=0 and never reads totalPages (csp:core/data/src/main/java/com/wiom/csp/core/data/rep… · TeamMemberAddedSignal has no emitter. HomeViewModel observes it and injects the new member into installExecutors (csp:feature/home/src/main/java/com/… · Manager permissions are not really a set. togglePermission() early-returns for INSTALLATION_SERVICE (csp:feature/my-team/.../MyTeamViewModel.kt:174-1… · Main Phone is client-fiction. The row is synthesized from SessionManager.loginPhone or scraped out of JWT claims, and any server-sent MAIN_PHONE row…

> ⚠️ **9 corrections, 6 missed on adversarial re-read — profile still shaky.** FALSE — purpose: "It is the register that populates every executor picker in the app." No executor picker reads this roster. Install/NBREC/Shifting pickers are filled by GET /home/executors…

### `renewal-recharge-habit` ↻ — Renewal / Recharge Habit
**Active customer (customer app chat, plan selection, payment). CSP partner runs a parallel batch rail for the connections they own (ISP Recharge module + connections drilldown). · recurring lifecycle loop with a terminal decay path; two independent rails for the same money · built yes · confidence high**

Keep a live connection live — carry the customer from an expiring plan through recharge back to active, and when they do not recharge, walk them down grace period → NetBox pickup. This is the recurring money and the retention spine.

**Wire.** Customer rail: purpose="recharge" + plan_id on POST /api/payments/create-order (customer:backend/src/routes/payments.js:16, :192-204; customer:android/app/src/main/java/in/wiom/chatx/data/remote/PaymentApiService.kt:30-34, PlanDto :76-84)…
**Entries.** **Recharge CTA from active — pre-buying while the curren…** (Customer asks about plan status or recharge in the active state…) · **Recharge CTA from grace_period — the net is already pa…** (plan_expired fires the customer into grace_period; on_entry rend…) · **Recharge from pickup_scheduled — last chance before th…** (grace_expired moved the customer to pickup_scheduled; recharge S…) · **PlanSelectionScreen → chatPayment with purpose=recharg…** (openPlanPage CTA; plan tap carries planId and pricePaise into th…) · **Time, not the customer — the 15-minute planExpiry job** (Cron sweep finds ACTIVE customer_plans with expires_at <= now, o…)
**States (10).** `active with an ACTIVE plan`(S) · `QUEUED plan (pre-bought renewal)`(S) · `seamless rollover`(S) · `grace_period`(S) · `pickup_scheduled`(S) · `netbox_returned`(S†) · `recharge order PENDING / SUCCESS / F`(M) · `recharge SUCCESS → plan_renewed → ac`(S†) · `CSP rail: RechargeStatus PENDING / V`(S) · `CSP rail dialog machine: None → Conf`(C†)
**Terminal.** The loop has two exits and they are opposite. Success exit (repeating, not final): recharge order SUCCESS → planOps.createCustomerPlan → for a grace_period/pickup_scheduled user, plan_renewed → active pushed over SSE; for an active user, a QUEUED row that later rolls over seamlessly. Decay exit (fi…
**Funnel.** instrumented — recharge_customer_selected (csp:core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsTracker.kt:152, fired at csp:feature/recharge/src/main/java/com/wiom/csp/feature/…
**Spec home.** customer:context/CUSTOMER_JOURNEY.md (install + renewal lifecycle flows) · customer:context/renewal_workflow_templates.csv (renewal copy incl. pickup/refund/security-dep… · **Escalation class.** For the customer there is no escalation ladder, only a decay ladder that runs on time rather than on attentio…
**Cross-app boundary.** Two boundaries, both leaky. (1) Customer app ↔ CSP app around the same connection: the CSP sees a customer needing money as a row with statusDetail == "recharge.pending" plus a planExpiryDate on RechargeCustomer (csp:core/model/.../recharge/RechargeModels.kt:…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Two rails, one debt, no reconciliation. The customer can recharge themselves in the customer app (POST /api/payments/create-order purpose=recharge, c… · The CSP rail asks the partner to attest, not to transact: "क्या आपने {count} कनेक्शन का रिचार्ज किया?" / "यह कार्रवाई वापस नहीं हो सकती।" (csp:app/sr… · recharge_link_sent is fired from the wrong place (csp:feature/recharge/.../RechargeCustomerListScreen.kt:350) — a live instrumentation defect, not a… · Known open question on the CSP rail: the success dialog ("बढ़िया!") fires before releaseCommission runs — OQ-5 in csp:docs/features/recharge-batch-fl… · No reminders anywhere. Everything the customer sees about an approaching or elapsed expiry is pull-only chat: grace_period's on_entry fires when the…

> ⚠️ **5 corrections, 3 missed on adversarial re-read — profile still shaky.** MATERIALLY INCOMPLETE — "two independent rails" is wrong; there are THREE. The CSP app ships a full recharge-automation module the profile never mentions: csp:feature/recharge-automation/sr…

### `technician-job-execution` ↻ — Technician Job Execution
**technician (field executor, Hindi-first, budget Android, delegated by one CSP) · multi-family execution workflow, single app, server-driven state · built yes · confidence medium**

A technician opens a job his CSP delegated to him, travels to site, and walks it to a proof-backed close inside a single-CTA execution workspace — the 29-route install wizard (s3→s33), the restore proof/diagnose flow, or the NetBox pickup photo capture. This…

**Wire.** On the wire the technician IS a CSP. Feed and drilldown are the CSP app's own endpoints — GET home/feed and GET home/tasks/{id} (technician:core/network/src/main/java/com/wiom/technician/core/network/service/HomeApiService.kt:16-20) — sepa…
**Entries.** **Cold open / pull-to-refresh of the task feed** (Technician opens the app or refreshes; refreshOnOpen calls refre…) · **OTP login → session → feed** (POST api/auth/verify-otp returns access_token + user.id, stored…) · **FPN full-screen push auto-routes straight into the dri…** (FpnEventBus event: 'for the technician, an FPN means a job has b…) · **CleverTap deep-link push (page_name → drilldown / wall…** (openPage parses CtPageName from the push payload and emits a Fee…) · **Task-card tap → drilldown, which fire-and-forget acks…** (DELEGATED_NOT_STARTED triggers an unconditional POST accept-assi…)
**States (22).** `INSTALL / DELEGATED_NOT_STARTED`(S) · `INSTALL / DELEGATED_IN_PROGRESS`(S) · `INSTALL / SLOT_CONFIRMED`(S) · `INSTALL / DELEGATED_OVERDUE`(S) · `INSTALL / ARRIVED_AT_SITE`(S) · `INSTALL / IN_PROGRESS, FEE_COLLECTIO`(S) · `INSTALL wizard sub-state (s3…s33)`(C) · `INSTALL / INSTALL_SUBMITTED`(S) · `INSTALL / VERIFICATION_PENDING`(S) · `INSTALL / RESOLVED`(S†) · `INSTALL / INSTALLATION_REPORTED_FAIL`(S†) · `RESTORE / DELEGATED_NOT_STARTED, DEL`(S) · `RESTORE / WORKING`(S) · `RESTORE / ESCALATED_CSP_ACTIVE, ESCA`(S) · `RESTORE / VERIFICATION_PENDING`(M) · `RESTORE / CUSTOMER_DENIED`(S) · `RESTORE / RESOLVED`(S†) · `RESTORE / RECLASSIFIED`(S†) · `NETBOX / PENDING_PICKUP`(S) · `NETBOX / IN_PROGRESS (reason PICKUP_`(S) · `NETBOX / PROOF_SUBMITTED`(S) · `NETBOX / RESOLVED`(S†)
**Terminal.** Install: the technician enters the customer's 4-digit Happy Code (closeStep OTP_VERIFIED) and then submits a 5-star rating (closeStep RATING), which clears the resume cache, resets the flow and pops the wizard back to home; the task's server terminal is RESOLVED, or INSTALLATION_REPORTED_FAILED on…
**Funnel.** **none — uninstrumented**
**Spec home.** technician:docs/BACKEND_SPEC_TECHNICIAN_FEED.md (feed contract; the delegated-state list at :67; the exact response shape at :73-93) · technician:docs/API_STATUS.md (wha… · **Escalation class.** None by design. ES-07 places the technician outside the escalation system entirely — no escalation policy may…
**Cross-app boundary.** Technician app → csp-gateway → (documented) customer app. The customer's chat state machine mirrors this job step for step: tech_assigned → rohit_assigned, tech_arrived → rohit_arrived, payment_completed → installation_payment_completed, wifi_configured → wif…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** Server-side execution is dead. Every install action returns 500 — 'Access denied: not permitted to perform MARK_ARRIVED on resource INSTALL_COMMAND'… · The feed itself falls back to hard-coded MOCK_TASKS on any failure (technician:feature/home/src/main/java/com/wiom/technician/feature/home/FeedViewMo… · DELEGATED_OVERDUE is a dead end: a negative banner reading 'समय निकल गया' / 'CSP से बात करें' with no CTA, because the state falls through ctaFor's e… · RestoreState.fromString maps any unrecognised server state to VERIFICATION_PENDING (technician:feature/home/src/main/java/com/wiom/technician/feature… · Wallet is 401 across every endpoint because partner-service rejects the CSP-gateway JWT (technician:docs/API_STATUS.md:31-35), and it carries no per…

> ⚠️ **12 corrections, 7 missed on adversarial re-read — profile still shaky.** REPO CONFIRMED (correcting the earlier pass): technician = /Users/wiom/wiom-technician-lottery-sunset, wiom-tech/Technician-App, branch lottery-sunset, HEAD 1a3e56ad03d3a65d36c01174096f8111…

### `welcome-internet-first-recharge` ↻ — Welcome Internet → First Recharge
**Newly installed customer (customer app chat). CSP/technician deliver the education about it at the end of the install wizard but never see the conversion. · doctrine-named journey stage; in code, a free customer_plans row plus one unmarked pass through the generic recharge path · built **NO** · confidence low**

Give the newly installed customer a short free plan so they experience the flexibility of the model, then have them convert that experience into the first paid recharge — which the doctrine names as the acquisition event.

**Wire.** customer_plans.is_free_plan = 1 (customer:backend/src/db/database.js:166) — the only durable marker of Welcome Internet. Chat-side the day count travels as context var freePlanDays (customer:backend/data/event_registry.json:63, required on…
**Entries.** **Welcome Internet is created automatically on plan_acti…** (resolver.handleEvent('plan_activated', …, 'active') and planOps…) · **The "अगला रिचार्ज करें" CTA on happy_code — the only s…** (Entry into state happy_code (event rating_submitted)) · **Generic recharge CTA from the active state — indisting…** (Customer types/taps recharge, or opens check_plan_status, while…) · **CSP/technician-side education only: s30 Recharge Info…** (Wizard reaches s30 after s29 SpeedTest)
**States (4).** `free plan ACTIVE (is_free_plan = 1)`(S) · `active (chat lifecycle) during the f`(S) · `first paid customer_plans row (QUEUE`(S†) · `— no state named for First Recharge `(?)
**Terminal.** No code-defined terminal. The doctrine's terminal — "First Recharge = the acquisition event" — has no representation in any repo. The nearest derivable proxy is: the first customer_plans row for a user with is_free_plan = 0 and a non-null payment_order_id reaching status ACTIVE. Nothing computes, s…
**Funnel.** **none — uninstrumented**
**Spec home.** /Users/wiom/.claude/skills/wiom-design-ux/customer-adoption-doctrine.md:24 (Doctrine 8 Experience Before Revenue), :50-52 (stages 7 Welcome Internet, 8 Guided Adoption… · **Escalation class.** None, and per doctrine none is permitted in a form that applies pressure. WF-22 and the no-pressure visual do…
**Cross-app boundary.** CSP/technician app → customer app, education only, and the boundary is one-way and lossy. The installer's s30 screen tells the customer (via the CSP's mouth) that the net runs for `free_internet_for_days` and "इसके बाद रिचार्ज कस्टमर अपनी मर्ज़ी से करता है" (…
**Cross-cutting rules touching it.** _none name it_
**Gaps.** This is not a distinct workflow. Welcome Internet is one boolean column on a plan row; First Recharge is the generic recharge path executed once. Nei… · The previous pass's finding that this is doctrine-only is half right and half wrong, and the half it got wrong matters. Welcome Internet IS in code (… · The free plan is chosen by duration-matching against the paid catalog with a silent fallback: catalog.find(p => p.duration_days === freeDays) \|\| ca… · Welcome Internet's own copy undercuts its doctrinal purpose. Doctrine ST-09 requires the state to show remaining days, recharge rhythm, control and n… · There is no expiry-approaching surface during the free days. The only thing that happens when the free plan runs out is planExpiry's 15-minute sweep…

> ⚠️ **REFUTED — not a distinct workflow.** FALSE — "Welcome Internet is created automatically on plan_activated". Nothing in the customer repo fires plan_activated. The only two occurrences in customer:backend/src and customer:andro…

## §4 SUB-FLOWS (25)

*Reached only from inside a primary; inherits the parent's rules unless a rule names it.*

### `device-pickup-return` — NETBOX_RETURN — device collection from the customer (DevicePickupFlow)
**Parent: `netbox-recovery` · CSP · built yes · confidence medium · funnel instrumented**

"The Net Box has to come back — let me go get it, scan it, and prove I have it." The CSP (or their executor) collects a NetBox from a customer whose connection is closing, scans the device ID as proof, and hands the ver…

**States (16).** `CandidateState.PENDING_PICKUP`(S) · `CandidateState.IN_PROGRESS`(S) · `CandidateState.PROOF_SUBMITTED`(S) · `CandidateState.VERIFICATION_PENDING`(S) · `CandidateState.COMPLETED`(S†) · `CandidateState.CANCELLED`(S†) · `CandidateState.FAILED`(S†) · `verificationStatus ∈ {null, PENDING,`(S) · `ThresholdState ∈ {NORMAL, URGENT, OV`(S) · `PickupStep.SCANNER (client) — DEFAUL`(C) · `PickupStep.PHOTO_INFO / CAMERA (clie`(C) · `PickupStep.HELP_INFO / HELP_CAMERA_1`(C) · `PickupStep.VERIFICATION_PENDING (cli`(C) · `PickupStep.TICKET_DETAILS (client) —`(C) · `PickupStep.PHOTO_REVIEW → CONDITION `(C) · `Client submission state: SubmitResul`(C)
**Terminal.** DISPUTED / invisible. The client-side terminal is only a screen exit: onComplete(taskId) fired from VERIFICATION_PENDING's close, SUCCESS's done, or REWARD's done, which pops back to Home (feature/pi…
**Gaps.** DEAD STEPS — 6 of the 14 PickupStep values are unreachable on the shipped happy path. Nothing navigates to TICKET_DETAI… · FUNNEL BLIND ON THE MODAL PATH — the scan → confirmOcrRecovery → VERIFICATION_PENDING path emits no event after pickup_… · THREE DECLARED EVENTS NEVER FIRE — barcode_scanned (PickupFlowViewModel.kt:200), pickup_condition_selected (:212) and p… · NO PER-STEP SCREEN — the whole wizard is one nav route, so every step reports screen="pickup_flow" (RouteScreenMapper.k…

_Verified: 3 correction(s), 3 missed._

### `install-execution-wizard` — On-site install execution wizard (s3–s33)
**Parent: `—` · CSP partner and their delegated field technician (both run the identical wizard in the CSP app — there is no separate technician build on this machine). The customer appears only as a co-present participant: they pay the fee, receive and speak the Happy Code OTP, and are rated at s33. Cited: docs/features/install-flow/Install_Flow_Visual_Spec_v2.2.0.md:37 — "a sequential, single-session Android wizard run by the CSP (or their field technician) at the customer's home". · built yes · confidence high · funnel instrumented**

"Get this customer's connection live today" — the CSP or their technician, standing in the customer's home, walks one unbroken sequence (paperwork, fee, device, wiring, internet, speed, the customer's Happy Code and a r…

**States (18).** `SCHEDULED`(S) · `TECHNICIAN_ASSIGNED`(S) · `ARRIVED_AT_SITE`(S) · `INSTALLATION_IN_PROGRESS_PRE_FEE`(S) · `FEE_COLLECTION_PENDING`(S) · `INSTALLATION_IN_PROGRESS_POST_FEE / `(S) · `AWAITING_CUSTOMER_OTP`(S) · `RATING_PENDING`(S) · `IN_PROGRESS`(S) · `completed_step 0..7 (SELFIE / AADHAR`(S) · `INSTALL_SUBMITTED`(M) · `VERIFICATION_PENDING`(S) · `RESOLVED`(S†) · `INSTALLATION_REPORTED_FAILED`(S†) · `UNKNOWN (client sentinel)`(C) · `Wizard position s3…s33 (29 routes) +`(C) · `ConfigPhase (IDLE / SCANNING_WIFI / `(C) · `SpeedTestPhase (IDLE / TESTING_DOWNL`(C)
**Terminal.** TWO real terminals, and the shipped one contradicts the spec. (1) SUCCESS TERMINAL — s33 Rating, not s32 OTP. The agent submits the 5-star customer rating at s33; submitRating() calls closeStep(RATIN…
**Gaps.** SPEC TERMINAL IS WRONG. Install_Flow_Visual_Spec_v2.2.0.md:49 and :72 both name S32 Happy Code OTP as the completion mo… · SPEC FLOW ORDER IS WRONG in three ways. Spec :120 lists s4 (Transfer Info) — it does not exist in InstallationScreen.kt… · NO SURFACE CONTRACT. install-flow is the only major workflow with no sc_*.md on origin/main (home, restore, NBREC, assu… · NO SPEC FOR THE ROUTER AUTO-CONFIG MODULE (s26). The 'CleverTap Events Spec v1.0', 'AMENDMENT-03 DIFF E' and the 'GAP d…

> ⚠️ **11 corrections, 7 missed on adversarial re-read — profile still shaky.** ENTRIES — three, not one. (1) Task drilldown CTA: TaskDrilldownScreen.kt:579 and the completed_step-rescue branch at TaskDrilldownScreen.kt:585-589 b…

### `netbox-swap` — NetBox swap — replace a faulty device at a live connection
**Parent: `—` · CSP · built yes · confidence high · funnel **none****

"The customer's NetBox is dead — I put a new one in, and the app tells me whether Wiom can see it working before I close the service ticket."

**States (14).** `INTRO (+ reason bottom sheet)`(C) · `SCAN_NEW`(C) · `SCAN_NEW_SUCCESS`(C) · `PHYSICAL_SETUP`(C) · `PROCESSING`(M) · `VERIFYING`(M) · `PHOTO_EDU → PHOTO_CAPTURE → PHOTO_CO`(C) · `SUCCESS`(S†) · `NOT_VERIFIED`(S) · `FAILED`(S†) · `ERROR`(M) · `WIRE: state = REQUESTED \| PROVISION`(S†) · `WIRE: vl_result = CONFIRMED \| NOT_C`(S) · `UNKNOWN — the client polls a literal`(?)
**Terminal.** The SWAP terminates client-side on SUCCESS or FAILED. SUCCESS is server-owned and reached when S4 returns state == "COMMITTED" or vl_result == "CONFIRMED", or when S6 self-confirm succeeds (NetBoxSwa…
**Gaps.** NO SPEC. Zero spec artifacts on origin/main — no surface contract, no visual spec, no FEATURE_STATUS, no journey map. T… · NO FUNNEL. Not one of the 14 steps and not one of the 4 terminals emits an event. Success rate, abandon rate, where CSP… · TERMINAL DISPUTED for the parent ticket: AppNavGraph.kt:915-921 says the swap resolves it server-side; netbox_swap_labe… · PHOTO PROOF IS NOT PROOF. The three-screen photo sub-flow captures a bitmap that never leaves the device — onPhotoSubmi…

_Verified: 3 correction(s), 3 missed._

### `bank-account-management` — Bank account add / replace / deactivate
**Parent: `—` · CSP (Owner only for mutations; Admin can view the account but every add/replace/deactivate CTA is absent client-side and server-rejected — docs/features/wallet/surface-contract.md:1147-1149 INV-P2/P3/P4, :1174 INV-F6) · built yes · confidence high · funnel instrumented**

"Mera paisa kahan aayega" — the CSP Owner attaches (or swaps) the bank account that Wiom pays into, and until one is attached and verified no withdrawal is possible.

**States (14).** `AddBankStep.FORM`(C) · `AddBankStep.CONFIRM`(C) · `AddBankStep.PROCESSING`(C) · `AddBankStep.SUCCESS`(M†) · `AddBankStep.FAILURE`(M) · `IfscLookupState.IDLE / VALIDATING / `(C) · `BankAccountUiState.Loading / Error /`(M) · `DeactivateBankState (isVisible / isP`(C) · `bank_account.state = ACTIVE`(S†) · `bank_account.state = INACTIVE (deact`(S†) · `bank_account.state = PENDING`(?) · `bank_account.state = SUPERSEDED / DE`(?†) · `has_active_account = false → withdra`(S) · `Wallet-state gates on bank ops (ACTI`(M)
**Terminal.** DISPUTED between the code and the contract. Client terminal: AddBankStep.SUCCESS, reached the moment POST /wallet/bank-account returns success — the success screen renders the new bank name + masked…
**Gaps.** REPLACE IS UNREACHABLE. The whole replace path — the CTA, the warning dialog, the bank_set_primary event — is dead code… · DEACTIVATE IS UNREACHABLE. Nothing navigates to WalletRoutes.DEACTIVATE_BANK and nothing calls initDeactivate() outside… · THE BANK ACCOUNT DRILLDOWN HAS NO ACTIONS. BankAccountScreen.kt:230-241 computes bankOpsAllowed for ACTIVE/HOLD/FROZEN… · EMPTY-STATE ADD CTA MISSING AND THE EMPTY STATE IS NEARLY UNREACHABLE. BankAccountScreen.kt:242-278 renders title + blo…

> ⚠️ **8 corrections, 6 missed on adversarial re-read — profile still shaky.** THIS IS TWO MACHINES, NOT ONE. (a) Add/replace: AddBankStep { FORM, CONFIRM, PROCESSING, SUCCESS, FAILURE } (feature/wallet/src/main/java/com/wiom/cs…

### `bonus-qualification-window` — Bonus qualification window (half-monthly)
**Parent: `—` · CSP · built yes · confidence high · funnel **none****

The CSP finds out how much extra money this half-month has earned him, whether that number is still movable, and what to fix while the window is still open.

**States (20).** `BonusWindow.status = OPEN`(S) · `BonusWindow.status = CONFIRMED`(S†) · `BonusWindow.status = EXPIRED`(S†) · `tier_label = BASIC`(S) · `tier_label = GOOD`(S) · `tier_label = VERY_GOOD`(S) · `tier_label = AT_RISK`(S) · `tier_label = NOT_ELIGIBLE`(S) · `tier_label = NONE`(S) · `Wallet CycleSummary.bonus_status = P`(S) · `Wallet CycleSummary.bonus_status = F`(S†) · `Wallet CycleSummary.bonus_status = N`(S†) · `Wallet CycleSummary.bonus_status = N`(S†) · `comp_state = COMP_STATE_BONUS_AT_RIS`(S) · `comp_state = COMP_STATE_BONUS_SUSPEN`(S) · `comp_state = COMP_STATE_FINANCIAL_HO`(S) · `Bonus block render state: notEligibl`(C) · `Bonus block render state: belowFloor`(C) · `Bonus block render state: hasConfirm`(C) · `OPEN vs CONFIRMED is not visually di`(C)
**Terminal.** Primary terminal: the server flips BonusWindow.status from OPEN to CONFIRMED at the half-month boundary, at which point tier_label and amount_display are fixed and the money is credited — "cycle 2 on…
**Gaps.** NO FUNNEL. Zero events for a MONEY-tagged workflow. No bonus_block_opened, no at-risk banner impression or action event… · THE AT-RISK BANNER IS DEAD CODE IN PRODUCTION. The gate is data.bonusAtRisk && data.currentWindowOpen && compositeQuali… · THE BANNER'S OWN COPY IS UNFILLABLE. BonusAtRiskBanner reads data.atRiskMetric and data.daysBelowThreshold (EarningsDri… · OPEN vs CONFIRMED IS INVISIBLE TO THE CSP. BonusCycleEntry never reads window.status — 'confirmed and open use the same…

_Verified: 3 correction(s), 2 missed._


### `installation-payout-credit` — Installation payout credit issuance
**Parent: `earnings-cycle-payout` · CSP · built yes · confidence medium · funnel **none****

"मेरा इंस्टॉलेशन का पैसा आ गया" — the CSP finds out that the money for a completed NetBox installation has actually landed in their wallet, and can go see it in the ledger.

**States (11).** `INSTALL_COMPLETED (rating closeStep `(S) · `ELIGIBILITY_EVALUATION (rating / TAT`(S) · `INELIGIBLE / NOT_CREDITED`(S†) · `CREDIT_ISSUED (push in flight)`(S) · `PUSH_DROPPED_LOGGED_OUT`(C†) · `POPUP_PENDING (foreground)`(C) · `TRAY_POSTED (background/killed)`(C) · `PAYLOAD_INCOMPLETE_FALLBACK`(C) · `POPUP_DISMISSED (X)`(C†) · `WALLET_OPENED via CTA "कमाई देखें"`(C†) · `LEDGER_RECORDED (INSTALLATION_PAYOUT`(S†)
**Terminal.** Two different terminals, and only one of them is honest. The DURABLE terminal is server-owned: the `INSTALLATION_PAYOUT` ledger row in the wallet — it exists whether or not the CSP ever saw the push…
**Gaps.** NO spec of record. The celebratory popup, its copy, its dismissal semantics and the INSTALLATION_PAYOUT ledger type exi… · SPEC CONTRADICTION, unresolved: docs/features/wallet/surface-contract.md:1499 and docs/features/wallet/Wallet_Visual_Sp… · NO negative-path surface at all. Eligibility failure on rating/TAT/optical/zone produces silence: no push, no ledger ro… · NO in-between state. Between "install completed" and "credit landed" there is no pending/under-evaluation representatio…

_Verified: 3 correction(s), 2 missed._

### `negative-balance-payoff` — Negative-balance liability payoff
**Parent: `reconciliation-settlement` · CSP · built yes · confidence low · funnel **none****

"मेरा वॉलेट माइनस में है — मुझे कितना और कैसे चुकाना है": the CSP sees the amount they now owe Wiom instead of a balance they can withdraw, and pays exactly that amount in one locked step to get their wallet (and their…

**States (12).** `NO_LIABILITY (wallet.liability == nu`(S) · `LIABILITY_ACCRUED_WALLET_STILL_POSIT`(S) · `NEGATIVE_ACTIVE (balance_paise < 0, `(S) · `NEGATIVE_ACTIVE_NON_OWNER (same bala`(M) · `NEGATIVE_NON_ACTIVE (balance_paise <`(S) · `PAYOFF_METHOD (AddFundsStep.METHOD w`(C) · `PAYOFF_PROCESSING (AddFundsStep.PROC`(C) · `PAYOFF_SUCCESS (AddFundsStep.SUCCESS`(C) · `PAYOFF_FAILURE (AddFundsStep.FAILURE`(C) · `PAYOFF_PENDING (AddFundsStep.PENDING`(C) · `LIABILITY_DISCHARGED (server-side au`(S) · `UNKNOWN — "liability cleared" as a s`(?)
**Terminal.** DISPUTED / MISSING — this workflow has no agreed terminal. Three candidates exist and none of them closes it. (1) Client terminal: AddFundsStep.SUCCESS, but that is a purely local mutation — `newBala…
**Gaps.** NO FUNNEL. Zero analytics events on the entire path — not on the 'Pay ₹X' render, tap, method selection, submit, succes… · NO WIRE FOR THE PAYMENT. WalletApiService has eleven endpoints and none of them is add-funds or payoff (WalletApiServic… · NO SPEC FOR THE PAYOFF ACTION. wallet.cta.payOff, wallet.label.owed and addFunds.payoff.title/subtitle/cta (wallet_labe… · CODE CONTRADICTS THE LOCKED SPEC. The visual spec mandates a liability strip inside the wallet card whenever liability_…

> ⚠️ **REFUTED — not a distinct workflow.** This is not a distinct workflow — it is the payoff mode of `wallet-add-funds`, and that profile already documents it. Same route (WalletRoutes.ADD_FU…

### `netbox-order-payment` — NetBox order payment (wallet debit for device orders)
**Parent: `netbox-stock-order` · CSP · built **NO** · confidence medium · funnel **none****

"I need more boxes — what does this order cost me and can I afford it right now?" — a payment summary showing the order total against the wallet balance before the order is placed. As designed, the CSP never gets this m…

**States (10).** `RequestNewState.actionResult = Idle`(C) · `RequestNewState.actionResult = InPro`(C) · `RequestNewState.actionResult = Succe`(C†) · `RequestNewState.actionResult = Failu`(C†) · `walletShortfall (derived)`(C) · `orderAffordability = AFFORDABLE \| W`(C) · `orderEligibility = ELIGIBLE \| NOT_E`(C) · `pendingOrderQty + payoffCompletedSig`(C) · `Order lifecycle after placement (ser`(S) · `Payment outcome (SUCCESS / GENERIC_F`(C)
**Terminal.** NO TERMINAL — THE WORKFLOW CANNOT START. The route is not registered, so nothing reaches it. Were it revived, its terminal would be the local ActionResultState.Success → seed the order tracker → succ…
**Gaps.** ROUTE NOT REGISTERED. netbox_order_payment's composable() is commented out (NetBoxNavGraph.kt:308-320). The screen cann… · THE DEAD-CODE CHAIN IS DEEPER THAN THE LEAD SUGGESTS. NetBoxHomeScreen — which hosts the quantity sheet, the low-balanc… · EVEN IN V1 THE SHEET WAS PRE-EMPTED: amendmentOverlay defaults to true (AmendmentDebugStore.kt:56-57) and takes precede… · AFFORDABILITY IS MOCK-ONLY AND FAILS OPEN. PaymentDebugStore is documented as not shipped to prod (PaymentDebugStore.kt…

> ⚠️ **REFUTED — not a distinct workflow.** NOT A WORKFLOW — A SURFACE, the same pattern the prior pass caught with negative-balance-payoff. Its own code calls it one: "Surface 6b — Order Payme…

### `recharge-automation` — Agentic ISP recharge (AUTO_RECHARGE_FLOW)
**Parent: `renewal-recharge-habit` · CSP · built yes · confidence high · funnel **none****

"Get the customers whose ISP plan is due renewed — the app logs into my ISP portal and does it for me — and collect my commission for each one that goes through."

**States (15).** `UNCLAIMED (candidate.status default)`(S) · `PENDING (poll)`(S) · `IN_PROGRESS`(S) · `CLAIMED / SUCCESS`(S) · `FAILED (and any unrecognised status `(S) · `ErrorStatus: PARTNER_ACTION_REQUIRED`(S) · `ErrorSubStatus: USER_NOT_FOUND · USE`(S) · `RechargeProgressState: Idle · Trigge`(C) · `ProgressStep (renderer): LOGGING_IN `(C) · `CommissionReleaseState: Idle · Relea`(M) · `Commission screen (earnedAmount/tota`(C†) · `Session-local "recharged" map`(C) · `Session-local "paused" map: PausedRe`(C) · `Portal / credential pre-states: Port`(M) · `AutoRechargeStatus: pending · inProg`(S)
**Terminal.** DISPUTED — only the happy path has a terminal. SUCCESS PATH: the run ends when the CSP taps collect on the success bar, POST recharge/csp-app-confirmed/batch returns 200 (CommissionReleaseState.Relea…
**Gaps.** NO FUNNEL. Zero analytics calls in feature/recharge-automation (grep for Analytics\|track( across the module on origin/… · NO SPEC. No Visual Spec, Surface Contract or FEATURE_STATUS exists for this module anywhere under docs/features/ on ori… · THE WIRE IDENTITY IS SPLIT ACROSS A LIVE AND A DEAD PATH. AutoRechargeStatus(pending\|inProgress\|success\|failed) and… · ErrorStatus (PARTNER_ACTION_REQUIRED vs SYSTEM_ACTION_REQUIRED) NEVER REACHES THE PARTNER. The one-line promise of this…

_Verified: 3 correction(s), 2 missed._

### `recharge-batch-claim` — ISP recharge batch — collect, claim and release commission
**Parent: `—` · CSP · built yes · confidence high · funnel instrumented**

"I collected this month's cash from these customers today — tick them off in one go and get my commission moving."

**States (19).** `RechargeStatus.PENDING`(S) · `RechargeStatus.VERIFIED`(S) · `RechargeStatus.IN_PROGRESS`(S) · `RechargeStatus.SUCCESS`(S) · `RechargeStatus.FAILED`(S) · `RechargeStatus.UNCLAIMED`(S) · `RechargeStatus.CLAIMED`(S) · `RechargeStatus.DISBURSED`(S†) · `RechargeStatus.UNKNOWN`(S) · `RechargeUiState.Loading`(C) · `RechargeUiState.Error`(C) · `RechargeUiState.Loaded(customers, co`(M) · `RechargeDialogState.None`(C) · `RechargeDialogState.Confirmation(sel`(C) · `RechargeDialogState.Processing`(C) · `RechargeDialogState.CommissionCalcul`(M) · `RechargeDialogState.CommissionReleas`(M†) · `RechargeDialogState.Error(messageLab`(C) · `Education gate: seen / not-seen`(C)
**Terminal.** DISPUTED — the workflow has two different endings and neither is the money terminal. (1) Client terminal: RechargeDialogState.CommissionReleased, reached when POST recharge/csp-app-confirmed/batch re…
**Gaps.** TERMINAL: no claim-state truth. CLAIMED and DISBURSED are enum values with zero consumers in origin/main; the app never… · SUCCESS BEFORE THE FACT: the "बढ़िया! … कमीशन कुछ घंटों में ट्रांसफर हो जाएगा" dialog is shown from CommissionCalculate… · BUSINESS SUCCESS = HTTP 200: ReleaseCommissionResult.isSuccess is a hardcoded `true` with the comment "Reaching this ob… · ERROR DIALOG HAS NO RETRY: RechargeDialogState.Error's only button is "रद्द करें" → dismissDialog. A failed release aft…

_Verified: 3 correction(s), 2 missed._

### `sd-onboarding-deposit` — Security-deposit onboarding (₹20,000 partnership deposit)
**Parent: `sd-top-up` · CSP · built **NO** · confidence medium · funnel **none****

A newly registered partner puts down the one-time ₹20,000 partnership deposit by UPI and sees it confirmed, so capacity requests unlock.

**States (4).** `prompt_shown`(C) · `success_shown`(C) · `INITIAL_DEPOSIT / SECURITY_PAID / SE`(S) · `payment in-flight / payment failed /`(?)
**Terminal.** None in code — the flow cannot terminate because it never starts. Tapping the ₹20,000 CTA performs no payment and no server write; it navigates to the success screen and pops the prompt off the back…
**Gaps.** NO doctrine rule names this workflow. The listed IDs are the generic money/state/funnel rules that govern it (WF-13 mon… · UNREACHABLE IN PRODUCTION: the only entry is the DEBUG-build NetBox debug panel (NetBoxDebugScreen.kt:262). CSP_REGISTE… · NO PAYMENT: there is no UPI handoff, no payment endpoint, no idempotency token. The ₹20,000 CTA is a navigate() call · NO TERMINAL: the flow cannot complete; a partner who taps through sees a success screen that confirms money that never…

_Verified: 4 correction(s), 5 missed._

### `wallet-add-funds` — Wallet top-up (Add Funds)
**Parent: `csp-wallet-withdrawal` · CSP · built yes · confidence high · funnel **none****

"I owe Wiom money (or my wallet won't cover the NetBox order I'm trying to place), so I pay it from outside — UPI or a wallet app — and get back to what I was doing."

**States (7).** `INPUT`(C) · `METHOD`(C) · `PROCESSING`(C) · `SUCCESS`(C†) · `FAILURE`(C) · `PENDING`(C†) · `Injected verdict source: PaymentDebu`(C)
**Terminal.** DISPUTED / FAKED. The shipped terminal is client-invented: after a hard-coded 2.5s delay, `confirmAddFunds()` reads `PaymentDebugStore.paymentOutcome` — an in-memory debug StateFlow defaulting to "SU…
**Gaps.** NO PAYMENT GATEWAY. The single largest gap: `confirmAddFunds()` is a 2.5s `delay()` followed by a read of a debug flag… · TERMINAL IS FAKED, so the state owner column is a lie-in-waiting. Every state is client-owned today; in production PROC… · PENDING HAS NO RESOLVER. The one state that models real-world payment ambiguity is a dead end — no polling, no reconcil… · NO FUNNEL. Not one step-level event. Money-out has WITHDRAW_INITIATED/WITHDRAW_CONFIRMED; money-in has nothing (Analyti…

_Verified: 3 correction(s), 3 missed._

### `wallet-to-deposit-transfer` — Wallet → security-deposit cross-ledger transfer
**Parent: `csp-wallet-withdrawal` · CSP · built yes · confidence medium · funnel instrumented**

"Mere wallet ka paisa deposit me daal doon taaki naye NetBox mil jaayein" — the CSP moves spendable wallet money one-way into the NetBox/Security Deposit ledger so blocked device capacity gets released.

**States (9).** `CTA gate (pre-flow): available / blo`(M) · `BLOCKED (defensive screen gate)`(M) · `INPUT`(C) · `CONFIRM`(C) · `PROCESSING`(C) · `SUCCESS`(M†) · `FAILURE`(M) · `TIMEOUT / UNKNOWN OUTCOME`(?) · `Server-side ledger state (the real r`(S†)
**Terminal.** The 200 response to POST /wallet/transfer-to-deposit is the terminal event: the server writes both ledger legs atomically under one correlation_id, the client moves to TransferStep.SUCCESS, fires wal…
**Gaps.** TWO PARALLEL IMPLEMENTATIONS OF ONE INTENT. The spec'd, confirmed, ACTIVE-gated wallet flow (POST /wallet/transfer-to-d… · WF-13 VIOLATION ON THE PARALLEL RAIL. HomeViewModel.kt:131-158 and NetBoxViewModel.kt:1361-1378 debit the wallet via sd… · THE WORK STATUS HAND-OFF IS MISSING. काम की स्थिति names the exact money chain (kaam_ki_sthiti_context.md:112: deposit… · NO SPEC'D ENTRY THAT EXISTS: Visual Spec §17 (:994) promises a Wallet Home nav link; WalletHomeScreen.kt has none. The…

_Verified: 3 correction(s), 3 missed._

### `id-password-login` — User-ID + password login (dark fallback path)
**Parent: `csp-login-otp` · CSP · built **NO** · confidence high · funnel instrumented**

Nothing today — a partner or an internal user would sign in with a user ID and password instead of an OTP, but no one can reach the screen.

**States (6).** `Idle`(C) · `Loading`(C) · `Verified`(M†) · `Error(message)`(M) · `TechnicianRole`(M) · `UNREACHABLE (the real state of this `(C†)
**Terminal.** In code: AuthUiState.Verified → onVerified() → the same onAuthenticated pop as the OTP path. In practice: the workflow has no reachable terminal because it has no reachable entry — it is dead-but-com…
**Gaps.** Unreachable route: destination registered, callback wired, screen and repository call complete, entry point commented o… · No spec, no FEATURE_STATUS — GT-49 breach. · No password-recovery, no attempt limiting, no lockout copy anywhere in IdLoginScreen.kt. · Error copy is the raw server/exception string (IdLoginScreen.kt:72-73), which breaks the Hindi-first copy discipline th…

> ⚠️ **REFUTED — not a distinct workflow.** EXISTS = FALSE: this is a MODE of csp-login-otp, not a distinct workflow — the same pattern the earlier pass caught with negative-balance-payoff. Evi…

### `platform-initiated-exit` — Platform-initiated exit — B1 viability / B2 integrity
**Parent: `csp-exit-journey` · CSP · built yes · confidence low · funnel **none****

Wiom, not the partner, ends the partnership — either because the partnership is no longer viable (B1, explicitly "no wrongdoing") or because an integrity violation was verified (B2) — and the partner sees where they are…

**States (7).** `exit_class = B1_VIABILITY`(S) · `exit_class = B2_INTEGRITY`(S) · `B2 truncated timeline: S1 → S3 → S5 `(S) · `abortable = false (B2, permanently)`(S) · `timeline_display = "" for B2`(S) · `Internal risk classification R0/R1/R`(S) · `S1–S6 progression states`(S)
**Terminal.** EXIT_COMPLETE (S6) with final_status. B2 in particular can only terminate — there is no abort, no appeal surface and no dispute path anywhere in the app. As with the voluntary flow, the client has no…
**Gaps.** B1_VIABILITY IS A DOC-ONLY CLASS. It exists as one KDoc word (ExitStatusData.kt:17) and nowhere else: no client branch… · THE B2 TERMINAL HAS NEVER BEEN BUILT OR EXERCISED. No status__b2_complete fixture; no EXIT_COMPLETE rendering; no appea… · NO CLASS-AWARE ATTENTION. One banner fixture serves all three classes. A B2 termination and a partner's own voluntary d… · THE CI → B1 HAND-OFF IS UNWIRED. docs/BACKEND_CI_SPEC.md:30 names CI_EXIT_RECOMMENDED as a CI terminal, and the CI deta…

> ⚠️ **REFUTED — not a distinct workflow.** THIS IS A MODE OF csp-exit-journey, NOT A DISTINCT WORKFLOW — the same pattern as the previously-caught 'negative-balance-payoff'. It shares the endp…

### `delegated-actor-bridging` — Delegated-actor bridging (G8) — stalled-delegate nudge
**Parent: `es-escalation-ladder` · CSP · built **NO** · confidence low · funnel **none****

When the teammate a CSP handed a job to goes quiet past a threshold, the CSP — who still carries the commitment — would be told, once and quietly, with a way to reassign or take the job back.

**States (4).** `DELEGATED_NOT_STARTED`(S) · `DELEGATED_OVERDUE`(S) · `NUDGE_PENDING / NUDGE_DELIVERED / NU`(?) · `Reassign / take-over (the CTA the nu`(C)
**Terminal.** NO TERMINAL — by doctrine, deliberately, and this is a key finding rather than an omission. "No independent terminal. Delegate stalls never terminate on their own — the parent task class's curve and…
**Gaps.** DOC-ONLY. Nothing in the CSP app implements, references, or is named after G8. No page_name (CtPageName.kt:22-31), no F… · THE PARAMETER DOCTRINE CALLS "(exists)" DOES NOT EXIST HERE. escalation-plan-v0.2-ladder-capture.txt line 166 annotates… · THE CTA THE NUDGE WOULD LAND ON IS BROKEN IN THREE OF FOUR FAMILIES. WF-36 is explicit: "every nudge needs a CTA to lan… · NO TAKE-OVER PRIMITIVE FOR INSTALL. "Take over" is half the promised CTA and install has no equivalent of RECALL_TASK…

> ⚠️ **REFUTED — not a distinct workflow.** NOT A DISTINCT WORKFLOW — it is rung A2 of task-delegation's parent attention ladder, i.e. a single silent push plus the CTA it lands on. Its own sta…

### `enforcement-standing-ladder` — Enforcement / account-standing ladder
**Parent: `quality-compliance-ladder` · CSP · built **NO** · confidence low · funnel **none****

The partner learns that Wiom has changed their standing on the platform — bonus held, new work tapered, account suspended, or account ended — and what, if anything, they can do about it.

**States (12).** `CAPABILITY_RESET (renamed CAPABILITY`(S) · `ENFORCEMENT_RESTRICTED`(S) · `ENFORCEMENT_SUSPENDED`(S) · `ENFORCEMENT_TERMINATED`(S†) · `RESTRICTION_LIFTED`(S) · `posture_state (Enforcement OS wire t`(S) · `exposure eligibility — vocabulary A `(S) · `exposure eligibility — vocabulary B `(S) · `exposure effectiveState — vocabulary`(C) · `comp_state = COMP_STATE_PAYOUT_FROZE`(S) · `exit_class = B2_INTEGRITY`(S†) · `UNKNOWN — no client enum exists`(?)
**Terminal.** Disputed and, in the app, effectively absent. On paper the terminal is ENFORCEMENT_TERMINATED / posture_state = TERMINATED, realised as an Exit OS B2_INTEGRITY exit that ends in wallet SETTLING → CLO…
**Gaps.** NOT BUILT — correcting the lead's built:true. There is no enforcement enum, no repository field, no renderer branch and… · No spec home at all. No docs/features/enforcement/, no Enforcement OS state table in the repo, and the LOCKED Banner Sy… · Stale vocabulary in the locked spec: Banner Spec §6.1 (:198) still says CAPABILITY_RESET after Lock Patch 7 (:435) rena… · Two rungs strand the partner. ENFORCEMENT_SUSPENDED and ENFORCEMENT_TERMINATED are CRITICAL, non-dismissible, subtitle…

> ⚠️ **8 corrections, 6 missed on adversarial re-read — profile still shaky.** The JSON field `built: true` contradicts the profile's own first gap ('NOT BUILT — correcting the lead's built:true'). Correct value: built = false…

### `install-decline-exit` — Install decline / exit ("काम छोड़ें")
**Parent: `install-task-lifecycle` · CSP · built yes · confidence high · funnel instrumented**

When the CSP realises they cannot do an install they have already claimed, they name a reason and hand the candidate back instead of sitting on it until the deadline sweeps it.

**States (10).** `HIDDEN (no exit affordance)`(C) · `AVAILABLE_TERTIARY`(C) · `AVAILABLE_KEBAB`(C) · `REQUESTED (catalog in flight)`(C) · `SHEET_VISIBLE`(C) · `REQUESTED_BUT_INVISIBLE (silent no-o`(C) · `SUBMITTING`(M) · `SUBMIT_FAILED`(C) · `CARD_REMOVED (client closure)`(C†) · `INSTALLATION_REPORTED_FAILED (server`(S†)
**Terminal.** POST /install/candidates/{id}/actions/report-installation-failed returns success → client removes the card and toasts; server moves the candidate to INSTALLATION_REPORTED_FAILED. The overlay itself h…
**Gaps.** TWO CONTRADICTORY VISIBILITY RULES FOR ONE OVERLAY. The repository derives TaskDetail.exitAvailable with a DENYLIST (IN… · SPEC CONTRADICTS CODE ON WHERE EXIT IS AVAILABLE. Build Instructions v1.4 line ~137 says exit shows on "All [states] ex… · SPEC CONTRADICTS CODE ON FORM. Spec §7 mandates a text link in brand.primary / bodySmall 12sp "below timeline"; code sh… · COPY DRIFT: spec and the group lead both name this "नहीं कर पाएँगे" / "मना करें"; the shipped label is "काम छोड़ें" / "…

> ⚠️ **5 corrections, 4 missed on adversarial re-read — profile still shaky.** WIRE IDENTITY over-claim: "Visibility is 100% client-derived; no exit_available on the wire" is too broad. `TaskDetail.exitAvailable` is a real model…

### `swap-self-attestation-escape` — Stuck-executor escape in NetBox swap (retry → exhaust cap → self-attestation)
**Parent: `netbox-swap (entered from the RESTORE task drilldown)` · CSP · built yes · confidence medium · funnel **none****

When Wiom's own telemetry cannot confirm a NetBox the CSP has physically already swapped, the CSP gets to say "मेरी तरफ से हो गया" and close the job on his word instead of being trapped in front of the customer.

**States (12).** `VERIFYING`(M) · `Server swap.state = REQUESTED / PEND`(S) · `Server vl_result = CONFIRMED / NOT_C`(S) · `NOT_VERIFIED`(C) · `canSelfConfirm = false (retry-only)`(C) · `canSelfConfirm = true (escape unlock`(C) · `SELF_CONFIRMING`(M) · `SUCCESS`(M†) · `FAILED`(S†) · `ERROR (blocking full-screen)`(M) · `ABANDONED`(S†) · `commit_reason (e.g. CSP_OVERRIDE) / `(S)
**Terminal.** SUCCESS on a self-confirm 2xx (server commits custody with CSP_OVERRIDE), or SUCCESS on server state == COMMITTED / vl_result == CONFIRMED, or FAILED (non-retryable, ops owns it), or ABANDONED via S7…
**Gaps.** NO SPEC AT ALL. A shipped flow with 7 backend endpoints, a money/custody-committing override, and a hardcoded legal att… · NO INSTRUMENTATION AT ALL (see funnel). The CSP_OVERRIDE rate — the single number that tells you whether the escape is… · THE ATTESTATION IS INVISIBLE AND ENGLISH-ONLY. NetBoxSwapViewModel.kt:495-497 sends "I confirm the customer's internet… · THE UNLOCK GATE IS CLIENT-OWNED. canSelfConfirm is computed in the ViewModel (NetBoxSwapViewModel.kt:357-369) from serv…

> ⚠️ **5 corrections, 5 missed on adversarial re-read — profile still shaky.** "CSP_OVERRIDE IS INVISIBLE AFTER THE FACT … only logged (RealSwapRepository.kt:181); no client state field holds them" is HALF FALSE. commit_reason /…

### `threshold-attention-ladder` — Threshold / deadline urgency ladder (NORMAL → URGENT → OVERDUE)
**Parent: `es-escalation-ladder` · CSP · built yes · confidence high · funnel **none****

The CSP sees, without opening anything, which of today's jobs are still comfortable, which are getting tight, and which are already late.

**States (6).** `NORMAL`(S) · `URGENT`(S) · `OVERDUE`(S) · `Client-derived threshold (the shadow`(C) · `Countdown-vanished (install P74 and `(C) · `Second ThresholdState enum (pickup m`(S)
**Terminal.** None. This ladder has no terminal — it is a display posture that rides whatever task it is attached to and stops existing when the host task reaches ITS terminal (card filtered out of the feed). OVER…
**Gaps.** No funnel at all — not one event fires on a NORMAL→URGENT or URGENT→OVERDUE flip. This is the named blocker for the §0… · Two wire names ship simultaneously (timer_state on the feed card and restore detail; threshold_state on the drilldown a… · Client re-derivation violates the state-driven-renderer law (RD-01): IstFormatter.kt:143-149 computes its own <4h URGEN… · ESC-DB-1 (defect against locked D-6 / ST-21): install P74 and slot countdowns silently vanish at zero (TaskCard.kt:301…

> ⚠️ **5 corrections, 4 missed on adversarial re-read — profile still shaky.** Enum citations are off and they carry the terminal argument. `enum class ThresholdState { NORMAL, URGENT, OVERDUE }` is core/model/.../TaskDetail.kt:…

### `delegated-automation` ↻ — Delegated Automation (CSP-configured standing instructions to technicians)
**Parent: `—` · Configured by the CSP partner in the CSP app; received by the technician in the Technician App. Nothing in the customer app. · built **NO** · confidence low · funnel **none****

Doctrine intent: let the CSP configure standing instructions in advance that Wiom then executes on his behalf against his technicians — e.g. "notify technician 15 minutes before appointment", "notify technician when cus…

**States (0).** _none recorded_
**Terminal.** Not applicable — no state machine exists to terminate. I am deliberately not manufacturing one: there is no rule entity, no schedule entity, no send log, no counter, and therefore no owner and no ter…
**Gaps.** NOT DISTINCT AS A BUILT WORKFLOW — it is not a mode or branch of another workflow either; it simply does not exist in c… · LOCKED requirement unimplemented — rule ownership: "the CSP owns the automation rules" (escalation-doctrine-capture-aug… · LOCKED requirement unimplemented — execution boundary: "Wiom only executes those rules" and may never independently ori… · LOCKED requirement unimplemented — visibility: "every communication sent under delegated automation must be visible to…

> ⚠️ **REFUTED — not a distinct workflow.** FALSE AND INVERTED — cross_app_boundary: "the only working CSP→technician contact is a manual masked IVR call" (citing csp:core/common/src/main/java/…

### `execution-blocker-reporting` ↻ — Execution Blocker Reporting
**Parent: `technician-job-execution` · technician (reporter); CSP and/or Wiom operations (recipient) · built yes · confidence high · funnel **none****

Give the technician a structured, non-negotiable exit when he cannot complete a delegated job — a fixed reason code rather than a free-text negotiation — so the job leaves his queue and someone else owns it. In the ship…

**States (5).** `BLOCKER_UNREPORTED`(C) · `REASON_PICKER_OPEN`(C) · `SUBMITTING`(C) · `REPORTED`(M†) · `MISSING — no post-report state exist`(?)
**Terminal.** The technician's terminal is NavigateBack: the drilldown closes and the task is expected to leave his feed. There is no confirmation screen, no 'reported' banner, no post-report state in the state en…
**Gaps.** ONLY ONE OF THREE FAMILIES HAS IT. NetBox pickup can be blocked; install and restore cannot (technician:feature/home/… · The generic POST tasks/{id}/actions/return-to-csp endpoint does not exist — unbuilt backend item B5 (technician:docs/CO… · ROUTING CONTRADICTION IN COPY. §9 v1.2 routes blockers to the CSP; the confirmation warning tells the technician 'वापसी… · FIRE-AND-FORGET SUBMIT. onReportUnable navigates back on success and on failure alike — the repository already collapse…

> ⚠️ **REFUTED — not a distinct workflow.** NOT A DISTINCT WORKFLOW — judged against the stated criterion, and the profile's own fields agree even though it sets built:true. Its kind reads 'exi…

### `install-slot-scheduling` ↻ — Install slot scheduling (CSP proposes, customer confirms)
**Parent: `—` · CSP partner (proposes, waits, reschedules) and customer (accepts or asks for another day). The technician is a downstream reader of the confirmed slot, not a party to the handshake. · built yes · confidence medium · funnel instrumented**

Fix the day the technician will come. The CSP names a date under a countdown; the customer accepts it in chat; the candidate becomes SLOT_CONFIRMED, which is the only state that unlocks technician assignment. A genuine…

**States (11).** `AWAITING_SLOT_PROPOSAL (CSP)`(S) · `AWAITING_CUSTOMER_SELECTION (CSP)`(M) · `AWAITING_CUSTOMER_SLOT_CONFIRMATION `(S) · `SLOT_CONFIRMED (CSP)`(S†) · `NEEDS_RESCHEDULING (CSP)`(S) · `SCHEDULING_FAILED (CSP)`(S†) · `slot_proposed (customer)`(S) · `slot_confirmed (customer)`(M†) · `slot_change_pending (customer)`(S) · `slot_breached (customer)`(S) · `cancel_refund_initiated (customer, f`(S†)
**Terminal.** The handshake closes successfully when the customer's acceptance lands as step `slot_confirmed` on the customer side and the candidate reads SLOT_CONFIRMED on the CSP side — the single state that ope…
**Gaps.** The customer's 'choose another day' path is a stub. customer:android/app/src/main/java/in/wiom/chatx/ui/screens/slot/Sl… · Both customer CTAs collapse to the same outcome: `openSlotPickerScreen` and `selectOtherSlot` map to identical TriggerE… · The customer's confirmed date is client-supplied, not echoed from the server's proposedInstallationDate — the client se… · Time-of-day is dropped in the CSP UI but still required on the wire, so every proposal carries "12:00"/"12:00" (csp:fea…

> ⚠️ **6 corrections, 7 missed on adversarial re-read — profile still shaky.** TERMINAL IS WRONG. 'SLOT_CONFIRMED … the single state that opens the ExecutorAssignmentSheet' is refuted twice: csp:feature/home/src/main/java/com/wi…

### `serviceability-waitlist` ↻ — Serviceability waitlist (not a distinct workflow — the not-serviceable branch, plus an unbuilt doctrine capability)
**Parent: `—` · Customer whose location fails a serviceability check (pre-auth prospect, or a paid customer whose address fails post-payment) · built **NO** · confidence medium · funnel **none****

Intended purpose per doctrine: turn a not-serviceable answer into a captured lead — record location/phone/interest, explain what happens next, and notify when coverage arrives, so stage 2 is "resolved-or-waitlist" and n…

**States (4).** `notServiceable (pre-chat)`(C) · `unserviceable (post-payment, BOOKING`(S) · `cancelled_refund_completed (CANCELLE`(S†) · `waitlisted / notify-when-available`(?)
**Terminal.** As a workflow of its own: none — it has no terminal because it is not a workflow. As a branch: the pre-chat variant has NO terminal at all (an unbounded client-side retry loop with no server record a…
**Gaps.** PLAINLY: serviceability-waitlist is NOT a distinct workflow and should not hold an inventory entry as one. It is the no… · No waitlist exists in any form: no table, no endpoint, no screen, no event, no notify-me. Repo-wide greps across all th… · Nothing is captured on refusal, which is the sharpest product gap. Doctrine requires capturing location/phone/interest… · Both branches violate the doctrine's "never a dead end" rule (customer-adoption-doctrine.md:45). Pre-chat is a literal…

> ⚠️ **REFUTED — not a distinct workflow.** CENTRAL WIRING CLAIM REFUTED: the unserviceable CTA does NOT fire `retry_serviceability`. customer:backend/data/states/install/unserviceable.json:20…

### `technician-work-delivery` ↻ — Technician Work Delivery
**Parent: `task-delegation` · technician (recipient); CSP (originator) · built **NO** · confidence high · funnel **none****

The claimed workflow: a CSP's assignment decision reaching the technician's phone as a push, so he learns about the job without polling. Tested against code, this is not a workflow — it is the delivery leg of the CSP's…

**States (6).** `CT_PUSH_RENDERED`(C) · `FPN_NEW_INSTALL / FPN_GENERAL`(C) · `APP_LAUNCHED`(C) · `OVERLAY_SHOWN`(C) · `NOTIFICATION_POSTED`(C) · `FEED_REFRESHED / DRILLDOWN_OPENED`(C)
**Terminal.** None of its own. Every branch terminates by refreshing the feed and handing control to technician-job-execution — this workflow's terminal is literally another workflow's entry, which is the structur…
**Gaps.** NOT A DISTINCT WORKFLOW — state this plainly. It has no server state, no terminal of its own, no surface the technician… · THE EARLIER REFUTATION WAS RIGHT FOR THE WRONG REASON. The technician app is not missing push handling — it has a compl… · POST push/register is declared with a typed request body and has ZERO call sites in the entire repository (technician:c… · DOCTRINE CONTRADICTION #1 (§12: Wiom-originated push → Technician = ✗). The only push channel actually wired is CleverT…

> ⚠️ **REFUTED — not a distinct workflow.** VERDICT UPHELD AND THE REASONING IS SOUND — this is a delivery mode, not a workflow. Confirmed independently: it owns no server state, every 'state'…

## §5 OVERLAYS (13)

*No journey of their own — they ride a host and are entered by system events, not intent.*

### `carry-fee-accrual` — Carry fee accrual on idle NetBoxes
**CSP · money · built yes · confidence high**

"Which of my boxes are costing me money every day, and how do I stop the bleed?" — the CSP sees a per-day charge on undeployed devices, opens the list of which ones, and returns or deploys them to end it.

**Wire.** GET /netbox/carry-fee-detail → NetBoxCarryFeeApiResponse{cost_header{total_daily_carry_fee_display\|_paise, carry_fee_device_count}, devices[]{netbox_id, state, idle_days, daily_carry_fee_*, accumulated_carry_fee_*, carry_fee_capped, accen…
**Entries.** **NetBox Home → "अभी ध्यान दें" carry-fee attention row** (Server sends attention_counts.carry_fee_active > 0 (or, on pre-V…) · **Home assurance strip → कमाई (earnings) chip → drilldow…** (CSP taps the earnings chip; the drilldown renders carry_fee_bloc…) · **Earnings drilldown carry-fee row → wallet ledger filte…** (Tap a carry-fee line item; routes to wallet_ledger?filter=penalty) · **NetBox inventory / device detail → per-device cost blo…** (Opening any device whose cost block is non-null; the state banne…) · **Server-driven unseen highlight on the carry-fee earnin…** (Server sets carry_fee_latest_entry.is_new_entry = true (entry.cr…)
**States (14).** `device.state = IDLE`(S) · `device.state = CUSTODIED`(S) · `device.state = OVERDUE_FOR_RETURN`(S) · `device.state = RETRIEVAL_PENDING`(S) · `device.state = RETURNED`(S†) · `device.state = DEPLOYED`(S†) · `device.state = WRITTEN_OFF`(S†) · `carry_fee_capped = true (flag, not a`(S) · `auto_return_reason = MAX_CARRY_FEE \`(S) · `effectiveReason = autoReturnReason ?`(C) · `accent_type = NORMAL \| WARNING \| U`(S) · `carry_fee_latest_entry.is_new_entry `(S) · `carryFeeState = NONE \| ACCRUING \| `(C) · `CarryFeeDetailUiState = Loading \| S`(C)
**Terminal.** There is NO money-side terminal. Accrual ends only at the DEVICE level — the box reaches RETURNED, DEPLOYED or WRITTEN_OFF, or carry_fee_capped flips true (accrual stops, liability stands). The charge itself is netted into the earnings cycle as a negative line and lands as a CARRY_FEE wallet-ledger…
**Funnel.** instrumented — strip_chip_opened {chip: "earnings", module: home}, screen_viewed {screen: "netbox_carry_fee_detail", module: "netbox"}, screen_viewed {screen: "netbox_device_detail", module: "ne…
**Spec home.** docs/features/netbox-module/NetBox_Visual_Spec_v2.2_FROZEN.md §1c Carry Fee Detail (lines 386-440) and §1a carry-fee strip (lines 227-231, 81-82) · docs/features/assuran… · **Escalation class.** none — carry fee maps to none of the four policy classes (Install / Complaint / Recovery / Renewal per ESCALA…
**Cross-cutting rules touching it.** `No rule ID in /Users/wiom/.claude/skills/wiom-design-ux/workflow-funnel-doctrine.md names carry fee, carry-fee accrual or the NetBox carry-fee surface — grep for "carry fee", "carry-fee" returns zero hits. The rules below apply by class (money workflow), not by name.`, `WF-13 — money and irreversible actions gated by explicit confirmation (line 75)`, `FN-13 — every drop in a money funnel step attributable to exactly one design element (line 211)`, `FN-14/FN-18 — instrument only decision-bearing exits (line 214)`, `GT-10 — instrument-before-ship: every funnel leg defined in spec before the leg ships (line 359)`, `WF-09 — no dead ends: every state reaches at least one exit (line 91)`, `ES-11 — human help path always visible on money screens (line 304)`
**Gaps.** The five-value carry-fee ladder in the discovery lead (NONE → ACCRUING → DUE_THIS_CYCLE → OVERDUE → WRITTEN_OFF) does not exist as a server state mac… · NO MONEY TERMINAL. Nothing in the client ever says a carry fee has been charged, settled or closed. A capped, unreturned device leaves the CSP with a… · OVERDUE_FOR_RETURN — the state the entire overdue scenario is built on — has no entry in stateLabelKey (RealNetBoxRepository.kt:416-431), so every de… · accent_type "CRITICAL" sent by the overdue fixture is not in the AccentType enum and silently degrades to NORMAL (RealNetBoxRepository.kt:458-463 vs… · Spec §1c.3 mandates a per-device वापस करें CTA on carry-fee rows (NetBox_Visual_Spec_v2.2_FROZEN.md:406-408, rule 21 at :82). The shipped row removed…

> ⚠️ **6 corrections, 4 missed on adversarial re-read — profile still shaky.** INVENTED STATE. `CarryFeeDetailUiState` has exactly TWO members — Loading and Success — there is no Error variant: `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxUiState…

### `liability-dispute` — Liability dispute / correction (W10)
**Host: `device-loss-liability (loss feed) and reconciliation-settlement (settlement detail) — it rides whichever charge is being contested` · CSP · built yes · confidence medium · funnel **none****

The partner says a charge against them is wrong, picks a reason, and is told it is under review and will not be taken from the next settlement.

**States (5).** `form_open (selectedReason pre-set to`(C) · `pending_shown`(C) · `disputeFlow NONE \| RAISED \| UNDER_`(C) · `DISPUTED_PENDING_REVIEW`(?) · `ops decision (accepted → forward cor`(?)
**Terminal.** ABSENT — and this is the key finding. Submitting the dispute performs NO network call: the CTA only navigates to the pending screen and pops the form, and both selectedReason and moreInfo are silentl…
**Gaps.** NO doctrine rule names this workflow — grepping workflow-funnel-doctrine.md for dispute returns only ST-06's body text… · NO SUBMISSION: the form posts nothing. The structured reason and free text are collected and discarded — DisputeFormScr… · NO TERMINAL: the pending screen has no CTA and no data source; a dispute can never resolve in the app · DEAD STATE FIELD: disputeFlow's four values (NONE/RAISED/UNDER_REVIEW/RESOLVED) are declared and settable but read by n…

_Verified: 3 correction(s), 4 missed._

### `post-login-permission-gauntlet` — Device permission gauntlet (cold-start, five steps)
**Host: `all — activity-level overlay above the NavHost, independent of login state` · CSP · built yes · confidence high · funnel **none****

Before the partner can use the app at all, Android is walked through — notifications, location, battery whitelist, draw-over-other-apps, and on Xiaomi the MIUI autostart toggles — so that pushes, FPN overlays and locati…

**States (8).** `PENDING`(C) · `REQUIRED`(C) · `DENIED`(C) · `PERMANENTLY_DENIED`(C) · `GRANTED`(C) · `SKIPPED`(C) · `XIAOMI_AUTOSTART_AND_LOCKSCREEN — ad`(C) · `currentStep == null (all resolved)`(C†)
**Terminal.** currentStep resolves to null — i.e. every applicable step is GRANTED or capability-SKIPPED — which fires onAllGranted, flips permsGranted, unmounts the overlay and shows a native Toast. There is NO u…
**Gaps.** Two parallel permission systems still ship: the live one (app/src/main/.../PermissionFlow.kt) and a fully-coded dead on… · Copy governance split: the live flow uses Android `R.string` resources (PermissionFlow.kt:918-1010), while app/src/main… · No terminal for the user: permanent denial is an unbounded strand with no skip, no back, no degraded-mode entry (Permis… · Not instrumented at all — no grant/deny/strand events, no OEM segmentation.

_Verified: 4 correction(s), 4 missed._

### `app-update-gate` — App update gate (in-app APK download and install)
**Host: `all — an activity-level dialog above the NavHost, so it can interrupt any screen including login` · CSP · built yes · confidence high · funnel **none****

The partner is told a newer app exists and is walked through downloading and installing it in place, without leaving for a store.

**States (8).** `no snapshot (null)`(C) · `Snapshot(isUpdateAvailable=true) — o`(S) · `Snapshot(forceUpdate=true) — nominal`(S) · `DownloadStatus.Idle`(C) · `DownloadStatus.InProgress(percent)`(C) · `DownloadStatus.Ready(apkPath)`(C) · `DownloadStatus.Failed(reason)`(C) · `install handed to the OS`(?)
**Terminal.** There is no in-app terminal. The workflow ends only extrinsically — the OS installer replaces the app and the process dies — or is abandoned by dismissal (clearSnapshot + DownloadStatus reset to Idle…
**Gaps.** `isForce = false` is hardcoded at the only call site (MainActivity.kt:286) — the server's force_update flag cannot actu… · No terminal, and a re-show loop every 60 s of foreground with no cadence bound — ES-15 (workflow-funnel-doctrine.md:302… · Zero instrumentation across the whole chain — no adoption curve for the update mechanism itself. · `update_message` is parsed off the wire (AppUpdateApiService.kt:21) and never rendered; the dialog always shows the sta…

_Verified: 4 correction(s), 6 missed._

### `attention-ack` — Unseen-update attention acknowledgement
**Host: `all task families (INSTALL, RESTORE, SHIFTING, NETBOX_PICKUP/NBREC, RECHARGE, OUTAGE)` · CSP · built yes · confidence medium · funnel **none****

The CSP sees how many updates landed on a task since they last looked, and opening that task clears the badge and tells Wiom they have actually seen them.

**States (10).** `latest_attention_version (absolute m`(S) · `acked_attention_version`(S) · `unseen_count (= latest − acked)`(S) · `UNSEEN (badge + timestamp rendered)`(C) · `LOCALLY_ACKED (optimistic clear)`(C) · `ACK_IN_FLIGHT / ACK_FAILED`(C) · `SERVER_ACKED (per-version)`(S) · `ACK_REFUSED_501 (NETBOX_PICKUP / NET`(S) · `409 ATTENTION_VERSION_STALE`(S) · `UNKNOWN — archived / attention-log r`(?)
**Terminal.** No durable terminal. The per-version terminal is server acked_attention_version == latest_attention_version, but the loop reopens every time the server bumps latest, so the workflow never ends while…
**Gaps.** Ack is a no-op for four of six task families — NETBOX_PICKUP, NETBOX_RETURN, RECHARGE, OUTAGE all 501 at the gateway (s… · POST /install/candidates/{id}/ack is declared on HomeApiService.kt:171-175 and never called by any repository or ViewMo… · POST /api/netbox-recovery/csp/{cspId}/candidates/{id}/ack is fully implemented (PickupApiService.kt:55-60, RealPickupRe… · RESTORE acks twice from two different places on two different triggers: HomeViewModel.kt:2555-2570 on detail load and R…

> ⚠️ **7 corrections, 6 missed on adversarial re-read — profile still shaky.** latest_attention_version location: the profile says it lives in `drilldown.install_details` / `drilldown.restore_details` citing HomeApiService.kt:96…

### `bell-inbox` — Bell — cross-surface attention inbox
**Host: `all — it is a routing layer over every other workflow's events` · CSP · built yes · confidence high · funnel **none****

One place where the CSP notices things that happened somewhere else in the app, and taps through to wherever the real truth lives.

**States (10).** `Loading`(C) · `Content (non-empty)`(M) · `Content (empty)`(C) · `Error`(C) · `item unread (is_read = false)`(S) · `item optimistically read`(C) · `item read (server-confirmed)`(S) · `grouped (grouped_count > 1, shared g`(S) · `source_class (5 values + UNKNOWN)`(M) · `archived / aged out`(S†)
**Terminal.** There is no client-side terminal. Per doctrine ST-16 / UAF §5b an item retires when it is BOTH read AND its underlying state is resolved, or at 7 days, whichever first, with a hard 50-item cap archiv…
**Gaps.** THE DEEP LINK IS BROKEN END TO END. The contract and every mock fixture send `deep_link` as a nav-graph route string (`… · Even a correctly shaped task deep link cannot land: BellNavGraph calls DeepLinkRouter.handleResult WITHOUT the openPage… · `policies_graph` — the contract's canonical example destination — is not in the DeepLinkRouter registry at all (no `pol… · Endpoint drift: the spec says GET /bell/items and POST /bell/items/{id}/read (FEATURE_STATUS.md v1 scope item 5, endpoi…

_Verified: 4 correction(s), 6 missed._

### `dues-escalation-w7` — Risk-triggered dues escalation (W7)
**Host: `reconciliation-settlement (the NetBox / security-deposit money module, F7 in the amendment screen set)` · CSP · built **NO** · confidence high · funnel **none****

Tell a CSP whose unpaid dues have crossed the safety line that no new NetBoxes will ship until it is cleared — while making unmistakably clear that existing connections, commission and payouts all keep running — and giv…

**States (5).** `Threshold breached / capacity frozen`(?) · `15-day grace clock running`(?) · `Settlement triggered (early reconcil`(?) · `Freeze cleared / capacity re-enabled`(?†) · `Provisioning-freeze posture on the g`(S)
**Terminal.** None reachable. Doctrine/prototype say the workflow ends when the freeze clears after settlement or top-up, but nothing in the app can observe or announce that: the screen has no state, no live dues…
**Gaps.** Unreachable route in production: netbox_escalation_notice is registered in the nav graph (NetBoxNavGraph.kt:214) but th… · Backend-TODO everywhere: no dues endpoint, no threshold field, no grace-clock field, no freeze flag. The nav-graph comm… · The debug trigger is inert — NetBoxViewModel.triggerNetBoxDebugEvent logs a warning and does nothing (NetBoxViewModel.k… · Hardcoded money on a money screen: the dues amount is the literal string "15,000" (EscalationNoticeScreen.kt:167), and…

> ⚠️ **REFUTED — not a distinct workflow.** NOT A WORKFLOW — a single stateless surface that hands off to two other workflows. In the app it is one screen with no state input (feature/netbox/…

### `es-escalation-ladder` — ES0–ES5 escalation ladder (per policy class)
**Host: `all task workflows, one curve per policy class (Install / Complaint / Recovery / Renewal), plus a cross-cutting delegated-work curve with no independent terminal` · CSP · built **NO** · confidence low · funnel **none****

Give every stalled job one honest, progressively louder path — from a quiet card to a real human or system that can actually finish it — so a customer never sits offline while a task rots and a CSP is never nagged about…

**States (7).** `ES0 — ambient`(S) · `ES1 — surfaced urgency`(S) · `ES2 — delivered nudge (silent push)`(?) · `ES3 — audible alert`(?) · `ES4 — overlay`(?) · `ES5 — authority transfer`(S†) · `Silent branch (deliberate non-escala`(S)
**Terminal.** Per class, ES5 = transfer to a named terminal authority. But the terminal authority is UNKNOWN for three of the four classes and is explicitly blocked: doctrine's §0 gate says the authority "is not a…
**Gaps.** Not built: zero code. No ES field, no rung enum, no curve config, no per-class parameters anywhere in origin/main. · Numbers are deliberately absent, not missing by oversight: §§7–8 are "EVIDENCE SLOTS ONLY… No value in these sections i… · Terminal authority unknown for three of four classes; only Complaint/Restore terminates end-to-end. Renewal's candidate… · Enabler E0.4 (foreground/current-screen telemetry) missing — the G1/G4/G5 gates that decide when to climb from ES1 to E…

> ⚠️ **REFUTED — not a distinct workflow.** NOT A DISTINCT WORKFLOW — it is the naming scheme over the other two profiles in this family. The profile itself concedes the shape: 'it IS rungs ES0…

### `fpn-overlay` — Full-page push notification (FPN) interrupt
**Host: `install-task-lifecycle` · CSP · built yes · confidence high · funnel instrumented**

When a new install lead lands, the app takes over the whole screen — waking the device and sounding an alert if it has to — so the CSP cannot miss it, and they either take the job or dismiss it.

**States (14).** `TRIGGER_ADMITTED`(S) · `DROPPED_LOGGED_OUT`(C†) · `APP_LAUNCH_ATTEMPTED`(C) · `FOREGROUND_OVERLAY (in-app full-page`(C) · `SYSTEM_OVERLAY (WindowManager)`(C) · `LOCK_SCREEN_NOTIFICATION (id 102)`(C) · `NOTIFICATION_FALLBACK (id 101)`(C) · `RENDER_FAILED`(C) · `ENRICHING (address / lat-lng backfil`(M) · `ACTED (primary_cta)`(C†) · `DISMISSED (× tap)`(C†) · `BACK_PRESSED`(C†) · `DIRECTIONS_TAPPED`(C) · `CONSUMED (session-scoped)`(C)
**Terminal.** Act, dismiss, or back — all three null _fpnOverlay, markConsumed(taskId) and stop the sound. There is NO TIMEOUT: nothing in FpnOverlayService or HomeViewModel auto-expires the overlay, so it persist…
**Gaps.** THE SHIPPED FPN OCCUPIES AN UNSANCTIONED LEVEL-3 CELL. UAF v1.5 activates exactly one L3 cell in v1 — customer-paid-rec… · No timeout and no declared fallback, both of which UAF makes preconditions of activating any L3 cell (Unified_Attention… · No spec doc anywhere in docs/features/ — the only behavioural record is code (AT-04). · fpn_delivered fires only on the CleverTap branch; the jsData `rohit_new_install` / `fpn_notification` branch delivers w…

> ⚠️ **5 corrections, 5 missed on adversarial re-read — profile still shaky.** CONSUMED state: 'a genuinely new server push calls markFresh to clear it deliberately' overstates coverage. markFresh is called ONLY on the CleverTap…

### `quality-compliance-ladder` — Quality compliance & recovery ladder (P15 correction window)
**Host: `Home → Assurance Strip → Quality (सेवा की स्थिति / service_status) full-page drilldown. Cross-links into the Earnings drilldown (bonus) and the CI Detail Surface. The composite state is also read by the Earnings drilldown to decide bonus eligibility copy.` · CSP · built yes · confidence medium · funnel instrumented**

The partner asks 'am I doing this well enough to keep my bonus and keep getting work?' and gets a named verdict, the exact metrics that are failing, and — while the correction window is open — a chance to fix it before…

**States (12).** `COMPLIANT`(S) · `AT_RISK`(S) · `NON_COMPLIANT`(S) · `RECOVERY`(S) · `INSUFFICIENT_DATA`(S) · `P15 window ACTIVE_RECOVERY`(S) · `P15 window ACTIVE_GRACE`(S) · `p15Active (client derivation)`(C) · `failing_metric_count`(M) · `Recovery block rendered without comp`(C) · `Empty / unrecognised composite strin`(C) · `Bonus tier band (BASIC \| GOOD \| VE`(S)
**Terminal.** There is NO terminal. This is a permanent-guidance posture that is visible exactly while true and is never 'completed'. RECOVERY is the closest thing to an exit rung but it exits back to COMPLIANT, a…
**Gaps.** No terminal and no completion evidence. RECOVERY resets to zero on regression and exits by silently vanishing; there is… · P15 ACTIVE_GRACE is PRD-UNVERIFIED (GS-13): the sub-enum is not defined in Quality OS v1.14 or Enforcement OS v1.10, ye… · No visible UNKNOWN state (ST-24): QualityCompositeDto.state has no enum and no safeEnum, defaults to "", and an unknown… · Client-side business logic in the mapper (RD-01/WF-42): failing_metric_count and the entire primary-failing list are re…

> ⚠️ **7 corrections, 6 missed on adversarial re-read — profile still shaky.** ENTRY CITATION WRONG: the Exposure→Quality SUSPENDED cross-link is not at feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/Ex…

### `restore-escalation-ladder` — Complaint escalation / authority transfer (Tier 0/1/2 → platform takeover)
**Host: `restore-flow (RESTORE task family); the same escalation_tier field also rides SHIFTING` · CSP · built yes · confidence high · funnel **none****

When a customer's connection stays down past its response/resolution window, the CSP is told the ticket has escalated and is given one last chance to fix it — until Wiom takes the ticket away and handles it itself.

**States (7).** `escalation_tier = 0 (not escalated)`(S) · `ESCALATED_CSP_ACTIVE (spec Tier 0/1)`(S) · `CUSTOMER_DENIED (re-escalation rung)`(S) · `ESCALATED_PLATFORM_TAKEOVER (spec Ti`(S†) · `RECLASSIFIED`(S†) · `VERIFICATION_PENDING (silent fallbac`(C) · `WORKING (what a real backend IN_PROG`(C)
**Terminal.** ESCALATED_PLATFORM_TAKEOVER — Wiom assumes control, the CSP loses every action, and the card leaves the feed. It is a real terminal for the CSP but it terminates into a blackout: no status line, no c…
**Gaps.** No funnel: zero analytics events for tier change, escalation entry, or platform takeover. Doctrine's own §0 Q1 states c… · escalation_tier is parsed and carried all the way into TaskDetail (core/data/.../RestoreRepository.kt:395, core/model/… · EscalationBadge.kt is dead code — a complete, styled component with no call site. · Orphan copy for a push channel that does not exist: notif.escalated_tier0 / notif.escalated_tier1 (app/src/main/assets/…

> ⚠️ **7 corrections, 5 missed on adversarial re-read — profile still shaky.** TERMINAL EVIDENCE MISCITED (load-bearing). The profile cites Restore_Flow_Visual_Spec_v1.1.md:237 twice — in the ESCALATED_PLATFORM_TAKEOVER state an…

### `wallet-posture-ladder` — Wallet posture ladder (ACTIVE → HOLD → FROZEN → SETTLING → CLOSED)
**Host: `Rides every money surface in the wallet nav graph: Wallet Home, Withdraw flow, Transfer-to-deposit flow, Bank Account, Deposit Detail, Ledger. Does not ride task surfaces.` · CSP · built yes · confidence high · funnel **none****

The partner opens the wallet and learns, in one glance, whether their money is theirs to move right now — and if not, why not and since when.

**States (10).** `ACTIVE`(S) · `HOLD`(S) · `FROZEN`(S) · `SETTLING`(S) · `CLOSED`(S†) · `exit_financial_status sub-state on C`(M†) · `ACTIVE + negative balance (देय राशि)`(C) · `Unrecognised wire value → laundered `(C) · `Stale / offline overlay on ACTIVE`(C) · `bank_account_summary.state = PENDING`(M)
**Terminal.** CLOSED is the single terminal state, entered only by EXIT_COMPLETED, and it is genuinely terminal in the contract: INV-S5 says no further transitions and INV-S4 makes SETTLING one-way into it. The su…
**Gaps.** The overlay is uninstrumented. No event fires on a posture transition, no event carries wallet.state, and no CT profile… · Only ctas.withdraw is consumed. add_bank_account, replace_bank_account, deactivate_bank_account and transfer_to_deposit… · Dead permission logic on Bank Account: bankOpsAllowed (ACTIVE \|\| HOLD \|\| FROZEN) is computed and never used — the s… · Unknown wire state is laundered to the most permissive posture (ACTIVE) rather than surfaced as UNKNOWN — a direct ST-2…

> ⚠️ **7 corrections, 6 missed on adversarial re-read — profile still shaky.** FALSE: 'only ctas.withdraw is ever read by the client' (wire_identity LEAD CORRECTION, and repeated in gaps). ctas.transfer_to_deposit IS consumed: `…

### `belief-break` ↻ — Belief Break (inform → mandatory quiz interrupt)
**Host: `—` · CSP partner only. No customer-app or technician-app surface exists — grep for belief/quiz across customer:. returns only two unrelated prose lines (customer:context/PRODUCT_CHAT_SYSTEM.md:157 and :736), and technician:. returns only a copied CleverTap channel constant (technician:app/src/main/java/com/wiom/technician/TechnicianApp.kt:40). · built **NO** · confidence high · funnel **none****

A one-time, non-skippable full-screen interrupt that replaces an old CSP mental model with a new commercial rule (carry fee, withdrawal governance, ₹300 recharge, ₹50 pickup, quality→bonus), then verifies the replacemen…

**States (8).** `Idle`(C) · `Inform`(C) · `Quiz`(C) · `AnsweredRight`(C) · `AnsweredWrong`(C) · `Complete`(C†) · `(spec-only) Submitting`(S) · `(forbidden) Skipped / Deferred / Nex`(?)
**Terminal.** Complete — reached identically from AnsweredRight (1.5 s auto-dismiss) and AnsweredWrong (ठीक है tap). Completion is written at ANSWER time, not at Complete: answerBeliefBreak calls completionStore.m…
**Gaps.** NOT SHIPPED. On csp origin/main (HEAD 151729f4, 2026-09-04) there is no feature/attention module, no BeliefBreak* class… · The branch is a dead-end, not a stream: origin/attention-v1 HEAD is b4f663ef dated 2026-04-30, exactly 2 commits ahead… · TWO INCOMPATIBLE WIRE SCHEMAS for the same workflow. main's PendingBeliefBreakDto sends flat display strings and an ind… · Doctrine contradicts itself on WHEN belief breaks fire, and the two halves are both marked locked. The doctrines-folder…

> ⚠️ **10 corrections, 6 missed on adversarial re-read — profile still shaky.** REFUTED — the headline architecture gap is false. Profile gap #9 says 'the branch nav graph implements the separate-screen reading (AttentionNavGraph…

## §6 Refuted — named by discovery, rejected on adversarial re-read (15)

*Real behaviour, but not a *workflow*: a mode, a branch, a surface, or a naming scheme over others. **Do not write per-workflow rules against these slugs** — write them against the parent named in the reason. They stay in §3–§5 with ⚠️ so the reasoning is visible where you meet them.*

| Slug | Why it is not a distinct workflow |
|---|---|
| `delegated-actor-bridging` | NOT A DISTINCT WORKFLOW — it is rung A2 of task-delegation's parent attention ladder, i.e. a single silent push plus the CTA it lands on. Its own state space is admitted non-existent by the profile itself ("NUDGE_PENDING / NUDGE_DELIVERED / NUDGE_ACTED / NUDGE_SUPPRESSED … None of it exists"); every state it does list (DELEGATE… |
| `delegated-automation` | FALSE AND INVERTED — cross_app_boundary: "the only working CSP→technician contact is a manual masked IVR call" (citing csp:core/common/src/main/java/com/wiom/csp/core/common/composables/ContactSection.kt:20-23 and csp:app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:177,346-348). The masked-IVR path is the CUSTOMER call… |
| `dues-escalation-w7` | NOT A WORKFLOW — a single stateless surface that hands off to two other workflows. In the app it is one screen with no state input (feature/netbox/.../ui/EscalationNoticeScreen.kt:55-63; the ViewModel parameter is `@Suppress("UNUSED_PARAMETER")` at :57 and the dues figure is the literal "15,000" at :167), reachable only from a… |
| `es-escalation-ladder` | NOT A DISTINCT WORKFLOW — it is the naming scheme over the other two profiles in this family. The profile itself concedes the shape: 'it IS rungs ES0 (NORMAL, ambient card) and ES1 (URGENT…)' — i.e. the threshold-attention-ladder — and its single shipped ES5 is ESCALATED_PLATFORM_TAKEOVER (feature/home/.../drilldowns/restore/Re… |
| `execution-blocker-reporting` | NOT A DISTINCT WORKFLOW — judged against the stated criterion, and the profile's own fields agree even though it sets built:true. Its kind reads 'exit / send-back sub-flow attached to technician-job-execution'. Verified shape: one text link → one dialog → one POST → NavigateBack. Every state it lists (BLOCKER_UNREPORTED, REASON… |
| `id-password-login` | EXISTS = FALSE: this is a MODE of csp-login-otp, not a distinct workflow — the same pattern the earlier pass caught with negative-balance-payoff. Evidence: it has no state machine of its own (it drives the identical AuthUiState declared at AuthViewModel.kt:20-27, via loginWithId at :103-124 on the SAME shared AuthViewModel inst… |
| `kyc-verification` | exists=false. This is not a multi-step stateful workflow — it is a single labelled surface. On origin/main KYC consists of exactly four artefacts: a route constant (feature/settings/src/main/java/com/wiom/csp/feature/settings/navigation/SettingsRoutes.kt:6), a Settings row (feature/settings/src/main/java/com/wiom/csp/feature/se… |
| `lead-allocation` | NOT A WORKFLOW — fails the group's own test. The profile concedes it: 'Allocation is therefore a transition, not a workflow with its own closure', 'Not a state machine on the CSP side', 'CSP side: no allocation state exists'. The customer-side states it lists (latlong_submission_pending, lead_allocated, unserviceable) are three… |
| `negative-balance-payoff` | This is not a distinct workflow — it is the payoff mode of `wallet-add-funds`, and that profile already documents it. Same route (WalletRoutes.ADD_FUNDS = "wallet_add_funds?payoffPaise={payoffPaise}", WalletRoutes.kt:28-33), same graph destination (WalletNavGraph.kt:118-140), same ViewModel state machine (AddFundsStep INPUT/MET… |
| `netbox-order-payment` | NOT A WORKFLOW — A SURFACE, the same pattern the prior pass caught with negative-balance-payoff. Its own code calls it one: "Surface 6b — Order Payment Summary" (`feature/netbox/.../ui/OrderPaymentScreen.kt:51`; `NetBoxNavGraph.kt:308`). It owns no state — it reads `RequestNewState` (`feature/netbox/.../ui/NetBoxUiState.kt:96-1… |
| `outage-flow` | wire_identity: 'task_family = "OUTAGE" — sixth value of the INV-H-20 enum, declared in TaskDetail.kt:12'. It is not declared anywhere — core/model/src/main/java/com/wiom/csp/core/model/TaskDetail.kt:12 is `val taskFamily: String,` with a trailing COMMENT `// INSTALL | RESTORE | NETBOX_PICKUP | NETBOX_RETURN | RECHARGE | OUTAGE`… |
| `platform-initiated-exit` | THIS IS A MODE OF csp-exit-journey, NOT A DISTINCT WORKFLOW — the same pattern as the previously-caught 'negative-balance-payoff'. It shares the endpoint (core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:30-33), the DTO (:679-692), the model (core/model/src/main/java/com/wiom/csp/core/model/ExitSta… |
| `serviceability-waitlist` | CENTRAL WIRING CLAIM REFUTED: the unserviceable CTA does NOT fire `retry_serviceability`. customer:backend/data/states/install/unserviceable.json:20 gives the 'दूसरा पता आज़माएं' CTA the action `send_message_customer_latlong_unserviceable_resubmit_checkstatus_if_yes` — a message-chain action that leads to another Yes/No bubble… |
| `technician-work-delivery` | VERDICT UPHELD AND THE REASONING IS SOUND — this is a delivery mode, not a workflow. Confirmed independently: it owns no server state, every 'state' listed is a branch of onMessageReceived, and every branch terminates by calling refreshFromSource and handing control to the drilldown (technician:app/src/main/java/com/wiom/techni… |
| `welcome-internet-first-recharge` | FALSE — "Welcome Internet is created automatically on plan_activated". Nothing in the customer repo fires plan_activated. The only two occurrences in customer:backend/src and customer:android are the handler itself (customer:backend/src/engine/resolver.js:542 comment, :543 condition). Like tech_arrived, it must be fired externa… |

Two of these deserve care. **`serviceability-waitlist` was refuted twice and the second refutation reversed the first** — with the customer app open, the code shows it *is* a branch, but there are **two** not-serviceable branches at different points with different owners (client-only pre-auth, server-owned post-payment) and different consequences (no record vs a 7-day auto-cancel-with-refund). **`outage-flow`** was refuted for citing a `task_family` enum value that did not exist — but a later verifier found `OUTAGE` *is* named in a KDoc comment on `TaskDetail.kt:12` listing the family domain. The refutation of the *enum* stands; the workflow's existence is genuinely unsettled.


## §7 Reshaping — RULED at the Sep 8 sitting

*Every proposal below was put to the lock authority and disposed of. **APPLIED** = carried out. **NOT APPLIED / REJECTED** = the proposal does not hold. **SUPERSEDED** = another ruling settled the question the proposal was trying to answer. Nothing here is still pending.*

### 7.1 Proposed merges

| Proposal (keep ← absorb) | Disposition | Why |
|---|---|---|
| `csp-wallet-withdrawal` | **APPLIED** | Q6 — money grouped by intent; the three wallet movements are one intent. |
| `sd-top-up` | **APPLIED** | Q6 — same intent (put money into the deposit); rail recorded as an attribute. |
| `csp-exit-journey` | **APPLIED** | platform-initiated-exit was refuted as a mode field (exit_class) on the same S0–S6 machine. |
| `csp-login-otp` | **APPLIED** | id-password-login was refuted as a sibling credential mode in the same auth graph. |
| `netbox-stock-order` | **APPLIED** | netbox-order-payment was refuted as a parked surface, not a workflow. |
| `renewal-recharge-habit` | **APPLIED** | recharge-automation is renewal_flow_type — a mode field on the same task. |
| `earnings-cycle-payout` | **APPLIED** | installation payout is a credit entry type inside the cycle, with no entry or terminal of its own. |
| `reconciliation-settlement` | **SUPERSEDED** | negative-balance-payoff was refuted as a mode of wallet-add-funds (same route, payoffPaise param) — so under Q6 it lands inside the wallet money entry, not here. |
| `es-escalation-ladder` | **NOT APPLIED** | Q1 — one vocabulary with an explicit ES0–ES1 mapping instead. Both entries stay distinct: one is built, one is not, and merging would lose that. |
| `quality-compliance-ladder` | **APPLIED & EXTENDED** | Q2 — enforcement merges in, AND capability-intervention joins them as one conduct machine. Wallet posture stays separate; work-status eligibility becomes a derived view. |
| `task-delegation` | **APPLIED** | Q5 — one canonical delegation pattern; technician work delivery has no terminal of its own and its origination is the assign act this entry already owns. |
| `netbox-recovery` | **REJECTED** | Checked against origin/main: NETBOX_PICKUP and NETBOX_RETURN are different task families with different routes, state machines and terminals. Three machines, not one. |

### 7.2 Proposed splits

| Proposal | Disposition | Why |
|---|---|---|
| `work-status-growth` | **PARTLY SUPERSEDED** | Q2 — the eligibility half becomes a derived view rather than its own entry; the capacity-request (नया काम) half remains a workflow. |
| `install-security-fee-payment` | **APPLIED** | Q3 — the doctrine governs all three audiences, so the customer's paying journey and the CSP's fee-collection gate are separately governable. |
| `device-loss-liability` | **APPLIED** | Consistent with Q6 and Q10 — the device-custody half is a lifecycle posture, the charge-and-reward half is a money workflow. |
| `technician-job-execution` | **APPLIED** | Q3 — the CSP mirror and the technician's own execution are two journeys in two apps, both now in scope. |
| `pathshala-agreement-onboarding` | **APPLIED** | The consent gate has a real client terminal; the rate-card reference is not a workflow. |
| `customer-acquisition-booking` | **SUPERSEDED** | Q7 resolved the disputed terminal that motivated the split — the journey runs to lead allocation as one flow. |

### 7.3 Tier changes ruled

| Workflow | Was | Now | Ruling |
|---|---|---|---|
| `exit-settlement` | SUB-FLOW | **PRIMARY** | Q8 — "recover my deposit" is its own partner intent (consistent with Q6); the exit journey references it. It is the only place deposit money returns to a bank. |
| `carry-fee-accrual` | PRIMARY | **OVERLAY** | Q10 — a posture on the device lifecycle, not a journey: the partner never enters it and it has no terminal of its own. |

## §8 What the map shows

*The reasons to write per-workflow rules at all — from profiling and verification, not prior belief.*

**F1. Terminals Are The Inventory'S Biggest Hole.** Roughly 24 of the 45 profiled here have no reachable terminal: absent (liability-dispute submits with no network call; technician-work-delivery; execution-blocker-reporting; dues-escalation-w7), impossible (sd-onboarding-deposit and netbox-order-payment cannot start), split with one half missing (device-loss-liability money side; technician-job-execution), disputed (customer-acquisition-booking; enforcement-standing-ladder), or absent by design (task-delegation, delegated-actor-bridging, threshold-attention-ladder, quality-compliance-ladder, work-status-growth). Rule-writing should therefore start with a terminal doctrine — for every workflow, name the state that ends it and who owns that state — because more than half the inventory currently cannot answer it.

**F2. Instrumentation Is The Exception, Not The Rule.** only 14 of 45 profiled workflows are instrumented. Whole families have zero coverage. Money/settlement: sd-top-up, sd-onboarding-deposit, liability-dispute, reconciliation-settlement, exit-settlement, netbox-order-payment are all uninstrumented (only device-loss-liability and carry-fee-accrual are covered) — meaning no money workflow's success or abandonment can be measured. Attention overlays: attention-ack, bell-inbox, belief-break uninstrumented, only fpn-overlay covered. Escalation and standing ladders: every one uninstrumented except quality-compliance-ladder. Exit and standing: csp-exit-journey, platform-initiated-exit, work-status-growth uninstrumented. Any rule of the form 'measure X before changing it' is unwritable for those families today.

**F3.** THE 'built' FLAG IS NOT TRUSTWORTHY AND CONTRADICTS ITSELF ACROSS SOURCES. Direct contradictions between the index, inv_args.json and the verification pass: pathshala-agreement-onboarding (index built:true, inv_args built:false), enforcement-standing-ladder (inv_args built:true, index built:false), dues-escalation-w7 (inv_args built:true, verification exists:false), execution-blocker-reporting (index built:false, verification exists:true), platform-initiated-exit (built:true, exists:false), belief-break (built:false, exists:true). Ten slugs come back exists:false from verification. The document needs a single evidence field per workflow — routed / reachable / server-backed / instrumented — rather than one boolean, or rules will be written against screens no user can reach.

**F4. Eight Workflows Are Doctrine.** ONLY, WITH NO CODE SUBSTRATE AT ALL: es-escalation-ladder, belief-break, delegated-automation, technician-work-delivery, delegated-actor-bridging, welcome-internet-first-recharge, serviceability-waitlist, execution-blocker-reporting. Every one of them carries verification confidence low or medium. These are build briefs, not design rules, and mixing them into the same document as shipped flows will make the rule set look more real than it is. Consider a visible DRAFT / NO-SUBSTRATE marking.

**F5. State Ownership Is Split Along A Consistent And Dangerous Line.** postures are server-owned, escapes and completions are client-derived. Server owns threshold_state, wallet.state, escalation_tier, ci_state, exit current_state, quality composite state. But install-decline-exit derives exitAvailable client-side because the backend does not emit exit_available; pathshala's terminal (first_time_flow_completed) is written by the client only when a rate-card download succeeds; attention-ack's ack POST returns 501 ACK_NOT_IMPLEMENTED for every family except INSTALL, so the read-state terminal exists on one family only. Rule needed: an escape hatch or a completion may never depend on client-derived availability.

**F6. Money Surfaces Exist Without Money Rails.** Four money workflows have screens and CTAs but no transaction: sd-onboarding-deposit's ₹20,000 CTA performs no payment and no service call, liability-dispute's submit only navigates to the pending screen, netbox-order-payment's route is declared but never registered, and work-status-growth's POST endpoints are frontend-on-mock with backend not implemented. sd-top-up itself is BACKEND-TODO and mock-served. A rule-writer reading these screens will describe behaviour that no user has ever experienced.

**F7. Five Overlapping Words For One Idea.** 'you are restricted'. quality-compliance-ladder (COMPLIANT/AT_RISK/NON_COMPLIANT/RECOVERY), enforcement-standing-ladder (CAPABILITY_RESET/RESTRICTED/SUSPENDED/TERMINATED), capability-intervention (ci_state), work-status-growth eligibility (AUTHORIZED/FROZEN_QUALITY/FROZEN_DEMAND/DEACTIVATED) and wallet-posture-ladder (ACTIVE/HOLD/FROZEN/SETTLING/CLOSED) each come from a different endpoint, each render in a different surface, and none references another's state name. A single CSP in trouble can be shown four different vocabularies for the same standing. This is the highest-value cross-cutting rule in the inventory: one standing vocabulary, one source of truth, a defined precedence when two are true at once.

**F8. The Escalation Substrate Is One Integer.** ES0–ES5 is specified across four policy classes, but the code holds only a bare escalation_tier Int plus timer_state/threshold_state and two restore escalated states — and the terminal authority is UNKNOWN for three of the four classes. Rules that assume rungs exist will not be implementable; the honest rule set names the two rungs that exist and specifies the rest as a build brief.

**F9. Cross-Actor Workflows Stop At The Repo Boundary.** technician-job-execution, install-security-fee-payment, customer-acquisition-booking, install-slot-scheduling, lead-allocation and welcome-internet-first-recharge all have their counterpart half in another app (wiom-tech/Expert-App, the customer app, the demand engine). Five of these six carry verification confidence low or medium, and lead-allocation has a real CSP-side stranding path with no terminal. For these, rules should be written about the HANDOFF CONTRACT (what must arrive, in what time, and what happens when it does not) rather than about screens this repo cannot see.

**F10. Verification Correction Density Flags Where Profiles Are Still Wrong.** install-execution-wizard (11 corrections), customer-acquisition-booking (10), install-security-fee-payment (9), enforcement-standing-ladder (8, confidence low), plus restore-flow, shifting-flow, csp-wallet-withdrawal and bank-account-management at 8 each. Every entry with confidence low AND corrections ≥5 — enforcement-standing-ladder, lead-allocation, technician-work-delivery — should be re-profiled before it receives rules, not written against as-is.

**F11. The Interrupt Layer Has No Priority Model.** app-update-gate, post-login-permission-gauntlet, fpn-overlay and belief-break can each fire over any screen (two of them above the NavHost, one over the lock screen with sound), and attention-ack plus bell-inbox add badge-level demands on top. Nothing in the inventory states what happens when two fire at once, and fpn-overlay explicitly has no timeout. A collision and precedence rule is needed before per-workflow interrupt rules are written.

**F12. The customer app ships no analytics at all.** A repo-wide grep for `analytics|clevertap|firebase|mixpanel` and for `track(` under `customer:android/app/src/main/java` returns zero; the manifest declares no FCM service. The ten-stage adoption journey therefore fires none of its named success events, and the app cannot reach a user who has closed it — every state change is delivered over an in-app SSE stream only.

**F13. The client fires server transitions on both sides of the customer↔CSP bridge.** `ChatViewModel.getCtaFollowupEvent` fires `latlong_serviceable` and `slot_confirmed` itself with hardcoded context, under a TODO admitting the serviceability API is never called. The customer cannot actually choose a slot date — the 'choose another day' screen is a placeholder that fires with a hardcoded `28 Feb`.

**F14. The two apps are joined by one bit, and nothing writes it.** Every occurrence of `security_fee_status` in the CSP repo is a read or a mock fixture; the customer app pays a separate prototype backend on a hardcoded `http://localhost:3000/` whose mock gateway resolves outcomes by coin flip (60 success / 10 fail / 30 pending). The cross-app journey is documented line-for-line in both repos and carried by nothing.

**F15. Measurement is the estate's asymmetry.** The CSP app carries a 90+ event catalogue; the technician app's tracker is fully implemented and stamps page/flow/Role on every event, yet a repo-wide grep for `.track(` there returns **zero** — the only analytics call is `identifyUser`. One confirmed live defect: `recharge_link_sent` fires from the confirm-recharge dialog's confirm button, not from any send-link action.

## §9 Shipped code vs locked doctrine — live breaches

*Found while profiling, each confirmed against source by an adversarial verifier. These are not rule proposals; they are places where what ships already contradicts something the system has locked. They belong in front of the lock authority before any new rule is written.*

| # | Doctrine | What ships instead |
|---|---|---|
| B1 | **WF-15 (LOCKED)** — Delegated Automation requires the CSP to own the rules, every automated communication visible to the CSP, any automation modifiable/disableable, and a CSP-controlled visible per-technician volume ceiling | None of the four exist. No automation config, log or ceiling surface in any repo. |
| B2 | **Technician Positioning v1.2 §6** — *"The Technician App is not an accountability workspace"* | The shipped restore drilldown renders Wiom's accountability verdicts about the CSP as technician-facing banners (`एस्केलेट हुआ`, `प्लैटफ़ॉर्म टेकओवर`). |
| B3 | **Positioning v1.2 / ES-07** — no Wiom-originated push to a technician | The technician app registers its FCM token with CleverTap on every cold start, and `CtPageName` documents Wiom-side `Role='technician'` campaign targeting. Delivery is siren + system overlay + `CATEGORY_CALL` — the loudest surface in the app. |
| B4 | **ST-21 / D-6 (LOCKED)** — *"a passed deadline stays visible as a state, never disappears"* (defect ESC-DB-1) | `TaskCard.kt:335-338` still silently drops the countdown at zero. The doctrine's own defect item is unfixed and a profile ratified the behaviour rather than flagging it. |
| B5 | **WF-18 (BINDING)** — at Payment the Truth Pack stays visible and no new information is introduced | The ₹300 security fee appears in no install state before `rohit_arrived` — the customer first learns of it at the payment moment. |
| B6 | **WF-21 (BINDING)** — no auto-credited promotional days; every promotional benefit is claimed through a recharge action | Welcome Internet is created as a zero-priced plan row with no recharge action. |
| B7 | **WF-27 (BINDING)** — a paused state must read as neutral, without pressure | The grace-period state applies `"अरे!"` and NetBox-confiscation messaging. |
| B8 | **Adoption doctrine stage 4** — Model Confirmation ("understanding VERIFIED, never test intelligence, never block") | Stage 4 is absent from the shipped funnel entirely. |
| B9 | **ST-12 (LOCKED)** — belief-break completion truth lives on the backend, *"never stores locally"* | The built flow stores completion in a client DataStore. |

**A correction to the doctrine itself, found here:** two verifiers independently flagged that **ES-07 is `ADVISORY`, not `LOCKED`**, in `workflow-funnel-doctrine.md:320` — arguments about Wiom→technician push must be grounded on **WF-15 (LOCKED)** instead. One verifier also found `Unified_Attention_Framework_v1_5.md` **contradicting itself with both halves marked locked** (§ proactive-only triggers vs the v1.5 amendment the code implements). Both belong on the doctrine's tension list.

## §10 Questions only the lock authority can answer

*About the map's **shape**, not its rules — they decide how it is cut before anything is written on it.*

**Q1.** Is ES0–ES5 the single naming frame for all urgency and attention, so the shipped NORMAL/URGENT/OVERDUE threshold ladder is folded into it as ES0–ES1 — or do the shipped ladder and the ES doctrine stay two separate documents with two vocabularies? My merge assumes the former; it is the biggest single reshaping call in the inventory.

**Q2.** Do quality, enforcement, capability intervention, work-status eligibility and wallet posture become ONE account-standing state machine with one vocabulary, or stay five? I merged enforcement into quality but left CI, work-status and wallet posture standing — that is the most defensible split I can justify from evidence, not a decision I can make for you.

**Q3.** Where is the boundary of this inventory? Do the customer-app and technician-app halves (technician-job-execution, the customer's ₹300 payment, welcome-internet-first-recharge, the customer side of slot scheduling and lead allocation) get rules here, or does this document stop at the handoff contract and reference them only as counterparties?

**Q4.** Should the eight doctrine-only workflows with no code substrate get rules now — written as build briefs that constrain the eventual build — or be parked in an appendix until substrate exists? Writing rules for them makes the document a specification; parking them makes it a description of what ships.

**Q5.** Is delegation a primary workflow with its own rule set, or a pattern that gets applied inside each task family's rules? I made it primary because four entries hang off it, but if it is a pattern then install, restore and NBREC each absorb their own delegation section and task-delegation disappears.

**Q6.** Is money organised by RAIL (UPI vs wallet vs security deposit) or by INTENT (top up / withdraw / settle / pay off)? My wallet merge and my sd-top-up merge both assume intent. Organised by rail, sd-top-up and wallet-to-deposit-transfer separate again and the wallet bundle holds only two.

**Q7.** Does exit-settlement stay inside the exit journey, or does it move to the money family? It is the only place deposit money returns to a bank and the only exit terminal that genuinely closes (wallet CLOSED) — arguably it deserves primary status of its own rather than being a section of csp-exit-journey.

**Q8.** For customer acquisition, which terminal counts as the acquisition event: booking_paid, BOOKING_SLOT_CONFIRMED, or first recharge (which doctrine names as the acquisition event in welcome-internet-first-recharge)? Three documents currently claim three different answers, and the answer determines where I cut that entry.

**Q9.** Do install decline, execution blocker reporting and swap self-attestation belong to one 'escape hatch' rule set — the rules for a person who cannot finish the work — or does each stay attached to its own task family? They share a shape (bounded, reason-coded, reputation-relevant) but sit in three different tiers today.

**Q10.** Should carry-fee-accrual be primary at all, or is it a posture riding the NetBox inventory rather than a workflow? It has a detail surface and 14 states but no money terminal — it ends only when the device does. I kept it primary; the alternative is an overlay on netbox-stock-order and the device lifecycle.

**Q11.** Does the merge of device-pickup-return into netbox-recovery hold? I judged it from the task-family enums in the overlay host lists (NETBOX_PICKUP/NBREC as one family, NETBOX_RETURN as another) rather than from the first-pass profiles, and it is the one merge I would want checked against the code before it is applied.

## §11 How this pairs with the doctrine, and what comes next

| | `workflow-funnel-doctrine.md` | `workflow-inventory.md` (this file) |
|---|---|---|
| Holds | CROSS-CUTTING rules — true of every flow | The MAP — named flows, states, terminals, gaps |
| A rule reads | "every flow must…" | "in `netbox-recovery`, when state is `VERIFICATION_PENDING`, …" |
| Status | 200 verified rules, §9 empty, awaiting the sitting | 65 workflows, shape unsettled (§7, §10) |

**Order of work.** 1. Answer §10 (shape). 2. Apply or reject §7. 3. Write rules — cross-cutting into the doctrine's §9, per-workflow into §12 here. 4. Decide what to do about §9's breaches. 5. Lock both in one sitting, then wire the design-qa checks.

**What a per-workflow rule needs to be checkable:** a slug that exists in §3–§5, a state name that appears in that workflow's state list (or an explicit statement that the state must be created), and a terminal or funnel claim consistent with what the map records.

## §12 Ashish's per-workflow rules (to be added before lock)

*Empty by design. Rows enter only on the lock authority's instruction, one at a time, and are not in force until the sitting records them.*

| ID | Workflow (slug) | State / moment | Rule | Decision test | Owning lane |
|---|---|---|---|---|---|
| WR-01 | | | | | |
| WR-02 | | | | | |

---

## SITTING RECORD — Ashish Agrawal, 8 September 2026

*Answered one question at a time in chat; recorded by the operator. **Status: rulings LOCKED; the documents are NOT yet locked** — per D-11 the operator applies every ruling below, re-verifies citations mechanically, and brings back the revised files with a diff for the lock decision. What becomes SoT is what Ashish then reads, not the pre-sitting text.*

### Foundation

| # | Ruling |
|---|---|
| **D-1** | **Definition ADOPTED as written.** A workflow/funnel rule governs (a) workflow structure, (b) funnel & measurement, (c) process gates a builder must pass. Copy, visual tokens, motion, component choice and terminology stay with their own doctrines. All three limbs stand; the 90 dropped candidates stay dropped. |

### The map's shape (inventory §10)

| # | Ruling |
|---|---|
| **Q1** | **One vocabulary, explicit mapping.** ES0–ES5 is the single policy vocabulary; shipped NORMAL/URGENT/OVERDUE (`timer_state`/`threshold_state`) is recorded as its realization of **ES0–ES1** in a mapping table. Both inventory entries stay distinct — one built, one not. The proposed merge of threshold-attention-ladder + delegated-actor-bridging into es-escalation-ladder is **NOT applied**. |
| **Q2** | **One conduct machine; money separate; eligibility derived.** quality-compliance + enforcement-standing + capability-intervention collapse into ONE account-standing machine. wallet-posture stays its own (it answers "can I be paid?"). work-status eligibility becomes a derived view over conduct + demand. |
| **Q3** | **All three audiences, fully.** Doctrine, inventory AND pipeline govern CSP, customer and technician surfaces. *Consequences recorded as declared gaps:* copy lanes and spec authority needed for the customer and technician apps; the customer app ships **no analytics at all**, so its funnel rules are unenforceable until instrumentation exists; `O-NO-COPY-LANE` becomes a gap to close, not a scope statement. |
| **Q4** | **Rules only where a LOCKED doctrine already obliges the capability**; everything else parked in an appendix. In force: delegated-automation (WF-15's four requirements) and belief-break (UAF). Parked: upper ES rungs, technician work delivery, delegated-actor bridging, serviceability waitlist. |
| **Q5** | **Delegation is one canonical pattern, referenced by each family.** It keeps its own entry (assignment, executor identity, accountability routing, the never-push rule); install, restore and NBREC reference it and record only their family-specific state names. |
| **Q6** | **Money grouped by INTENT, with rail recorded as an attribute.** Both proposed money merges hold. Engineering can still slice by rail via each entry's wire identity. |
| **Q7** | **Two distinct milestones.** `customer-acquisition-booking` terminates at **lead allocation**; **First Recharge remains THE acquisition event** per locked Product Doctrine 8. A workflow terminal and a business milestone are not the same thing. |
| **Q8** | **exit-settlement promoted to a PRIMARY money workflow.** "Recover my deposit" is its own intent (consistent with Q6); the exit journey references it. |
| **Q9** | **One escape-hatch rule set; entries stay per-family.** Every task family must offer a bounded, reason-coded way out that is never punitive by default. The absence of any escape on INSTALL and RESTORE (present only on NETBOX_PICKUP) now reads as a **breach**, not an omission. |
| **Q10** | **carry-fee-accrual is a posture on the device lifecycle**, not a primary workflow — it is not entered by the partner and has no terminal of its own. Its rules attach to the device lifecycle and the earnings cycle. |
| **—** | **Resolved by evidence, not ruled:** the flagged merge `netbox-recovery ← device-pickup-return` **does NOT hold**. Checked against `origin/main`: netbox-recovery is `task_family="NETBOX_PICKUP"` terminating on `DEVICE_RECOVERY_CONFIRMED` (asset-custody service); device-pickup-return is `NETBOX_RETURN` with its own route, 16 states and a disputed terminal; netbox-warehouse-return is keyed on `NetBoxDevice.stateRaw`, not a task family at all. Three machines, not one. |

### Depth and standing policies

| # | Ruling |
|---|---|
| **Q11** | **Rule all 24 substantive conflicts now** (done below). Three standing policies applied to the mechanical 31: **(a)** composite rows are split and each clause graded by its own source — no row carries a status stronger than its weakest cited clause (24 items); **(b)** clauses citing no source are struck from the rule and recorded as candidate NEW rules for adoption or rejection (2 items); **(c)** lane and naming alignment follows the Lane Map and the ES0–ES5 rename (5 items). |

### Conflicts ruled

| # | Ruling |
|---|---|
| **T-01** | **No celebration until the service works.** Payment and commit moments get the calm confirmation motif; celebration is earned when the customer's internet is live. The UX skill's Payment arc ("बेस्ट चोइस") is corrected. |
| **T-02** | **Teach what you pay today; defer how recharge works.** Before payment the customer must understand what they pay now, what they receive, what is refundable and that there are no hidden charges. The recharge cycle is taught during Welcome Internet, before it matters. |
| **T-03** | **Auto-save is the rule; today's loss is a defect.** Multi-step flows preserve progress across cold re-entry. The renewal run's EC-1 becomes a named defect — the install wizard's server-owned `completed_step` proves it is achievable. |
| **T-13 / T-18 / T-33** | **Belief break is never a gate at app open.** It is mandatory but fires at the first moment the CSP is not mid-task, never blocking app open or interrupting work in progress. "Inline" means one continuous flow with no separate entry point — a dedicated screen is permitted, a second entry is not. |
| **T-19** | **Never map an unknown state to a real one.** An unrecognised server state renders as an explicit, logged UNKNOWN with a safe action. The systemic silent fallbacks become defects in all three machines: restore→VERIFICATION_PENDING, netbox→PENDING_PICKUP, and especially install→DELEGATED_NOT_STARTED, which asserts something false about the partner's own work. |
| **T-22** | **Flagging is a legitimate escape.** Renderer notes are required unless the run raises `J-NO-SCHEMA-DOC` naming what could not be determined. The rule text is aligned to the QA check, not the reverse — consistent with flag-don't-guess. |
| **T-26** | **Property contracts serve every tracker that actually receives the event**, and the spec must say which ones were verified. Claiming Firebase coverage requires evidence. The customer app's total absence of analytics is a named gap, not a silent violation. |
| **T-43** | **AT-CONFLICT-1 resolved: Constitution §5 governs what is admitted; the UAF gains the missing §8a row.** Treated as an omission in the register, not a disagreement. attention-agent drafts the row for lock; the renewal-class ES2+ block lifts once it lands. |
| **T-44** | **Reconcile into one attention budget before ratifying any numbers.** The bounded-budget principle stands; the daily caps (2×2b / 4×2a, overlays counted, double deduction) are NOT ratified until reconciled with the Constitution's 2-push/week cap in a single scheme. |
| **T-47** | **Reliability wins where reliability and install speed conflict** — recorded with its evidence limit: this rests on CSP-frontline evidence, which structurally under-represents install-wait pain, and is revisited if a customer-care export contradicts it. **Immediate consequence: scoring must stop penalising partners for doing reliability work** (BUG-56, accepted VoC). |
| **T-49** | **wioms-way may write final wording on NON-GOVERNED surfaces only.** The T5 fence holds for governed CSP strings, where copy-agent's register outranks it. *Interaction with Q3:* as copy lanes are built for the customer and technician apps, those surfaces become governed and this authority recedes automatically. |
| **T-50** | **A lost flag is always S1 → HOLD**, however it was lost. The renewal run's S2 grading of an ingestion gap is recorded as an error. The flag system's guarantee depends on this being absolute. |
| **T-51** | **Enabler build prep may proceed under the §0 gate; curves stay provisional and default OFF.** Consistent with D-0's blessing of pre-staging: §0 gates *behaviour and parameter lock*, not preparation. |
| **T-52** | **The render mechanism is settled BEFORE build starts**, as written — the stricter reading. The renewal run's decision to carry it as an open ship condition while building is recorded as a **deviation, not a precedent**. |
| **T-53** | **The pre-build gate reports each check by its real kind** — seven blocking, one warning, two human attestations naming who attested. "Ten blocking checks, all passing" overstates what is verified and stops being used. Build-side owner confirms the classification. |

### Enforcement and lock

| # | Ruling |
|---|---|
| **D-10** | **QA check rows APPROVED, scoped to LOCKED and BINDING rows only.** X-WF … X-NEW enter `design-qa-agent.md`'s closed authority list and may HOLD a run for those rows. DRAFT and ADVISORY rows report as advisory findings and never block a ship. |
| **D-11** | **Lock deferred by design.** The operator applies every ruling above, re-verifies all citations mechanically, and returns the revised documents with a diff. Ashish locks then — so what becomes the single source of truth is the text he has actually read. |

### Still open after this sitting

- **Ashish's own NEW rules** — doctrine §9 (cross-cutting) and inventory §12 (per-workflow). The sitting settled the base they land on; the rules themselves are still to come.
- **Work items created by these rulings:** copy lanes + spec authority for the customer and technician apps (Q3) · customer-app instrumentation (Q3, T-26) · the reconciled attention budget (T-44) · the UAF §8a row (T-43) · the ES0–ES1 mapping table (Q1) · scoring that stops penalising reliability work (T-47) · defects: auto-save loss (T-03), unknown-state mapping in three machines (T-19), missing escapes on INSTALL and RESTORE (Q9).
