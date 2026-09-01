# **LOCKED — v1.2 · Rider 1 (S8–S10 message keys) applied by the operator on the pre-authorization (sitting §11 T3.3-A), Aug 31 2026**

# SURFACE CONTRACT — Renewal Success & Share (recharge module extension)

**Module:** Recharge (STANDARD_FLOW) — `renewal-success` terminal surface + list delta states
**Run:** renewal-success-share · drafted 2026-08-27 by spec-author-agent for HUMAN lock
**Status:** **LOCKED v1.0** (line-1 stamp, Aug 27 2026) → **v1.1 — this bundle's lock ratified at sitting §11, Aug 31 2026; applied**. Filename retained for reference stability (PC-COPY-6 (A)).
**Convention authority:** `docs/features/wallet/surface-contract.md` v1.2 (Surface Contract Agent v1.1 conventions — key/value split, grouped-by-CSP-question §1, `Key | Semantic intent | Placeholders | Register hint | Source` §2 columns), `sc_home.md`, `sc_restore_v2.md`.
**Amends alongside:** `ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` via `ISP_Recharge_Visual_Spec_v1.1_Amendment_1_DRAFT.md` (this run dir).

**Inputs consumed (all in run dir unless pathed):** `JOURNEY_MAP.md` (state space), `SCREEN_HIERARCHY.md` (slot intents), `COMPONENT_SPEC.md` (realization + hard limits), `MOTION_SPEC.md`, `ATTENTION_SPEC.md` (R-1…R-4), `COMMS_SPEC.md` (M1/M1a/M1b, B1, M2, CM-* flags), `MEASUREMENT_SPEC.md` (ME-* contract dependencies), `TERM_RULING.md`, `CODE_TRUTH_REPORT.md`, `wiom-csp-app-jul28/docs/features/recharge-batch-flow/ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` (§7.3, §8.5–§8.6, §9, §11), `wiom-csp-app-jul28/docs/BACKEND_SUPPORT_NOTIFICATIONS.md` (BSN §1.1/§1.5/§3.2, cited via ATTENTION/COMMS).

