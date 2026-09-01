# **LOCKED & APPLIED — Aug 31 2026 · locked by the lock authority at the sitting (`DESIGN_RUN_PLAN.md` §11) and applied in place by the operator to the four SoTs (v1.0 → v1.1). Branch record: Q1 = FORM-only (option b — meta keeps the client-local share moment; formatter question → gate-item-13 backend brief) · Q2 RATIFIED (system back = recheck) · Q3 CONFIRMED (Constitution owner, §5 scope) · Q4 RATIFIED (chrome placement, hierarchy/ui-elements/comms concurrence recorded) · CH-13 Branch A ACTIVE (copy-agent scope amendment CONFIRMED at the same sitting).**

# SoT AMENDMENT BUNDLE 1 — renewal-success-share

**Drafted:** 2026-08-31 by spec-author-agent (amendment mode) for ONE human lock sitting. **Revised same day after adversarial review — 8 findings addressed; explicit ratifications collected in "Sitting questions" (§J).**
**Change authority:** `DESIGN_RUN_PLAN.md` §10 — PC GATE RECORD, answered by Ashish Agrawal (lock authority), Aug 31 2026; bundle instructed by gate item 9 ("DRAFT FULL BUNDLE: contract shapes + intent durability + structure + housekeeping in one amendment set for one lock sitting"), contents per plan §9.C.
**Amends (on lock):** `SC_DRAFT.md` LOCKED v1.0 → **v1.1** · `VS_DRAFT.md` LOCKED v1.0 → **v1.1** · `MODULE_TEMPLATE_DRAFT.md` LOCKED v1.0 → **v1.1** · `SLOT_KEY_MAP.md` LOCKED v1.0 → **v1.1**. Filenames retained for reference stability (PC-COPY-6 option A, ratified gate item 7). `ISP_Recharge_Visual_Spec_v1.1_Amendment_1_DRAFT.md` (LOCKED v1.0) is **not touched** by this bundle.
**Lock hygiene (R5/R6):** no locked file is edited by this draft — every change below is an exact old → new diff for the operator to apply **after** the lock authority locks this bundle. Version lineage v1.0 → v1.1 per SoT. **Zero §3 invariant texts change in this bundle** (see the invariants column in §G); no scope is widened beyond the §9.C list except one declared, justified extension (CH-07, W-6's second key — see §A) — items the gate did not rule are flagged (§H) or put to the sitting as explicit questions (§J), never decided silently.
**Flag sources cited:** `WIOMS_WAY_SCORECARD.md` (18:58 re-run) W-1/W-2/W-3/W-9/W-11/W-12/W-13/W-14 · `QA_REPORT.md` (19:08 re-run) QA-2/QA-4/QA-8/QA-11/QA-13 · `OUTPUT.md`/`LOG.md` (A1, 19:20/19:22 — strings of record; conditions 1–4; C20 ≤16; D-A1.8 40/40) · `COMMS_SPEC.md` A1–A7 · `GLOSSARY_CHANGE_PROPOSAL_2.md` §4c (LOCKED & APPLIED 19:26) · `CODE_TRUTH_REPORT.md` row 1 · `ATTENTION_SPEC.md` R-2 · Constitution v2.2 §5 never-notify row (pre-existing authority; v2.2 = live merged text, plan §5o).

---

## §A — Scope discipline

What this bundle does: converts the gate's rulings and the routed spec-author flags into SC/VS/MT/SLOT_KEY_MAP diffs. What it does not do: decide anything the gate left to another lane (W-4a help-slot presence — hierarchy; W-5 recourse — comms; W-7 tone/reading order — ui-elements; W-12 slot admission — hierarchy). Those carry SA-UPSTREAM flags in §H with **nothing drafted** — except W-12, whose spec-author half (key + contract field) is prepared **dormant** in §F exactly as W-12 routes it ("key + intent **if admitted**").

Four items in this bundle are **proposed, not ruled** — they require the lock authority's explicit answer at the sitting and are listed in §J: the `shared.meta` source question (Q1), the confirm-unknown back-parity journey call (Q2), the Constitution §5 celebration-scope confirmation (Q3), and the artifact-chrome placement/branch concurrence (Q4). The diffs for those items apply **only as ratified**.

**Declared scope extension (one):** CH-07 also edits `recharge.share.fallback.status` in SC §2.1, beyond §9.C's letter ("no-fault … folded into §2.3/§2.4/§2.5 intents") — justified because W-6 was resolved-in-strings on exactly two keys and `share.fallback.status` is the second (scorecard §2, W-6 row); folding one and not the other would leave half the exculpation rule unwritten. The lock is asked knowingly.

Register-hint edits below carry **register class only** — no terms, no sample phrasing (spec-author R2). All Devanagari in this bundle is prose citation of upstream evidence or of locked glossary entries, never a §2 value.

---

## §B — `SC_DRAFT.md` v1.0 → v1.1 diffs

### CH-01 · §1.2 + §1.3 — `confirmed_at_display` FULL BIND *(gate item 2: PC-COPY-2 (A) BIND FULLY; W-11; QA-11; C20 A1 budget ≤16)*

Three occurrences, exact old → new for each:

**(i) §1.2 top-level (line 70) — old:**
> `"confirmed_at_display": "server-formatted date-time string",`

**New:**
> `"confirmed_at_display": "server-formatted date-time string — HARD BIND (Amendment 1): (a) ≤16 rendered chars (code points), the A1-tightened budget for the re-entry headline (C20/QA-11); (b) Hindi-rendered — Arabic numerals + Devanagari month/time words, the shipped house form class (18 जून 2024 precedent; 27 अगस्त, 11:42 fits) — never an English month/AM-PM render (W-11); (c) quotable aloud on a phone call by a household reader (gate item 2). One form on every surface this field feeds: the {when} of recharge.success.title.reentry and artifact field A3. Whether recharge.receipt.shared.meta also renders THIS field (confirm-time) or a client-local share-moment stamp bound to the same FORM is Sitting question Q1 — not decided here.",`

**(ii) §1.2 `receipts[]` (line 92) — old:**
> `"confirmed_at_display": "server-formatted",`

**New:**
> `"confirmed_at_display": "server-formatted — display form hard-bound per §1.2 confirmed_at_display (Amendment 1 CH-01: ≤16 cp · Hindi-rendered · quotable aloud)",`

**(iii) §1.3 `recent[]` (line 136) — old:**
> `"confirmed_at_display": "server-formatted",`

**New:**
> `"confirmed_at_display": "server-formatted — display form hard-bound per §1.2 confirmed_at_display (Amendment 1 CH-01: ≤16 cp · Hindi-rendered · quotable aloud)",`

**Field-authority table** (§1.2, `confirmed_at` row): append — "Display form hard-bound by Amendment 1 (≤16 cp · Hindi-rendered · quotable aloud); bind is part of SA-ENDPOINT-NEEDED-3 (and -1 for §1.3)."

**Effect:** unblocks `recharge.success.title.reentry` immediately (LOG condition 1; rows 99/104/106/114). `recharge.receipt.shared.meta` unblocks on **Q1**'s answer: option (a) additionally amends its §2.1 intent/Source to confirm-time sourced from this field; option (b) binds the FORM only and routes the client-local share-timestamp formatter question to the gate-item-13 backend brief. Neither is picked here.

### CH-02 · §1.2 — `reference_display` legibility floor *(W-9, ledger row 81; pairs W-11)*

**Old** (line 87):
> `"reference_display": "verbatim reference string — rendered untruncated (INV-C3)",`

**New:**
> `"reference_display": "verbatim reference string — rendered untruncated (INV-C3) — LEGIBILITY FLOOR (Amendment 1, W-9): the server-issued display form must (a) fit one line at type.body.lg on the 360dp-class baseline card, (b) be readable aloud — server-defined segment grouping is permitted and, once issued, IS the canonical verbatim form everywhere, (c) render identically on-screen and on the artifact image. The numeric length bound is the backend owner's to confirm under SA-ENDPOINT-NEEDED-3 (same pattern as SA-IDENTITY-BOUND).",`

INV-C3's text is unchanged; the floor constrains the form the server issues, not the client's rendering rule.

### CH-03 · §1.2 + §1.3 — `{csp_name}` contracted source *(W-3 `{csp_name}` gap, ledger row 75)*

**New field**, §1.2 response (sibling of `receipts[]`) and §1.3 `recent[]` rows:
> `"csp": { "name_display": "server-formatted registered CSP name/firm — the accountable issuer (COMMS A6; Constitution accountable-node framing). Serves the {csp_name} placeholder of recharge.receipt.issuer. Server-authoritative registered form, never a client-side profile string." }`

**Field-authority table:** add row — `csp.name_display` | **NEW** | COMMS A6 issuer line; W-3 (`{csp_name}` previously uncontracted); rides **SA-ENDPOINT-NEEDED-3** (§1.2) and **SA-ENDPOINT-NEEDED-1** (§1.3).
**§2.2 `recharge.receipt.issuer` row, Source cell:** append "placeholder source: §1.2/§1.3 `csp.name_display` (Amendment 1 CH-03)".

### CH-04 · §2.1 `recharge.success.batchContext` — absent at zero *(gate item 3: PC-COPY-3 (A) RATIFIED)*

**Row note appended** (intent and hint otherwise per CH-06):
> "Renders **only when `pending_count ≥ 1`**; at `pending_count == 0` the slot is **absent** — the zero-case string never renders (PC gate Aug 31 2026, PC-COPY-3 (A)). Data-driven visibility, same class as INV-T2's absent-block ⇒ absent-slot."

VS-side twin is CH-C4.

### CH-05 · §2.3 `recharge.confirm.sheet.title` — intent narrowed scope-only *(gate item 1: PC-COPY-1 (A) RATIFIED; paper-trail hygiene)*

**Old intent:**
> "Name what is about to be committed and its scope: claiming commission for the N customers whose collected cash is in hand"

**New intent:**
> "Name what is about to be committed and its scope — **scope only**: the confirm covers exactly the N listed customers whose collected cash is in hand. No commission/benefit clause here: commission truth lives in the commission-status trust-signal slot (PC-COPY-1 (A), PC gate Aug 31 2026; INV-T1 discipline)."

**Row note appended:** "Envelope record: the A1 string of record sits at exactly **40/40** — zero headroom (LOG D-A1.8). Any future re-resolution inherits the 30–40 envelope with this consumption on record."

### CH-06 · §2 register hints — warm-neighbour register floor *(W-1 re-scoped + W-14; plan §9.A.3 carried into the gate; gate item 9)*

Append to the **Register hint** cell of exactly the seven keys W-1 names (the 32 locked strings of `OUTPUT.md` A1 are the worked example this floor describes):

| Key | Hint (old, unchanged text) | Appended clause (new) |
|---|---|---|
| `recharge.success.title` | screen-header; calm relief; factual; no celebration; no portal overclaim | + **register floor: warm-neighbour class — warmth within register required, not optional; celebration register remains barred** (Amendment 1, W-1/W-14) |
| `recharge.success.shareBenefit` | inline microcopy; warm; benefit-first; no pressure, no obligation framing | + register floor: warm-neighbour class (as above) |
| `recharge.success.batchContext` | sticky-bar microcopy; neutral status; finish-line motivation without urgency | + register floor: warm-neighbour class (as above) |
| `recharge.receipt.share.cta` | short CTA (2–3 words); offer, never demand | + register floor: warm-neighbour class (as above) |
| `recharge.fail.safety` | *(hint replaced by CH-09)* | CH-09's new hint carries the floor |
| `recharge.unknown.safety` | dialog body; reason-before-ask; protective | + register floor: warm-neighbour class (as above) |
| `recharge.processing.body` | loading-dialog body; reassuring; no duration promises | + register floor: warm-neighbour class (as above) |

Class only — no term, no phrasing, no Devanagari. The floor names a required register; it does not reopen celebration (W-2 guardrail, CH-D1).

### CH-07 · §2 intents — explicit no-fault exculpation folded as rule *(W-6 residue → W-14)*

**§2.5 `recharge.fail.cause`, intent appended:**
> "; must carry the **explicit no-fault exculpation — said in words, not merely avoided** (W-6/PC-2 folded as locked rule, Amendment 1)."

**§2.1 `recharge.share.fallback.status`, intent appended:**
> "; carries the **explicit no-fault exculpation in words** (W-6 second key, folded as locked rule)."

**Declared scope extension:** the §2.1 edit exceeds §9.C's letter (which names §2.3/§2.4/§2.5 only); justification and declaration in §A — W-6 was resolved-in-strings on exactly these two keys, and the rule is folded where the strings live.

### CH-08 · §2 intents — positive-frame-first folded as rule *(W-8 residue → W-14)*

**§2.3 `recharge.confirm.sheet.consequence`, old intent:**
> "This cannot be undone once confirmed — stakes visible, calm, **no threat or penalty framing**"

**New intent:**
> "Finality stated in **positive frame**: what is confirmed becomes final, exactly as listed — full stakes carried with **zero negation required** (W-8a folded as locked rule); calm; **no threat or penalty framing** (retired-penalty history unchanged)."

**§2.4 `recharge.processing.body`, intent appended:**
> "; must carry the **positive keep-the-app-open cue, no duration claim** (W-8c/PC-3 folded as locked rule)."

(`fail.safety`'s positive-frame half rides CH-09.)

### CH-09 · §2.5 `recharge.fail.safety` + §4.1 — attestable-set-only safety *(W-13; PC-6 direction; copy re-resolves the value in the §B batch)*

**Old intent / hint:**
> "Safety first: nothing was recorded, no double-claim risk, selections are kept" · "body paragraph, first in reading order; money-is-safe reassurance"

**New intent:**
> "Safety first, **attestable set only**: nothing was recorded, no double-claim risk, selections are kept — **lead with the intact fact** (positive frame, W-8b). Never attests the safety of money: in STANDARD_FLOW the app neither holds nor moves money (CODE_TRUTH row 1; W-13)."

**New hint:**
> "body paragraph, first in reading order; intact-facts reassurance — **never money-safety attestation**; + register floor: warm-neighbour class (CH-06)"

**§4.1 confirm-failed assertion, old:** "order = what happened → money-is-safe → cause → retry/dismiss (+ quiet help);" → **new:** "order = what happened → **intact-facts safety (attestable set, W-13)** → cause → retry/dismiss (+ quiet help);". Invariant texts untouched.

### CH-10 · §2.5/§2.6 help keys — destination resolved *(gate item 12; closes SA-UPSTREAM-1 at design level)*

**§2.5 `recharge.fail.help`, old Source:** "Hierarchy fail-help; destination unresolved (H-HELP-DEST / J-ESCALATION-TARGET → SA-UPSTREAM-1)" → **new Source:**
> "Hierarchy fail-help; **destination = the shipped feature/support surface** (PC gate item 12, Aug 31 2026 — truthful today; upgrade path = Escalation Policy Spec when it lands). SA-UPSTREAM-1 **closed at design level**; the concrete route is code-truth's pre-build verification (rides CD-STALE)."

**§2.6 `recharge.unknown.help`, old Source:** "Hierarchy unknown-help; same open destination (SA-UPSTREAM-1)" → **new Source:** "Hierarchy unknown-help; same resolved destination (gate item 12; code-truth verifies route pre-build)."

**Open-flags table, SA-UPSTREAM-1 row:** status → "**CLOSED at design level** (gate item 12) — residual: code-truth route verification pre-build (CD-STALE rider)."
**Consequence noted for the copy batch:** PC-8's own gate ("do not change before the destination is decided") is now evaluable — copy-agent's call in the §B re-run.

### CH-11 · §4.1 confirm-unknown assertion — back mirrors recheck *(PROPOSED — Sitting question Q2; QA-2 + the compliant alternative U-4 itself names; wiom-dialog §3 back-parity)*

**Lane status, stated plainly:** COMPONENT_SPEC's U-4 records the back-parity call as a **journey-lane decision not made there**, and no journey ruling exists on file. This diff is therefore the U-4-named compliant alternative **proposed for the lock authority to ratify explicitly at the sitting (Q2)** — it applies only as ratified.

**Proposed diff — old:** "no dismiss edge exists — recheck or help only (COMPONENT U-4 back-press dead-key carried open for journey confirmation);"
**New:** "no dismiss edge exists — recheck or help only; **system back mirrors the recheck action** (wiom-dialog §3 back-parity: back routes to the dismissless dialog's primary onClick — the alternative U-4 itself names; ratified at the Aug 31 sitting, Q2). No new edge is created: back fires exactly what the recheck CTA fires;"

VS twin CH-C6; MT twin CH-D3 — both carry the same Q2 condition. Journey §4's state space is untouched either way (no dismiss edge added).

### CH-12 · §2.2 + capture-region chrome contract *(content: W-3-ruled; placement: PROPOSED — Sitting question Q4)*

**Contracted (W-3-ruled, applies on lock):** the artifact image carries the full **A1–A7 content set whichever CM-ARTIFACT-MECH mechanism wins** — content parity is the contract; chrome elements are never interactive; the hierarchy card's field stack is unchanged; INV-T4 untouched.
**Proposed (Q4, applies only as the sitting records concurrence):** the concrete branch and placement — chrome (not card slots): Wiom mark + title above the field stack, issuer below, validity-in-chrome-when-asserted. Reviewers whose concurrence the sitting records: **hierarchy-agent, ui-elements-agent, comms-agent**.

**§2.2 rows** `recharge.receipt.title` / `recharge.receipt.issuer` / `recharge.receipt.label.validity`, Source cells append: "artifact content contracted (A1/A6/A7 — Amendment 1 CH-12); on-screen placement per the Q4-ratified chrome layout (VS §4 row 4, CH-C3)."
**Open-flags table, SA-UPSTREAM-2 row:** status → "**NARROWED (Amendment 1)** — artifact **content** decided (W-3-ruled A1–A7 set + content parity, any mechanism). **PROPOSED at the sitting (Q4):** the chrome-vs-card branch and concrete placement, with hierarchy + ui-elements + comms concurrence recorded. Still open inside this flag: chrome **realization** (component/tokens/layout — ui-elements-agent) and the render **mechanism** (CM-ARTIFACT-MECH client-render vs backend URL — code-truth/backend)."
The VS-side layout diff is CH-C3.

### CH-13 · §2.2 header + toast row — audience label corrected; value owner CONDITIONAL *(QA-8(b); interlock with the copy-agent scope amendment, gate item 11)*

**Old header:** "## 2.2 — Artifact & share-text keys (audience: CUSTOMER; value owner: **CM-STRINGS human copy owner, not copy-agent** — COMMS §4)"

**New header — conditional, two branches, resolved by whether the copy-agent scope amendment (gate item 11) is CONFIRMED at this same sitting:**

- **Branch A — scope amendment CONFIRMED at the sitting:**
  "## 2.2 — Artifact & share-text keys (audience: CUSTOMER, **one marked CSP-read exception**; value owner: **copy-agent (CUSTOMER register), under its sitting-confirmed surface-scoped contract extension — gate item 11**; the **W-10 wioms-way pass condition rides** every value before ship — COMMS §4)"
- **Branch B — scope amendment NOT confirmed at the sitting:**
  "## 2.2 — Artifact & share-text keys (audience: CUSTOMER, **one marked CSP-read exception**; value owner: **CM-STRINGS human copy owner, not copy-agent** — COMMS §4; owner assignment still open under SA-COPY-OWNER/W-10)"

The conditionality is explicit and the operator applies exactly one branch per the sitting's record — no premature owner rename ships either way.

**`recharge.share.copied.toast` row, hint appended (both branches):** "— **audience exception: CSP-read in-app action feedback** (QA-8b); listed in this section for value-ownership continuity only."

### CH-14 · Prose-citation reconciliation *(GCP-2 §4c, LOCKED & APPLIED; rides ledger rows 103/116)*

**Line 34, old:** "Terms in prose above are TERM_RULING citations (रसीद, रिचार्ज), never copy values."
**New:** "Terms in prose above are glossary citations, **audience-scoped per Usage Rule 7** (GCP-2 LOCKED & APPLIED 2026-08-27; R-A confirmed: CSP surfaces carry रिन्यूअल, customer-read surfaces including the shared artifact carry रिचार्ज; per-region co-occurrence ratified, PC-COPY-7 (A)) — never copy values."

**Line 193 (§2 header prose), old:** "Ruled terms bind through the glossary, not through hints: रिचार्ज is glossary-locked; the रसीद entry is **pending human lock** (TERM_RULING L-2/L-3, `GLOSSARY_CHANGE_PROPOSAL.md`) — every key whose value will carry the artifact term is gated on that lock (run-plan stage-7 gate; noted per key in Source)."
**New:** "Ruled terms bind through the glossary, not through hints: feature-area terms are **audience-scoped per Usage Rule 7** (CSP surfaces रिन्यूअल · customer surfaces रिचार्ज; GCP-2 LOCKED & APPLIED, R-A confirmed as drafted); the रसीद entry is **LOCKED** (`glossary.md` `Receipt | रसीद`, Aug 27 2026 — L-2 usage rule accepted, L-3 waived). The former stage-7 gate on artifact-term keys is **closed**."

### CH-15 · SC status lines *(gate item 7: PC-COPY-6 + QA-13 — statuses only, zero content)*

1. **Line 7, old:** "Status: DRAFT — NOT LOCKED. Nothing below is buildable until humans lock it." → **new:** "Status: **LOCKED v1.0** (line-1 stamp, Aug 27 2026) → **v1.1 pending this bundle's lock**. Filename retained for reference stability (PC-COPY-6 (A))."
2. **§2.2 preamble (line 219), old:** "Every one is additionally gated on the रसीद glossary lock." → **new:** "The रसीद glossary entry is locked (Aug 27 2026); the former gate is closed."
3. **§2.2 `recharge.receipt.title` Source, old:** "term binding via glossary entry (PENDING LOCK — GLOSSARY_CHANGE_PROPOSAL)" → **new:** "term binding via locked glossary entry (`Receipt | रसीद`, Aug 27 2026; compound audience-scoped per Usage Rule 7)."
4. **End line, old:** "*End SC_DRAFT … DRAFT — NOT LOCKED. …*" → **new:** "*End SC_DRAFT — renewal-success-share — LOCKED v1.1 lineage (line-1 stamp governs). Consumed by copy-agent alongside VS + Module Template + SLOT_KEY_MAP.*"
5. **Carried-open flags row (Open-flags table, last row):** drop "glossary lock L-2/L-3 gating §2.2 and every रसीद-value key" (closed at lock, §5f) — remainder of the row unchanged.

---

## §C — `VS_DRAFT.md` v1.0 → v1.1 diffs

### CH-C1 · §7 — `{when}` bind carried into the hand-off table *(with CH-01; QA-11)*

**Row `renewal-success.headline`, limit cell appended:** "Re-entry variant: 40 cp literal + `{when}`; **`{when}` hard-bound ≤16 chars** by SC §1.2/§1.3 (Amendment 1 CH-01) — envelope 40–50 holds by contract, not by luck."
**Row `renewal-success.receipt-share-status`, appended:** "meta `{when}`: source per Sitting question Q1 (confirm-time field vs client-local share stamp); the FORM bind (≤16 cp · Hindi-rendered · quotable aloud) applies under either answer."

### CH-C2 · §7 — confirm-headline zero-headroom record *(gate item 1)*

**Row `recharge-customer-list.confirm-headline`, appended:** "A1 string of record sits at exactly 40/40 — zero headroom recorded (LOG D-A1.8); scope-only intent per SC §2.3 (Amendment 1 CH-05)."

### CH-C3 · §4 row 4 — capture-region artifact chrome *(content: W-3-ruled; placement: PROPOSED — Q4)*

**Old Notes cell** (row 4, `renewal-success.receipt-card`): "≤5 fields; capture-boundary rules (no interactive children, opaque fill) if CM-ARTIFACT-MECH → client render; SA-UPSTREAM-2 covers the artifact-chrome question"
**New Notes cell:**
> "Hierarchy field stack unchanged (identity → amount → reference → date-time, ≤5 fields). **Contracted (W-3, Amendment 1):** the artifact image carries the full COMMS A1–A7 content set — Wiom brand mark + artifact title (`recharge.receipt.title`, A1), issuer (`recharge.receipt.issuer` + SC §1.2 `csp.name_display`, A6), conditional validity (`recharge.receipt.label.validity` + `receipts[].validity`, A7, only when server-asserted) — **whichever CM-ARTIFACT-MECH mechanism wins** (content parity is the contract); chrome elements are never interactive; amount stays IMAGE-ONLY and commission stays off every customer-facing surface (INV-T4 unchanged). **PROPOSED placement (Sitting question Q4, applies only as ratified with hierarchy/ui-elements/comms concurrence recorded):** chrome — not card slots — with mark + title above the field stack, issuer below it, validity in chrome. Chrome realization (component/tokens/layout) = ui-elements-agent under narrowed SA-UPSTREAM-2. **Render dependency:** chrome key values are owned per CH-13's ratified branch and are unwritten — the chrome cannot render before those values exist (W-10 condition). Capture-boundary rules (no interactive children, opaque fill) unchanged."

### CH-C4 · §4.1 row 7 — batch-context absent at zero *(gate item 3)*

**Old note:** "renders `pending_count` via its key" → **new:** "renders `pending_count` via its key **only when `pending_count ≥ 1`; slot absent at 0** (PC-COPY-3 (A) ratified — data-driven visibility, INV-T2 class; the DONE exit variant carries the finished story alone)."

### CH-C5 · §5 heading line — exact Journey state name *(QA-4, the VS-echo half)*

**Old:** "`loading` / `error` / `empty` / `loaded` are **inherited unchanged from the LOCKED VS v1.1** …" → **new:** "`loading` / `error (list fetch)` / `empty` / `loaded` are **inherited unchanged from the LOCKED VS v1.1** … (state names verbatim per Journey §4 — QA-4 fix; Hierarchy's own sub-section title remains hierarchy-agent's to fix in its file)."

### CH-C6 · §5.4 — confirm-unknown back-parity *(PROPOSED — Q2, with CH-11; QA-2/U-4; wiom-dialog §3)*

Applies only on Q2 ratification, with CH-11/CH-D3.

**Heading, old:** "State: confirm-unknown — `wiom-dialog` `Type = Alert`, `backDismissible = false`, header icon-badge tone `info`"
**New:** "State: confirm-unknown — `wiom-dialog` `Type = Alert`, **back-parity per wiom-dialog §3: system back routes to the recheck action's onClick (back mirrors recheck — ratified at the Aug 31 sitting, Q2)**, header icon-badge tone `info`"

**Closing paragraph, old:** "No dismiss edge exists (Journey §4); back-press dead-key carried open as U-4."
**New:** "No dismiss edge exists (Journey §4) and none is created: system back fires recheck, exactly as the recheck CTA does (wiom-dialog §3 back-parity — the compliant alternative U-4 itself names, ratified Q2). QA-2/U-4 close at this ratification."

### CH-C7 · §5.3 + §5.4 — help destinations *(gate item 12)*

**§5.3 `fail-help` row, old:** "destination pending (SA-UPSTREAM-1)" → **new:** "destination = the shipped feature/support surface (PC gate item 12; code-truth verifies the route pre-build — CD-STALE rider)."
**§5.4 `unknown-help` row, old:** "same open destination" → **new:** "same resolved destination (gate item 12)."

### CH-C8 · VS status lines *(gate item 7 — statuses only)*

1. **Line 7, old:** "Status: DRAFT — NOT LOCKED. Copy is `COPY: PENDING SoT LOCK` (run-plan stage-7 ruling): **no strings appear in this spec…**" → **new:** "Status: **LOCKED v1.0** (line-1 stamp, Aug 27 2026) → **v1.1 pending this bundle's lock**. Stage 7 is complete — strings of record live in `OUTPUT.md` (A1, 19:20); this spec still carries **no strings**, every text position resolving via `SLOT_KEY_MAP.md` → SC §2."
2. **§8 first bullet, old:** "Final strings in any language (COPY: PENDING SoT LOCK; §2.2 SC keys additionally await the रसीद glossary lock)." → **new:** "Final strings in any language (they live in `OUTPUT.md`, value-owned per SC §2; the §2.2 keys' value owner per CH-13's ratified branch — W-10 pass condition rides)."
3. **§8 third bullet, old:** "The help destinations (SA-UPSTREAM-1), the artifact-chrome question (SA-UPSTREAM-2), …" → **new:** "The help route's code-level wiring (design-level destination resolved, gate item 12; code-truth verifies pre-build), the artifact chrome's realization + mechanism (SA-UPSTREAM-2, narrowed; placement per Q4), …" (rest of bullet unchanged).
4. **End line:** "*…DRAFT — NOT LOCKED — humans lock; ui-builder/wiom-figma consume only after lock…*" → "*…LOCKED v1.1 lineage (line-1 stamp governs); ui-builder/wiom-figma consume alongside COMPONENT_SPEC.md and OUTPUT.md (A1).*"

---

## §D — `MODULE_TEMPLATE_DRAFT.md` v1.0 → v1.1 diffs

### CH-D1 · §0E register-governance note — celebration ban re-scoped *(W-2; authority = the pre-existing Constitution §5 never-notify congratulatory row; §5-scope confirmation = Sitting question Q3)*

**Old (line 26, second constraint):** "no congratulation/celebration register on any surface of this module (Constitution §5 via ATTENTION R-2; MOTION A6.4)."
**New:** "no congratulation/celebration register on any surface of this module — **scoped:** 'celebration' means congratulation vocabulary, festivity, and reward framing (**Constitution v2.2 §5 never-notify congratulatory row** — the pre-existing authority, cited via ATTENTION R-2, in the live merged v2.2 text; MOTION A6.4; M-CONFLICT-1 untouched — confetti and congratulatory pushes stay banned). **The ban does not extend to warmth:** SC §2's warm-neighbour register floor (Amendment 1 CH-06) applies alongside it — warm ≠ celebratory (W-2 guardrail)."

**Provenance note:** v2.2 **§12** is the capability-not-affordance/cancellation rule and is **not** a celebration authority — it is deliberately not cited here. Whether the §5 never-notify row's scope supports this on-screen-register scoping is the document owner's confirmation — **Q3** at the sitting (Ashish owns the Constitution; W-2's orchestrator half can close there).

### CH-D2 · §3.3 confirm-failed row — money clause narrowed *(W-13)*

**Old (Truthful-promise boundary cell):** "Safety copy may assert nothing was recorded and money is safe; may NOT promise follow-up contact, notifications, or auto-retry — none exist"
**New:** "Safety copy may assert **exactly the attestable set: nothing was recorded, no double-claim occurred, selections are kept — and no more**. It may NOT assert money safety: in STANDARD_FLOW the app neither holds nor moves money (CODE_TRUTH row 1; W-13). May NOT promise follow-up contact, notifications, or auto-retry — none exist"

### CH-D3 · §3.2 confirm-unknown dismiss row — back mirrors recheck *(PROPOSED — Q2, with CH-11/CH-C6)*

Applies only on Q2 ratification.

**Old:** "| confirm-unknown | Dismiss | **does not exist** — no dismiss edge in the journey (Journey §4); back is a dead key pending U-4 | — | the absence is the design: never invite abandoning an unknown money state |"
**New:** "| confirm-unknown | Dismiss | **does not exist** — no dismiss edge in the journey (Journey §4); **system back mirrors Recheck** (wiom-dialog §3 back-parity — ratified Q2, QA-2/U-4), so back can never abandon the state | — | the absence is the design: never invite abandoning an unknown money state |"

### CH-D4 · §3.2 help rows — destination resolved *(gate item 12)*

**confirm-failed Help row, old blocked cell:** "destination unresolved — action present, target pending (SA-UPSTREAM-1)" → **new:** "never — destination = the shipped feature/support surface (gate item 12); code-truth verifies the route pre-build".
**confirm-unknown Help row, old:** "same unresolved destination" → **new:** "same resolved destination (gate item 12)".

### CH-D5 · MT status line *(gate item 7 — status only)*

**End line, old:** "*End MODULE_TEMPLATE_DRAFT (§0E/§3.2/§3.3 only) — DRAFT — NOT LOCKED. Locks with …*" → **new:** "*End MODULE_TEMPLATE_DRAFT (§0E/§3.2/§3.3 only) — LOCKED v1.1 lineage (line-1 stamp governs). Locked with SC_DRAFT + VS_DRAFT + SLOT_KEY_MAP as the copy-agent SoT trio; the remaining Template sections (§0–§9) were not commissioned this run.*"

---

## §E — `SLOT_KEY_MAP.md` v1.0 → v1.1 diffs

### CH-E1 · receipt-card row — validity attachment corrected *(QA-8(a); rides Q4's ratified placement)*

Applies with CH-C3: if Q4 ratifies the chrome placement as proposed, the diff below resolves QA-8(a); if Q4 re-routes placement, QA-8(a) resolves per that ruling instead and this row is re-drafted.

**Old (row `renewal-success.receipt-card`, Notes):** "identity, amount value, date-time = `[data]` (§1.2 `receipts[]`); conditional validity label `recharge.receipt.label.validity` only when `validity` present; artifact-side keys (`recharge.receipt.title`, `recharge.receipt.issuer`, share text1–3) attach to the artifact, not this on-screen slot — SA-UPSTREAM-2"
**New:** "identity, amount value, date-time = `[data]` (§1.2 `receipts[]`); the conditional validity label attaches to the **capture-region artifact chrome, never this field stack** (COMMS A7 — per the Q4-ratified placement, Amendment 1 CH-C3; QA-8a resolved); artifact-chrome and share-payload keys (`recharge.receipt.title`, `recharge.receipt.issuer`, `recharge.receipt.label.validity`, share text1–3) are declared in the coverage cross-check below — SA-UPSTREAM-2 (narrowed)"

### CH-E2 · Coverage cross-check — chrome attachment + dormant-key declaration

**Key-coverage bullet, old:** "…§2.2 artifact keys (…) attach to the COMMS artifact/toast surfaces, not hierarchy slots — declared here so no key is an orphan and no slot is double-mapped."
**New:** "…§2.2 artifact keys attach as follows, none to a hierarchy slot: `recharge.receipt.title` (A1) + `recharge.receipt.issuer` (A6) + `recharge.receipt.label.validity` (A7, conditional) → the **capture-region artifact chrome** (VS §4 row 4, Amendment 1, per the Q4-ratified placement); `recharge.receipt.share.text1..3` → the share payload; `recharge.share.copied.toast` → the toast (CSP-read exception, QA-8b) — declared here so no key is an orphan and no slot is double-mapped. **Dormant key declaration:** the prepared `recharge.success.commission.ledgerLocator` (Bundle §F) maps to **no slot** and joins no count until hierarchy-agent admits the locator (SA-UPSTREAM-3); active registry count remains 39."

### CH-E3 · Map status line *(gate item 7 — status only)*

**End line, old:** "*DRAFT — NOT LOCKED. Locks together with SC_DRAFT + VS_DRAFT + MODULE_TEMPLATE_DRAFT.*" → **new:** "*LOCKED v1.1 lineage (line-1 stamp governs). Locked together with SC_DRAFT + VS_DRAFT + MODULE_TEMPLATE_DRAFT.*"

---

## §F — Prepared, DORMANT: W-12 ledger-locator (spec-author half only)

W-12 routes two halves: **hierarchy-agent (slot admission)** + **spec-author-agent (key + intent *if admitted*)**. The gate did not rule the admission; nothing renders from this section until hierarchy-agent does (SA-UPSTREAM-3). This section **only pre-drafts the spec-author half** so an admission, if granted, activates mechanically with no second amendment. The W-12 decision itself — admit or decline — is **recorded by hierarchy-agent and the lock authority on SA-UPSTREAM-3**, not by this section; a decline closes the flag with the decision on its record, and this prepared block simply never activates.

**Prepared §1.2 field** (inside the `commission` block, optional/nullable):
> `"ledger_locator": { "label_key": "recharge.success.commission.ledgerLocator" }` — server-present only when the locator ships; absent block ⇒ absent line (INV-T2 pattern).

**Prepared §2.1 key row:**
| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.success.commission.ledgerLocator` | Quiet locator: names the **place** where the recorded commission will appear (the earnings ledger) — a place, never a timing claim; link-not-duplicate per ATTENTION R-2 | — | inline meta microcopy; quiet; factual locator; no urgency, no promise register | W-12 (scorecard 18:58); ATTENTION R-2 (linking permitted, duplication barred); **DORMANT — activates only on hierarchy-agent's slot admission (SA-UPSTREAM-3)**; excluded from registry count, slot map, copy scope and build until then |

---

## §G — CONSOLIDATED CHANGE LEDGER

**Global R6 statement:** zero §3 invariant texts change anywhere in this bundle; "touched" below means an invariant's context is extended or cited, never rewritten. No amendment widens scope beyond plan §9.C except the one declared extension (CH-07, §A). Q-marked rows apply only as the sitting ratifies (§J); gate-unruled lane decisions are otherwise flagged (§H), not drafted.

| # | SoT · § | Change (one line) | Upstream authority | §3 invariants touched | Flags moved |
|---|---|---|---|---|---|
| CH-01 | SC §1.2/§1.3 | `confirmed_at_display` hard-bound at all three occurrences: ≤16 cp · Hindi-rendered (Arabic numerals + Devanagari month/time, shipped house form) · quotable aloud; `shared.meta` source = **Q1** | Gate item 2 (PC-COPY-2 (A) BIND FULLY); W-11; QA-11; C20 A1 ≤16 | none (INV-T3 context: artifact A3 one-form) | Unblocks `title.reentry` now; `shared.meta` rides Q1 (rows 99/104/106/114) |
| CH-02 | SC §1.2 | `reference_display` legibility floor: one-line fit at card baseline, read-aloud grouping server-defined, on-screen = artifact; numeric bound → backend | W-9 (row 81); gate item 9 | INV-C3 (context extended, text unchanged) | W-9 → resolved in contract; numeric bound rides SA-ENDPOINT-NEEDED-3 |
| CH-03 | SC §1.2/§1.3 | `csp.name_display` field minted — contracted source for `{csp_name}` (issuer A6) | W-3 `{csp_name}` gap (row 75); COMMS A6 | none | Rides SA-ENDPOINT-NEEDED-3 / -1 |
| CH-04 | SC §2.1 | `batchContext` renders only at `pending_count ≥ 1`; slot absent at 0 | Gate item 3 (PC-COPY-3 (A)) | none (INV-T2-class visibility rule) | Row 100 → closes at lock |
| CH-05 | SC §2.3 | `confirm.sheet.title` intent narrowed scope-only; 40/40 zero-headroom recorded | Gate item 1 (PC-COPY-1 (A)); LOG D-A1.8 | INV-T1 (cited) | Row 98 paper-trail → closes at lock |
| CH-06 | SC §2 hints | Warm-neighbour register floor appended to the 7 W-1 keys (success + recovery families), class-only | W-1 re-scoped / W-14; plan §9.A.3 carried into the gate; gate item 9 | none | Row 73 (W-1) → closes at lock |
| CH-07 | SC §2.5/§2.1 | Explicit no-fault exculpation folded into `fail.cause` + `share.fallback.status` intents — the §2.1 half is the **declared scope extension** (§A): W-6's second resolved-in-strings key | W-6 residue via W-14 (row 109); scorecard §2 W-6 row | none | W-14 (part) |
| CH-08 | SC §2.3/§2.4 | Positive-frame-first folded into `consequence` (finality, zero negation) + `processing.body` (keep-app-open cue) intents | W-8 residue via W-14 | none | W-14 (part) |
| CH-09 | SC §2.5 + §4.1 | `fail.safety` = attestable-set-only (lead with intact fact; money-safety attestation barred); §4.1 assertion wording aligned | W-13 (row 108); PC-6 direction; CODE_TRUTH row 1 | none (INV-T1/T3 spine cited) | W-13 (SC half) → closes at lock; PC-6 value → §B batch |
| CH-10 | SC §2.5/§2.6 + flags | Help destinations = the shipped feature/support surface; SA-UPSTREAM-1 closed at design level; code-truth verifies route pre-build | Gate item 12 (rows 24/35/69/76 W-4b half) | none | SA-UPSTREAM-1 → CLOSED (design level); PC-8 gate now evaluable |
| CH-11 | SC §4.1 | **PROPOSED (Q2):** confirm-unknown assertion — system back mirrors recheck (wiom-dialog §3 back-parity), no new edge; a journey-lane call U-4 left unmade, put to the lock authority explicitly | QA-2 + the compliant alternative U-4 itself names; §9.C | none (Journey no-dismiss preserved) | QA-2/U-4 → close on Q2 ratification (with CH-C6/CH-D3) |
| CH-12 | SC §2.2 + flags | Artifact **content** contracted (A1–A7 set, content parity, any mechanism — W-3-ruled); chrome-vs-card branch + placement **PROPOSED (Q4)** with hierarchy/ui-elements/comms concurrence recorded at the sitting; SA-UPSTREAM-2 narrowed accordingly | W-3; COMMS A1–A7; gate item 9 | INV-T4 (cited, unchanged) | W-3 content half → resolved; SA-UPSTREAM-2 → NARROWED (placement rides Q4) |
| CH-13 | SC §2.2 | Audience header corrected (customer section, one marked CSP-read toast exception); **value-owner line CONDITIONAL:** Branch A (copy-agent, CUSTOMER register, W-10 pass rides) iff the gate-item-11 copy-agent scope amendment is confirmed at this sitting; else Branch B (CM-STRINGS human copy owner, unchanged) — no premature rename either way | QA-8(b); gate item 11 (interlock resolved conditionally, applied per the sitting's record) | none | QA-8(b) → closes at lock; SA-COPY-OWNER → resolves per branch |
| CH-14 | SC prose | Term citations audience-scoped per Usage Rule 7 (lines 34, 193) | GCP-2 §4c LOCKED & APPLIED; rows 103/116 rider | none | GCP-2 §5.2 routing → done |
| CH-15 | SC status | Status lines reconciled to the lock (lines 7, 219, receipt.title source, end line, carried-flags row) — statuses only | Gate item 7 (PC-COPY-6 (A) + QA-13) | none | PC-COPY-6/QA-13 (SC quarter) |
| CH-C1 | VS §7 | `{when}` ≤16 bind carried into both hand-off rows; meta-row source per Q1 | CH-01; QA-11 | none | — |
| CH-C2 | VS §7 | Confirm-headline 40/40 zero-headroom recorded | Gate item 1; LOG D-A1.8 | none | — |
| CH-C3 | VS §4 row 4 | Artifact content set contracted (A1–A7, any mechanism); **placement PROPOSED (Q4)** — mark+title above, issuer below, validity-in-chrome; realization → ui-elements; render gates on CH-13-branch values | W-3; COMMS A1–A7 | INV-T4 (cited, unchanged) | Pairs CH-12 |
| CH-C4 | VS §4.1 | batch-context slot absent at `pending_count == 0` | Gate item 3 | none | Row 100 (VS record — "§C records it in the VS") |
| CH-C5 | VS §5 | State name `error` → `error (list fetch)` verbatim per Journey §4 | QA-4 (VS-echo half; hierarchy file fix stays hierarchy's) | none | QA-4 (VS half) |
| CH-C6 | VS §5.4 | **PROPOSED (Q2):** `backDismissible = false` → back-parity: back mirrors recheck | QA-2/U-4; wiom-dialog §3 | none | QA-2/U-4 (VS half, on Q2) |
| CH-C7 | VS §5.3/§5.4 | Help-destination notes resolved to the support surface | Gate item 12 | none | — |
| CH-C8 | VS status | Status lines reconciled (line 7, §8 bullets, end line) — statuses only | Gate item 7 | none | PC-COPY-6/QA-13 (VS quarter) |
| CH-D1 | MT §0E | Celebration ban scoped (congratulation/festivity/reward register) — authority = the **pre-existing Constitution §5 never-notify congratulatory row** (live v2.2 text) via ATTENTION R-2 + MOTION A6.4; §12 deliberately not cited; warm ≠ celebratory; A6.4/M-CONFLICT-1 untouched; §5-scope confirmation = **Q3** | W-2 (row 74); ATTENTION R-2 | none | W-2 → closes on Q3 confirmation at the sitting |
| CH-D2 | MT §3.3 | Confirm-failed promise boundary narrowed to the attestable set; money clause dropped | W-13 (row 108) | none | W-13 (MT half) → closes at lock |
| CH-D3 | MT §3.2 | **PROPOSED (Q2):** confirm-unknown row — back mirrors Recheck; still no dismiss edge | QA-2/U-4 | none | QA-2/U-4 (MT half, on Q2) |
| CH-D4 | MT §3.2 | Help rows: destination resolved (support surface; code-truth pre-build) | Gate item 12 | none | — |
| CH-D5 | MT status | End line reconciled — status only | Gate item 7 | none | PC-COPY-6/QA-13 (MT quarter) |
| CH-E1 | MAP row 17 | Validity label detached from the on-screen field stack → capture-region chrome — **rides Q4's ratified placement** (re-drafted if Q4 re-routes) | QA-8(a); CH-C3 | none | QA-8(a) → closes on Q4 |
| CH-E2 | MAP cross-check | Chrome/share/toast key attachments enumerated (per Q4); dormant ledgerLocator declared; active count stays 39 | QA-8(a); §F | none | — |
| CH-E3 | MAP status | End line reconciled — status only | Gate item 7 | none | PC-COPY-6/QA-13 (MAP quarter) |
| §F | SC (dormant) | W-12 spec-author half prepared dormant: optional `commission.ledger_locator` field + `recharge.success.commission.ledgerLocator` key/intent/hint; activates only on hierarchy admission; the admit/decline decision is recorded on SA-UPSTREAM-3, not here | W-12 (row 107); ATTENTION R-2 | INV-T2 (pattern reused) | NEW SA-UPSTREAM-3 raised |

---

## §H — SA- flags: closed, narrowed, new, carried

| Flag | Status after this bundle | Detail |
|---|---|---|
| **SA-UPSTREAM-1** | **CLOSED at design level** (CH-10) | Destination = shipped feature/support surface (gate item 12). Residual: code-truth route verification pre-build (CD-STALE rider). |
| **SA-UPSTREAM-2** | **NARROWED** (CH-12/CH-C3) | Artifact content decided (W-3-ruled A1–A7 set + content parity). Chrome-vs-card branch + placement = **Q4** (sitting records hierarchy/ui-elements/comms concurrence). Open after that: chrome realization (ui-elements-agent) + render mechanism (CM-ARTIFACT-MECH — code-truth/backend). |
| **SA-UPSTREAM-3** | **NEW** | W-12 ledger-locator **slot admission** on `renewal-success.commission-status` — hierarchy-agent's call, decision recorded on this flag by hierarchy + the lock authority (attention-agent awareness: R-2 link-permitted/duplicate-barred). Spec-author half prepared dormant in §F; nothing renders until admitted. |
| **SA-UPSTREAM-4** | **NEW — nothing drafted** | W-4a: whether `renewal-success` gains a quiet help slot — **hierarchy-agent's call**; the gate ruled only the destination (W-4b, item 12), not slot presence. U-5 (no top-bar chrome) rides it as realization context. |
| **SA-UPSTREAM-5** | **NEW — nothing drafted** | W-5: artifact recourse slot (a COMMS A8) or a recorded no-recourse decision — **comms-agent's call**; the gate did not rule it. Keys, if any, mint in a later amendment once comms decides. |
| **SA-UPSTREAM-6** | **NEW — nothing drafted** | W-7: confirm-failed tone/reading-order re-check (Critical badge before the no-fault words, at a doorstep) — **ui-elements-agent's call** inside the DS's own sanctioned table; hierarchy awareness (H-7). Any VS delta lands in a later amendment on that ruling. |
| SA-ENDPOINT-NEEDED-1..4 | CARRIED — extended | Now additionally carry: CH-01 display bind + CH-03 `csp.name_display` (-3, and -1 for §1.3) + CH-02 numeric floor (-3) + the Q1(b) share-timestamp formatter question if Q1 resolves (b). Package as one backend brief per gate item 13 (Builder-Mode September cohort). |
| SA-IDENTITY-BOUND | CARRIED, unchanged | — |
| SA-COPY-OWNER | CARRIED — resolves per CH-13's branch | Branch A (gate-item-11 scope amendment confirmed at the sitting): value owner = copy-agent (CUSTOMER register), W-10 wioms-way pass condition rides every value. Branch B (not confirmed): CM-STRINGS human copy owner unchanged, flag stays open. |

---

## §I — Downstream consequences on lock (for the operator's queue, plan §10 consequences order)

1. **§B copy re-run batch:** `title.reentry` unblocked (CH-01); `shared.meta` unblocked on Q1's answer; PC-6 re-resolution under the narrowed CH-09/CH-D2 intents; PC-7 (held reference-label key) unchanged by this bundle; PC-8 now evaluable (CH-10 destination); PC-9 optional; the two R-A hold keys untouched.
2. **Stages 8–9 re-run scope** (already scheduled): the §B batch + the deferred A1-flip re-verdict now also cover this bundle's SoT deltas.
3. **Build notes:** chrome renders only when the CH-13-branch owner's values exist (CH-C3 dependency; W-10); on Q2 ratification, back-parity (CH-C6) supersedes COMPONENT_SPEC's `backDismissible = false` rows for build — COMPONENT_SPEC's own reconciliation is ui-elements-agent's; QA-5/QA-6 citation fixes remain ui-elements', QA-7 remains comms', GCP-1 checklist tick + O-TERM-APPEND remain language-agent's (none drafted here — other lanes' files).
4. **design-qa re-check anchors:** active key count unchanged at 39 (+1 dormant, declared); SLOT_KEY_MAP rows unchanged at 28; zero Devanagari values in §2 rows (new hint clauses are class-only English).

---

## Sitting questions

Explicit ratifications the lock authority must answer at the sitting — the corresponding diffs apply **only as answered**; nothing below is decided by this draft:

| Q | Question | Options | Diffs riding it |
|---|---|---|---|
| **Q1** | `recharge.receipt.shared.meta` source: the key's intent is the **share** moment (client-local persistence, SC §1.3 note), which no server-formatted string serves — what does the meta render? | **(a)** confirm-time: the meta renders `confirmed_at_display` (then CH-01 also amends `shared.meta`'s §2.1 intent/Source to say so) · **(b)** FORM-only bind: the meta stays the share-moment stamp, bound to the same form class (≤16 cp · Hindi-rendered · quotable aloud); the client-local share-timestamp **formatter** question routes to the gate-item-13 backend brief | CH-01 (meta half), CH-C1 (meta row); `shared.meta` copy re-resolution |
| **Q2** | Confirm-unknown back-parity: U-4 records this as a **journey-lane call not made in COMPONENT_SPEC**, and no journey ruling exists — ratify the U-4-named compliant alternative (system back mirrors recheck, wiom-dialog §3 back-parity) explicitly? | Ratify as proposed · or return it to journey-agent for a lane ruling first | CH-11, CH-C6, CH-D3 (QA-2/U-4 close only on ratification) |
| **Q3** | Constitution §5 scope: CH-D1 scopes the module's celebration ban on the **pre-existing §5 never-notify congratulatory row** (via ATTENTION R-2 + MOTION A6.4) and explicitly not on v2.2 §12 — does the §5 row's scope support this on-screen-register reading? (Ashish owns the document; W-2's orchestrator half closes here.) | Confirm the §5 scoping · or narrow/redirect the citation | CH-D1 (W-2 closure) |
| **Q4** | Artifact chrome placement: the A1–A7 **content set** is W-3-ruled and contracted; the **chrome-vs-card branch and concrete placement** (mark + title above the field stack, issuer below, validity-in-chrome) are proposed — record the concurrence of **hierarchy-agent, ui-elements-agent, comms-agent** and ratify? | Ratify placement as proposed (concurrences recorded) · or route placement back to those lanes | CH-12, CH-C3, CH-E1/CH-E2 (QA-8a closes on this) |

**Recorded conditional (not a new ratification):** CH-13's §2.2 value-owner line applies Branch A iff the gate-item-11 **copy-agent scope amendment is confirmed at this same sitting**; otherwise Branch B (CM-STRINGS human copy owner, unchanged). The sitting's record picks the branch; the operator applies exactly one.

---

*End SOT_AMENDMENT_BUNDLE_1_DRAFT — renewal-success-share — **DRAFT — NOT LOCKED**. Humans lock; the operator applies the diffs to the four SoTs (v1.0 → v1.1) only after that lock, Q-marked diffs only as the sitting answers them. Drafted by spec-author-agent under the PC gate record of Aug 31 2026; revised after adversarial review, same day.*
