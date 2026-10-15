<!-- inv-part-C.md — §5 DESIGN-STAGE workflows (lifecycle, exit & support) + closing sections §6–§9. Merged verbatim into the customer workflow inventory; the doc-level status header lives in part A. Author: Rukmum (Design), 2026-10-06. -->

## §5 DESIGN-STAGE workflows — lifecycle, exit & support

*Nothing in this section is code-verified. Every entry below exists as a PRD, an OS spec, a prototype, or a problem record — not as a profiled state machine in a shipped repo. States carry `(?)` owners throughout: the owner column is a design intent, not a wire fact. Each entry closes with the Verification TODO that a code-truth pass must clear before any per-workflow rule may attach to a named state here. Funnels are "none — uninstrumented" in every entry below; where a spec declares events, that is recorded under Verification TODO, not under Funnel.*

*Status vocabulary used below:* **DESIGN-STAGE** = designed by the maintainer, unverified against code. **SPEC-STAGE** = the state machine is defined in a LOCKED OS spec (`github.com/aditgoel-ship-it/wiom-cust-os-docs`), still unverified against shipped code — a stronger source than a prototype, still not wire truth. **PROBLEM-STAGE** = a diagnosed problem with a JTBD, no solution states at all; listed so the gap has an address.

---

### `account-closure-exit` — Customer account closure / exit (Closure OS journey)

**status DESIGN-STAGE / SPEC-STAGE — not verified against code** · Customer · account-lifecycle · confidence low (design) / medium (spec-side state machine)

"मैं जा रहा हूँ — मेरा पैसा और मेरा हिसाब साफ़ करो" — the whole customer-side exit: from the first lapse or declaration, through recall/reversal, device custody, the refund, to CLOSURE_FINAL. The spec layer is strong — Closure OS v2.0 (LOCKED 2026-06-16, `os-specs/wiom-cust-closure-os-v2.0-locked-20260616.md`) defines two orthogonal machines (relationship × custody), five closure conditions, and a 4-stage refund lifecycle — but no part of that machine has been verified against shipped customer-app code. The maintainer's design work covers **11 scenarios**: 4A self-initiated (non-reaffirmation/passive lapse · explicit choice + pro-rata · reversal/welcome-back · refund tracker · custody dispute · non-recovery + D-007C · life-event overlay · B2I pre-install CLOSURE_HANDOFF) and 4B CSP migration (seamless CONNECTION_CHANGED continuity · service gap/plan frozen · forced/declined → full C2) — where 4B is mostly **continuity, NOT closure** (same `service_instance_id`); only no-alternative (N5) and customer-declines (N6) reach closure. Design was then rebuilt as **3 grounded cases** from Shail's PRDs: Case 1 non-reaffirmation (calm recall, deposit-first, NO pro-rata per BR-04), Case 2 explicit choice (immediate initiation, pro-rata at CLOSURE_INITIATED per BR-02/INV-01), Case 3 Wiom-initiated forced closure (apology-not-transaction; → `forced-closure-refund-bond` below).