**Conventions applied (mapping decisions):**
1. §1 endpoints are grouped **by CSP question, not by backend system** (wallet SC Skill 1 R3 convention).
2. **Keys are the contract, translations are values** (wallet v1.2 amendment principle). §2 carries zero Hindi/English values. Register hints carry register class only — no terms, no sample phrasing (per this run's TERM_RULING boundary and spec-author R2).
3. Amounts: GET/display surfaces carry server-formatted `*_display` strings + raw `*_paise` int64; the app never re-formats (wallet INV-A2 convention). This corrects the shipped `"%.0f".format(amount)` client formatting (VS v1.1 §6.3, OQ-15).
4. Every NEW field/endpoint that no backend serves today is marked **SA-ENDPOINT-NEEDED** — nothing here promises a field nobody serves (spec-author R3).
5. `rechargeTicketId` / `rechargeReferenceId` already exist in the data layer (CODE_TRUTH row 19) — §1 **surfaces** them; no new backend identity field is invented.

---

# SECTION 1 — Response JSON

## Endpoint inventory (grouped by CSP question)

| # | Method | Path | Serves CSP question | Status |
|---|---|---|---|---|
| 1 | GET | pending claims (existing `RechargeRepository.getPendingClaims`) | "Kaun kaun sa customer pending hai?" | EXISTING — unchanged; one contract note (§1.1) |
| 2 | POST | commission confirm chain (existing `calculateCommission` + `releaseCommission`) | "Maine jinka paisa liya, unka claim record hua? Commission kitna? रसीद kahan?" | EXISTING — release **request + response extended** (§1.2) — SA-ENDPOINT-NEEDED-3; chain semantics SA-ENDPOINT-NEEDED-4 |
| 3 | GET | `/recharge/confirmations/recent` | "App band ho gaya tha / customer baad me aaya — recent रसीद kahan?" (Journey E3) | **NEW — nothing exists server-side today** → SA-ENDPOINT-NEEDED-1 (J-BACKEND-RECENT) |
| 4 | POST | `/recharge/confirmations/{confirm_batch_id}/seen` | "System ko kaise pata main dekh chuka?" (M2 cancel-on-seen) | **NEW** → SA-ENDPOINT-NEEDED-2 (ME-SEEN-ACK-TRANSPORT / CM-SEEN-ACK) |
| 5 | — | BSN bell item + FCM data message payload (B1 / M2) | "Confirm record hua — बाद में kaise pata chale?" | Payload contract drafted (§1.5); wiring verification open (CM-ROUTE / ME-EVENT-TRUTH-1) |

Terms in prose above are glossary citations, **audience-scoped per Usage Rule 7** (GCP-2 LOCKED & APPLIED 2026-08-27; R-A confirmed: CSP surfaces carry रिन्यूअल, customer-read surfaces including the shared artifact carry रिचार्ज; per-region co-occurrence ratified, PC-COPY-7 (A)) — never copy values.

---

## 1.1 — Pending claims (EXISTING — referenced, not re-specified)

Shape per VS v1.1 §8.1–§8.4 (`PendingClaimsResponse { customers[], config }`). This run changes nothing in it. One contract note:

- **Identity single-line bound.** The confirm-roster row renders `customerName` at `maxLines = 1` (COMPONENT_SPEC hand-off, wiom-list-item ship value). The contract must guarantee a display-safe identity that fits one roster line, or the truncation risk lands on a money-verification surface (fear #4). Server-side display-name bounding is the preferred fix; the numeric bound is the backend owner's to confirm → **SA-IDENTITY-BOUND**. Until confirmed, the roster's ellipsization is a known contract gap, not a design intent.

## 1.2 — Commission confirm chain (EXISTING — extended)

**User-visible contract (Journey M-1):** one confirm tap → one continuous `processing` state covering the whole backend chain → terminal outcome. **No user tap exists between calculate and release.** Whether backend (a) auto-chains release after calculate or (b) merges the two calls into one endpoint is the backend owner's decision (VS v1.1 OQ-5 option b; Journey flag J-CALC-RELEASE-MERGE) → **SA-ENDPOINT-NEEDED-4**. Either way the response below is the contract of the *terminal* (release-success) payload.

### Request extension (whichever endpoint terminates the chain)

```json
{
  "items": [ { "nasId": 0, "fdmId": 0, "rechargeTicketId": 0 } ],
  "idempotency_key": "uuid — client-generated once per confirm decision, reused verbatim on every retry of that decision"
}
```

- `items[]` — existing `RechargeCommissionItem` shape (VS v1.1 §8.6), unchanged.
- `idempotency_key` — **NEW.** Required so retry from `confirm-failed` and recheck-then-retry from `confirm-unknown` (Journey EC-3/EC-4, flag J-IDEMPOTENT) are exactly-once server-side. Convention precedent: wallet SC INV-I2 idempotency keys. → part of SA-ENDPOINT-NEEDED-4.

### Response extension (today: `amount, status, message` only — VS v1.1 §8.5)

```json
{
  "amount": 0.0,
  "status": 0,
  "message": "",

  "confirm_batch_id": "rcb_…",
  "confirmed_at": "2026-08-27T11:42:00+05:30",
  "confirmed_at_display": "server-formatted date-time string — HARD BIND (Amendment 1): (a) ≤16 rendered chars (code points), the A1-tightened budget for the re-entry headline (C20/QA-11); (b) Hindi-rendered — Arabic numerals + Devanagari month/time words, the shipped house form class (18 जून 2024 precedent; 27 अगस्त, 11:42 fits) — never an English month/AM-PM render (W-11); (c) quotable aloud on a phone call by a household reader (gate item 2). One form on every surface this field feeds: the {when} of recharge.success.title.reentry and artifact field A3. recharge.receipt.shared.meta stays the client-local share-moment stamp, bound to the same FORM class (Q1 answered (b) at sitting §11 — FORM-only bind; the client-local share-timestamp formatter question routes to the gate-item-13 backend brief).",
  "pending_count": 2,

  "commission": {
    "amount_display": "server-formatted currency string",
    "amount_paise": 0,
    "label_key": "recharge.success.commission.recorded",
    "tone": "positive",
    "ledger_locator": { "label_key": "recharge.success.commission.ledgerLocator", "_note": "DORMANT (Amendment 1 Bundle §F) — optional/nullable; server-present only when the locator ships; absent block ⇒ absent line (INV-T2 pattern); activates only on hierarchy-agent's slot admission (SA-UPSTREAM-3)" },
    "_meta": {
      "tone_enum_values": ["positive", "neutral"],
      "note": "tone drives glyph family only (COMPONENT_SPEC commission-status note; MOTION N-10: non-positive renders static). label_key must be a §2-registered key — claim availability per state is server-decided (Journey H-3, OQ-5 truth discipline)."
    }
  },

  "receipts": [
    {
      "recharge_ticket_id": 0,
      "reference_display": "verbatim reference string — rendered untruncated (INV-C3) — LEGIBILITY FLOOR (Amendment 1, W-9): the server-issued display form must (a) fit one line at type.body.lg on the 360dp-class baseline card, (b) be readable aloud — server-defined segment grouping is permitted and, once issued, IS the canonical verbatim form everywhere, (c) render identically on-screen and on the artifact image. The numeric length bound is the backend owner's to confirm under SA-ENDPOINT-NEEDED-3 (same pattern as SA-IDENTITY-BOUND).",
      "connection_id": "customer-side key, no PII (measurement contract, EventProps.CONNECTION_ID)",
      "customer_name": "as registered (COMMS A2)",
      "amount_collected_display": "server-formatted — the cash the customer paid (plan price, COMMS A4)",
      "amount_collected_paise": 0,
      "confirmed_at_display": "server-formatted — display form hard-bound per §1.2 confirmed_at_display (Amendment 1 CH-01: ≤16 cp · Hindi-rendered · quotable aloud)",
      "validity": null
    }
  ],

  "csp": { "name_display": "server-formatted registered CSP name/firm — the accountable issuer (COMMS A6; Constitution accountable-node framing). Serves the {csp_name} placeholder of recharge.receipt.issuer. Server-authoritative registered form, never a client-side profile string." },

  "ctas": {
    "share": { "available": true, "label_key": "recharge.receipt.share.cta" },
    "exit":  { "variant": "CONTINUE", "label_key": "recharge.success.cta.continue",
               "_meta": { "variant_enum_values": ["CONTINUE", "DONE"],
                          "note": "server-decided per Journey §7 schema-drivable list; client never derives the variant (INV-C6)" } }
  },

  "_meta": {
    "cardinality": "single per confirm decision",
    "refresh_strategy": "none — renewal-success renders from this in-hand payload; no follow-up fetch may gate the screen (Journey §4 structural requirement, INV-R1)"
  }
}
```

Field-by-field authority:

| Field | New/Existing | Why it exists (upstream source) |
|---|---|---|
| `amount`, `status`, `message` | existing | VS v1.1 §8.5 — retained for wire compatibility; `status == 0` success sentinel unchanged |
| `confirm_batch_id` | **NEW** | ME-DENOMINATOR-1 (cross-session joins, M2 scheduler key, seen-ack key); COMMS B1/M2 payload key. Echoed on every surface of this contract (INV-C1) |
| `confirmed_at` / `confirmed_at_display` | **NEW** | COMMS A3 (anchors every claim to a moment); re-entry recency anchor (Hierarchy re-entry headline delta). Display form hard-bound by Amendment 1 (≤16 cp · Hindi-rendered · quotable aloud); bind is part of SA-ENDPOINT-NEEDED-3 (and -1 for §1.3) |
| `pending_count` | **NEW** | Feeds `batch-context` + server-decided exit variant. Replaces the shipped frozen client derivation `total − selected` (VS v1.1 §7.6 / R-06) — see Amendment A-3 |
| `commission.*` | **NEW** | Slot `renewal-success.commission-status` renders exactly and only these server display-ready fields (Hierarchy H-3; COMPONENT_SPEC "server display-ready fields only"). No delivery-time promise field exists — the OQ-5 overclaim is structurally unexpressable |
| `receipts[]` | **NEW (per-row enumeration)** | The रसीद units (Hierarchy receipt-card, one unit per confirmed customer); MEASUREMENT "per-row enumeration for the रसीद list"; per-row share events need `recharge_ticket_id`/`connection_id` (MEASUREMENT §3) |
| `receipts[].recharge_ticket_id`, `reference_display` | surfacing | Exist in DTOs data-layer-only today (CODE_TRUTH row 19) — surfaced, not invented |
| `receipts[].validity` | **NEW, conditional** | COMMS A7 — present **only if** backend asserts plan/validity; null otherwise; client never infers (claims discipline) |
| `csp.name_display` | **NEW** | COMMS A6 issuer line; W-3 (`{csp_name}` previously uncontracted); rides **SA-ENDPOINT-NEEDED-3** (§1.2) and **SA-ENDPOINT-NEEDED-1** (§1.3) |
| `ctas` | **NEW** | Journey §7 schema-drivable list: "CTA set (share / continue / done)"; server-flag CTA visibility house discipline (wallet INV-F6 precedent: absent, not disabled) |

**All of §1.2's new fields are SA-ENDPOINT-NEEDED-3** — the current backend returns none of them.

## 1.3 — `GET /recharge/confirmations/recent` (NEW — SA-ENDPOINT-NEEDED-1)

**Serves:** Journey E3 (re-entry to a recent acknowledgement; EC-2 recovery; same-day customer-asks-later). Nothing server-side re-exposes a completed confirm today (Journey J-BACKEND-RECENT). Consumed by: the bell deep-link landing (re-entry mode), M2 deep-link landing, and H-REENTRY-CLAIMS conditional rendering.

```json
{
  "recent": [
    {
      "confirm_batch_id": "rcb_…",
      "confirmed_at_display": "server-formatted — display form hard-bound per §1.2 confirmed_at_display (Amendment 1 CH-01: ≤16 cp · Hindi-rendered · quotable aloud)",
      "expires_at": "ISO — retrieval window end",
      "commission": null,
      "receipts": [ "— identical row shape to §1.2 receipts[] —" ],
      "csp": { "name_display": "server-formatted registered CSP name/firm — the accountable issuer (COMMS A6; Constitution accountable-node framing). Serves the {csp_name} placeholder of recharge.receipt.issuer. Server-authoritative registered form, never a client-side profile string." },
      "ctas": { "exit": { "variant": "HOME", "label_key": "recharge.success.cta.home" } }
    }
  ],
  "_meta": {
    "cardinality": "list — recency-bounded",
    "window_note": "retrieval window aligns with the bell item's 7-day read persistence (ATTENTION R-3, BSN §1.5) — the doctrinal window that scopes E3 to recent/same-day without inventing an expiry. Exact retention is the backend owner's within that ceiling.",
    "refresh_strategy": "on_demand (deep-link arrival)"
  }
}
```

- `commission` is **nullable by contract**: in re-entry mode the `commission-status` slot renders only when this block is present (Hierarchy re-entry delta; flag H-REENTRY-CLAIMS) — never client-inferred.
- Expired/unknown `confirm_batch_id` on arrival → route guard lands on `recharge_customer_list` (COMMS B1 safe-landing rule). See INV-C8.
- Per-row shared-status across sessions: **client-local persistence** (keyed `confirm_batch_id` × `recharge_ticket_id`), mirroring MEASUREMENT's `is_first_seen` local-store ruling. No server-side share tracking is drafted — no one serves it and share completion is unknowable to the platform anyway (MEASUREMENT share-completion truth).

## 1.4 — `POST /recharge/confirmations/{confirm_batch_id}/seen` (NEW — SA-ENDPOINT-NEEDED-2)

**Serves:** M2 cancel-on-seen + seen-latency distribution. An analytics event is not a cancellation signal (MEASUREMENT seen-ack transport contract) — this is the direct backend sink (b).

```json
Request:  { "seen_at": "ISO — client timestamp at first renewal-success render" }
Response: 204 (idempotent per confirm_batch_id; repeat calls are no-ops)
```

- Fired on first render of `renewal-success` per (`confirm_batch_id` × process), any `entry_source` — same trigger as the `recharge_success_viewed` event (MEASUREMENT §3), two sinks, one logical moment.
- Backend obligations riding this endpoint (same SA flag): T+5min unseen-check scheduler, single M2 send, cancel-on-seen, ≤2/day cap, 1h group-collapse, FCM TTL 1h (COMMS §1.1 M2 row + §2.1). The 5-minute grace constant is COMMS §2.2's; post-launch tuning is observational (MEASUREMENT R5).

## 1.5 — B1 bell item / M2 push payload (BSN conventions; wiring verification open)

Per BSN §1.1 (item shape) and §3.2 (FCM data message), as consumed by ATTENTION R-3 and COMMS B1/M2 rows:

```json
{
  "source_class": "TASK_EVENT",
  "event_type": "RECHARGE_CONFIRM_RECORDED",
  "attention_level": "2",
  "belief_break": "false",
  "title": "[SERVER-COMPOSED — BSN; value governed by §2.8: bell item renders recharge.bell.confirmRecorded.title, M2 push renders recharge.push.confirmRecorded.title — value owner copy-agent (sitting §11 T3.1/T3.3-A), fed to the backend composer]",
  "body": "[SERVER-COMPOSED — same, per-channel §2.8 .body keys]",
  "grouped_count": 1,
  "group_key": "per BSN §1.5 1h window",
  "deep_link": "recharge_success?confirm_batch_id={confirm_batch_id}"
}
```

- `event_type` naming fixed here (COMMS B1 row routes naming to spec-author): **`RECHARGE_CONFIRM_RECORDED`** — matches MEASUREMENT's `pn_type` expectation verbatim.
- `deep_link` target route **does not exist today** (COMMS CM-ROUTE): the route contract is drafted in VS_DRAFT §3 (`recharge_success` destination, arg `confirm_batch_id`, guard → list on expiry). Which push path is live for BSN data messages, and the handler for this `event_type`, is **code-truth's verification** (CM-ROUTE + ME-EVENT-TRUTH-1) — no funnel or behavior may be claimed on it until verified.
- B1/M2 `title`/`body` are server-composed strings, now **contract-registered in §2.8** (sitting §11 T3.3 Route A — supersedes this note's earlier exclusion): still not label-bundle keys — the value owner (copy-agent, CSP register, sitting §11 T3.1; CM-STRINGS **closed**) feeds the backend composer per COMMS §4 ownership wrinkle (a). Payload shape unchanged.

---

# SECTION 2 — Label Key Registry (contract layer — language-agnostic)

Column convention per wallet SC v1.2. **No value columns exist; any Devanagari value in this section is a defect.** Register hints carry register class only (surface type, formality, audience, tone constraints) — never term choices. Ruled terms bind through the glossary, not through hints: feature-area terms are **audience-scoped per Usage Rule 7** (CSP surfaces रिन्यूअल · customer surfaces रिचार्ज; GCP-2 LOCKED & APPLIED, R-A confirmed as drafted); the रसीद entry is **LOCKED** (`glossary.md` `Receipt | रसीद`, Aug 27 2026 — L-2 usage rule accepted, L-3 waived). The former stage-7 gate on artifact-term keys is **closed**.

Key naming extends the shipped `recharge.*` bundle convention (`recharge_labels_v1.0_hi_en.json`, VS v1.1 §9): dotted lowercase segments, camelCase leaves. Additions only; superseded keys are orphaned, never renamed (house pattern per VS v1.1 OQ-24).

## 2.1 — `renewal-success` screen keys (audience: CSP; value owner: copy-agent post-lock)

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.success.title` | Headline: the claim for the N confirmed customers is now recorded on Wiom's side — scoped strictly to what Wiom can attest; never portal-side success | `{count}` | screen-header; calm relief; factual; no celebration; no portal overclaim + **register floor: warm-neighbour class — warmth within register required, not optional; celebration register remains barred** (Amendment 1, W-1/W-14) | Hierarchy slot renewal-success.headline (H-4 scoping); Journey M-1 absorbed confirmation intent |
| `recharge.success.title.reentry` | Re-entry headline: same recorded-claim scope plus a recency anchor (when this set was recorded) | `{count}`, `{when}` | screen-header; calm; retrieval register (record being shown again, not news) | Hierarchy re-entry delta; §1.3 `confirmed_at_display` feeds `{when}` |
| `recharge.success.commission.recorded` | Commission line: amount and state exactly as the release response asserts — nothing more; no delivery-time promise | `{amount}` | inline trust-marker microcopy; factual; no promises beyond server assertion | Hierarchy commission-status (H-3, OQ-5 discipline); §1.2 `commission.label_key` selects it. Additional per-state keys are additions-only as backend commission states land (server picks via `label_key`) |
| `recharge.success.shareBenefit` | Benefit-before-ask: sending the receipt puts proof in the customer's hand and leaves a durable record in both chat threads | — | inline microcopy; warm; benefit-first; no pressure, no obligation framing + register floor: warm-neighbour class (as above) | Hierarchy share-benefit (H-5, EC-6) |
| `recharge.success.batchContext` | How many customers remain pending today | `{count}` | sticky-bar microcopy; neutral status; finish-line motivation without urgency + register floor: warm-neighbour class (as above) | Hierarchy batch-context; §1.2 `pending_count`. Renders **only when `pending_count ≥ 1`**; at `pending_count == 0` the slot is **absent** — the zero-case string never renders (PC gate Aug 31 2026, PC-COPY-3 (A)). Data-driven visibility, same class as INV-T2's absent-block ⇒ absent-slot |
| `recharge.success.cta.continue` | Exit CTA variant: continue the batch (customers remain) | — | descriptive CTA; forward; low-pressure | Hierarchy exit-action; §1.2 `ctas.exit` variant CONTINUE |
| `recharge.success.cta.done` | Exit CTA variant: batch finished, close to Home | — | descriptive CTA; closure; calm | same, variant DONE |
| `recharge.success.cta.home` | Exit CTA variant: re-entry mode, return Home | — | descriptive CTA; neutral | §1.3 `ctas.exit` variant HOME; Hierarchy re-entry delta |
| `recharge.receipt.label.amount` | Field label on the receipt unit: the cash amount the customer paid | — | card field label; sentence case; customer co-audience (Bharat-baseline, ~10s standalone read) | Hierarchy/COMPONENT receipt-card field stack; COMMS A4 (customer's amount — never commission) |
| `recharge.receipt.label.reference` | Field label: the system reference for this customer's recharge | — | card field label; sentence case; customer co-audience; proof register | Hierarchy receipt-reference (H-4 "right place"); CODE_TRUTH row 19 surfacing |
| `recharge.receipt.share.cta` | Per-unit action: send this customer's receipt over the habitual channel | — | short CTA (2–3 words); offer, never demand + register floor: warm-neighbour class (as above) | Hierarchy receipt-share-action (H-2/H-6); COMMS M1 |
| `recharge.receipt.shared.badge` | Short state mark on a shared unit: receipt has been sent | — | badge label (~2 words); completed-work register; passive | Hierarchy 4a receipt-share-status; COMPONENT badge half of "two keys, one slot" |
| `recharge.receipt.shared.meta` | When this unit's receipt was shared | `{when}` | meta microcopy; neutral timestamp register | same slot, meta half |
| `recharge.share.fallback.status` | The usual send route did not open — no blame, and explicitly not a money event: the claim is already recorded; carries the **explicit no-fault exculpation in words** (W-6 second key, folded as locked rule) | — | in-unit status; reassure-first; **must not read as money failure**; no blame | Hierarchy share-fallback-status; Journey §4 share-unavailable |
| `recharge.share.fallback.cta` | Hand over the same receipt another way (copy) | — | short CTA (2–3 words); plain mechanical | Hierarchy share-fallback-action; COMMS M1b clipboard decision (COMPONENT containers) |
| `recharge.success.commission.ledgerLocator` | Quiet locator: names the **place** where the recorded commission will appear (the earnings ledger) — a place, never a timing claim; link-not-duplicate per ATTENTION R-2 | — | inline meta microcopy; quiet; factual locator; no urgency, no promise register | W-12 (scorecard 18:58); ATTENTION R-2 (linking permitted, duplication barred); **DORMANT — activates only on hierarchy-agent's slot admission (SA-UPSTREAM-3)**; excluded from registry count, slot map, copy scope and build until then (Amendment 1 Bundle §F) |

## 2.2 — Artifact & share-text keys (audience: CUSTOMER, **one marked CSP-read exception**; value owner: **copy-agent (CUSTOMER register), under its sitting-confirmed surface-scoped contract extension — gate item 11**; the **W-10 wioms-way pass condition rides** every value before ship — COMMS §4)

These keys exist in the contract so the app can resolve the artifact and share text; their values are governed by the customer-audience receiver profile (PERSONA §4), outside copy-agent's CSP scope. The रसीद glossary entry is locked (Aug 27 2026); the former gate is closed.

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.receipt.title` | Artifact title naming the document type | — | document title; formal-proof register; customer audience | COMMS A1 / S1; term binding via locked glossary entry (`Receipt \| रसीद`, Aug 27 2026; compound audience-scoped per Usage Rule 7); artifact content contracted (A1/A6/A7 — Amendment 1 CH-12); on-screen placement per the Q4-ratified chrome layout (VS §4 row 4, CH-C3) |
| `recharge.receipt.issuer` | Issuer line: this CSP (name/firm) received the cash and it is recorded with Wiom | `{csp_name}` | document field; accountable-party register | COMMS A6 / S2; Constitution accountable-node framing cited there; placeholder source: §1.2/§1.3 `csp.name_display` (Amendment 1 CH-03); artifact content contracted (A1/A6/A7 — Amendment 1 CH-12); on-screen placement per the Q4-ratified chrome layout (VS §4 row 4, CH-C3) |
| `recharge.receipt.label.validity` | Conditional field label: plan/validity period | — | document field label; only when server asserts | COMMS A7 / S2; §1.2 `receipts[].validity` conditional; artifact content contracted (A1/A6/A7 — Amendment 1 CH-12); on-screen placement per the Q4-ratified chrome layout (VS §4 row 4, CH-C3) |
| `recharge.receipt.share.text1` | Share-text line 1: recharge recorded + customer name; **amount-free by rule** | `{customer_name}` | lock-screen-visible first line; ≤ ~35 Devanagari graphemes (COMMS T1 envelope); simple receiver-baseline register | COMMS T1 / S3; privacy rule §1.3.3 |
| `recharge.receipt.share.text2` | Share-text line 2: date + reference id | `{date}`, `{reference}` | one short line; factual | COMMS T2 / S4 |
| `recharge.receipt.share.text3` | Share-text line 3: keep this message — it is the proof; no CTA, no link | — | one short line; benefit-first; no CTA | COMMS T3 / S5 |
| `recharge.share.copied.toast` | Post-copy guidance: copied — send it to the customer | — | toast; single line; mechanical guidance — **audience exception: CSP-read in-app action feedback** (QA-8b); listed in this section for value-ownership continuity only | COMMS S7 (M1b); COMPONENT share-unavailable container row; shipped English toast explicitly NOT a precedent (COMMS M1b note) |

**M1a degraded text form** (amount folded in after line 1) is a composition rule over text1–text3 + `amount_collected_display`, not a fourth key — COMMS §1.1 M1a row governs; noted for build.

## 2.3 — Confirm decision sheet keys (audience: CSP; value owner: copy-agent post-lock)

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.confirm.sheet.title` | Name what is about to be committed and its scope — **scope only**: the confirm covers exactly the N listed customers whose collected cash is in hand. No commission/benefit clause here: commission truth lives in the commission-status trust-signal slot (PC-COPY-1 (A), PC gate Aug 31 2026; INV-T1 discipline). | `{count}` | sheet title; direct; stakes-aware but calm | Hierarchy confirm-headline (H-1). Envelope record: the A1 string of record sits at exactly **40/40** — zero headroom (LOG D-A1.8). Any future re-resolution inherits the 30–40 envelope with this consumption on record |
| `recharge.confirm.sheet.total` | Total-row label on the roster (n>1): sum of listed amounts | — | roster row label; neutral | Hierarchy confirm-roster ("total when n>1") |
| `recharge.confirm.sheet.consequence` | Finality stated in **positive frame**: what is confirmed becomes final, exactly as listed — full stakes carried with **zero negation required** (W-8a folded as locked rule); calm; **no threat or penalty framing** (retired-penalty history unchanged). | — | sheet body; calm; **no penalty vocabulary** (retired-penalty history — wioms-way-sensitive per Hierarchy) | Hierarchy confirm-consequence; VS v1.1 OQ-16 lineage |
| `recharge.confirm.sheet.commit` | Commit the claim for exactly the listed set | — | side-by-side CTA; decisive; ≤14 Hindi chars hard cap (COMPONENT) | Hierarchy confirm-commit-action |
| `recharge.confirm.sheet.cancel` | Step back with selections kept | — | side-by-side CTA; no-pressure escape; ≤14 Hindi chars | Hierarchy confirm-cancel-action; VS v1.1 T6 |

## 2.4 — Processing keys

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.processing.title` | The claim is being recorded — one continuous state over the whole chain | — | loading-dialog title; calm; present-progressive | Hierarchy processing-status; COMPONENT "one slot → two keys" mapping (declared to spec-author, made here) |
| `recharge.processing.body` | Expectation cue: what is happening and that waiting is normal — never reads as stuck; must carry the **positive keep-the-app-open cue, no duration claim** (W-8c/PC-3 folded as locked rule) | — | loading-dialog body; reassuring; no duration promises + register floor: warm-neighbour class (as above) | same; PERSONA §7 no-feedbackless-wait |

## 2.5 — Confirm-failed keys

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.fail.title` | The claim did not go through — direct, factual, zero user blame | — | sheet heading; factual; **no blame** | Hierarchy fail-headline (H-7) |
| `recharge.fail.safety` | Safety first, **attestable set only**: nothing was recorded, no double-claim risk, selections are kept — **lead with the intact fact** (positive frame, W-8b). Never attests the safety of money: in STANDARD_FLOW the app neither holds nor moves money (CODE_TRUTH row 1; W-13). | — | body paragraph, first in reading order; intact-facts reassurance — **never money-safety attestation**; + register floor: warm-neighbour class (CH-06) | Hierarchy fail-safety (EC-3) |
| `recharge.fail.cause` | Plain-language cause without blame — framed wide enough to cover "already confirmed by someone else" (EC-5) without accusing anyone; must carry the **explicit no-fault exculpation — said in words, not merely avoided** (W-6/PC-2 folded as locked rule, Amendment 1). | — | body paragraph; wide neutral framing; **one framing, no per-cause branching** (Hierarchy ruling) | Hierarchy fail-cause |
| `recharge.fail.cta.retry` | Retry the same claim with the preserved selection set | — | side-by-side CTA; ≤14 Hindi chars | Hierarchy fail-retry-action |
| `recharge.fail.cta.dismiss` | Return to the list without retrying (selections kept) | — | side-by-side CTA; ≤14 Hindi chars | Hierarchy fail-dismiss-action |
| `recharge.fail.help` | Reach a human about this money failure — last resort | — | tertiary text CTA (2–3 words); quiet | Hierarchy fail-help; **destination = the shipped feature/support surface** (PC gate item 12, Aug 31 2026 — truthful today; upgrade path = Escalation Policy Spec when it lands). SA-UPSTREAM-1 **closed at design level**; the concrete route is code-truth's pre-build verification (rides CD-STALE) |

## 2.6 — Confirm-unknown keys

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.unknown.title` | The outcome is not known yet and is being checked — **forbidden frame: failure vocabulary** (the confirm may have registered) | — | dialog title; checking register; explicitly not-failed | Hierarchy unknown-headline (H-7) |
| `recharge.unknown.safety` | Why not simply resubmit: the claim may already be recorded; checking first protects against confirming twice | — | dialog body; reason-before-ask; protective + register floor: warm-neighbour class (as above) | Hierarchy unknown-safety (EC-4) |
| `recharge.unknown.cta.recheck` | Check with the server now | — | stacked primary CTA; 2–3 words, descriptive 4–5 allowed (COMPONENT stacked-layout rationale) | Hierarchy unknown-recheck-action |
| `recharge.unknown.help` | Human path for the unresolved money state | — | tertiary text CTA (2–3 words); quiet | Hierarchy unknown-help; same resolved destination (gate item 12; code-truth verifies route pre-build) |

## 2.7 — Superseded keys (orphaned by Amendment 1 — never renamed, never deleted here)

`recharge.confirm.title`, `recharge.confirm.body`, `recharge.confirm.yes`, `recharge.confirm.cancel`, `recharge.processing`, `recharge.commission.title`, `recharge.commission.body`, `recharge.commission.pending`, `recharge.commission.cta.rechargeNow`, `recharge.commission.cta.otherTasks` — superseded by §2.3–§2.4 keys and the dialog retirement (Amendment A-1). They join the existing orphan list (VS v1.1 OQ-24) pending the same cleanup pass. The already-orphaned `recharge.released.*` keys stay orphaned — the new screen does **not** reuse them (their intents predate the रसीद job and the truth discipline).

## 2.8 — Message-surface keys (B1 bell / M2 push; audience: CSP; value owner: copy-agent under its v1.1 surface-scoped contract — sitting §11 T3.1/CONFIRM; W-10 wioms-way pass condition rides)

Minted per sitting §11 **T3.3 Route A**. These are **not label-bundle keys**: B1/M2 `title`/`body` are server-composed (BSN §1.1/§3.2) — the registry row governs the contract (key + intent + envelope + register class) and the resolved value is **fed to the backend composer** by the value owner (COMMS §4 ownership wrinkle (a)), never resolved from the app bundle. One §1.5 payload shape serves both channels; each channel renders its own key pair (bell item composition per BSN §1.1; FCM data-message composition per BSN §3.2).

**Term note (prose, not a hint):** CSP-audience surfaces — glossary **Usage Rule 7** applies (CSP-scope term). For the bell's grouped form, sitting §11 **T3.2** rules Usage Rule 7 **wins over the shipped BSN grouped-form convention** ("N रिचार्ज" shape, BSN §1.1) — the bell says रिन्यूअल; the shipped-side BSN copy-update rides the Builder-Mode backend brief + a term-audit row (T3.2's own routing). Term binding is the glossary's, never this column's.

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `recharge.push.confirmRecorded.title` | M2 unseen-success push title: the confirm is recorded — count carried when grouped; **never customer names, never amounts — lock-screen-visible surface** (COMMS S8 privacy rule) | `{count}` (= §1.5 `grouped_count`; grouped form only — single-event form must read without it) | push title, lock-screen-visible; calm record register; no congratulation, no urgency, no fear; count-agnostic composition | SC §1.5 BSN payload contract (`event_type RECHARGE_CONFIRM_RECORDED`, FCM data message BSN §3.2); COMMS §4 S8 + M2 row; sitting §11 T3.1 + T3.3-A |
| `recharge.push.confirmRecorded.body` | M2 push body: the रसीद-retrieval fact — ready to share whenever the CSP wants; a record, not a demand; **same lock-screen privacy constraint: no customer names, no amounts** | — | push body; calm record-keeping register; benefit-available framing without pressure; no congratulation, no urgency | same §1.5 contract; COMMS §4 S9 + M2 row ("no congratulation — Constitution §5; no urgency, no fear"); sitting §11 T3.1 + T3.3-A |
| `recharge.bell.confirmRecorded.title` | B1 bell item title: retrieval record of the recorded confirm — count interpolated when the 1h window groups events | `{count}` (= §1.5 `grouped_count`) | bell item title; retrieval-record register (record, not news); quiet; count-agnostic composition | SC §1.5 BSN payload contract (bell item shape BSN §1.1, 1h `group_key`, 7-day read persistence per ATTENTION R-3); COMMS §4 S10; sitting §11 T3.1 + **T3.2** + T3.3-A |
| `recharge.bell.confirmRecorded.body` | B1 bell item body: what tapping retrieves — the recorded set's रसीद via the §1.5 `deep_link` (re-entry mode); routing register, no claim beyond the record | — | bell item body; routing/retrieval register; quiet; no urgency | same §1.5 contract + COMMS §4 S10 ("same intent family as S8/S9, record register"); sitting §11 T3.1 + T3.3-A |

**Envelopes (channel limits, carried verbatim from COMMS §4 — hard limits for the value owner):** S8 title ≤ ~30 Devanagari graphemes, collapsed-safe · S9 body ≤ ~45 Devanagari graphemes, collapsed-safe · S10 title/body per the BSN §1.1 item-shape envelope with grouped-count interpolation (no numeric bound exists in BSN to cite — none invented; the item shape governs).

**Behavior unchanged:** send discipline, caps, TTL, cancel-on-seen and grouping stay exactly BA-EV.1/BA-EV.2 + INV-A1 — this section adds string contracts, zero behavior.

**Key-count cross-check:** 15 (§2.1) + 7 (§2.2) + 5 (§2.3) + 2 (§2.4) + 6 (§2.5) + 4 (§2.6) + 4 (§2.8) = **43 keys**, every one traced to a Hierarchy slot, a COMMS artifact slot, or a COMMS message slot (S8–S10) in `SLOT_KEY_MAP.md`. No orphans minted. (§2.7 lists superseded keys, outside the count; the §F ledgerLocator stays dormant and uncounted.)

---

# SECTION 3 — Invariants

## 3.1 — Truth discipline (closes shipped OQ-5 / G1–G5 class)

| ID | Invariant | Source |
|---|---|---|
| **INV-T1** | No success claim of any kind renders before the release call has succeeded. The terminal surface (`renewal-success`) is reachable only from release success (or §1.3 re-entry to a recorded confirm). | Journey M-1; VS v1.1 OQ-5; Amendment A-1 |
| **INV-T2** | The commission line renders exactly and only the server-returned `commission` block fields; if the block is absent (re-entry without it), the slot is absent. No client-side promise, estimate, or delivery-time claim can exist because no field carries one. | Hierarchy H-3; §1.2/§1.3; H-REENTRY-CLAIMS |
| **INV-T3** | The रसीद artifact and share text assert only past-tense facts: cash received, claim recorded, when, under what reference. Never portal-side success, never continuity promises, never commission. This is what makes the artifact's no-expiry rule true. | COMMS §1.3.1 claims discipline + §1.3.4; Hierarchy H-4 |
| **INV-T4** | Amount privacy: the customer-paid amount appears on the artifact image and on-screen card only — never in share text line 1 (lock-screen line). Commission never appears on any customer-facing surface. M1a degraded text knowingly excepts the amount rule (COMMS deliberate exception), never the commission rule. | COMMS §1.3.3, A4 hard rule |

## 3.2 — Rendering & schema discipline

| ID | Invariant | Source |
|---|---|---|
| **INV-R1** | `renewal-success` renders entirely from the in-hand §1.2 payload (or the §1.3 payload on re-entry). No fresh network fetch may gate the screen. It therefore owns no loading and no error state. | Journey §4 structural requirement |
| **INV-R2** | CTA visibility is server-flagged: the share and exit CTAs render from `ctas.*` blocks; absent block ⇒ absent CTA (absent, not disabled). The exit variant (`CONTINUE`/`DONE`/`HOME`) is server-decided; the client never derives it. | Journey §7 schema-drivable list; wallet INV-F6 house precedent |
| **INV-R3** | Every visible string resolves through a §2 key or a server-composed field; zero hardcoded strings; all tokens by name (VS_DRAFT §0 carries the build-side declaration). | VS v1.1 §0 discipline; docs/CLAUDE.md rules |
| **INV-R4** | The three client-side mechanisms — share-intent launch/fallback, E1/E2 resume-vs-cold-start handling, timeout classification (failed vs unknown) — are platform plumbing only: none decides *what* is shown, only how the platform executes a server-declared action. No further client branching is added. | Journey §7 J-CLIENT-LOGIC (declared, bounded) |
| **INV-R5** | Unit order on `renewal-success` and roster order are server order; no client sort, no reshuffle on share. | Hierarchy no-reshuffle rule; VS v1.1 R-02 |

## 3.3 — Contract integrity

| ID | Invariant | Source |
|---|---|---|
| **INV-C1** | `confirm_batch_id` is issued by the release response and echoed verbatim on: the seen-ack call, the B1/M2 `deep_link`, the §1.3 recent set, and every analytics event that carries it. One id, one confirm decision. | ME-DENOMINATOR-1; COMMS B1/M2 |
| **INV-C2** | `receipts[]` enumerates exactly the confirmed set of the release call — the client never reconstructs receipt rows from its selection state. | §1.2; Journey §4 (renders from payload) |
| **INV-C3** | `reference_display` is rendered verbatim, never truncated, abbreviated, or ellipsized, on-screen and on the artifact. | Hierarchy receipt-reference hard rule |
| **INV-C4** | The confirm chain is idempotent per `idempotency_key`: a retry of the same confirm decision can never double-claim. Without this, confirm-unknown's retry edge is unsafe. | Journey EC-4 / J-IDEMPOTENT; wallet INV-I2 precedent |
| **INV-C5** | `pending_count` is server-returned on the release response; the shipped frozen client derivation (VS v1.1 §7.6) is retired by Amendment A-3. | §1.2; Journey §7 |
| **INV-C6** | Selections survive `confirm-failed` (retry is one tap) and survive cancel from the confirm sheet. They do not survive process death (Journey EC-1 — recovery is re-selection; restoration would need contract-level selection memory, open as H-RESELECT). | Journey EC-3; Hierarchy H-RESELECT; Amendment A-2 |
| **INV-C7** | The seen-ack (§1.4) is a direct API call, not an analytics event; M2 scheduling/cancel keys off it alone. | MEASUREMENT seen-ack transport contract |
| **INV-C8** | Any deep-link arrival with an expired/unknown `confirm_batch_id` lands on `recharge_customer_list`, never a dead screen. | COMMS B1 expiry rule |
| **INV-C9** | Backend cannot express partial success (VS v1.1 G6); this contract stays all-or-nothing and models no partial state. If a partial shape ever ships, the state space reopens upstream first. | Journey J-PARTIAL |

## 3.4 — Attention & comms discipline

| ID | Invariant | Source |
|---|---|---|
| **INV-A1** | The success moment fires zero interrupting surfaces: no banner, no CT in-app, no bell interrupt, no push-at-success. The only out-of-flow surfaces are the B1 bell record (always) and the M2 silent 2a push (unseen-success only, T+5, ≤1/event, ≤2/day, TTL 1h, cancel-on-seen). | ATTENTION R-2/R-3; COMMS §2.1 |
| **INV-A2** | confirm-failed / confirm-unknown escalate to no attention surface; the standing Level-3 batch card is the recovery truth. | ATTENTION R-4 |
| **INV-A3** | The post-copy toast is component-owned action feedback, not an attention surface (attention-agent to confirm roster reading — carried flag U-6). | COMPONENT containers; ATTENTION surface roster |

---

# SECTION 4 — Behavioral Assertions

Format per wallet SC §4 (condensed to draft weight). Every assertion traces to an upstream file; none is invented.

## 4.1 — Per-state assertions

```
State: renewal-success · success (unshared)
Intent: absorb the confirmation moment (M-1) AND put a shareable रसीद in the customer's hand (H-2).
Expected: renders from the in-hand §1.2 payload (INV-R1); for n=1, headline, commission line,
  benefit line, first receipt unit, its share CTA and the exit CTA are all reachable without
  scrolling (Hierarchy above-fold set; H-6 doorstep path). Confirmation motif plays once on
  arrival, never gating content (MOTION S-1); no celebration (A6.4).
Failure signals: CSP exits without sharing and the benefit was not legible (EC-6 → share-benefit
  slot); CSP reads a portal-success claim that was never made (H-4 violation = defect).
Acceptance: given release success with n receipts, screen renders n units with reference ids
  verbatim (INV-C3) and share launches per unit (MEASUREMENT F6 event fires). Binary.
```

```
State: renewal-success · success (per-customer shared)
Expected: shared unit gains badge + timestamp meta above its share action; action demotes to
  re-send; unit keeps position (INV-R5); re-share always allowed (idempotent artifact —
  COMMS M1 re-share rule; is_reshare property keeps S1 clean).
```

```
State: renewal-success · share-unavailable (scoped to the failed unit)
Expected: status-then-action substitution inside the unit; framing is not-a-money-event
  (recharge.share.fallback.status intent); fallback = clipboard copy of the composed text form
  (COMMS M1b, COMPONENT decision); post-copy toast (recharge.share.copied.toast) auto-dismisses.
  Never a dead end (Journey §4). recharge_receipt_shared fires with share_channel=copy.
```

```
State: renewal-success · artifact-degraded (partial)
Expected: identical hierarchy, zero visual delta (Hierarchy ruling; MOTION N-9); share intent
  drops the image and sends the text form (COMMS M1a ladder). share_form=text_only in events.
```

```
State: renewal-success · re-entry mode
Expected: renders from §1.3; commission slot only if block present (INV-T2); batch-context
  absent; exit = HOME variant only; no success motif on arrival (MOTION N-5 — record, not news).
```

```
State: recharge-customer-list · confirm decision
Expected: modal sheet; roster shows every selected identity + amount (+ total when n>1) before
  the irreversible commit (fear #4 discharge); every dismiss affordance (CTA/handle/scrim/back)
  is the single cancel edge, selections kept (VS v1.1 T6; MOTION T7).
```

```
State: recharge-customer-list · processing
Expected: one continuous non-cancellable state over the whole chain (M-1); zero CTAs; back is
  uninterruptible (MOTION T24 no-motion, no edge). Exactly one terminal event follows
  (recharge_completed | recharge_confirm_failed | recharge_confirm_unknown — MEASUREMENT S3 hygiene).
```

```
State: recharge-customer-list · confirm-failed
Expected: order = what happened → **intact-facts safety (attestable set, W-13)** → cause → retry/dismiss (+ quiet help);
  selections preserved (INV-C6); retry re-fires with attempt_number+1 and the SAME
  idempotency_key (INV-C4). EC-5 (someone else confirmed) resolves through the same wide
  no-blame cause framing + reload truth.
```

```
State: recharge-customer-list · confirm-unknown
Expected: checking frame, never failure vocabulary (H-7); no dismiss edge exists — recheck or
  help only; **system back mirrors the recheck action** (wiom-dialog §3 back-parity: back routes
  to the dismissless dialog's primary onClick — the alternative U-4 itself names; RATIFIED at
  sitting §11, Q2). No new edge is created: back fires exactly what the recheck CTA fires;
  recheck reloads truth: rows gone ⇒ registered ⇒ रसीद reachable via E3/B1; rows present ⇒
  retry is safe because of INV-C4.
```

## 4.2 — §0E behavioral-constraint assertions (converted 1:1 from MODULE_TEMPLATE_DRAFT §0E, wallet Template v1.5 conversion rule)

| ID | From §0E row | Assertion (MUST) | Backed by |
|---|---|---|---|
| **BA-0E.1** | Portal-truth doubt | The headline and artifact claim only the Wiom-side record; the reference id is surfaced verbatim as the "went to the right place" anchor. No surface ever attests portal-side success. | INV-T3, INV-C3; keys `recharge.success.title`, `recharge.receipt.label.reference` |
| **BA-0E.2** | Proof void | Every confirmed customer gets a self-sufficient, shareable रसीद unit readable at customer baseline in ~10s; the text form is always available regardless of artifact richness. | §1.2 receipts[]; COMMS M1/M1a; artifact-degraded assertion |
| **BA-0E.3** | Commission distrust | The commission line renders only post-release, only server-asserted fields. The shipped pre-release promise is unexpressable in this contract. | INV-T1, INV-T2 |
| **BA-0E.4** | Irreversibility dread | Nothing irreversible can happen before the CSP has seen exactly who and how much (roster + total + consequence line precede commit); unknown outcomes never prompt blind resubmission (recheck-first + idempotency). | confirm decision assertion; INV-C4; keys §2.3/§2.6 |
| **BA-0E.5** | Later-dispute exposure | A completed share is a durable two-sided record; the artifact's past-tense facts survive any later dispute (no perishable claim rides it); recent retrieval exists for the interrupted case (E3). | INV-T3; COMMS §1.3.4; §1.3 endpoint |
| **BA-0E.6** | Performing competence | n=1 path is glance → share → continue entirely above the fold; the success motif never delays content; processing always shows feedback. | Hierarchy H-6; MOTION S-1/S-5; PERSONA §7 |

## 4.3 — Event & action assertions

| ID | Event / action | Assertion | Trace |
|---|---|---|---|
| **BA-EV.1** | Release success (every confirm event) | B1 bell item enters with `event_type RECHARGE_CONFIRM_RECORDED`, 1h grouping, 7-day read persistence, deep_link per §1.5. Bell is mock/debug-only today (AT-NOTE-2) — placement authority, not shipability. | ATTENTION R-3; COMMS B1 |
| **BA-EV.2** | Unseen success at T+5 | Exactly one M2 silent (2a) push per confirm event, grouped within 1h windows, ≤2/day, TTL 1h; cancelled by seen-ack; notification cleared on later render. | COMMS M2 + §2.1; §1.4 |
| **BA-EV.3** | First `renewal-success` render | Seen-ack fires to both sinks: `recharge_success_viewed` (tracker) + POST §1.4 (backend), once per (`confirm_batch_id` × process), whatever the implementation (route or state-swap — MEASUREMENT F5 warning). | MEASUREMENT §3; INV-C7 |
| **BA-EV.4** | Share tap (per unit) | Share intent launches with image+text (M1) or text (M1a/M1b ladder); `recharge_receipt_shared` fires with per-row `execution_id`/`connection_id`. Dashboards read it as "share initiated," never "receipt delivered" (platform truth limit — binding). | COMMS §1.2; MEASUREMENT share-completion truth |
| **BA-EV.5** | UI success vs server truth | UI success is never authoritative: after any recheck/reload, server truth wins the list; absent rows = registered = route to रसीद, with no removal animation (MOTION N-7). | wallet §4.9 universal assertion precedent; Journey EC-4/EC-5 |

---

# Open flags (this draft)

| Flag | What | Routed to |
|---|---|---|
| **SA-ENDPOINT-NEEDED-1** | §1.3 recent-acknowledgements endpoint — nothing exists server-side (J-BACKEND-RECENT). E3, bell/M2 landing, and re-entry mode all gate on it. | Backend owner via orchestrator |
| **SA-ENDPOINT-NEEDED-2** | §1.4 seen-ack endpoint + T+5 scheduler + cancel semantics (ME-SEEN-ACK-TRANSPORT / CM-SEEN-ACK). | Backend owner via orchestrator |
| **SA-ENDPOINT-NEEDED-3** | §1.2 release response extension: `confirm_batch_id`, `receipts[]` enumeration, `commission` block, `pending_count`, `ctas`, `confirmed_at*`. Today's response is `amount, status, message` only. | Backend owner via orchestrator |
| **SA-ENDPOINT-NEEDED-4** | Chain semantics: auto-chain vs merged endpoint (J-CALC-RELEASE-MERGE) + `idempotency_key` support (J-IDEMPOTENT). Feasibility side: code-truth. | Backend owner + code-truth-agent |
| **SA-UPSTREAM-1** | `recharge.fail.help` / `recharge.unknown.help` destinations: keys minted (J-ESCALATION-TARGET / H-HELP-DEST / AT-GAP-2). Status: **CLOSED at design level** (gate item 12) — residual: code-truth route verification pre-build (CD-STALE rider). | Orchestrator |
| **SA-UPSTREAM-2** | Status: **NARROWED (Amendment 1)** — artifact **content** decided (W-3-ruled A1–A7 set + content parity, any mechanism). **RATIFIED with lane concurrence recorded (sitting §11 Q4):** the chrome-vs-card branch and concrete placement, with hierarchy + ui-elements + comms concurrence recorded. Still open inside this flag: chrome **realization** (component/tokens/layout — ui-elements-agent) and the render **mechanism** (CM-ARTIFACT-MECH client-render vs backend URL — code-truth/backend). | Orchestrator → hierarchy-agent + ui-elements-agent + comms-agent |
| **SA-IDENTITY-BOUND** | §1.1 roster identity single-line bound — server display-safe name vs DS variant ask (COMPONENT hand-off routing). | Backend owner; ds-steward awareness (GAP-3-adjacent) |
| **SA-COPY-OWNER** | §2.2 keys: the on-screen receipt card doubles as the customer-read artifact — value ownership sits with the CM-STRINGS human copy owner (customer audience), not copy-agent, while the key contract lives here. Humans confirm the split at lock. | Human lock; orchestrator (pairs with CM-STRINGS) |
| Carried open (not mine to close) | CM-ROUTE / ME-EVENT-TRUTH-1 (push-path + handler verification), U-4 (confirm-unknown back dead-key), U-6 (toast roster reading), H-RESELECT, J-PARTIAL, CD-STALE (re-verify all file:line anchors before build). | Per source specs' routing |

---

*End SC_DRAFT — renewal-success-share — LOCKED v1.1 lineage (line-1 stamp governs). Consumed by copy-agent alongside VS + Module Template + SLOT_KEY_MAP.*

---

**Amendment 1 applied (Aug 31 2026):** SoT Amendment Bundle 1 (`SOT_AMENDMENT_BUNDLE_1_DRAFT.md`) applied in place by the operator per the lock sitting record (`DESIGN_RUN_PLAN.md` §11) — v1.0 → v1.1. Diffs landed in this file: CH-01 (three occurrences + field-authority append), CH-02, CH-03, CH-04, CH-05, CH-06, CH-07, CH-08, CH-09, CH-10, CH-11 (Q2 RATIFIED), CH-12 (Q4 RATIFIED, concurrences recorded), CH-13 **Branch A** (copy-agent scope amendment CONFIRMED same sitting), CH-14, CH-15, Bundle §F dormant block. Q1 = FORM-only (option b): `shared.meta` keeps the client-local share moment; its §2.1 intent was deliberately NOT amended to confirm-time; the formatter question rides the gate-item-13 backend brief. Q3 CONFIRMED (Constitution owner) — recorded in MODULE_TEMPLATE §0E. Prior line-1 stamp: LOCKED v1.0, Ashish Agrawal, Aug 27 2026 (A-5 supersession confirmed in the same lock).

**Rider 1 applied (Aug 31 2026):** `SOT_AMENDMENT_RIDER_1_DRAFT.md` applied in place by the operator on the pre-authorization (sitting §11 T3.3 Route A) — v1.1 → v1.2; diffs landed: R-01 (new §2.8, 4 message-surface keys), R-02 (§1.5 annotations reconciled), R-03 (key count 39 → 43). Prior line-1 stamp: LOCKED v1.1, Aug 31 2026.
