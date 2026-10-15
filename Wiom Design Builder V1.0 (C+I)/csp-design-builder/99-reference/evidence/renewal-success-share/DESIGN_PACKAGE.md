# DESIGN PACKAGE — renewal-success-share (FINAL ASSEMBLY)

Package of record. Assembled by design-orchestrator, 2026-08-27 (second final assembly); **§12 appended by the operator 2026-08-31 (THIRD FINAL ASSEMBLY — cycle-3 close) and is the operative record.** Layering: §1–§10 retained verbatim as the Aug 27 19:17 state · §11 = the post-19:17 reconciliation addendum · **§12 = the cycle-3 close (current)**. This assembly supersedes `DESIGN_PACKAGE.draft.md` (all refreshes).

**Run status (current, §12): BUILD-READY — SHIP (CYCLE 3).** Verdicts: wioms-way **"यह Wiom है"** (0❌; W-10 pass 11/1) · design-qa **SHIP** (0×S1). Copy 43/43; SoTs SC/MAP v1.2 + VS/MT v1.1 LOCKED-APPLIED; ledger finalized at 144 rows (§12.5); standing ship conditions in §12.4. The §5-header below describes the superseded 19:17 state.

**Run status (historical, 19:17): BUILD-READY — post-lock backlog attached** (operator ruling). Build gates recorded in §8 verbatim from the artifacts: 2 of 32 strings are build-blocked on PC-COPY-2; the 7 CM-STRINGS keys are unowned; W-4b help destination is a ship condition; SA-ENDPOINT-NEEDED-1..4 and the pre-build verifications stand.

**Cycle record:** SoT set + रसीद glossary entry HUMAN-LOCKED 17:38–39 (line-1 stamps, Ashish Agrawal via operator; L-3 waived by lock authority) → stage 7 ran (OUTPUT 18:43, LOG 18:46, CONDITIONAL PASS) → stages 8–9 went STALE per R5 and RE-RAN in order (scorecard 18:58, QA 19:08) → this assembly. Verdicts: wioms-way **"यह Wiom है"** (2✅/4⚠️ post-copy… see §6); QA **SHIP** (0×S1, 3×S2, 8×S3).

**Assembly deviation (operator-approved, plan §5c; audited QA-10):** stage outputs referenced by filename + abstract, not inlined. Files in this run directory are the content of record.

Run directory: `/Users/wiom/csp app for review (14th Apr)/design-runs/renewal-success-share/`
Working repo: `/Users/wiom/csp app for review (14th Apr)`

---

## 1. Problem statement (verbatim scope)

Create a success page for renewal — shown when a CSP completes a customer's plan renewal on the third-party ISP portal (manual STANDARD_FLOW) and returns to the CSP App. The page must include the ability to share an acknowledgement with the customer. Target app: **CSP App** (copy lane applies).

## 2. Stages run / skipped (final)

| Stage | Agent | Status | Output file(s) |
|---|---|---|---|
| 0a Code truth | code-truth-agent | DONE | `CODE_TRUTH_REPORT.md` |
| 0b Insight | insight-agent | SKIPPED (no funnel exports; QA N/A) | — |
| 1 Persona | persona-agent | DONE | `PERSONA_BRIEF.md` (ratification as persona-of-record pending PC-COPY-4) |
| L Language (on-demand) | language-agent | DONE + second proposal pending apply | `TERM_RULING.md` + `GLOSSARY_CHANGE_PROPOSAL.md` (**LOCKED & APPLIED**, L-3 waived) + `GLOSSARY_CHANGE_PROPOSAL_2.md` (**DRAFT — substance pre-approved, awaiting apply**, R-A open) |
| 2 Journey | journey-agent | DONE | `JOURNEY_MAP.md` |
| 2a Attention | attention-agent | DONE | `ATTENTION_SPEC.md` |
| 2b Comms | comms-agent | DONE | `COMMS_SPEC.md` |
| 3 Hierarchy | hierarchy-agent | DONE | `SCREEN_HIERARCHY.md` |
| 4 UI elements | ui-elements-agent | DONE | `COMPONENT_SPEC.md` |
| 5 Motion | motion-agent | DONE | `MOTION_SPEC.md` |
| ME Measurement | measurement-agent | DONE | `MEASUREMENT_SPEC.md` |
| 6 Spec drafts | spec-author-agent | DONE → **HUMAN-LOCKED v1.0** 17:38–39 (all five, line-1 stamps; A-5 supersession confirmed in the lock) | `VS_DRAFT.md` + `SC_DRAFT.md` + `SLOT_KEY_MAP.md` + `MODULE_TEMPLATE_DRAFT.md` + `ISP_Recharge_Visual_Spec_v1.1_Amendment_1_DRAFT.md` |
| 7 Copy | copy-agent (operator-run) | **DONE — CONDITIONAL PASS** (0×S1, 2×S2: C20, C9); 32/32 in-scope keys resolved, 6 PC requests, 0 overrides, 7 out-of-scope CM-STRINGS keys listed; protocol deviation (async PCs) operator-authorized, recorded §5g | `OUTPUT.md` + `LOG.md` |
| 8 Values | wioms-way (operator-run) | **RE-RUN DONE** (supersedes STALE 15:55 pass) — "यह Wiom है", 0❌; W-6/W-8 closed in strings; new W-11..W-14, PC-6..PC-9 | `WIOMS_WAY_SCORECARD.md` |
| 9 QA | design-qa-agent | **RE-RUN DONE** (supersedes STALE 16:09 pass) — SHIP; 3×S2 (QA-2 locked-in, QA-11, QA-12), 8×S3 | `QA_REPORT.md` |
| ST ds-steward (on-demand, landed post-QA) | ds-steward-agent | DRAFT in run dir, **not covered by the stage-9 re-run** (landed 19:07; QA 19:08 — §5k) | `CONSTITUTION_AMENDMENT_DRAFT.md` |

## 3. Stage 0 evidence

**`CODE_TRUTH_REPORT.md`** — stage-0 forensics (jul28 copy): manual STANDARD_FLOW terminal surface today is a dialog; share mechanics exist, acknowledgement artifact absent; ticket/reference ids data-layer-only. CD-STALE open; QA-3 enum normalization rides the re-verify.

## 4. Stage outputs (referenced)

### 4.1–4.10 (unchanged from the pre-copy assembly)
Abstracts for `PERSONA_BRIEF.md`, lane-L first ruling set, `JOURNEY_MAP.md`, `ATTENTION_SPEC.md`, `COMMS_SPEC.md`, `SCREEN_HIERARCHY.md`, `COMPONENT_SPEC.md`, `MOTION_SPEC.md`, `MEASUREMENT_SPEC.md`, and the five SoT drafts stand as written in the 16:14 assembly (verified accurate by QA-10); the five SoTs now carry line-1 **LOCKED v1.0** stamps (body-text DRAFT remnants = QA-13/PC-COPY-6).

### 4.11 Stage 7 — `OUTPUT.md` + `LOG.md` (copy-agent, operator-run)
32 of 39 SC §2 keys resolved in Hindi against the locked SoT trio + locked glossary (incl. `Receipt | रसीद`); 7 customer-audience §2.2 keys listed unresolved for the CM-STRINGS owner; 0 overrides; 6 PC requests (PC-COPY-1..6, each with exact placement + options + recommendation). LOG records 28/28 checks (0×S1; S2 = C20 length contingency on `title.reentry`, C9 register notes cleared), kill conditions unfired, D-1..D-15 structural decisions incl. stamp-over-body lock validation (D-1), persona substitute (D-2), scorecard-as-advisory with SC §2 outranking (D-3/D-8). Conformance: **CONDITIONAL PASS** with 4 recorded conditions (PC answers; CM-STRINGS unowned; `unknown.safety` contingent on INV-C4; help destination = ship condition).

### 4.12 Lane artifacts landed post-copy
- **`GLOSSARY_CHANGE_PROPOSAL_2.md`** (language-agent, 19:08) — audience-scoped terminology: NEW `Renewal | रिन्यूअल` (CSP/technician surfaces), Recharge scoped to customer-audience, Receipt compound audience-scoped, new Usage Rule 7. Substance pre-approved by the lock authority; **awaiting human application** (diff §6). Impact on this run: 9 CSP-audience strings re-resolve post-apply (+2 co-audience keys if R-A reverses); SC prose reconciliation; withdraws L-1; TERM_AUDIT backlog (253 shipped occurrences). Flags: R-A, L-UNVALIDATED, L-COMPREHENSION.
- **`CONSTITUTION_AMENDMENT_DRAFT.md`** (ds-steward-agent, 19:07) — Constitution v2.1→v2.2 proposal: capability-not-affordance rule (post-acceptance cancellation), §12 named rule + §5 never-notify row, exact diffs, per-lane binding consequences, conflict check. Owner to merge: Ashish Agrawal. Optional pre-merge code-truth blast-radius check offered.

## 5. Assembly notes (gate log mirror — authoritative copy in DESIGN_RUN_PLAN.md §5)

Carried: 5a (ME sequencing, closed QA-9) · 5b (stage-6 contracted-plus outputs) · 5c (referenced-format deviation, closed QA-10) · 5d (gate 8 first pass, closed QA-1) · 5e (gate 9 first pass).