**Proposed states** (SPEC-STAGE where Closure OS v2.0 defines them; all `(?)` — unverified against code). Relationship machine: `ACTIVE_ENTITLED`(?) · `recall window (GRACE-adjacent calm period)`(?) · `CLOSURE_INITIATED`(?) · `RECALL_CANCELLED (reversal, same SI)`(?) · `CLOSURE_HANDOFF (B2I pre-install)`(?) · `CLOSURE_FINAL`(?†) — the 4A machine is a 13-state spine with 10 reason codes converging on CLOSURE_INITIATED→CLOSURE_FINAL or reversing to ACTIVE_ENTITLED [per Closure OS v2.0 §4A, SPEC-STAGE]. Custody machine: `self-return / pickup pending`(?) · `dual-attestation handover`(?) · `RECOVERY_IN_PROGRESS`(?) · `not-recovered → non_recovery_reason (7 codes)`(?) · custody-dispute → **v3.0 delta: `CUSTODY_DISPUTED` removed — disputes auto-resolve inside `CP-CLOSURE-20` (7-day adjudication, confidence=AMBIGUOUS, never branded a refuser; Doctrine #11 / INV-EXIT-01)** — the only customer-facing change in the 22-Jun v2.0→v3.0 relock (B2I v5.0 / Recovery v3.0 are boundary-test cleanups with zero customer-facing surface). Refund machine: see `forced-closure-refund-bond`.

**Proposed terminal.** `CLOSURE_FINAL`(?†) — and the spec's load-bearing nuance: closure gates on refund **Stage 3 FINALIZED initiated, not Stage 4 EXECUTED** [Closure OS v2.0 §5.11, SPEC-STAGE]. Reversal is a non-terminal exit back to ACTIVE_ENTITLED.

**Funnel.** none — uninstrumented. No closure event spine exists in any design doc read.

**Spec home.** Closure OS **v2.0 LOCKED 2026-06-16** + **v3.0 re-lock 22 Jun** (+ ESR v2.4, SPR v2.9) — `github.com/aditgoel-ship-it/wiom-cust-os-docs` · PRDs (owner Shail, all v0.2.2, DRAFT): `wiom-nonreaffirmation-closure-PRD-v0_1.5.html`, `wiom-explicit-choice-closure-PRD-v0_1.5.html`, `wiom-initiated-forced-closure-service-unavailability-PRD-v0_1.5.html` (Downloads) · Prototypes (repo `rukmumvatsalya/wiom-os-comparison`): `closure-cases.html` (tabbed 3-case shell, Prototype/Design toggle), `closure-build-delta.html` (Reuse/Improve/Add build map), `closure-build-checklist.html` (30 items), `closure-new-screens.html` (28 net-new screens: 9/7/8/4). Earlier superseded: `closure-exit-flows.html`, `closure-exit-master-flow.html`.

**Cross-app edge.** Device pickup/recovery leg hands off to → **csp:`device-pickup-return`** (SUB, code-verified in the CSP inventory) and → **csp:`netbox-recovery`** (PRI, code-verified; NBREC = recovery from a churned customer — exactly this flow's custody leg, with its own code-verified non-happy paths). The 4B migration scenarios ride → **csp:`csp-exit-journey`** (code-verified) on the partner side.

**Gaps.** (1) What the live app has today is maintainer-recorded from a June-2026 explore pass, not a CSP-inventory profile — recorded as: only a transactional cancel-reason list, RouterRecovery self-drop(₹300)/pickup(₹250) + UPI refund, a PaymentHistory that filters refunds out, GRACE with no recall comms; nothing for refund-stage tracking, pro-rata, reversal, custody dispute, write-off, SD-first recall, life-event, or CSP-migration continuity **[ASSUMPTION — verify via code-truth-agent]**. (2) PRD TBDs pending Satyam/Legal: advance-notice period, reroute ceiling, CP-CLOSURE-CONFIRM-WINDOW, UPI-RETRY count, UPI name-mismatch policy — designs carry placeholders. (3) The per-scenario file and the delta file disagree on rendering doctrine (screen-everywhere vs chat/screen split) — the chat/screen split is the governing one per the belief-stabilization lane.

**Verification TODO.** Establish against the live customer repo: which CustomerStatus values actually exist (memory records `ACTIVE/GRACE/ROUTER_REFUND_ORDER_*` in RenewalModels.kt **[ASSUMPTION — verify via code-truth-agent]**); whether ANY Closure OS state (CLOSURE_INITIATED, PROVISIONED, RECALL_CANCELLED) has shipped; whether the refund-lifecycle/reversal/write-off specced since v1.2 ever reached customers (flagged unverified in the v3 comparison work); commit + corrections recorded per §8.

---

### `forced-closure-refund-bond` — Forced-closure refund delivery + Bond Write-Off Protocol A–D

**status DESIGN-STAGE — not verified against code (spec facts verified against the LOCKED OS text)** · Customer (disengaged — uninstalled app / unreachable / failed rail) · money overlay on `account-closure-exit` · confidence low (design) / high (spec facts)

How refund money reaches a customer the app can no longer reach, after a Wiom-initiated forced closure (reason 8, `service-unavailability`). The one entry in this section whose spec layer is **verified against the LOCKED OS text itself** (`reference_closure_os_bond_protocol.md`, verified against Closure OS v2.0 LOCKED 2026-06-16): cite those facts as spec-verified, not assumption — they are still unverified against shipped code. Design model: **two parallel tracks, money leads** — Track 1 Money (4-stage lifecycle → bond ladder A–D), Track 2 Device (custody; for reason 8 every device outcome is no-penalty, trust NONE, device NEVER gates or reduces the money). Governing principle: **the channel that failed (the app) cannot be the channel of repair** — WhatsApp thread is home, login-less web handshake (number→OTP→UPI/confirm-device/declare-lost) is the doorway, IVR/CC is fallback; never ask the customer to reinstall the app, in any phase.

**Proposed states** (spec-verified against Closure OS v2.0 LOCKED; all `(?)` — unverified against code). Refund lifecycle [§5.11]: `ELIGIBLE`(?) → `PROVISIONED (amount reserved + customer-visible — the deadlock break for the "device taken, money held" class)`(?) → `FINALIZED`(?) → `EXECUTED`(?†). Bond Write-Off [§5.12], triggered on `CUSTOMER_UNREACHABLE` at longstop OR `NO_UPI` payment failure, **device-agnostic — it only delivers money already determined owed**: `Phase A — automated UPI retry, Day 0–7 (CP-CLOSURE-WO-AUTO-WINDOW=7)`(?) · `Phase B — ops fallback, Day 7–30 (WO-OPS-WINDOW=30, ≤3 attempts WO-OPS-ATTEMPTS=3; alternate UPI / bank / cash via CSP — cash is sanctioned in Phase B ONLY)`(?) · `Phase C — alt payout, Day 30–60 (LOCKED spec = WALLET_CREDIT only)`(?) · `Phase D — REFUND_WRITTEN_OFF at Day 60 (CP-CLOSURE-BOND-HOLD-LONGSTOP=60; explicit/auditable; reactivates on re-entry per AMD-CM-18; prohibited before A/B/C exhausted per INV-EXIT-29)`(?†). Attribution rail: 7 `non_recovery_reason` codes [§5.5] with the **D-007C filter (INV-EXIT-28)**: `CUSTOMER_REFUSED` may be set ONLY on genuine (not circumstantial) refusal AND Wiom's committed actions complete — else `CSP_OPERATION_FAILURE`/`THIRD_PARTY_UNAVAILABLE`. Reason-8 refund is **unconditional full C2 (deposit + all unused balance), regardless of device, via PRD BR-05** — refund-without-device is NOT a bond-protocol clause; it is decided upstream by §5.4 reason + §5.5 code.

**Proposed terminal.** `EXECUTED`(?†) on any successful rail, else `REFUND_WRITTEN_OFF`(?†) — a parked, reactivatable terminal, not an extinguished one (AMD-CM-18).

**Funnel.** none — uninstrumented.

**Spec home.** Closure OS **v2.0 LOCKED 2026-06-16** §5.11/§5.12/§5.5 (spec-verified via `reference_closure_os_bond_protocol.md`) · PRD `wiom-initiated-forced-closure-service-unavailability-PRD-v0_1.5.html` (Shail, v0.2.2, DRAFT) · Design: `Downloads/wiom-forced-closure-refund-bond-protocol-flow-v0.1.html` (two-track swimlanes, Day 0→60 timeline, phase cards with WhatsApp-style Hindi comms, web-handshake screens, action×phase execution map).

**Cross-app edge.** Phase-B "cash via CSP" and every field visit (device recovery, on-spot disbursement) execute through the CSP: hands off to → **csp:`device-pickup-return`** / **csp:`netbox-recovery`** (both code-verified). The cash-disbursement leg has **no CSP-side workflow at all** today — a boundary with only one bank.

**Gaps — the 4 open questions for Shail/Satyam (all PROPOSED, none in locked spec).** (1) Phase-C wallet-only is wrong for reason 8 — no service exists in a dead area to spend wallet credit against; proposed reorder to cash/bank-first. (2) No `DEVICE_LOST_DECLARED` taxonomy code exists — risk of mis-coding a lost-device declaration as `CUSTOMER_REFUSED` → wrong forfeiture. (3) Cash-disbursement proof is undefined in spec (device pickup-proof IS defined, §5.2 — a real proof asymmetry); proposed OTP-receipt + signed/thumbprint voucher + geotagged photo. (4) One handshake, two independent legs (Device → `DEVICE_RECOVERED`; Cash → new `CASH_DISBURSED` event) rather than a separate cash handshake.

**Verification TODO.** Whether any refund-lifecycle state is persisted anywhere customer-visible today; whether WhatsApp outbound exists as a rail at all (no outbound rail is on record anywhere in this inventory — see §7); whether the "524 stuck-refund" class the PROVISIONED stage was designed to fix is measurable in current data. Commit + corrections per §8.

---

### `netbox-return-for-all` — Netbox Return for All (return decoupled from refund)

**status DESIGN-STAGE — not verified against code** · Customer · device-custody / support · confidence low

"नेट बॉक्स वापस करना है" for **every** holder — including J3/J4 no-deposit customers. Core unlock per PRD v0.4: the "Return netbox" option is gated on refund eligibility today, so no-deposit customers cannot raise a pickup at all [per PRD v0.4 — a PRD claim about current behavior, **[ASSUMPTION — verify via code-truth-agent]**]; the fix gates on *netbox held · no open pickup · plan active or inside C-08* and resolves the deposit branch **after** the tap. Five guardrails: G1 return≠refund · G2 no money where none is due (zero tolerance) · G3 one pickup at a time · G4 missing UPI blocks nothing · G5 full amount before submit.

**Proposed states (10, designed).** `T1/T2/T3 menu entry states`(?) · `T5 confirm bottom sheet (new)`(?) · `C-02 amount-free drop-mode (new variant)`(?) · chat states `T5, T12, T10, T7, T14/T8, T2, T15`(?). Design decisions on record (not to be silently re-litigated): confirm is a bottom sheet, not a centre dialog; PRD R6a's "two buttons" built as a split text-link row per the chat-bubbles rule (flagged to PM, not silently reinterpreted); `netbox_pickup_confirmed_no_refund` must be **its own workflow**, never T6's template with amounts nulled (nulling leaks "₹0"/empty UPI and breaks G2); T14 refund-pending is two bubbles (pickup / money) carrying "साथी का आना इस पर नहीं रुकेगा।"; return/cancel/retry never use `negative.primary`.

**Proposed terminal.** Pickup raised and confirmed (chat T15 / confirmation state)(?†); the refund branch terminates independently — that decoupling IS the feature (G1).

**Funnel.** none — uninstrumented.

**Spec home.** `Netbox_Return_For_All_PRD.md` v0.4, 15 Sep 2026 (PM Namrata Biswas, Eng Akash Sharma — DRAFT) · Design: `Documents/netbox-return-states.html` (10 states, Wiom DS tokens, final Hindi copy) · artifact `2d1a0d0f-7047-4158-81ea-6d1ecbddbb55`.

**Cross-app edge.** The raised pickup becomes a CSP task: hands off to → **csp:`device-pickup-return`** (SUB, code-verified, 16 states — the partner-side half of this exact handshake).

**Gaps.** Open, blocking: does raising a pickup stop नेट immediately or only at collection? — three designed screens carry that promise either way. C-08 < C-04 silent dead zone. Which of the 8 message workflows already exist is unestablished.

**Verification TODO.** Confirm the current refund-eligibility gate in code; establish which chat workflows (T-series) ship today; resolve the stop-नेट timing question with backend truth before the promise copy locks. Commit + corrections per §8.

---

### `cancel-pickup-inactive-plan` — Cancel netbox pickup on an inactive plan

**status DESIGN-STAGE — not verified against code** · Customer · device-custody / support · confidence low

Plan lapsed + open pickup + customer taps "cancel pickup" → today they are bounced to chat workflow `cancel_netbox_pickup_plan_inactive`; the tap cancels nothing (only a completed recharge rescues a pickup) and the message never says the netbox goes anyway without a recharge [per PRD v0.3's problem statement — **[ASSUMPTION — verify via code-truth-agent]**; the PRD cites customer-java#105 (menu cancel, released 13 Aug 2026) and #122 (chat intent) as the shipped substrate]. The fix: replace that chat message with an in-place bottom sheet carrying 5 facts and two ways forward. Guardrails: G1 this flow cancels nothing · G2 nothing is charged · G3 always told the netbox goes unless they recharge · G4 told once, no duplicate chat message.

**Proposed states (12, designed).** `T1 customer-raised`(?) · `T1b system-raised`(?) · **`T2 the recharge-or-continue choice sheet — the only new screen`**(?) · `T4 plan page`(?) · `T5 chat ack`(?) · `T6 backed out`(?) · `T8 left without paying`(?) · `T9 unconfirmed (C-02 60s)`(?) · `T3 not offered (C-01)`(?) · `P2 already collected`(?) · `P1 recharge mid-flight`(?) · `AC-REG-1 live plan`(?). Design calls on record: T2 = 3 status facts then an अगर-तो consequence pair (positive.tint "अभी रिचार्ज किया तो" / warning.subtle "रिचार्ज नहीं किया तो" — the second block IS G3); CTA vertical stack, Primary "रिचार्ज करके वापसी रोकें", Tertiary "वापसी होने दें", **not Destructive**; T3 removes the row entirely rather than disabling; T9 stays neutral, not negative.tint.

**Proposed terminal.** Either recharge completes (pickup auto-rescued, → recharge rails)(?†) or the customer lets the return proceed (pickup continues to its own terminal in `netbox-return-for-all` / csp:`device-pickup-return`)(?†). This flow itself cancels nothing by design (G1).

**Funnel.** none — uninstrumented (M1 baseline unfilled in the PRD).

**Spec home.** `Cancel_Netbox_Pickup_Inactive_Plan_PRD.md` v0.3, 15 Sep 2026 (Namrata Biswas / Akash Sharma — DRAFT; builds on Jaivin Prajapati's Cancel_Device_Pickup_PRD v0.2) · Design: `Documents/cancel-pickup-inactive-plan-states.html` (12 states, rail nav + per-state token/anchor panel).

**Cross-app edge.** The pickup being (not) cancelled is the partner's task: → **csp:`device-pickup-return`** (code-verified). The rescue path exits into the recharge rails (part B's money workflows).

**Gaps.** Menu vs chat now give different answers (AC-REG-4 vs #122). The "return goes ahead otherwise" line is maintainer-added and needs PM sign-off. C-02 60s default, M1 baseline, 3 Consulted names unfilled. Jaivin's R5 is being overridden — he must be told. The T4 info banner is a maintainer addition outside the PRD's §1 Boundary.

**Verification TODO.** Confirm `cancel_netbox_pickup_plan_inactive` exists and what it says today; confirm #105/#122 shipped behavior; establish C-02's real value. Commit + corrections per §8.

---

### `service-transfer-shifting` — Service transfer / shifting (customer relocation, 5a)

**status DESIGN-STAGE — not verified against code** · Customer · account-lifecycle (continuity) · confidence low

A customer moving to a **Wiom-serviceable** address keeps Wiom: the relationship *moves with them* — old `service_instance` closes `service-transfer` (custody-only, no churn), new SI stands up at the new address. Experience model (A8): ONE continuous relationship — never exit/churn/signup language; system **reads** `custody_state` + plan state, never asks (BR-03); the only customer-meaningful fork is **keep-netbox** (carry it, deposit persists, BR-04) vs **new-netbox**; same-CSP vs new-CSP is invisible (territory-driven, BR-06); funded days carry as **credit**, not cash (BR-09); no second booking fee/deposit (Guardrail 2). Grounded in Closure OS v2.0 **§5.9 Transfer Mode**: `TRANSFER_IN_PROGRESS` suppresses churn closure (INV-01); A17 `TRANSFER_COMPLETED` → close old SI `service-transfer`, device routes to new SI, pro-rata carries; A18 `TRANSFER_CANCELLED` → old SI resumes, clock from pause; reason 10 `customer-relocation`, trust NONE; window CP-CON-20 = 14 days [SPEC-STAGE].

**Proposed states** (?-owned throughout): 5-stage spine → `declare move`(?) · `serviceability check at new address`(?) · `TRANSFER_IN_PROGRESS`(?) · keep-vs-new-netbox fork — keep: `carry box, deposit persists`(?); new: `6a rollover (old box recovered → ₹0)`(?) / `6b pay new ₹300 deposit (old box not recovered → Exit OS forfeiture)`(?) / `6c UPI payment`(?) / `6d paid`(?) · `install at new address`(?) · `TRANSFER_COMPLETED`(?†) / `TRANSFER_CANCELLED`(?) · unserviceable off-ramp → exit (screen 14, ⚑ blocked on C-02).

**Proposed terminal.** `TRANSFER_COMPLETED`(?†) — old SI closed `service-transfer`, new SI live. Off-ramp terminal belongs to `account-closure-exit` / `forced-closure-refund-bond`.

**Funnel.** none — uninstrumented.

**Spec home.** `wiom-service-transfer-PRD-v0_2.html` (Shail, v0.2, DRAFT) · Closure OS v2.0 §5.9 (LOCKED) · service-transfer workflow draft (booking fee WAIVED, deposit ROLLOVER_ON_RECOVERY, `CASE_VACATED_BY_SERVICE_TRANSFER`) · Designs: `Downloads/wiom-shifting-customer-flow-v0.1.html` (spine, fork, off-ramp, 15-screen inventory) + `Downloads/wiom-shifting-screens-v0.1.html` (14 screens, Wiom DS, Hindi-first).

**Cross-app edge.** Hands off to → **csp:`shifting-flow`**, which **IS code-verified in the CSP inventory** (PRI, mixed audience, 9 states, confidence high) — and that profile's own findings bind this design's expectations hard: the CSP side has **no spec, zero funnel instrumentation, no attention surface** (no CleverTap page_name, so no push can route to a shifting task), and both CSP terminals vanish the card locally in violation of WF-36 [per CSP inventory @ bbca195]. A customer-side "transfer tracker" promising movement would today be watching a partner-side flow that reports nothing.

**Gaps.** C-09 netbox compatibility-check timing (S3 vs S10 — decides whether "carry your box" can break on-site). C-02 unserviceable-exit refund class (`service-unavailability` full vs `EXTERNAL_LIFE_EVENT`) — screen 14 blocked. BR-07 preferred date = preference not promise. **C-08 (new-netbox deposit) is RESOLVED by founder ruling (service-transfer workflow §6.3: rollover on recovery, else new ₹300) — PRD v0.2 still cites it as "pending"; the PRD is stale, reconcile it rather than trusting its "pending" at face value.** Out of scope: 5b Wiom-initiated transfer; same-address swap (`CONNECTION_CHANGED`).

**Verification TODO.** Whether any transfer state exists in the customer app (the CSP inventory verified only the CSP side); whether the customer can even declare a move in-app today; the C-09 check's real location. Commit + corrections per §8.

---

### `pause-declaration` — Customer pause declaration ("ब्रेक")

**status DESIGN-STAGE — not verified against code** · Customer · account-lifecycle (continuity) · confidence low

A customer going away declares a **break** so the silence that follows is designed, not accidental. Core model per spec v1.1: pause (`CUSTOMER_PAUSED`) is captured ONLY in the unfunded/reservation window (after plan expiry); it is **system-internal** — the customer gets a warm chat ack, then total silence, then a frictionless return. Not a mode, no re-enrolment. **Passive-only posture**: no push/SMS/email; recharge always accessible (C4). Term decision: pause = **"ब्रेक"** (warm, non-ceremonial). Governed by RS OS v2.0 + Continuity OS v2.0 (both LOCKED 2026-06-15).

**Proposed states / flows (7 designed, customer-app scope).** `A — declare break via User Agent chat (say-break → reason enum + optional duration → confirm with silence promise; Workflow 4, BR-09)`(?) · `B — blocked while plan active (BR-08/BEC-01/AC-14: non-negative refusal, door open post-expiry)`(?) · `C — pull-only nudges (near-end + staleness-end + already-recharged suppression; BR-10/B6.4; max 2, in-app only)`(?) · `D — welcome back (BR-07/AMD-CON-15/AC-15; no absence duration, no guilt) + memory-not-loaded fallback`(?) · `E — recharge under Passive-only: deliberately IDENTICAL to normal expired, NO pause label (B6.3)`(?) · `F — reversal after CLOSURE_INITIATED, Zone 2 (Workflow 5/BEC-08/ALT-06: RECALL_CANCELLED zero-fee, fork → declare break OR recharge)`(?) · `G — manage break (extend/cancel, ALT-04) — flagged [ASSUMPTION]: spec routes this via support, not self-serve; shown for discussion only`(?).

**Proposed terminal.** None of its own by design — the break ends by recharge (→ recharge rails) or decays into the closure machine (→ `account-closure-exit`). That terminal-lessness is the feature: `CUSTOMER_PAUSED` suppresses the decay comms, it does not create a new journey.

**Funnel.** none — uninstrumented (nudge-suppression correctness is unmeasurable today).

**Spec home.** `Customer_Pause_Declaration_Spec_v1_1.html` (Downloads, DRAFT) under RS OS v2.0 + Continuity OS v2.0 (LOCKED 20260615) · Design: `Downloads/pause-customer-screens.html` (Wiom DS, Hindi-first, bilingual copy table per B6.4). Copy is first-draft, pending the 5-point chat checklist.

**Cross-app edge.** None — deliberately. The pause is invisible to the CSP (system-internal); flow F's reversal edge touches `account-closure-exit`'s recall machinery, not any CSP surface.

**Cross-cutting rules touching it.** **WF-27 (CSP builder `workflow-funnel-doctrine.md`) — the neutral-state rule — applies**: Flow E's recharge screen renders the paused customer's expiry state exactly as the normal expired state, no pause label, no special framing (spec B6.3 is the same rule stated locally). The Passive-only posture is also the attention-agent's cleanest precedent for "designed silence."

**Verification TODO.** Whether `CUSTOMER_PAUSED` exists anywhere server-side; whether the User Agent chat can carry Workflow 4 today; nudge-suppression mechanics. Open spec Q-01: duration field structured vs free-text (affects nudge timing). Commit + corrections per §8.

---

### `net-down-complaint` — Net down / slow → complaint transfer (call deflection)

**status PROBLEM-STAGE — diagnosed, not designed, not verified against code** · Customer · support · confidence low

Customer's नेट stops or slows → they open the app → chat → describe the problem → **the app tells them to call customer care** → they call, repeat everything, a ticket gets created [maintainer-recorded problem statement — **[ASSUMPTION — verify via code-truth-agent]**]. Volume/cost figures on record: ~1050 calls/day at ₹30/call — **maintainer-recorded [ASSUMPTION], pending a data pull; do not cite as measured fact.** The diagnosis that binds all future design here: chat collects the complaint but does not create **belief that the problem has been transferred** — customers did use chat first (discoverability is not the problem); they don't prefer calling, they prefer certainty of transfer, and today only the call delivers it. JTBD (Functional): transfer the problem to someone who will own it, so I can get back to what I was doing. (Emotional): feel heard, know movement is happening. (Social): look like I picked a reliable provider in front of the people I recommended it to. The design test is not "did the customer get information" but "does the customer believe the problem is now in someone else's hands and movement is happening" — belief-stabilization lane territory, stated verbatim in its doctrine.

**Proposed states.** None exist — no solution has been designed. The only recorded sequence is the problem's own: `chat complaint collected`(?) → `pushed to call`(?) → `CC ticket created out-of-band`(?).

**Proposed terminal.** Undefined. The future terminal must be a belief event (problem visibly in Wiom's hands + movement visible), not an information event.

**Funnel.** none — uninstrumented (even the chat→call drop is unmeasured; the ₹30×1050 figure has no instrumented source).

**Spec home.** `project_net_down_call_deflection.md` (maintainer problem record + JTBD framing). No PRD, no prototype.

**Cross-app edge.** The repair itself is → **csp:`restore-flow`** (PRI, code-verified, confidence high, 14 states, funnel partially instrumented) — and the CSP profile already confirms the customer appears in it only as the confirming party in the proof step [per CSP inventory @ bbca195]. The missing piece is the customer-side read of that machine: restore's states exist server-side; nothing on record shows them projected into customer chat.

**Gaps.** The entire workflow is the gap: no designed transfer-belief moment, no customer-side status projection of the restore ticket, no measured baseline.

**Verification TODO.** Pull the real call volume/cost (replace the [ASSUMPTION] figures); establish via code-truth what the chat actually does on a net-down intent today (which workflow fires, whether a ticket is created in-app or only via CC); establish whether any restore-state projection reaches the customer app. Commit + corrections per §8.

---

### `multi-account-recharge` — Multi-account recharge misattribution

**status PROBLEM-STAGE — diagnosed, not designed, not verified against code** · Customer · money / identity · confidence low

Same person, 2+ Wiom accounts across phone numbers/devices. They recharge Account A, open the app on Phone 2 (Account B), see the old balance, and call CC: "पैसा कटा, recharge नहीं दिख रहा।" The recharge landed correctly — on the account they are not looking at. Root cause is an **identity-model gap**: the system's model is 1 phone number = 1 account = 1 customer; the customer's model is "I am one person, I have Wiom at home." Suspected contributors (all unquantified): UPI/shortlink recharge abstracts away which number received credit; dual SIM / SIM swap / shared family phones; recharges done by shopkeepers/relatives/agents; duplicate accounts created after SIM change or reinstall [maintainer problem record — **[ASSUMPTION — verify via code-truth-agent]** throughout]. Frame as an identity-architecture signal, not a CC-ticket problem: the same root cause plausibly drives duplicate accounts, broken tenure/loyalty, referral leakage, wrong segmentation.

**Proposed states.** None — no solution designed. Solution layers on record for future diagnosis work only: band-aid (CC lookup, post-recharge SMS with account ID) · mid (self-serve "find my recharge", account linking) · deep (Customer → N Connections identity re-architecture — which is what the OS four-tier hierarchy `customer_id → service_instance_id → connection_id → netbox_id` already formalizes on paper [per OS comparison v2 record, SPEC-STAGE]).

**Proposed terminal.** Undefined.

**Funnel.** none — uninstrumented; the three sizing questions are themselves unanswered: (1) what % of "recharge not reflecting" calls are this vs real failures, (2) how many customers hold multi-accounts, (3) intentional (shop+home) vs accidental.

**Spec home.** `project_multi_account_recharge_confusion.md` (maintainer problem record). No PRD.

**Cross-app edge.** None — this rides the recharge rails (part B) and the CC channel; no CSP workflow is party to it.

**Gaps.** Everything after the diagnosis. Stage-0 (problem-diagnosis lane) must run before any journey work; the three sizing questions are its entry criteria.

**Verification TODO.** The sizing data pull; whether the shipped identity model matches the recorded 1-number-1-account claim; whether the OS four-tier hierarchy has any code reality. Commit + corrections per §8.

---

### `installation-slot-journey` — Post-booking installation slot journey

**status PROBLEM-STAGE / DESIGN-STAGE boundary — diagnosed + reframed, not redesigned, not verified against code** · Customer · customer-journey · confidence low

Between booking and install, the customer's doubts — when will it happen, why the delay, where is the engineer, can I change the date, what time on the day — generate CC calls. The load-bearing reframe (user-corrected 2026-04-29): this is a **push-vs-pull gap, NOT a missing-information gap**. In-app information was confirmed shown at every stage (booking confirmed · slot assigned · shared · confirmed · slot day · missed) — but customers don't open the app between booking and install, so they never see it [user-confirmed as of 2026-04-29 — **[ASSUMPTION — verify via code-truth-agent]** for current code]. Recorded constraints as of then: day-only slots (no time windows), **no PN, no WhatsApp — everything pull-only**, no preference capture, no self-serve reschedule. Two priority levers: (1) a push channel (PN + WhatsApp) — the biggest lever, an infra decision not a UX one; (2) a day-of time window — the only real missing-info gap. Secondary: preference capture, unmissable status on open, self-serve agency.

**Proposed states.** No redesign exists. The slot states on record: `slot not shared`(?) · `shared but unconfirmed`(?) · `confirmed`(?) — and the customer side of the handshake IS code-verified in the CSP inventory's ↻ profile: `slot_proposed`(S) · `slot_confirmed`(M†) · `slot_change_pending`(S) · `slot_breached`(S) · `cancel_refund_initiated`(S†) [per CSP inventory @ bbca195 — with that profile's own caveat: 6 corrections, 7 missed on adversarial re-read, confidence medium].

**Proposed terminal.** Customer-side `slot_confirmed` ↔ CSP-side `SLOT_CONFIRMED` — the handshake close that unlocks technician assignment [per CSP inventory @ bbca195; its claimed exclusivity was refuted on re-read — treat as approximate].

**Funnel.** CSP-side instrumented; customer-side design work has none of its own.

**Spec home.** `project_installation_slot_journey.md` (maintainer record, reframe + lever ranking). Strategic questions already queued for product: is no-PN/WhatsApp a real constraint or never-prioritized; day-only slots ops constraint or simplification; cost of a missed slot; are best-effort preferences acceptable to capture.

**Cross-app edge.** → **csp:`install-slot-scheduling`** ↻ — **code-verified, and the CSP side of this exact handshake** (two-actor cross-app handshake, server-owned state machine on each side, client-rendered deadline on the CSP side) [per CSP inventory @ bbca195]. Its code-verified customer-side findings bind any redesign here: the customer's "choose another day" path is a **stub**; both customer CTAs collapse to the same outcome (`openSlotPickerScreen` and `selectOtherSlot` map to identical TriggerEvents); the customer's confirmed date is client-supplied, not echoed from the server's `proposedInstallationDate` [per CSP inventory @ bbca195].

**Gaps.** The push rail does not exist (see §7 — this is the inventory's single widest standing gap, and this workflow is where it bites hardest). The "choose another day" stub means the one agency affordance shown to customers is false. Time-of-day is dropped in the CSP UI but required on the wire ("12:00"/"12:00" on every proposal) [per CSP inventory @ bbca195] — so a day-of time-window promise has no data to stand on today.

**Verification TODO.** Re-verify the "info shown at every stage" claim against current code (user-confirmed Apr 2026, 5+ months stale); confirm the slot-picker stub is still a stub; establish whether any outbound channel has shipped since. Commit + corrections per §8.

---

## §6 Cross-app edge table

Every boundary where a customer workflow in this inventory hands work to — or consumes work from — the CSP system (`wiom-tech/wiom-builder-documents`, Wiom Design Builder V.0). One row per edge. **"CSP side verified" = the slug carries a code-verified profile in the CSP inventory @ bbca195; "customer side" states this inventory's own status.** Rules about these boundaries should be written about the HANDOFF CONTRACT (what must arrive, in what time, what happens when it does not) — the CSP inventory's own F9 finding, adopted here verbatim as method.

| Customer slug (this inventory) | → CSP slug | What crosses the boundary | CSP side | Customer side |
|---|---|---|---|---|
| customer acquisition / booking (part A) | csp:`lead-allocation` ↻ | Completed booking → CSP install candidate (push + feed arrival; not a state machine on the CSP side) | code-verified (low conf, REF — stranding path, no terminal) | per part A |
| customer acquisition / booking (part A) | csp:`customer-acquisition-booking` ↻ | The same journey's customer half is itself profiled in the CSP inventory (18 states, server-owned machine) | code-verified (high conf) | per part A |
| booking deposit / ₹300 (parts A–B) | csp:`install-security-fee-payment` ↻ | ₹300 NetBox deposit money-gate inside the installation wizard | code-verified (high conf, funnel ✓) | per parts A–B |
| recharge rails (part B) | csp:`renewal-recharge-habit` ↻ | Recurring recharge loop; two independent rails for the same money | code-verified (high conf, funnel ✓) | per part B |
| first recharge / welcome (part B) | csp:`welcome-internet-first-recharge` ↻ | Doctrine-named stage; in code a free customer_plans row + one unmarked generic recharge pass | code-verified as NOT distinctly built (REF, low conf) | per part B |
| `installation-slot-journey` | csp:`install-slot-scheduling` ↻ | The slot handshake itself — CSP proposes under countdown, customer confirms in chat; SLOT_CONFIRMED unlocks technician assignment | code-verified (medium conf, funnel ✓; profile flagged shaky) | PROBLEM/DESIGN-STAGE |
| `net-down-complaint` | csp:`restore-flow` | The complaint's repair: RESTORE candidate lifecycle; customer is the confirming party in the proof step | code-verified (high conf) | PROBLEM-STAGE |
| `service-transfer-shifting` | csp:`shifting-flow` | The relocation execution: CSP moves the connection; customer-side transfer states unverified | code-verified (high conf — but no spec, no funnel, no attention surface on the CSP side) | DESIGN-STAGE |
| `netbox-return-for-all` | csp:`device-pickup-return` | Customer-raised pickup → CSP collection task (16 states) | code-verified (medium conf) | DESIGN-STAGE |
| `cancel-pickup-inactive-plan` | csp:`device-pickup-return` | The same pickup task, approached from the cancel side; recharge rescues it, nothing else does | code-verified (medium conf) | DESIGN-STAGE |
| `account-closure-exit` (custody leg) | csp:`device-pickup-return` / csp:`netbox-recovery` | Exit-time device recovery from a churned/churning customer (NBREC); dual-attestation handover is the designed meeting point | code-verified (medium conf; NBREC drilldown renderer dormant per its profile) | DESIGN/SPEC-STAGE |
| `account-closure-exit` (4B migration) | csp:`csp-exit-journey` | CSP withdrawal → customer continuity-or-closure fork (N5/N6 only reach closure) | code-verified (high conf) | DESIGN/SPEC-STAGE |
| `forced-closure-refund-bond` (Phase B cash; field legs) | csp:`device-pickup-return` / csp:`netbox-recovery` | Cash-via-CSP disbursement + device recovery visits; **no CSP-side cash-disbursement workflow exists at all** | code-verified for device legs only — cash leg has NO profile on either side | DESIGN-STAGE |
| `pause-declaration` | — (none) | Deliberately nothing crosses: pause is system-internal and invisible to the CSP | — | DESIGN-STAGE |
| `multi-account-recharge` | — (none) | Rides recharge rails + CC channel only | — | PROBLEM-STAGE |

*Merge note: part A/B authors — reconcile your slugs into the first five rows (written here from the CSP inventory's ↻ roster, since those are the only code-verified customer profiles that exist); if a part A/B entry adds an edge not listed, add the row rather than widening an existing one.*

## §7 Known gaps rollup

The standing gaps that recur across entries — each is ONE gap with many surfaces, and should be fixed once, not per-workflow.

1. **No outbound reminder/push rail.** No PN, no WhatsApp, no SMS ladder reaches the customer at the moments this inventory's workflows need one: post-booking slot movement (`installation-slot-journey` — user-confirmed pull-only as of 2026-04-29), closure recall bookends, refund-stage changes, transfer progress. `forced-closure-refund-bond` *designs around* its absence (WhatsApp thread + web handshake, because the app channel is dead by definition) — the rest of the inventory simply suffers it. Status: **[ASSUMPTION — verify via code-truth-agent]** that no rail has shipped since Apr 2026; the comms-agent lane owns the ladder design once verified; the infra decision is not a design-lane call.
2. **Uninstrumented funnels, inventory-wide.** Every §5 entry's funnel reads "none." On the code-verified side the picture is barely better: csp:`shifting-flow` zero events, csp:`install-slot-scheduling`'s customer re-entry legs uncontracted [per CSP inventory @ bbca195]. The customer milestone spine (First Recharge as THE acquisition event) exists in doctrine and nowhere in instrumentation this inventory can cite. measurement-agent lane; GT-10's instrument-before-ship discipline (CSP builder) is the precedent to mirror.
3. **Client-stubbed serviceability.** The not-serviceable branch is a client-side dead end: nothing captured on refusal, no waitlist table/endpoint/screen/event anywhere, pre-chat refusal is an unbounded client retry loop with no server record [per CSP inventory @ bbca195, `serviceability-waitlist` — code-verified as NOT built]. This poisons two §5 entries directly: `service-transfer-shifting`'s new-address check and `account-closure-exit`'s B2I/unserviceable off-ramps inherit whatever the check really does.
4. **DESIGN-STAGE verification debt — the §5 ledger itself.** Nine entries; zero verified against code; two (net-down, multi-account) have no design at all; three rest on PRDs whose own claims about current behavior are unverified ([ASSUMPTION] markers above); one (`service-transfer-shifting`) rests partly on a PRD known to be stale against a founder ruling (C-08). Until the §8 pass runs per entry, **no per-workflow rule may cite a §5 state as real**, and every prototype screen in the spec homes above is a proposal, not a contract.
5. **The spec↔code gap has a known sign.** The CSP inventory's honest-limits note (repo docs overstate completeness, consistently in one direction) applies with more force here: our sources are PRDs and LOCKED OS specs that *precede* implementation. Default assumption for any §5 state: it does not exist in code until code-truth says otherwise.

## §8 How to update this inventory

1. **DESIGN-STAGE → code-verified requires a code-truth pass. Nothing else promotes an entry.** The pass is the CSP inventory's ↻ convention, adopted whole: code-truth-agent reads the live customer repo at a named commit, re-profiles the entry (entries, states with real (S)/(C)/(M) owners, terminal, funnel, gaps), and the updated entry records **(a) the repo + commit read, (b) every correction against the design-stage claims, (c) what the adversarial re-read missed** — the ⚠️ corrections note format, verbatim. An entry that survives gains the ↻ mark and a real confidence grade; one that doesn't is re-marked (REFUTED / not-built / branch-of) exactly as the CSP inventory does, never quietly deleted.
2. **Identify the repo first.** Maintainer records name `wiom-tech/customer-app-kotlin`; the CSP inventory's cross-app correction read `wiom-tech/zerobase-customerapp` (`in.wiom.chatx`) @ `46fda75`. Whether these are the same repo, a rename, or two apps is itself the first code-truth question — no §5 entry may cite either until it is settled.
3. **[ASSUMPTION] markers are work orders.** Each one names exactly what the pass must establish; clearing one without recording the answer (and its citation) in the entry is a defect. New claims about current behavior added between passes take the same marker — per DECISIONS.md convention 4, there is no third state.
4. **SPEC-STAGE is not a waiver.** A LOCKED OS spec (Closure OS v2.0/v3.0, RS/Continuity OS v2.0) fixes what the system SHOULD do; the entry still needs the code pass to say what it DOES. Spec-verified facts keep their citation to the spec file + lock date; code facts cite file:line + commit; the two are never merged into one unlabeled claim.
5. **Edits route by lane.** Per-entry state/terminal changes: code-truth-agent evidence → maintainer applies. New workflows: through stage-0 diagnosis, not direct insertion. §6 edge rows change only when either side's inventory changes, and name the CSP inventory commit they were checked against. Lock: this document locks only by sitting ruling (lock authority: Ashish Agrawal); until then every entry stays DRAFT and the §9 record stays the only promotion path.

## §9 Sitting record

*(empty — no sittings held on this document yet)*