New at this assembly (executes QA-12):
- **5f. LOCK EVENT (recorded late — due at stage-7 landing):** 17:38–39, all five SoTs stamped LOCKED v1.0 line-1 (Ashish Agrawal via operator; A-5 supersession confirmed in the same lock); `GLOSSARY_CHANGE_PROPOSAL.md` LOCKED & APPLIED to `glossary.md` (**L-3 waived by the lock authority**; L-2 usage rule accepted; NetBox re-run remains scheduled). Ledger rows 2/16/17/21 closed accordingly; the 8 "pre-lock/close-before-lock" rows (46, 73–74, 78–81, 95) passed their event unclosed — the lock authority's decision to lock anyway is recorded, and those rows are flipped to their post-lock paths per the fresh scorecard/QA statuses.
- **5g. Gate 7 — PASSED.** `OUTPUT.md` + `LOG.md` exist at contracted paths; LOG conformance = CONDITIONAL PASS (not FAIL — output emitted). **Protocol deviation recorded per QA-14:** the run held no synchronous human conversation; JUDGMENT items were raised as PCs with exact placement — operator-authorized on the lock authority's instruction (LOG §2 step 4(c)); QA verified zero self-resolved judgments. Conformant under the recorded authorization; §5c-class operator-approved deviation.
- **5h. STALE cycle closed.** Stage-7 landing made the 15:55 scorecard and 16:09 QA report STALE per R5 (plan marks were not written at the time — the lapse is QA-12, closed here); both re-ran in order on the copy-complete package and their files were overwritten in place. The 15:45 draft package's re-assembly was overtaken by events and is superseded by this final assembly (recorded, not re-executed).
- **5i. Gate 8 (re-run) — PASSED.** Fresh `WIOMS_WAY_SCORECARD.md` (18:58) at contracted path, verdict verbatim in §6; W-11..W-14 + PC-6..PC-9 + the W-1..W-10/PC-1..PC-5 status dispositions ingested (ledger rows 73–87 updated, 106–113 added).
- **5j. Gate 9 (re-run) — PASSED.** Fresh `QA_REPORT.md` (19:08) at contracted path; QA-11..QA-14 ingested (rows 114–117); QA-2..QA-8 re-check statuses applied; QA-1/QA-9/QA-10 verified still closed; QA-12 CLOSED by this assembly; QA-14 CLOSED (deviation recorded in 5g).
- **5k. Post-QA arrivals.** `CONSTITUTION_AMENDMENT_DRAFT.md` (19:07) and `GLOSSARY_CHANGE_PROPOSAL_2.md` (19:08) landed at/after the stage-9 re-run and are **not covered by it** (QA's F-ST N/A predates the ds-steward draft by a minute). Both ingested to the ledger (rows 118–125); any conformance pass on them belongs to a future QA cycle.
- **5l. Orchestration observation (routed, not adjudicated):** GCP-2 cites a companion audience-scoped supersession ruling, but the accumulating `TERM_RULING.md` (mtime 14:45) carries no appended section for it — lane convention says rulings append. Routed to language-agent as row 124.

## 6. Values verdict (stage 8 RE-RUN — appended)

**`WIOMS_WAY_SCORECARD.md`** (18:58, supersedes the STALE 15:55 pass) — scored against the 32 resolved Hindi strings + locked structure. Litmus: pillars 4 फ़ायदा पहले ✅ and 6 सकारात्मकता ✅ (upgraded); pillars 1 हिंदी (downgraded — `confirmed_at_display` language gap, "newly visible, not newly broken"), 2 गर्मजोशी (softened — warmth delivered but resting on a verbal instruction), 3 भरोसा पहले, 5 कोई दोष नहीं (copy's half closed), 7 परिवार (now weakest — the 7 household strings are the only unwritten ones) all ⚠️. **Overall verdict, verbatim: "यह Wiom है"** — zero ❌. Dispositions: PC-1 applied-within-register (badge decline accepted), PC-2/3/4 applied and closed, PC-5 stands under W-10; W-6/W-8 **resolved in strings** (residue → W-14); W-1 re-scoped to durability; W-3/W-4/W-5/W-7/W-9/W-10 standing, verified unchanged at lock. New: **W-11..W-14**, **PC-6..PC-9**, plus values input on all six PC-COPY items (supports (A) on each, with additions on PC-COPY-2).

## 7. QA verdict (stage 9 RE-RUN — appended)

**`QA_REPORT.md`** (19:08, supersedes the STALE 16:09 pass). **Verdict: SHIP.** 0×S1; 3×S2 — QA-2 (confirm-unknown back-parity, now locked-in → post-lock amendment), QA-11 (`{when}` contract hole; all other 31 strings independently re-measured, 0 over-limit), QA-12 (orchestrator stage-7-landing duties — closed by this assembly); 8×S3 — QA-3..QA-8 re-checked open, QA-13 (lock-stamp vs DRAFT-body contradiction, confirms PC-COPY-6), QA-14 (protocol deviation record-only, closed at 5g). F-C PASS (32+7=39 accounted, zero invented/renamed/merged; out-of-scope exclusion authority verified); F-W PASS; X6/X7 copy legs PASS (रिचार्ज throughout, glossary human-locked not silently applied; persona-substitute chains match).

## 8. Path to build (gates recorded verbatim from the artifacts)

**Buildable now:** 30 of 32 resolved strings; the locked VS/SC/MT/SLOT_KEY_MAP + `COMPONENT_SPEC.md` + `MOTION_SPEC.md` as build contracts (wiom-figma / ui-builder consume COMPONENT_SPEC + OUTPUT.md).
**Build-blocked:** `recharge.success.title.reentry` + `recharge.receipt.shared.meta` until PC-COPY-2/QA-11/W-11 bound `confirmed_at_display` (LOG condition 1). `recharge.unknown.safety` contingent on INV-C4 idempotency landing (LOG condition 3).
**Ship conditions:** W-4b help destination (LOG condition 4; J-ESCALATION-TARGET/SA-UPSTREAM-1); CM-STRINGS owner + 7 customer keys + W-10 Wiom's Way pass; backend SA-ENDPOINT-NEEDED-1..4; bell go-live dependency (AT-NOTE-2) for the E3/B1/M2 legs.
**Pre-build verifications:** CD-STALE re-verify (QA-3 rides it); CM-ROUTE/ME-EVENT-TRUTH-1 push-path; QA-5 spinner token ruling; MEASUREMENT C1–C14 (+C14 baseline pull).
**Pending re-runs that will touch shipped strings of this run:** GCP-2 apply → 9-key copy re-resolution (+2 if R-A reverses) + PC-6/PC-7/PC-8/PC-9 batch; spec-author post-lock amendment batch (§10 list).

## 9. Open Flags — FINALIZED ledger (125 rows)

Identical table maintained in `DESIGN_RUN_PLAN.md` §6. Rows 1–97 carried with status updates from the lock/copy/re-run cycle; rows 98–125 ingested at this assembly.

| # | Flag | Raised by | What | Owner / routed to | Status |
|---|---|---|---|---|---|
| 1 | CD-STALE | code-truth (0a) | Re-verify file:line anchors before build; QA-3 enum normalization rides the pass | code-truth-agent (operator-run) pre-build | OPEN |
| 2 | COPY-PENDING-SOT-LOCK | orchestrator | SoT + glossary lock gate for stage 7 | Humans | **CLOSED** — lock 17:38–39 (§5f); stage 7 ran |
| 3 | P-MISSING-DOC | persona (1) | Pinned CSP Persona doc not found; brief is substitute | Humans; PC-COPY-4 asks ratification of the substitute as version-of-record | OPEN |
| 4 | P-SEGMENT | persona (1) | Owner-of-small-CSP segment choice; customer = co-audience | Humans confirm | OPEN |
| 5 | P-TERM | persona (1) | रिचार्ज vs renewal naming split | language-agent | **RESOLVED** (TERM_RULING); now re-partitioned by GCP-2 audience rule (row 118) |
| 6 | P-SCOPE-UX-SKILL | persona (1) | ux-skill trust model applied segment-general; persona doc would outrank | Humans (with row 3) | OPEN |
| 7–14 | P-A1..P-A8 | persona §8 | Eight assumptions (competence-performance; mobile data; cold re-entry; English portal; numeracy; entering state; reputation; no-routine-support-calls) | Humans confirm | OPEN (8 rows) |
| 15 | L-1 (REGISTRY-DRIFT) | language (L) | Registry "Renewal \| रिन्यूअल" vs glossary | ds-steward | **WITHDRAWN** — GCP-2 §2.2: registry row agrees with the CSP-scope term; withdrawal notice → ds-steward |
| 16 | L-2 (COLLISION) | language (L) | रसीद vs NetBox goods-receipt sense | Humans → copy-agent | **CLOSED at lock** — usage rule accepted; residual NetBox re-run = row 122 |
| 17 | L-3 (UNVALIDATED) | language (L) | Trends check रसीद vs पावती | Humans | **CLOSED — WAIVED** by lock authority (GCP header) |
| 18 | J-ATTN-UNRULED | journey (2) | Attention surfaces unruled | attention-agent | **RESOLVED** (ATTENTION_SPEC R-1..R-4) |
| 19 | J-BACKEND-RECENT | journey (2) | E3 backend recent-set | spec-author (SA-ENDPOINT-NEEDED-1) + orchestrator | OPEN |
| 20 | J-CALC-RELEASE-MERGE | journey (2) | Chain semantics feasibility | code-truth + spec-author (SA-ENDPOINT-NEEDED-4) | OPEN |
| 21 | J-SPEC-AMEND | journey (2) | LOCKED VS v1.1 amendments | spec-author → humans | **RESOLVED** — Amendment 1 LOCKED v1.0 (line-1 stamp, A-5 confirmed) |
| 22 | J-IDEMPOTENT | journey (2) | Idempotent retry (INV-C4); `unknown.safety` string contingent on it (LOG condition 3) | code-truth + spec-author | OPEN |
| 23 | J-PARTIAL | journey (2) | No partial-success contract (INV-C9) | spec-author (on record) | OPEN |
| 24 | J-ESCALATION-TARGET | journey (2) | No human-path target | orchestrator (needs human owner) | OPEN — ship condition (W-4b; LOG condition 4) |
| 25 | J-CLIENT-LOGIC | journey (2) | Three bounded client mechanisms | ui-builder via spec-author | OPEN (declared) |
| 26 | J-AUTO-ACK | journey (2) | AUTO_RECHARGE_FLOW follow-up run | orchestrator | OPEN (backlog) |
| 27 | J-HISTORY | journey (2) | Durable receipt history journey | orchestrator | OPEN (backlog) |
| 28 | AT-GAP-1 | attention (2a) | E3-as-Home-card undoctrined; bell admitted | Humans via spec-author | OPEN |
| 29 | AT-GAP-2 | attention (2a) | No locked money-failure escalation policy | Orchestrator + ED Policy owners | OPEN |
| 30 | AT-CONFLICT-1 | attention (2a) | Constitution §5 vs UAF §8a batch-block row | Human lock (doc owners) | OPEN |
| 31 | AT-NOTE-1 | attention (2a) | UAF-Level vocabulary, not A0–A5 | — | OPEN (non-blocking) |
| 32 | AT-NOTE-2 | attention (2a) | Bell mock/debug-only; E3/B1/M2 shipability dependency | Orchestrator (sequencing) | OPEN (dependency) |
| 33 | H-RESELECT | hierarchy (3) | Cold-re-entry selection restoration | spec-author; journey awareness | OPEN |
| 34 | H-REENTRY-CLAIMS | hierarchy (3) | Re-entry commission server-driven visibility | spec-author | OPEN (contract drafted) |
| 35 | H-HELP-DEST | hierarchy (3) | Help destination unresolved | orchestrator | OPEN — ship condition (with 24/69) |
| 36 | CM-STRINGS | comms (2b) | Human copy owner for S1–S10 + §2.2 keys | Orchestrator to assign | OPEN — acute (only unwritten strings in the run; W-10 review condition) |
| 37 | CM-ROUTE | comms (2b) | Deep-link route + live push path unverified | code-truth + spec-author | OPEN |
| 38 | CM-SEEN-ACK | comms (2b) | Seen-ack + scheduler | measurement + spec-author | **PARTIALLY CLOSED** (event half; transport = 61/66) |
| 39 | CM-ARTIFACT-MECH | comms (2b) | Artifact production mechanism | spec-author + code-truth; GAP-1 | OPEN |
| 40 | CM-DISPUTE | comms (2b) | No correction ladder possible | orchestrator | OPEN (backlog) |
| 41 | CM-CHANNEL | comms (2b) | None open | — | NONE (recorded absence) |
| 42 | CM-MATRIX | comms (2b) | None; sheet recommendation to xlsx owner | xlsx owner | NONE (recorded absence) |
| 43 | U-1 | ui-elements (4) | Per-unit action pairing row missing in DS | ds-steward | OPEN |
| 44 | U-2 | ui-elements (4) | Lone-Secondary sticky bar unlisted | ds-steward | OPEN |
| 45 | U-3 | ui-elements (4) | Toast gutter token conflict | ds-steward | OPEN |
| 46 | U-4 | ui-elements (4) | confirm-unknown back dead-key; QA-2 adds DS back-parity dimension; compliant alternative = back mirrors recheck | journey + spec-author + ui-elements | OPEN — **post-lock amendment path** (event passed; QA-2 locked-in) |
| 47 | U-5 | ui-elements (4) | No top-bar chrome; W-4a weighs a help slot | hierarchy; ds-steward | OPEN |
| 48 | U-6 | ui-elements (4) | Toast = action feedback, attention to confirm | attention-agent | OPEN |
| 49 | GAP-1 | ui-elements (4) | Receipt card component absent; W-3 adds content constraint | ds-steward | OPEN |
| 50 | GAP-2 | ui-elements (4) | WhatsApp glyph absent | ds-steward | OPEN |
| 51 | GAP-3 | ui-elements (4) | Trailing-meta emphasis variant absent | ds-steward | OPEN |
| 52 | GAP-4 | ui-elements (4) | Illustration second-body Figma prop | ds-steward | OPEN |
| 53 | M-CONFLICT-1 | motion (5) | Shipped confetti vs A6.4/D-4 | ds-steward + orchestrator (J-AUTO-ACK) | OPEN |
| 54 | M-GAP-1 | motion (5) | Sequential modal replacement unruled | ds-steward | OPEN |
| 55 | M-GAP-2 | motion (5) | Confirmation-motif host undefined | ds-steward; hierarchy/ui-elements awareness | OPEN |
| 56 | M-DEP-1 | motion (5) | Escalation-edge motion pends target | orchestrator | OPEN |
| 57 | ME-EVENT-TRUTH-1 | measurement | M2 delivery/open events unverified | code-truth + spec-author | OPEN |
| 58 | ME-EVENT-TRUTH-2 | measurement | Bell instrumentation at go-live | code-truth; orchestrator | OPEN |
| 59 | ME-EVENT-TRUTH-3 | measurement | CT-only binding awareness | operator; build side | OPEN (awareness) |
| 60 | ME-DENOMINATOR-1 | measurement | `confirm_batch_id` needs contract | spec-author (SA-ENDPOINT-NEEDED-3) | OPEN |
| 61 | ME-SEEN-ACK-TRANSPORT | measurement | Seen-ack transport/API | spec-author (SA-ENDPOINT-NEEDED-2) | OPEN |
| 62 | ME-SAMAJH-OFFAPP | measurement | Customer comprehension unmeasurable in-app | orchestrator | OPEN |
| 63 | ME-CALENDAR | measurement | None | — | NONE (recorded absence) |
| 64 | ME-NAMING | measurement | None | — | NONE (recorded absence) |
| 65 | SA-ENDPOINT-NEEDED-1 | spec-author (6) | Recent-confirmations endpoint | Backend owner via orchestrator | OPEN |
| 66 | SA-ENDPOINT-NEEDED-2 | spec-author (6) | Seen-ack endpoint + scheduler | Backend owner via orchestrator | OPEN |
| 67 | SA-ENDPOINT-NEEDED-3 | spec-author (6) | Release-response extension | Backend owner via orchestrator | OPEN |
| 68 | SA-ENDPOINT-NEEDED-4 | spec-author (6) | Chain semantics + idempotency_key | Backend owner + code-truth | OPEN |
| 69 | SA-UPSTREAM-1 | spec-author (6) | Help destination keys minted, target unresolved | Orchestrator | OPEN — ship condition |
| 70 | SA-UPSTREAM-2 | spec-author (6) | Artifact field-set mismatch; W-3 constrains direction | Orchestrator → hierarchy + ui-elements + comms | OPEN |
| 71 | SA-IDENTITY-BOUND | spec-author (6) | Roster identity single-line bound | Backend owner; ds-steward awareness | OPEN |
| 72 | SA-COPY-OWNER | spec-author (6) | §2.2 value-ownership split; QA-8b audience label rides it | Humans; orchestrator | OPEN |
| 73 | W-1 | wioms-way (8) | **Re-scoped (re-run):** warmth delivered in strings but not in the SoT — durability flag; register floor into SC §2 hints for success + recovery families (32 strings = the worked example) | spec-author | OPEN — post-lock amendment (event passed; pairs W-14) |
| 74 | W-2 | wioms-way (8) | Blanket celebration ban in MT §0E over-extends Constitution §5/A6.4 to on-screen language; guardrail: confetti/A6.4/M-CONFLICT-1 untouched | spec-author + orchestrator (Constitution §5 scope) | OPEN — post-lock amendment (event passed) |
| 75 | W-3 | wioms-way (8) | Artifact must carry Wiom mark + title + issuer in capture region; `{csp_name}` uncontracted. "Highest-stakes open flag in the run" (re-run) | hierarchy + ui-elements; comms/spec-author awareness; pairs 70 | OPEN — standing, verified unchanged at lock |
| 76 | W-4 | wioms-way (8) | (a) help slot on `renewal-success`; (b) destination = ship condition (copy LOG condition 4 concurs) | hierarchy (a) + orchestrator (b) | OPEN — standing |
| 77 | W-5 | wioms-way (8) | Artifact recourse slot (A8) or record the decision | comms + spec-author | OPEN — standing |
| 78 | W-6 | wioms-way (8) | Explicit "not your fault" | spec-author; copy | **RESOLVED in strings** (2 keys carry it verbatim); intent-level residue → W-14 |
| 79 | W-7 | wioms-way (8) | Critical badge before safety line at a doorstep; sharpened: container now contradicts the no-fault words beside it | ui-elements; hierarchy awareness | OPEN — standing, post-lock amendment |
| 80 | W-8 | wioms-way (8) | Positive-frame-first trio | spec-author; copy | **RESOLVED in strings** (all three); residue → W-14 |
| 81 | W-9 | wioms-way (8) | `reference_display` legibility floor | spec-author; ui-elements awareness | OPEN — standing (pairs W-11) |
| 82 | W-10 | wioms-way (8) | No voice owner on household strings; Wiom's Way pass = ship condition once owner assigned | orchestrator | OPEN — standing, now acute |
| 83 | PC-1 | wioms-way (8) | Warm register at success moment | copy-agent | **CLOSED** — applied within register; badge decline accepted on SC authority (D-8) |
| 84 | PC-2 | wioms-way (8) | Say the no-fault line | copy-agent | **CLOSED** — applied verbatim, 2 keys |
| 85 | PC-3 | wioms-way (8) | Keep-the-app-open cue | copy-agent | **CLOSED** — applied (`ऐप खुला रखें`) |
| 86 | PC-4 | wioms-way (8) | Finality before negation | copy-agent | **CLOSED** — applied (`पक्का हो जाएगा`) |
| 87 | PC-5 | wioms-way (8) | Household-reader register for artifact/share text | CM-STRINGS owner | OPEN — stands under W-10 |
| 88 | QA-1 (S2) | design-qa (9) | Stage-8 gate lapse (first cycle) | orchestrator | **CLOSED** (§5d; verified still closed by re-run) |
| 89 | QA-2 (S2) | design-qa (9) | confirm-unknown `backDismissible=false` vs wiom-dialog back-parity; **now baked into LOCKED VS §5.4** → requires VS/SC amendment on top of the U-4 ruling | ui-elements + journey (U-4) + spec-author (amendment) | OPEN — post-lock amendment |
| 90 | QA-3 (S3) | design-qa (9) | CODE_TRUTH enum deviation | code-truth (rides CD-STALE) | OPEN — re-checked |
| 91 | QA-4 (S3) | design-qa (9) | State-name mismatch `error`; now echoed in locked VS §5 | hierarchy-agent | OPEN — re-checked |
| 92 | QA-5 (S3) | design-qa (9) | Spinner 20-vs-32 dp conflict, carried into locked VS §5.2 | ui-elements → ds-steward | OPEN — re-checked |
| 93 | QA-6 (S3) | design-qa (9) | `fail-help` centered vs cited "hugs, end-aligned" | ui-elements-agent | OPEN — re-checked |
| 94 | QA-7 (S3) | design-qa (9) | COMMS T3 unstamped Hindi fragment; more urgent once CM-STRINGS owner arrives | comms-agent | OPEN — re-checked |
| 95 | QA-8 (S3) | design-qa (9) | SoT tensions (validity slot map; §2.2 audience header) — survived the lock; OUTPUT.md reproduces the ambiguity | spec-author (post-lock amendment; rides 70/72) | OPEN — post-lock amendment |
| 96 | QA-9 (S3) | design-qa (9) | ME sequencing record-only | orchestrator | **CLOSED** |
| 97 | QA-10 (S3) | design-qa (9) | Referenced-format deviation | orchestrator | **CLOSED** |
| 98 | PC-COPY-1 | copy (7) | `confirm.sheet.title` scope-only: SC intent's commission clause vs INV-T1 can't both fit 30–40; rec (A) ratify scope-only (roster carries the benefit); scorecard supports (A), warns (B) invites the overclaim back | Lock authority at PC gate (option C = spec-author) | OPEN |
| 99 | PC-COPY-2 | copy (7) | `{when}` uncontracted — hits `title.reentry` (C20) + `shared.meta` (bare passthrough, zero Hindi); rec (A) spec-author bounds `confirmed_at_display` short absolute (≤~12 chars); scorecard adds: bind **language** too (W-11) + read-aloud form; **build-blocking for both keys** (LOG condition 1) | Lock authority → spec-author → copy re-resolve | OPEN — build-blocking (2 keys) |
| 100 | PC-COPY-3 | copy (7) | `batchContext` at `pending_count == 0` ("0 रिचार्ज अभी बाकी"); rec (A) slot absent at 0; scorecard supports | Lock authority → spec-author/VS | OPEN |
| 101 | PC-COPY-4 | copy (7) | Persona substitute ratification: name `PERSONA_BRIEF.md` the version-of-record (pairs row 3); rec (A); scorecard supports (also gives W-10's owner a named receiver standard) | Lock authority | OPEN |
| 102 | PC-COPY-5 | copy (7) | Surface-pattern taxonomy gap — ratify the declared R1–R10 mapping + route a pattern-table extension (header/body/meta surfaces) to agent-builder; rec (A) | Lock authority; agent-builder | OPEN |
| 103 | PC-COPY-6 | copy (7) | LOCKED stamps vs "DRAFT — NOT LOCKED" body text in 4 SoTs + stale SC §2 रसीद-gating note; rec (A) spec-author reconciles, filenames kept | Lock authority → spec-author (confirms QA-13) | OPEN |
| 104 | C20 (copy S2) | copy (7) LOG | Length contingency on `title.reentry` (39 cp + `{when}`); rewrite already maximal; root cause = uncontracted field | Rides 99/114 | OPEN |
| 105 | C9 (copy S2) | copy (7) LOG | Register notes on `अन्य`/`सुरक्षित` — reviewed, cleared as shipped house usage; QA dispositioned no-finding | copy lane record | **CLOSED** (cleared) |
| 106 | W-11 | wioms-way (8 re-run) | `confirmed_at_display` has **no language binding** — could render an English date inside the re-entry headline, the shared-meta slot, and the रसीद itself; bind to Arabic numerals + Devanagari month/time (shipped `18 जून 2024` form) as part of the PC-COPY-2 answer | spec-author (SC §1.2/§1.3); comms awareness (A3) | OPEN |
| 107 | W-12 | wioms-way (8 re-run) | Commission declared, no place named — decide a ledger locator ("कमाई में दिखेगा" class, no timing claim); ATTENTION R-2 permits linking, bars duplicating; record the decision either way | hierarchy (slot) + spec-author (key/intent); attention awareness | OPEN |
| 108 | W-13 | wioms-way (8 re-run) | MT §3.3 permits a money-safety assertion in a flow where the app moves no money (CODE_TRUTH row 1); narrow the permission to attestable facts (nothing recorded, no double-claim, selections kept) | spec-author (MT §3.3); copy via PC-6 | OPEN |
| 109 | W-14 | wioms-way (8 re-run) | Three best values outcomes (no-fault line, positive-frame trio, warm register) rest on a verbal run-time instruction, not the locked chain — a copy re-run is guaranteed (six PCs) and would correctly re-derive the cold version; fold the outcomes into SC §2.3/§2.4/§2.5 intents + MT §0E/§3.3 at the next amendment | spec-author + orchestrator (carry into PC gate) | OPEN — durability, first priority per scorecard |
| 110 | PC-6 | wioms-way (8 re-run) | `fail.safety` opens by attesting money Wiom neither holds nor moved ("आपका पैसा सुरक्षित है"); lead with the attestable intact fact instead; frame (W-8b) preserved, object corrected; scorecard notes its own earlier wording invited this | copy-agent re-run, under W-13 | OPEN |
| 111 | PC-7 | wioms-way (8 re-run) | `रिचार्ज नंबर` reads in Bharat idiom as "the number being recharged"; direction `रसीद नंबर` (glossary-clean both halves); artifact-label knock-on for CM-STRINGS. Note: this key is also a GCP-2 R-A hold key (row 119) | copy-agent re-run; CM-STRINGS awareness | OPEN |
| 112 | PC-8 | wioms-way (8 re-run) | `मदद चाहिए` vs naming the human side ("हमसे बात करें" class) — **gated on W-4 destination**; do not change before the destination is decided | copy-agent re-run, gated on 76 | OPEN — gated |
| 113 | PC-9 | wioms-way (8 re-run) | `processing.title` active-with-व्योम option; strong counter-evidence recorded (shipped passive precedent + deliberate parallel pair); copy's call, no follow-up needed | copy-agent re-run (optional) | OPEN — lowest priority |
| 114 | QA-11 (S2) | design-qa (9 re-run) | The one length-agreement break is prospective and contract-owned: `{when}` unbounded in SC §1.2/§1.3 (companion: `shared.meta` carries zero Hindi); all 31 other strings verified in-envelope, hard caps confirmed; fix = spec-author field bound, then copy re-resolves the 2 keys | spec-author; then copy-agent | OPEN |
| 115 | QA-12 (S2) | design-qa (9 re-run) | Stage-7-landing duties unexecuted on the plan (lock/gate-7 unlogged; STALE marks unwritten; ledger stale; 8 pre-lock rows passed their event) | design-orchestrator | **CLOSED** at this assembly (§5f–5j executed; statuses flipped; ledger current) |
| 116 | QA-13 (S3) | design-qa (9 re-run) | Locked artifacts contradict their own lock (stamps vs DRAFT body; SC §2 stale gating note; unticked GCP §6 checklist) — reconcile by amendment, keep `_DRAFT` filenames | spec-author (4 SoTs) + language-agent (GCP checklist); humans confirm at PC gate (with PC-COPY-6) | OPEN |
| 117 | QA-14 (S3) | design-qa (9 re-run) | Stage-7 protocol deviation (async PCs in lieu of synchronous JUDGMENT), operator-authorized; conformant; gate log to record | design-orchestrator | **CLOSED** — recorded §5g |
| 118 | GCP-2-APPLY | language (L, post-QA) | Audience-scoped terminology (CSP/technician = रिन्यूअल, customer = रिचार्ज; Receipt compound audience-scoped; Usage Rule 7) — substance pre-approved by lock authority; **awaiting human application of diff §6**; on apply: 9 CSP-audience keys re-resolve (+2 if R-A reverses), SC prose reconciliation (bundle with 103/116), row 15 withdrawal notice to ds-steward | Humans (apply) → copy-agent + spec-author + language-agent per GCP-2 §5 | OPEN |
| 119 | R-A | language (L) | Co-audience tiebreak: customer-read surfaces inside the CSP app follow रिचार्ज (drafted resolution) — confirm or reverse at apply; decides the 2 hold keys (`receipt.label.amount`, `receipt.label.reference`) | Humans (lock authority) at apply | OPEN |
| 120 | L-UNVALIDATED | language (L) | रिन्यूअल spelling Trends check not runnable in-environment; recommended before apply; waivable (as L-3 was) | Humans | OPEN — waivable |
| 121 | L-COMPREHENSION | language (L) | Advisory: रिन्यूअल comprehension for the CSP persona unvalidated (253 shipped रिचार्ज occurrences are CSP-audience); recommend field/Trends check; the lock stands | Humans acknowledge | OPEN — advisory |
| 122 | L-NETBOX-RERUN | language (L) / lock event | L-2 residual: NetBox module keys using रसीद in the goods-receipt sense re-run under the locked usage rule — scheduled, not immediate | Operator + copy-agent on lock authority's schedule | OPEN (backlog) |
| 123 | TERM-AUDIT | language (L) | GCP-2 §4b: scoped `TERM_AUDIT.md` sweep classifying the 253 shipped रिचार्ज occurrences under Usage Rule 7, then module-batched copy re-runs on schedule; explicitly NOT an immediate re-run | language-agent (on schedule) | OPEN (backlog) |
| 124 | O-TERM-APPEND | orchestrator (§5l) | GCP-2 cites an audience-scoped supersession ruling, but no dated section was appended to the accumulating `TERM_RULING.md` (mtime unchanged) — lane convention says rulings append | language-agent | OPEN |
| 125 | ST-CONST-V22 | ds-steward (post-QA) | Constitution v2.1→v2.2 amendment draft (capability-not-affordance: post-acceptance cancellation) — exact diffs + per-lane consequences; owner merge = Ashish Agrawal; optional pre-merge code-truth blast-radius check; missing v2.1 history row noted for the owner. Landed after the stage-9 re-run — not QA-covered (§5k) | Ashish Agrawal (merge); code-truth optional; future QA cycle | OPEN |

**Final tally: 125 rows — 101 OPEN** (incl. 8 persona assumptions, 5 backlog, 2 advisory/waivable, 1 build-blocking, 3 ship conditions), **1 PARTIALLY CLOSED** (CM-SEEN-ACK), **5 RESOLVED** (P-TERM, J-ATTN-UNRULED, J-SPEC-AMEND, W-6, W-8), **13 CLOSED** (rows 2, 16, 17, 83–86, 88, 96, 97, 105, 115, 117), **1 WITHDRAWN** (L-1), **4 recorded absences**. Nothing is silently dropped.

## 10. Post-lock backlog

Authoritative single list in `DESIGN_RUN_PLAN.md` §9 (PC gate → copy re-run → spec-author amendment batch → build gates → out-of-run).

---

*End DESIGN_PACKAGE.md — renewal-success-share. Run status: BUILD-READY — post-lock backlog attached. Next human moment: the PC gate (PC-COPY-1..6 + R-A + GCP-2 apply), then the batched copy re-run and the spec-author amendment batch; build proceeds in parallel on the 30 unblocked strings per §8.*

---

## 11. Reconciliation addendum — post-19:17 events (assembly glue only; gate log §5m–5p in DESIGN_RUN_PLAN.md)

Four events post-date the 19:17 final assembly above. §1–§10 are retained verbatim as the 19:17 state; this addendum records the delta. Operator reconciliation on record.

1. **GCP-2 LOCKED & APPLIED (19:26, §5m).** Audience-scoped Usage Rule 7 is live in the wiom-design-ux glossary — CSP/technician surfaces रिन्यूअल; customer surfaces (incl. the shared artifact) रिचार्ज. R-A guardrail applied as drafted — **confirmed**; the 2 co-audience hold keys stay रिचार्ज. Ledger rows 118/119 CLOSED; L-UNVALIDATED (120) carried at apply, waivable.
2. **Constitution v2.2 MERGED (§5o).** PR `wiom-tech/wiom-csp-app-apr09#602`, plain-merged 13:43Z by the operator on Ashish Agrawal's lock instruction (squash disallowed by repo rules). Row 125 CLOSED. The capability-not-affordance rule is citable as **Constitution v2.2 §12 + the §5 never-notify row**; §4.12's "owner to merge" and §9 row 125 are superseded accordingly.
3. **Stage-7 amendment run A1 (§5n).** `OUTPUT.md` 19:20 / `LOG.md` 19:22 — **now the strings of record**, superseding the 18:43/18:46 versions in place (§4.11 abstract otherwise stands). From the artifacts: 9 CSP-audience keys re-resolved रिचार्ज→रिन्यूअल; 2 receipt keys HELD per R-A; composition preserved; zero envelope breaches (`success.title` 49/50; `confirm.sheet.title` exactly 40/40 — folded into PC-COPY-1); conformance CONDITIONAL PASS unchanged; C20 `{when}` budget tightened to ≤16. **NEW flag PC-COPY-7** (ledger row 126): both terms now legally co-occur on one screen — CSP headline रिन्यूअल above the customer-read capture region's रिचार्ज; partition-granularity ratification question for the lock authority; copy-agent recommends (A) ratify per-region granularity.
4. **Stages 8–9 PARTIALLY STALE, scoped (§5p).** The §6/§7 verdicts above scored the PRE-flip strings. STALE scope = the 9 re-resolved keys only. Operator judgment on record: term-only substitution, composition preserved; full re-verdicts deferred to the next cycle unless the lock authority asks. wioms-way's W-14 warmth-durability note applies to the flip.

**Ledger of record:** `DESIGN_RUN_PLAN.md` §6 is now the current authoritative table — **126 rows: 99 OPEN, 1 PARTIALLY CLOSED, 5 RESOLVED, 16 CLOSED, 1 WITHDRAWN, 4 recorded absences.** Delta vs the §9 table above: rows 118/119/125 CLOSED, row 126 (PC-COPY-7) added, annotations on rows 98/99/104/109/111/120. Nothing is silently dropped.

**Build note:** §8 stands with one substitution — the buildable strings are the A1 `OUTPUT.md` (19:20); the 2 `{when}` keys remain build-blocked; ship conditions unchanged.

**Next human moment (supersedes the End line above):** the PC gate per `DESIGN_RUN_PLAN.md` §9.A — PC-COPY-1..7, the W-14 amendment instruction, ratify-or-override the scoped re-verdict deferral, L-UNVALIDATED waive-or-run, L-COMPREHENSION acknowledgement, owner assignments (CM-STRINGS, help destination, backend), and the persona ratifications. R-A/GCP-2 and ST-CONST-V22 are off the list (done).

*End addendum — DESIGN_PACKAGE.md remains the package of record; run status BUILD-READY, post-lock backlog attached.*


---

## 12. CYCLE 3 CLOSE — THIRD FINAL ASSEMBLY (2026-08-31; operative record; gate log §5q–5z in DESIGN_RUN_PLAN.md)

**Run status: BUILD-READY — SHIP (CYCLE 3).** Assembly glue only — zero design decisions; every ruling below is quoted or cited from its artifact. §1–§11 retained as history; where they conflict with this section, this section governs.

### 12.1 Cycle record (lock sitting → applies → rider → batch B → re-verdicts)

All Aug 31 2026; timestamps = file mtimes; authority = `DESIGN_RUN_PLAN.md` §10 (PC gate record) + §11 (lock sitting record), Ashish Agrawal, via operator.

1. **PC gate + lock sitting recorded (15:29)** — §10 items 1–13 (PC-COPY-1..7 answered, persona ratified wholesale, L-waivers, CM-STRINGS → copy-agent scope extension, help destination → shipped support module, backend asks → Builder Mode) and §11 (Bundle 1 LOCKED, Rider pre-authorized T3.3-A, scope amendment CONFIRMED, Q1(b)/Q2/Q3/Q4, T1–T5).
2. **Gate-item applies (15:03, §5q)** — GCP-3 per-region clause applied to glossary Usage Rule 7 (PC-COPY-7 (A)); `TERM_RULING.md` §2026-08-31 appended; Builder-Mode backend brief packaged and **merged (builder-documents PR #16)**.
3. **Code-truth pre-build pass (15:16, §5r)** — **CD-STALE CLOSED @ origin/main a6713d12**; help route confirmed viable; CM-ROUTE/ME-EVENT-TRUTH-1 verified; three build findings → ledger rows 134–136.
4. **Copy-agent scope amendment applied (15:34, §5s)** — copy-agent v1.0 → **v1.1** (audience-scoped registers, C29–C37, W-10 condition; CH-13 **Branch A ACTIVE**); **roster PR #18**; CM-STRINGS ownership closes.
5. **SoT Amendment Bundle 1 LOCKED & APPLIED (15:37–38, §5t)** — SC/VS/MT/MAP v1.0 → **v1.1**; CH-01..CH-15 + twins; nine W-flags CONTRACT-FOLDED; zero §3 invariant texts changed.
6. **Rider 1 applied (15:44–45, §5u)** — SC/MAP → **v1.2**; SC §2.8 mints the 4 message-surface keys (S8–S10); **active registry 39 → 43**.
7. **Copy amendment batch B — cycle 3 (16:03/16:06, §5x)** — **43/43 active keys resolved; CONDITIONAL PASS** (0×S1, 3×S2); C20 retired; PC-COPY-8/9/10 raised; `## Ship Conditions` emitted (W-10); `OUTPUT.md` 16:03 = strings of record.
8. **Stage 8 re-verdict — cycle 3 (16:38, §5y)** and **stage 9 re-verdict — cycle 3 (16:50, §5z)** — quoted in §12.2/§12.3.
9. **This assembly (§5z)** — ingests W-15/16/17 + QA-15..19 (rows 137–144), applies the condition annotations (rows 32/111/127/128/129), **closes QA-16 (row 141)**, flips roster rows 8/9 to COMPLETE, finalizes the ledger at **144 rows**.

### 12.2 Values verdict (stage 8, cycle 3) — quoted

**`WIOMS_WAY_SCORECARD.md`** (16:38). Overall verdict, verbatim:

> # यह Wiom है

Litmus 5⚠️/2✅, **0❌ for the third cycle running** — and, in the scorecard's own words: *"this is the cycle where the run stopped being warm because someone said so and started being warm because the contract says so."* §0 verifies all nine claimed CONTRACT-FOLDS at file and line: *"All nine satisfy me. All nine close."* The one-sentence read, verbatim: *"the household's side of this moment finally exists — it is written, it is owned, it carries a Wiom mark and an accountable name, and eleven of its twelve values are worthy of the family that will read them; what remains is one label that would turn the proof into a puzzle, a screen that shows money with no human on it, and a receipt a family cannot reply to."*

**The W-10 pass is performed** (the cycle-2 ship condition): twelve customer-read/message values — verbatim: *"Result: 11 pass · 1 flag. Three passes are conditional — the words are right and the value must not ship until a named condition is met. A conditional pass does not clear ship."* Gate outcomes: **W-17** fails `recharge.receipt.label.reference` as written (releases via PC-7/PC-COPY-10 (A) + one single-key re-resolution); `share.text2` gates on PC-COPY-9 (A); the two §2.8 retrieval-promise values gate on a live bell/E3 leg. New flags **W-15** (household register floor — *"cheapest durability fix still available in this run"*), **W-16** (SC §2.2 preamble ownership contradiction), **W-17** (the gate fail). No new PC minted. Values input: supports **(A)** on PC-COPY-8/9/10. Fence honoured: *"I gate, I never write… Zero files changed but this one."*

### 12.3 QA verdict (stage 9, cycle 3) — quoted

**`QA_REPORT.md`** (16:50, supersedes the 19:08 report in place). Verdict, verbatim:

> ## Verdict: SHIP

*"Zero open S1. 2 × S2, 7 × S3 attached. The remaining gates are the recorded, ledgered ones — they are ledger conditions, not QA blocks."* Findings: **QA-15** (S2 — prospective contract holes on the two household placeholders; rides PC-COPY-8/9 + SA-IDENTITY-BOUND) · **QA-16** (S2 — the stage-8 cycle-3 ingestion gap; *"overdue, not lost"*; **CLOSED at this assembly**, row 141) · QA-4/5/6/7 carried (re-verified at DS source @ 02ffa6a) · **QA-17** (stale SoT texts beyond the ledgered rows) · **QA-18** (GCP-2 contradictory status header) · **QA-19** (code-truth off-enum tokens). All 43 strings verified in-envelope with sampled counts re-measured exact; the 28 slot rows re-walked; F-C/F-W/F-SA/F-M/X-checks PASS except the four carried S3 legs; QA-1..QA-14 dispositions verified in-file.

### 12.4 Path to build — gates and standing ship conditions

**Buildable now:** the locked SC v1.2 / VS v1.1 / MT v1.1 / MAP v1.2 + `COMPONENT_SPEC.md` (Q2 back-parity supersedes its `backDismissible=false` rows) + `MOTION_SPEC.md` + `OUTPUT.md` (batch B, 16:03 — 43/43 strings of record). The §2.8 values feed the backend composer via the Builder-Mode brief (merged PR #16), never a label bundle.

**Build gate:** **PC-COPY-8/9/10** (rows 127–129) before the §2.2 values build; their (A) answers also settle QA-15 (140) and release the W-17 re-resolution. `unknown.safety` re-opens only if the backend declines INV-C4.

**Standing ship conditions (cycle-3 close):**
1. **W-17 (row 139)** — `recharge.receipt.label.reference` does not ship as written: single-key copy re-resolution once the lock authority answers **PC-7 / PC-COPY-10 (A)** and releases the R-A hold.
2. **W-10 conditional — `share.text2` (rows 128/140)**: ships only after **PC-COPY-9 (A)** lands (contracted `{date}`/`{reference}` sources carrying the CH-01/W-9 binds).
3. **W-10 conditional — the two §2.8 retrieval-promise values (row 32)**: `push.confirmRecorded.body` and `bell.confirmRecorded.body` ship only with a **live bell/E3 retrieval leg**.
4. **Bell go-live (row 32, AT-NOTE-2)** — shipability dependency for the E3/B1/M2 legs as a whole.
5. **CM-ARTIFACT-MECH (row 39)** — the render mechanism (client compose-to-bitmap vs backend pre-rendered URL) must be decided; content parity (A1–A7) is already the contract.
6. **CT-BUILD rows (134–136)** — typed-DTO client change to consume the ASK-1 payload; every M2/E3 leg specced as CT `page_name` push (or the external App-Link drop fixed); help destination is dial-only (factual input to gate item 12's "truthful today" framing).
7. **Instrument-before-ship** — MEASUREMENT C1–C14, incl. the C14 baseline pull.

**Backend (parallel):** SA-ENDPOINT-NEEDED-1..4 with the Builder-Mode September cohort — P1 = ASKs 1+2 + the `confirmed_at_display` format deliverable; P2 = ASKs 3+4.

### 12.5 Open Flags — FINALIZED ledger (144 rows; identical to `DESIGN_RUN_PLAN.md` §6 at §5z)

| # | Flag | Raised by | What | Owner / routed to | Status |
|---|---|---|---|---|---|
| 1 | CD-STALE | code-truth (0a) | Re-verify file:line anchors before build; QA-3 enum normalization rides the pass | code-truth-agent (operator-run) pre-build | **CLOSED — pre-build pass @ a6713d12 (§5r)**: anchors refreshed (2 doc-line shifts, 1 shape precision); reopen condition recorded on the report; residual CD-UNVERIFIED-1 (navController prod nullness) noted there |
| 2 | COPY-PENDING-SOT-LOCK | orchestrator | SoT + glossary lock gate for stage 7 | Humans | **CLOSED** — lock 17:38–39 (§5f); stage 7 ran |
| 3 | P-MISSING-DOC | persona (1) | Pinned CSP Persona doc not found; brief is substitute | Humans; standing doc-reissue item | OPEN — **no longer blocking** (gate item 5: PERSONA_BRIEF ratified persona-of-record) |
| 4 | P-SEGMENT | persona (1) | Owner-of-small-CSP segment choice; customer = co-audience | Humans confirm | **CLOSED — CONFIRMED (Owner) at gate item 5** |
| 5 | P-TERM | persona (1) | रिचार्ज vs renewal naming split | language-agent | **RESOLVED** (TERM_RULING); re-partitioned by GCP-2 audience rule, now applied (row 118) |
| 6 | P-SCOPE-UX-SKILL | persona (1) | ux-skill trust model applied segment-general; persona doc would outrank | Humans (with row 3) | OPEN — subsumed in practice by the persona ratification (gate item 5); rides row 3's doc-reissue |
| 7–14 | P-A1..P-A8 | persona §8 | Eight assumptions (competence-performance; mobile data; cold re-entry; English portal; numeracy; entering state; reputation; no-routine-support-calls) | Humans confirm | **CLOSED — CONFIRMED wholesale (gate item 5)** (8 rows) |
| 15 | L-1 (REGISTRY-DRIFT) | language (L) | Registry "Renewal \| रिन्यूअल" vs glossary | ds-steward | **WITHDRAWN** — GCP-2 §2.2: registry row agrees with the CSP-scope term; withdrawal notice → ds-steward (due now GCP-2 is applied, §5m) |
| 16 | L-2 (COLLISION) | language (L) | रसीद vs NetBox goods-receipt sense | Humans → copy-agent | **CLOSED at lock** — usage rule accepted; residual NetBox re-run = row 122 |
| 17 | L-3 (UNVALIDATED) | language (L) | Trends check रसीद vs पावती | Humans | **CLOSED — WAIVED** by lock authority (GCP header) |
| 18 | J-ATTN-UNRULED | journey (2) | Attention surfaces unruled | attention-agent | **RESOLVED** (ATTENTION_SPEC R-1..R-4) |
| 19 | J-BACKEND-RECENT | journey (2) | E3 backend recent-set | spec-author (SA-ENDPOINT-NEEDED-1) + orchestrator | OPEN — contract = backend brief ASK 3 (P2), routed via PR #16 (§5q) |
| 20 | J-CALC-RELEASE-MERGE | journey (2) | Chain semantics feasibility | code-truth + spec-author (SA-ENDPOINT-NEEDED-4) | OPEN — brief ASK 2 (P1); pre-build fact: client parses nothing from the release response today (row 134) |
| 21 | J-SPEC-AMEND | journey (2) | LOCKED VS v1.1 amendments | spec-author → humans | **RESOLVED** — Amendment 1 LOCKED v1.0 (line-1 stamp, A-5 confirmed) |
| 22 | J-IDEMPOTENT | journey (2) | Idempotent retry (INV-C4); `unknown.safety` string contingent on it (LOG condition 3) | code-truth + spec-author | OPEN — brief ASK 2, **early-decision priority** (a decline forces the `unknown.safety` re-resolution, batch-B condition 4) |
| 23 | J-PARTIAL | journey (2) | No partial-success contract (INV-C9) | spec-author (on record) | OPEN |
| 24 | J-ESCALATION-TARGET | journey (2) | No human-path target | orchestrator (needs human owner) | **CLOSED at design level — gate item 12 + CH-10**; route verified viable pre-build (§5r); the dial-only reality of the target = row 136 |
| 25 | J-CLIENT-LOGIC | journey (2) | Three bounded client mechanisms | ui-builder via spec-author | OPEN (declared) |
| 26 | J-AUTO-ACK | journey (2) | AUTO_RECHARGE_FLOW follow-up run | orchestrator | OPEN (backlog) |
| 27 | J-HISTORY | journey (2) | Durable receipt history journey | orchestrator | OPEN (backlog) |
| 28 | AT-GAP-1 | attention (2a) | E3-as-Home-card undoctrined; bell admitted | Humans via spec-author | OPEN |
| 29 | AT-GAP-2 | attention (2a) | No locked money-failure escalation policy | Orchestrator + ED Policy owners | OPEN — interim: money-failure help lands on the shipped support module (gate item 12); upgrade path = Escalation Policy Spec |
| 30 | AT-CONFLICT-1 | attention (2a) | Constitution §5 vs UAF §8a batch-block row | Human lock (doc owners) | OPEN |
| 31 | AT-NOTE-1 | attention (2a) | UAF-Level vocabulary, not A0–A5 | — | OPEN (non-blocking) |
| 32 | AT-NOTE-2 | attention (2a) | Bell mock/debug-only; E3/B1/M2 shipability dependency | Orchestrator (sequencing) | OPEN (dependency) — carried as batch-B ship condition 4 (bell go-live for the E3/B1/M2 legs); **now also a W-10 gate condition (§5y; scorecard §2 rows 10/12): the two §2.8 retrieval-promise values ship only with a live bell/E3 retrieval leg** (CT-BUILD-2 external-route drop noted alongside) |
| 33 | H-RESELECT | hierarchy (3) | Cold-re-entry selection restoration | spec-author; journey awareness | OPEN |
| 34 | H-REENTRY-CLAIMS | hierarchy (3) | Re-entry commission server-driven visibility | spec-author | OPEN (contract drafted) |
| 35 | H-HELP-DEST | hierarchy (3) | Help destination unresolved | orchestrator | **CLOSED at design level — gate item 12 (with 24/69); CH-C7/CH-D4 applied; MAP rows fixed (Rider R-06)** |
| 36 | CM-STRINGS | comms (2b) | Human copy owner for S1–S10 + §2.2 keys | Orchestrator to assign | **CLOSED — T3.1 complete (§5s/§5u)**: M1 family + §2.2 → copy-agent v1.1 (Branch A); S8–S10 minted as SC §2.8 keys (Rider 1) and resolved in batch B; the hardcoded-English toast replaced (`recharge.share.copied.toast`) |
| 37 | CM-ROUTE | comms (2b) | Deep-link route + live push path unverified | code-truth + spec-author | **CLOSED — VERIFIED (§5r)**: CT `page_name` push path wired end-to-end; BSN data path fires nothing; the external App-Link drop = row 135; the `recharge_success` re-entry target is a build item with the feature (brief ASK 3) |
| 38 | CM-SEEN-ACK | comms (2b) | Seen-ack + scheduler | measurement + spec-author | **PARTIALLY CLOSED** (event half; transport = 61/66 → brief ASK 4) |
| 39 | CM-ARTIFACT-MECH | comms (2b) | Artifact production mechanism | spec-author + code-truth; GAP-1 | OPEN — narrowed: artifact content + chrome placement decided (CH-12/CH-C3, Q4); the render **mechanism** (client compose-to-bitmap vs backend URL) is the remaining half; gates how the three chrome values reach the image (batch-B condition 5) |
| 40 | CM-DISPUTE | comms (2b) | No correction ladder possible | orchestrator | OPEN (backlog) |
| 41 | CM-CHANNEL | comms (2b) | None open | — | NONE (recorded absence) |
| 42 | CM-MATRIX | comms (2b) | None; sheet recommendation to xlsx owner | xlsx owner | NONE (recorded absence) |
| 43 | U-1 | ui-elements (4) | Per-unit action pairing row missing in DS | ds-steward | OPEN |
| 44 | U-2 | ui-elements (4) | Lone-Secondary sticky bar unlisted | ds-steward | OPEN |
| 45 | U-3 | ui-elements (4) | Toast gutter token conflict | ds-steward | OPEN |
| 46 | U-4 | ui-elements (4) | confirm-unknown back dead-key; QA-2 adds DS back-parity dimension; compliant alternative = back mirrors recheck | journey + spec-author + ui-elements | **CLOSED — Q2 RATIFIED (§11/§5t)**: system back mirrors recheck (wiom-dialog §3 back-parity; CH-11/CH-C6/CH-D3 applied); COMPONENT_SPEC's own `backDismissible` rows remain ui-elements' reconciliation |
| 47 | U-5 | ui-elements (4) | No top-bar chrome; W-4a weighs a help slot | hierarchy; ds-steward | OPEN — rides SA-UPSTREAM-4 (row 76) as realization context |
| 48 | U-6 | ui-elements (4) | Toast = action feedback, attention to confirm | attention-agent | OPEN |
| 49 | GAP-1 | ui-elements (4) | Receipt card component absent; W-3 adds content constraint | ds-steward | OPEN — the capture-region contract is now written (CH-12/CH-C3); the DS component itself is still absent |
| 50 | GAP-2 | ui-elements (4) | WhatsApp glyph absent | ds-steward | OPEN |
| 51 | GAP-3 | ui-elements (4) | Trailing-meta emphasis variant absent | ds-steward | OPEN |
| 52 | GAP-4 | ui-elements (4) | Illustration second-body Figma prop | ds-steward | OPEN |
| 53 | M-CONFLICT-1 | motion (5) | Shipped confetti vs A6.4/D-4 | ds-steward + orchestrator (J-AUTO-ACK) | OPEN |
| 54 | M-GAP-1 | motion (5) | Sequential modal replacement unruled | ds-steward | OPEN |
| 55 | M-GAP-2 | motion (5) | Confirmation-motif host undefined | ds-steward; hierarchy/ui-elements awareness | OPEN |
| 56 | M-DEP-1 | motion (5) | Escalation-edge motion pends target | orchestrator | OPEN — unblocked: help target now known (`support_graph` full screen, §5r); T14/T16 rows finalize at the next motion touch |
| 57 | ME-EVENT-TRUTH-1 | measurement | M2 delivery/open events unverified | code-truth + spec-author | **CLOSED — VERIFIED (§5r)**: the spec's flag is accurate — `pn_delivered`/`pn_clicked` fire CT-path-only, BSN path fires nothing, no RECHARGE_CONFIRM-class handler exists; the to-be-built premise of MEASUREMENT §2.2 stands and rides C1–C14 instrument-before-ship |
| 58 | ME-EVENT-TRUTH-2 | measurement | Bell instrumentation at go-live | code-truth; orchestrator | OPEN |
| 59 | ME-EVENT-TRUTH-3 | measurement | CT-only binding awareness | operator; build side | OPEN (awareness) |
| 60 | ME-DENOMINATOR-1 | measurement | `confirm_batch_id` needs contract | spec-author (SA-ENDPOINT-NEEDED-3) | OPEN — brief ASK 1 (P1); consuming any echo requires the typed-DTO client change (row 134) |
| 61 | ME-SEEN-ACK-TRANSPORT | measurement | Seen-ack transport/API | spec-author (SA-ENDPOINT-NEEDED-2) | OPEN — brief ASK 4 (P2) |
| 62 | ME-SAMAJH-OFFAPP | measurement | Customer comprehension unmeasurable in-app | orchestrator | OPEN — the W-10 wioms-way pass (Ship Conditions) is the recorded guard for the customer-read surfaces |
| 63 | ME-CALENDAR | measurement | None | — | NONE (recorded absence) |
| 64 | ME-NAMING | measurement | None | — | NONE (recorded absence) |
| 65 | SA-ENDPOINT-NEEDED-1 | spec-author (6) | Recent-confirmations endpoint | Backend owner via orchestrator | OPEN — **ROUTED (gate item 13, §5q)**: brief ASK 3 (P2), merged builder-documents PR #16; extended by CH-01/CH-03 binds |
| 66 | SA-ENDPOINT-NEEDED-2 | spec-author (6) | Seen-ack endpoint + scheduler | Backend owner via orchestrator | OPEN — **ROUTED**: brief ASK 4 (P2), PR #16 |
| 67 | SA-ENDPOINT-NEEDED-3 | spec-author (6) | Release-response extension | Backend owner via orchestrator | OPEN — **ROUTED**: brief ASK 1 (**P1** — the screen renders entirely from this payload; `confirmed_at_display` format deliverable rides it); extended by CH-01/CH-02/CH-03 |
| 68 | SA-ENDPOINT-NEEDED-4 | spec-author (6) | Chain semantics + idempotency_key | Backend owner + code-truth | OPEN — **ROUTED**: brief ASK 2 (P1, early-decision priority — see row 22); Q1(b) formatter + T3.2 BSN copy-update riders travel on the same brief |
| 69 | SA-UPSTREAM-1 | spec-author (6) | Help destination keys minted, target unresolved | Orchestrator | **CLOSED — design level (CH-10, gate item 12) + route verified pre-build (§5r §2: `support_graph` registered, cross-feature navigations exist)** |
| 70 | SA-UPSTREAM-2 | spec-author (6) | Artifact field-set mismatch; W-3 constrains direction | Orchestrator → hierarchy + ui-elements + comms | **CLOSED per Q4 (§11/§5t)** — content contracted (CH-12: A1–A7 set, content parity, any mechanism) + chrome placement ratified with hierarchy/ui-elements/comms concurrence recorded (CH-C3); residuals live elsewhere: chrome realization = ui-elements at build, render mechanism = row 39 |
| 71 | SA-IDENTITY-BOUND | spec-author (6) | Roster identity single-line bound | Backend owner; ds-steward awareness | OPEN — pair with **PC-COPY-8 (row 127)**: same display-safe-name class, same backend owner (brief awareness note) |
| 72 | SA-COPY-OWNER | spec-author (6) | §2.2 value-ownership split; QA-8b audience label rides it | Humans; orchestrator | **RESOLVED — Branch A (CH-13; sitting §11 CONFIRM row)**: value owner = copy-agent (CUSTOMER register), W-10 pass rides every value; the stale in-file flag text = row 131 |
| 73 | W-1 | wioms-way (8) | **Re-scoped (re-run):** warmth delivered in strings but not in the SoT — durability flag; register floor into SC §2 hints for success + recovery families (32 strings = the worked example) | spec-author | **CLOSED — CONTRACT-FOLDED (CH-06)**: warm-neighbour register floor appended to the 7 named keys; batch B re-verified the worked examples unchanged (D-B.9) |
| 74 | W-2 | wioms-way (8) | Blanket celebration ban in MT §0E over-extends Constitution §5/A6.4 to on-screen language; guardrail: confetti/A6.4/M-CONFLICT-1 untouched | spec-author + orchestrator (Constitution §5 scope) | **CLOSED — CONTRACT-FOLDED (CH-D1; Q3 CONFIRMED by the Constitution owner)**: ban scoped to congratulation/festivity/reward register; warm ≠ celebratory; confetti/A6.4/M-CONFLICT-1 untouched |
| 75 | W-3 | wioms-way (8) | Artifact must carry Wiom mark + title + issuer in capture region; `{csp_name}` uncontracted. "Highest-stakes open flag in the run" (re-run) | hierarchy + ui-elements; comms/spec-author awareness; pairs 70 | **CLOSED — CONTRACT-FOLDED (CH-12/CH-C3 content + Q4 placement; `{csp_name}` contracted CH-03)**; chrome values resolved in batch B; render-mechanism residual = row 39 |
| 76 | W-4 | wioms-way (8) | (a) help slot on `renewal-success`; (b) destination = ship condition (copy LOG condition 4 concurs) | hierarchy (a) + orchestrator (b) | OPEN — **re-scoped to (a) only**, tracked as **SA-UPSTREAM-4** (hierarchy-agent's call, nothing drafted; U-5 rides as realization context); (b) destination CLOSED (gate item 12/CH-10) |
| 77 | W-5 | wioms-way (8) | Artifact recourse slot (A8) or record the decision | comms + spec-author | OPEN — tracked as **SA-UPSTREAM-5** (comms-agent's call, nothing drafted; keys, if any, mint in a later amendment) |
| 78 | W-6 | wioms-way (8) | Explicit "not your fault" | spec-author; copy | **CLOSED — CONTRACT-FOLDED (CH-07**, both resolved-in-strings keys incl. the declared §2.1 extension**)**; batch B re-verified both strings unchanged |
| 79 | W-7 | wioms-way (8) | Critical badge before safety line at a doorstep; sharpened: container now contradicts the no-fault words beside it | ui-elements; hierarchy awareness | OPEN — tracked as **SA-UPSTREAM-6** (ui-elements-agent's call within the DS sanctioned table; any VS delta lands in a later amendment) |
| 80 | W-8 | wioms-way (8) | Positive-frame-first trio | spec-author; copy | **CLOSED — CONTRACT-FOLDED (CH-08 + CH-09's positive-frame half)**: finality/keep-open/intact-fact-leads now locked intents |
| 81 | W-9 | wioms-way (8) | `reference_display` legibility floor | spec-author; ui-elements awareness | **CLOSED — CONTRACT-FOLDED (CH-02)**: one-line fit, read-aloud grouping, on-screen = artifact; numeric bound rides brief ASK 1 |
| 82 | W-10 | wioms-way (8) | No voice owner on household strings; Wiom's Way pass = ship condition once owner assigned | orchestrator | **CLOSED — owner assigned (T3.1/Branch A, §5s)**; the wioms-way pass survives as OUTPUT.md Ship Conditions 1–2 and rides the stage-8 re-verdict scope |
| 83 | PC-1 | wioms-way (8) | Warm register at success moment | copy-agent | **CLOSED** — applied within register; badge decline accepted on SC authority (D-8) |
| 84 | PC-2 | wioms-way (8) | Say the no-fault line | copy-agent | **CLOSED** — applied verbatim, 2 keys |
| 85 | PC-3 | wioms-way (8) | Keep-the-app-open cue | copy-agent | **CLOSED** — applied (`ऐप खुला रखें`) |
| 86 | PC-4 | wioms-way (8) | Finality before negation | copy-agent | **CLOSED** — applied (`पक्का हो जाएगा`) |
| 87 | PC-5 | wioms-way (8) | Household-reader register for artifact/share text | CM-STRINGS owner | **CLOSED — Branch A (§5s)**: §2.2 values resolved under the CUSTOMER register with the ratified receiver profile (PERSONA §4; batch B D-B.18); the W-10 pass rides them |
| 88 | QA-1 (S2) | design-qa (9) | Stage-8 gate lapse (first cycle) | orchestrator | **CLOSED** (§5d; verified still closed by re-run) |
| 89 | QA-2 (S2) | design-qa (9) | confirm-unknown `backDismissible=false` vs wiom-dialog back-parity; **now baked into LOCKED VS §5.4** → requires VS/SC amendment on top of the U-4 ruling | ui-elements + journey (U-4) + spec-author (amendment) | **CLOSED — Q2 RATIFIED (§11/§5t)**: CH-11/CH-C6/CH-D3 applied on the locked chain (with row 46) |
| 90 | QA-3 (S3) | design-qa (9) | CODE_TRUTH enum deviation | code-truth (rides CD-STALE) | **CLOSED — enum normalization executed in the pre-build pass (§5r)**: no Kotlin enum exists (doc convention); stage-0 rows restated on the closed list |
| 91 | QA-4 (S3) | design-qa (9) | State-name mismatch `error`; now echoed in locked VS §5 | hierarchy-agent | OPEN — VS half fixed (CH-C5: `error (list fetch)` verbatim); the hierarchy file's own sub-section title remains hierarchy-agent's |
| 92 | QA-5 (S3) | design-qa (9) | Spinner 20-vs-32 dp conflict, carried into locked VS §5.2 | ui-elements → ds-steward | OPEN — re-checked |
| 93 | QA-6 (S3) | design-qa (9) | `fail-help` centered vs cited "hugs, end-aligned" | ui-elements-agent | OPEN — re-checked |
| 94 | QA-7 (S3) | design-qa (9) | COMMS T3 unstamped Hindi fragment; more urgent once CM-STRINGS owner arrives | comms-agent | OPEN — now also carries the stale COMMS §4 ownership preamble (post-T3.1; LOG D-B.3 + OUTPUT housekeeping); D12-class replacement text exists in the applied scope amendment |
| 95 | QA-8 (S3) | design-qa (9) | SoT tensions (validity slot map; §2.2 audience header) — survived the lock; OUTPUT.md reproduces the ambiguity | spec-author (post-lock amendment; rides 70/72) | **CLOSED — (a) CH-E1 per Q4 (validity → capture-region chrome); (b) CH-13 audience header corrected (CSP-read toast exception marked)** |
| 96 | QA-9 (S3) | design-qa (9) | ME sequencing record-only | orchestrator | **CLOSED** |
| 97 | QA-10 (S3) | design-qa (9) | Referenced-format deviation | orchestrator | **CLOSED** |
| 98 | PC-COPY-1 | copy (7) | `confirm.sheet.title` scope-only: SC intent's commission clause vs INV-T1 can't both fit 30–40; rec (A) ratify scope-only (roster carries the benefit); scorecard supports (A), warns (B) invites the overclaim back. **A1: post-flip the string lands exactly 40/40 — envelope fully consumed, folded into this PC (§5n)** | Lock authority at PC gate (option C = spec-author) | **CLOSED — (A) RATIFIED (gate item 1); CH-05 narrowed the locked intent; 40/40 zero-headroom recorded (CH-C2)** |
| 99 | PC-COPY-2 | copy (7) | `{when}` uncontracted — hits `title.reentry` (C20) + `shared.meta` (bare passthrough, zero Hindi); rec (A) spec-author bounds `confirmed_at_display` short absolute; scorecard adds: bind **language** too (W-11) + read-aloud form; **build-blocking for both keys** (LOG condition 1). **A1: `{when}` budget tightened to ≤16 (§5n)** | Lock authority → spec-author → copy re-resolve | **CLOSED — (A) BIND FULLY (gate item 2); CH-01 applied (≤16 cp · Hindi-rendered · quotable aloud); both keys re-resolved in batch B (Q1 = (b) for the meta) — build block LIFTED** |
| 100 | PC-COPY-3 | copy (7) | `batchContext` at `pending_count == 0` ("0 रिचार्ज अभी बाकी"); rec (A) slot absent at 0; scorecard supports | Lock authority → spec-author/VS | **CLOSED — (A) RATIFIED (gate item 3); CH-04/CH-C4 applied — the zero-case string can no longer render** |
| 101 | PC-COPY-4 | copy (7) | Persona substitute ratification: name `PERSONA_BRIEF.md` the version-of-record (pairs row 3); rec (A); scorecard supports | Lock authority | **CLOSED — gate item 5 (persona-of-record ratified; consumed by batch B as receiver-profile authority)** |
| 102 | PC-COPY-5 | copy (7) | Surface-pattern taxonomy gap — ratify the declared mapping + route a pattern-table extension (header/body/meta surfaces) to agent-builder; rec (A) | Lock authority; agent-builder | **CLOSED — gate item 6 (mapping ratified; pattern-table extension → agent-builder backlog; re-applied per row in batch B under R26)** |
| 103 | PC-COPY-6 | copy (7) | LOCKED stamps vs "DRAFT — NOT LOCKED" body text in 4 SoTs + stale SC §2 रसीद-gating note; rec (A) spec-author reconciles, filenames kept | Lock authority → spec-author (confirms QA-13) | **CLOSED — gate item 7; CH-14/CH-15/CH-C8/CH-D5/CH-E3 (+ Rider R-02) applied — status lines read the v1.1/v1.2 lock lineage** |
| 104 | C20 (copy S2) | copy (7) LOG | Length contingency on `title.reentry` (39 cp + `{when}`); rewrite already maximal; root cause = uncontracted field. **A1: budget tightened to ≤16 (§5n)** | Rides 99/114 | **CLOSED — retired by the CH-01 bind (batch B §B.5: ≤46/50 by contract, 4 cp headroom)** |
| 105 | C9 (copy S2) | copy (7) LOG | Register notes on `अन्य`/`सुरक्षित` — reviewed, cleared as shipped house usage; QA dispositioned no-finding | copy lane record | **CLOSED** (cleared) |
| 106 | W-11 | wioms-way (8 re-run) | `confirmed_at_display` has **no language binding** — could render an English date in the re-entry headline, the shared-meta slot, and the रसीद; bind to Arabic numerals + Devanagari month/time (shipped `18 जून 2024` form) as part of the PC-COPY-2 answer | spec-author (SC §1.2/§1.3); comms awareness (A3) | **CLOSED — CONTRACT-FOLDED (CH-01 language bind: Hindi-rendered · quotable aloud); closed at source per batch B D-B.8** |
| 107 | W-12 | wioms-way (8 re-run) | Commission declared, no place named — decide a ledger locator ("कमाई में दिखेगा" class, no timing claim); ATTENTION R-2 permits linking, bars duplicating; record the decision either way | hierarchy (slot) + spec-author (key/intent); attention awareness | OPEN — spec-author half prepared **DORMANT** (Bundle §F: field + `recharge.success.commission.ledgerLocator` key/intent); slot admission = hierarchy-agent, tracked as **SA-UPSTREAM-3**; nothing renders or counts until admitted |
| 108 | W-13 | wioms-way (8 re-run) | MT §3.3 permits a money-safety assertion in a flow where the app moves no money (CODE_TRUTH row 1); narrow to attestable facts (nothing recorded, no double-claim, selections kept) | spec-author (MT §3.3); copy via PC-6 | **CLOSED — CONTRACT-FOLDED (CH-09 + CH-D2)**; value re-resolved in batch B (D-B.10 — money clause struck, intact fact leads) |
| 109 | W-14 | wioms-way (8 re-run) | Three best values outcomes (no-fault line, positive-frame trio, warm register) rest on a verbal run-time instruction, not the locked chain — a guaranteed copy re-run would correctly re-derive the cold version; fold into SC §2.3/§2.4/§2.5 intents + MT §0E/§3.3 at the next amendment. **Operator record (§5p): the warmth-durability note applies to the A1 flip; the scoped deferral rests on term-only substitution** | spec-author + orchestrator (carry into PC gate) | **CLOSED — CONTRACT-FOLDED (CH-06/07/08/09 + CH-D1)**: the warmth/no-fault/positive-frame rules now live in the locked chain; batch B's re-verify-unchanged on the worked examples (D-B.9) is the durability demonstration |
| 110 | PC-6 | wioms-way (8 re-run) | `fail.safety` attests money Wiom neither holds nor moved; lead with the attestable intact fact; frame (W-8b) preserved, object corrected | copy-agent re-run, under W-13 | **CLOSED — CH-09 intent + batch B re-resolution (D-B.10)** |
| 111 | PC-7 | wioms-way (8 re-run) | `रिचार्ज नंबर` reads as "the number being recharged"; direction `रसीद नंबर`; artifact-label knock-on for CM-STRINGS. R-A confirmed at apply (row 119 closed); key HELD in A1 — direction awaits the copy re-run batch | copy-agent re-run; lock authority (releases the R-A hold) | OPEN — key HELD again in batch B (outside mandate); C32 flags it under the re-attributed CUSTOMER (co-audience) register; **coupled to PC-COPY-10 (row 129) — one answer ((A) रसीद नंबर) settles both, then one single-key re-resolution is owed**. **ESCALATED (cycle 3, §5y): from advisory to W-10 gate FAIL — W-17 (row 139) bars the key's shipment as written**; copy, scorecard and QA converge on (A) |
| 112 | PC-8 | wioms-way (8 re-run) | `मदद चाहिए` vs naming the human side — **gated on W-4 destination**; do not change before the destination is decided | copy-agent re-run, gated on 76 | **CLOSED — destination is a human (dial-out, §5r); both help keys re-resolved `हमसे बात करें` (batch B D-B.12)** |
| 113 | PC-9 | wioms-way (8 re-run) | `processing.title` active-with-व्योम option; strong counter-evidence recorded (parallel pair); copy's call, no follow-up needed | copy-agent re-run (optional) | **CLOSED — DECLINED by copy on the call PC-9 delegates (D-B.13); logged reviewed-not-missed** |
| 114 | QA-11 (S2) | design-qa (9 re-run) | The one length-agreement break is prospective and contract-owned: `{when}` unbounded in SC §1.2/§1.3; all 31 other strings verified in-envelope, hard caps confirmed; fix = spec-author field bound, then copy re-resolves the 2 keys | spec-author; then copy-agent | **CLOSED — CH-01 field bound + both keys re-resolved (batch B); zero envelope breaches batch-wide (D-B.24)** |
| 115 | QA-12 (S2) | design-qa (9 re-run) | Stage-7-landing duties unexecuted on the plan (lock/gate-7 unlogged; STALE marks unwritten; ledger stale; 8 pre-lock rows passed their event) | design-orchestrator | **CLOSED** at the 19:17 assembly (§5f–5j; statuses flipped; ledger current) |
| 116 | QA-13 (S3) | design-qa (9 re-run) | Locked artifacts contradict their own lock (stamps vs DRAFT body; SC §2 stale gating note; unticked GCP §6 checklist) — reconcile by amendment, keep `_DRAFT` filenames | spec-author (4 SoTs) + language-agent (GCP checklist); humans confirm at PC gate (with PC-COPY-6) | **CLOSED — status-line reconciliation applied (CH-14/15, CH-C8, CH-D5, CH-E3 + Rider R-02; filenames kept)**; residual: GCP-1 §6 checklist tick (language-agent) rides the §9.C housekeeping list |
| 117 | QA-14 (S3) | design-qa (9 re-run) | Stage-7 protocol deviation (async PCs), operator-authorized; conformant; gate log records | design-orchestrator | **CLOSED** — recorded §5g |
| 118 | GCP-2-APPLY | language (L, post-QA) | Audience-scoped terminology (CSP/technician = रिन्यूअल, customer = रिचार्ज; Receipt compound audience-scoped; Usage Rule 7) — substance pre-approved; was awaiting human application of diff §6 | Humans (apply) → copy-agent + spec-author + language-agent per GCP-2 §5 | **CLOSED — LOCKED & APPLIED 19:26 (§5m)**; 9-key re-resolution executed by A1 (§5n); SC prose reconciliation done (CH-14, §5t); row-15 withdrawal notice stands |
| 119 | R-A | language (L) | Co-audience tiebreak: customer-read surfaces inside the CSP app follow रिचार्ज (drafted) — confirm or reverse at apply; decides the 2 hold keys (`receipt.label.amount`, `receipt.label.reference`) | Humans (lock authority) at apply | **CLOSED — CONFIRMED as drafted at apply (§5m)**; the 2 hold keys stay रिचार्ज (HELD in A1 and batch B) |
| 120 | L-UNVALIDATED | language (L) | रिन्यूअल spelling Trends check not runnable; recommended before apply; waivable (as L-3 was) | Humans | **CLOSED — WAIVED by the lock authority (gate item 8)** |
| 121 | L-COMPREHENSION | language (L) | Advisory: रिन्यूअल comprehension for the CSP persona unvalidated (253 shipped रिचार्ज occurrences are CSP-audience); recommend field/Trends check; the lock stands | Humans acknowledge | **CLOSED — WAIVED by the lock authority (gate item 8)**; carried in batch B C28 as already-adjudicated, not re-raised |
| 122 | L-NETBOX-RERUN | language (L) / lock event | L-2 residual: NetBox module keys (रसीद goods-receipt sense) re-run under the locked usage rule — scheduled, not immediate | Operator + copy-agent on schedule | OPEN (backlog) |
| 123 | TERM-AUDIT | language (L) | GCP-2 §4b: `TERM_AUDIT.md` sweep classifying 253 shipped रिचार्ज occurrences under Usage Rule 7 → module-batched copy re-runs on schedule; NOT immediate | language-agent (on schedule) | OPEN (backlog) — sweep test now **per-region** (GCP-3); riders added: T1 legacy "Recharge" occurrences, T3.2 shipped BSN grouped-form row |
| 124 | O-TERM-APPEND | orchestrator (§5l) | Audience-scoped supersession ruling exists in GCP-2 but no dated section appended to accumulating `TERM_RULING.md` — lane convention says rulings append | language-agent | **CLOSED — dated section appended (`TERM_RULING.md` §2026-08-31, GCP-3 companion; §5q)** |
| 125 | ST-CONST-V22 | ds-steward (post-QA) | Constitution v2.1→v2.2 draft (capability-not-affordance: post-acceptance cancellation) — diffs + per-lane consequences; owner merge = Ashish Agrawal; optional pre-merge code-truth blast-radius check; missing v2.1 history row noted | Ashish Agrawal (merge); code-truth optional; future QA cycle | **CLOSED — MERGED (§5o)**: PR wiom-tech/wiom-csp-app-apr09#602, plain merge 13:43Z (squash disallowed by repo rules), operator on the lock authority's instruction; rule citable as **Constitution v2.2 §12 + §5 never-notify row**; residual blast-radius check rode CD-STALE and is done (§5r — v2.2 anchors verified) |
| 126 | PC-COPY-7 | copy (7, A1) | Both terms now legally co-occur on one screen — CSP headline रिन्यूअल above the customer-read capture region's रिचार्ज; partition-granularity ratification question for the lock authority; copy-agent recommends **(A) ratify per-region granularity** | Lock authority (Ashish) at PC gate | **CLOSED — (A) RATIFIED (gate item 4); GCP-3 clause applied to glossary Usage Rule 7 (§5q); presence verified in-glossary by batch B (D-B.1); string-level consequence = nil (GCP-3 §3)** |
| 127 | PC-COPY-8 | copy (7, batch B) | `{customer_name}` has no length bound — the lock-screen line (`share.text1`, ≤~35 gr envelope) holds by luck, not contract (26–32 gr on realistic names, 19 gr fixed spend); rec **(A)** spec-author binds a display-safe `customer_name` form in SC §1.2/§1.3 — answer together with SA-IDENTITY-BOUND, same backend owner | Lock authority → spec-author + backend (pairs row 71) | OPEN — gates the §2.2 values to build (batch-B condition 1); **scorecard values input (§5y): supports (A); argues against (C)** ("do not pay in warmth for a fix that does not fix it"); QA-15 (row 140) carries the same hole |
| 128 | PC-COPY-9 | copy (7, batch B) | `{date}`/`{reference}` have no contracted source in SC §2.2 `share.text2` — the CH-01/W-9 binds transfer to the customer's message only if the binding is stated; risk: raw ISO date / abbreviated reference reaching a household; rec **(A)** add the two sources exactly as CH-03 did for `{csp_name}` | Lock authority → spec-author (one-line §C-class amendment) | OPEN — gates the §2.2 values to build; **now a W-10 gate condition (§5y; scorecard §2 row 5): `share.text2` ships only after (A) lands** — scorecard supports (A), rejects (B) ("the option that puts a raw ISO date on a nani's phone"); QA-15 (row 140) carries the same hole |
| 129 | PC-COPY-10 | copy (7, batch B) | One reference id, two labels: `रसीद नंबर` (message text2, resolved) vs `रिचार्ज नंबर` (card label, held) can reach the same household in one send — declared, not hidden (D-B.20); **rides PC-7's answer**; rec **(A)** answer PC-7 (A) → `रसीद नंबर` and release the R-A hold; one single-key re-resolution then owed and both surfaces agree | Lock authority (rides PC-7, row 111) | OPEN — gates the §2.2 values to build; **now carries the W-10 gate FAIL (W-17, row 139; §5y)** — scorecard values input supports (A), rejects (B) on values grounds ("optimises the audit trail against the reader") |
| 130 | C34-S10-ENVELOPE | copy (7, batch B) | S10 bell envelope is **non-numeric** (BSN item shape; SC §2.8 deliberately invents no bound) — no length check performable; both bell strings held inside the S8/S9 ceilings as a self-imposed conservative bound (14 gr / 12 gr); not a PC per R23(ii) — recorded spec-author decision (D-B.23) | Build awareness; spec-author decision on record | OPEN — recorded condition, carried on the OUTPUT rows |
| 131 | SC-OWNER-TEXT-STALE | rider 1 §3 (b) | SC §4-end Open-flags **SA-COPY-OWNER** row still carries pre-Branch-A ownership text ("value ownership sits with the CM-STRINGS human copy owner… humans confirm the split at lock") — stale after CH-13 Branch A + T3.1; verified still present by batch B | spec-author — next housekeeping amendment (§9.C) | OPEN — housekeeping |
| 132 | MAP-PREAMBLE-STALE | rider 1 §3 (a) | `SLOT_KEY_MAP.md` line-5 preamble still says "…except §2.2-flagged rows whose value owner is the CM-STRINGS human copy owner" — stale the same way | spec-author — same housekeeping amendment | OPEN — housekeeping |
| 133 | COPY-VERB-DECLINE | copy (7, batch B) | Record: the scorecard's "restore a verb" on `.title.reentry` is **DECLINED on grammar, not space** — a copula breaks count agreement both directions (`दर्ज है` fails n>1, `दर्ज हैं` fails n=1); the 4 cp headroom existed and is recorded so the decline is overrulable with the cost visible (D-B.7) | Lock authority (overrule available at any gate); otherwise record-only | OPEN — record, overrulable |
| 134 | CT-BUILD-1 | code-truth (§5r) | Release response is **opaque client-side**: body stringified whole (`ReleaseCommissionResult(message = r.string())`), `isSuccess` hardcoded `true` on any HTTP 200, `totalAmountPaise` never parsed (RealRechargeRepository.kt:101-105; RechargeModels.kt:100-106) — consuming any ASK-1 field (`confirm_batch_id`, `receipts[]`, commission) requires a **typed-DTO client change**, not just a backend field | spec-author awareness + build side (rides brief ASK 1) | OPEN — build finding |
| 135 | CT-BUILD-2 | code-truth (§5r) | External App-Link path **drops PageName/Chip routes to Home** (MainActivity.kt:229-234 calls DeepLinkRouter without `openPage`/`openChip`): an external URI `…/recharge/customers` lands Home today; the CT `page_name=RECHARGE_CUSTOMER_LIST` push is the path that works end-to-end | comms + measurement awareness; build side (spec every M2/E3 leg as CT `page_name` push, or fix the drop) | OPEN — build finding |
| 136 | CT-BUILD-3 | code-truth (§5r) | Help destination surface is **dial-only**: SupportHomeScreen = single `ACTION_DIAL tel:$PTL_SUPPORT_PHONE` (SupportHomeScreen.kt:64-65) — no FAQ, no chat, no ticket; wirable in one callback (netbox raw-string precedent) — factual input to gate item 12's "truthful today" framing; the resolved help strings (`हमसे बात करें`) already match a human-dial destination | Orchestrator + lock-authority awareness; ui-builder at wiring | OPEN — build finding |
| 137 | W-15 | wioms-way (8, cycle 3) | **The register floor was folded for the partner and not for the family.** SC §2.2's customer register inherited the full forbidden-vocab ban (T2) with **no positive floor** — 0 of 6 keys, vs the CSP family's 7 of 7 (CH-06); the six household values are warm because copy chose well under a brand-new scope extension, not by rule — and a §2.2 re-resolution is already owed (PC-COPY-10). Ask: append a positive warm-neighbour-to-a-household floor to the §2.2 Register-hint column, the six resolved values as the worked example, exactly as CH-06 did for CSP. Changes not one shipped word. "Cheapest durability fix still available in this run" — scorecard puts it first | spec-author-agent (SC §2.2 Register-hint column) | OPEN — next amendment |
| 138 | W-16 | wioms-way (8, cycle 3) | SC §2.2's body paragraph still reads *"outside copy-agent's CSP scope"* two lines below the header that assigns copy-agent (CUSTOMER register) as value owner — the most consequential of the pre-Branch-A ownership residuals (it sits directly under the header that assigns the owner, on the keys that sat unowned for two cycles) | spec-author-agent (SC §2.2 preamble; ride the rows-131/132 housekeeping amendment, with QA-17) | OPEN — housekeeping |
| 139 | W-17 | wioms-way (8, cycle 3) | **W-10 gate FAIL — `recharge.receipt.label.reference` = `रिचार्ज नंबर` does not ship as written.** (i) Reads in Bharat recharge idiom as *the number being recharged* — the proof stops being quotable, the artifact's only job; (ii) new since PC-7: the same send now carries **two labels for one identifier** (`रसीद नंबर` on text2). No new PC minted — releases via **PC-7 / PC-COPY-10 (A)** + one single-key re-resolution; the flag asks only that the key re-resolve once the R-A hold is released, never that copy accept the scorecard's wording | Lock authority (releases the hold via PC-7/PC-COPY-10) → copy-agent (single-key re-resolution) | OPEN — **SHIP GATE** (the 1 fail of the 12-value W-10 pass) |
| 140 | QA-15 (S2) | design-qa (9, cycle 3) | QA-11-class prospective, contract-owned length-agreement breaks — both on the household's own surfaces: (a) `share.text1`'s lock-screen envelope holds by luck (`{customer_name}` unbounded, `"as registered"` — the SA-IDENTITY-BOUND gap on the one line a lock screen renders); (b) `share.text2`'s `{date}`/`{reference}` name no source fields, so the CH-01/CH-02 binds do not provably transfer. All 43 resolved strings verified in-envelope today (zero breaches; sampled counts re-measured exact). Already raised (PC-COPY-8/9) and gated — nothing silent; the contract hole is real until spec-author binds the fields | spec-author-agent (SC §1.2/§1.3/§2.2 source binds, with row 71); lock authority answers rows 127/128 first | OPEN — build-gating via 127/128 |
| 141 | QA-16 (S2) | design-qa (9, cycle 3) | QA-12-class ingestion gap: the 16:38 scorecard postdated the 16:28 reconciliation — W-15/16/17 in no ledger, conditional-pass conditions + the PC-7 escalation unannotated, gates 8/9 unlogged, roster rows 8/9 unflipped. Adjudicated "overdue, not lost" (every item lives in an on-file, routed artifact); close = the third final assembly's ingestion duty | design-run operator (orchestrator lane) | **CLOSED — at this assembly (§5z, which row this cites)**: rows 137–144 ingested; annotations applied (rows 32/111/127/128/129); gates 8/9 logged (§5y/§5z); roster rows 8/9 flipped COMPLETE (cycle 3) |
| 142 | QA-17 (S3) | design-qa (9, cycle 3) | QA-13-class stale texts beyond the ledgered rows 131/132/W-16, verified in the applied v1.1/v1.2 files: (a) VS §7 comms-S7 toast row still assigns the value to CM-STRINGS ("never copy-agent") though the value now exists under copy-agent v1.1; (b) VS §9 carried-flags list still names closed flags (SA-UPSTREAM-1, SA-COPY-OWNER, CM-STRINGS, CD-STALE, the L-2/L-3 gate); (c) SC line-7 / MAP end-note lineage stops at v1.1 while the governing line-1 stamps read v1.2 (hygiene — "line-1 stamp governs" is declared) | spec-author-agent (housekeeping amendment, §9.C, with 131/132/138) | OPEN — housekeeping |
| 143 | QA-18 (S3) | design-qa (9, cycle 3) | QA-13-class, language lane: `GLOSSARY_CHANGE_PROPOSAL_2.md` carries contradictory status lines — header "DRAFT — awaiting human application" vs the "LOCKED & APPLIED" record; the apply itself is verified real in the glossary (Usage Rule 7 read directly); the header was never flipped | language-agent (rides the GCP-1 §6 checklist-tick housekeeping, §9.C) | OPEN — housekeeping |
| 144 | QA-19 (S3) | design-qa (9, cycle 3) | QA-3-class recurrence: the § Pre-build verification tables use off-enum status tokens ("MOVED (one anchor)", "CONFIRMED (precision)") outside the CONFIRMED/REFUTED/DORMANT/UNVERIFIED contract set; evidence quality otherwise exemplary — normalize at the next report touch, no re-verification needed | code-truth-agent (at next report touch) | OPEN — housekeeping |

**Final tally: 144 rows — 69 OPEN, 1 PARTIALLY CLOSED (38), 4 RESOLVED (5, 18, 21, 72), 65 CLOSED, 1 WITHDRAWN (15), 4 recorded absences (41, 42, 63, 64).** Nothing is silently dropped.

### 12.6 Next human moment

The PC gate: **PC-COPY-8 / PC-COPY-9 / PC-COPY-10** (all carry (A) recommendations; copy, wioms-way and QA converge) + the overrulable COPY-VERB-DECLINE record (133). Then: the W-17 single-key re-resolution, the housekeeping amendment batch (rows 131/132/138/142/143/144 + QA-4/5/6/7 + W-15's §2.2 register floor — the scorecard's first ask), and the backend asks with the September cohort. Build proceeds now on everything outside the §2.2 gate.

*End §12 — DESIGN_PACKAGE.md, third final assembly. Run status: BUILD-READY — SHIP (cycle 3). Ledger of record: `DESIGN_RUN_PLAN.md` §6 (144 rows), mirrored above.*
