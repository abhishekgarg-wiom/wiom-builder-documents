# BUILDER-MODE BACKEND BRIEF — Renewal Success & Share (recharge module)

**Audience:** Builder-Mode September cohort, backend stream. Written to be read with ZERO context on the design run — everything you need to build is in this file; source pointers are for verification only.
**Scope:** Four backend asks (flag IDs SA-ENDPOINT-NEEDED-1..4) + one bound format deliverable (`confirmed_at_display`).
**Contract authority:** `SC_DRAFT.md` — **LOCKED v1.0 by Ashish Agrawal, Aug 27 2026** (filename keeps `_DRAFT` by run convention). All request/response shapes below are quoted from its Section 1 verbatim.
**Code evidence authority:** `CODE_TRUTH_REPORT.md` (stage-0 probe of the `wiom-csp-app-jul28` local copy, Aug 27 2026). ⚠ CD-STALE: re-verify file:line anchors against current main before building — the probe copy is ~1 month behind.

---

## Problem context (5 lines)

1. Wiom CSP partners (local cable/internet operators) confirm cash-collected customer renewals in the CSP Android app ("STANDARD_FLOW" manual recharge); one confirm tap releases the partner's commission on the backend.
2. Today the flow ends in a transient dialog with a bare payload — the release response is `amount, status, message` only — so there is no receipt artifact, no batch reference, and no way to ever re-open a completed confirmation.
3. The completed design run **renewal-success-share** replaces that dialog with a `renewal-success` screen: per-customer रसीद (receipt) cards the CSP shares to the customer over WhatsApp, plus re-entry via bell/push when the app died before the CSP saw the success.
4. The screen renders **entirely from the release response** (no follow-up fetch may gate it), so the design is build-blocked on four backend asks: a richer release-terminal payload, idempotent confirm semantics, a recent-confirmations endpoint, and a seen-acknowledgement call with a T+5 unseen-push scheduler.
5. Two already-resolved Hindi app strings and the entire analytics funnel for this feature also hang on these contracts — the "Why" subsection of each ask names exactly what is riding on it.

---

## Vocabulary (read once)

| Term | Meaning |
|---|---|
| CSP | Wiom's channel partner (the app user). Collects cash from customers, confirms in-app to claim commission. |
| STANDARD_FLOW | The manual recharge flow (vs `AUTO_RECHARGE_FLOW` portal automation). All four asks concern STANDARD_FLOW only. |
| Confirm decision | One tap on the confirm sheet committing N selected customers → one backend chain (calculate + release commission) → one terminal outcome. |
| `confirm_batch_id` | NEW server-issued id, one per confirm decision. The join key for everything: seen-ack, push scheduler, deep links, recent set, analytics. |
| रसीद (receipt) | The per-customer acknowledgement artifact (on-screen card + WhatsApp share) this run introduces. |
| E3 | Journey entry point: re-entry to a recent acknowledgement (app died mid-flow, or customer asks later the same day/week). |
| B1 / M2 | B1 = the always-written bell (notification center) record of a confirm. M2 = the single silent recovery push sent at T+5min only if the success screen was never seen. |
| BSN | Backend Support Notifications — the existing server-composed bell-item + FCM data-message conventions (`docs/BACKEND_SUPPORT_NOTIFICATIONS.md`). |
| INV-xx | Locked invariants from SC_DRAFT §3 (cited inline where they bind an acceptance criterion). |
| VS v1.1 | `ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` — the shipped recharge spec this run amends; §8.x = today's wire shapes. |

House conventions that bind every shape below (SC_DRAFT §0):

- **Server formats, client renders.** Money/date display surfaces carry server-formatted `*_display` strings plus raw `*_paise` int64; the app never re-formats. (This deliberately retires the shipped client-side `"%.0f".format(amount)`.)
- **Absent, not disabled.** CTA visibility is server-flagged via `ctas.*` blocks; an absent block means the CTA does not render.
- **Keys, not strings.** `label_key` fields select entries from the app's label bundle; the backend never sends display copy in them.

---

## ASK 1 — Release-response extension (flag SA-ENDPOINT-NEEDED-3 · ledger row 67)

### What exists today

- The manual confirm chain is two calls, `calculateCommission` + `releaseCommission` — `feature/recharge/.../RechargeApiService.kt:13-26` (CODE_TRUTH row 11).
- The release response today is **`amount, status, message` only** (VS v1.1 §8.5); success sentinel is `status == 0`. The app's success event fires on `release.isSuccess` — `RechargeViewModel.kt:178` (MEASUREMENT_SPEC §3).
- `rechargeTicketId` and `rechargeReferenceId` **already exist in the data-layer DTOs but are never surfaced** to any screen — `RechargeAutomationResponses.kt:20-191`; greps for receipt/transactionId/invoice/pdf found no rendering anywhere (CODE_TRUTH row 19). Ask 1 *surfaces* these fields; it invents no new identity field.
- The remaining-pending count today is a frozen **client-side derivation** `total − selected` (VS v1.1 §7.6) — retired by this contract (INV-C5).

### Requested contract (SC_DRAFT §1.2 — response of whichever endpoint terminates the chain)

```json
{
  "amount": 0.0,
  "status": 0,
  "message": "",

  "confirm_batch_id": "rcb_…",
  "confirmed_at": "2026-08-27T11:42:00+05:30",
  "confirmed_at_display": "server-formatted date-time string",
  "pending_count": 2,

  "commission": {
    "amount_display": "server-formatted currency string",
    "amount_paise": 0,
    "label_key": "recharge.success.commission.recorded",
    "tone": "positive",
    "_meta": {
      "tone_enum_values": ["positive", "neutral"],
      "note": "tone drives glyph family only. label_key must be a §2-registered key — claim availability per state is server-decided."
    }
  },

  "receipts": [
    {
      "recharge_ticket_id": 0,
      "reference_display": "verbatim reference string — rendered untruncated (INV-C3)",
      "connection_id": "customer-side key, no PII (measurement contract, EventProps.CONNECTION_ID)",
      "customer_name": "as registered (COMMS A2)",
      "amount_collected_display": "server-formatted — the cash the customer paid (plan price, COMMS A4)",
      "amount_collected_paise": 0,
      "confirmed_at_display": "server-formatted",
      "validity": null
    }
  ],

  "ctas": {
    "share": { "available": true, "label_key": "recharge.receipt.share.cta" },
    "exit":  { "variant": "CONTINUE", "label_key": "recharge.success.cta.continue",
               "_meta": { "variant_enum_values": ["CONTINUE", "DONE"],
                          "note": "server-decided; client never derives the variant (INV-C6)" } }
  },

  "_meta": {
    "cardinality": "single per confirm decision",
    "refresh_strategy": "none — renewal-success renders from this in-hand payload; no follow-up fetch may gate the screen (INV-R1)"
  }
}
```

`amount`/`status`/`message` are retained unchanged for wire compatibility. Everything else is new — the current backend returns none of it. `receipts[].recharge_ticket_id` and `reference_display` are the two *surfaced* existing DTO fields.

### NEW deliverable inside this ask — the `confirmed_at_display` format contract

Ruled at the PC gate (DESIGN_RUN_PLAN §10 item 2, Ashish Agrawal, Aug 31 2026): **bind fully** —

- **≤16 characters** total,
- **Hindi-rendered** (Devanagari date/time form, not an English locale string),
- **quotable aloud** — a CSP must be able to read it to a customer over a doorstep conversation as one natural phrase (short absolute form: date + time).

This is a **backend-implemented format**: the app renders the string verbatim and never re-formats (house `*_display` rule). The identical format serves `confirmed_at_display` in this response, in every `receipts[]` row, and in the Ask 3 recent-set rows. Two already-resolved Hindi strings (`recharge.success.title.reentry`, `recharge.receipt.shared.meta`) are **build-blocked** until this format exists, because their `{when}` placeholder budget was sized to it (≤16, ledger row 99 / copy LOG condition 1).

### Why (what rides on it)

- **Analytics joins are undefinable without `confirm_batch_id`** (measurement flag ME-DENOMINATOR-1): cross-session funnels (re-entry shares counting toward the primary proof-in-hand metric S1), the M2 scheduler key, and the seen-latency distribution all key on it. It must be echoed verbatim on the seen-ack call, the B1/M2 push `deep_link`, the recent set, and every analytics event that carries it — one id, one confirm decision (INV-C1).
- **`receipts[]` per-row enumeration** is what makes the रसीद list and the per-row share event possible: `recharge_receipt_shared` carries `execution_id = rechargeTicketId` and `connection_id` per shared row (MEASUREMENT_SPEC §3).
- **`pending_count`** feeds the batch-context bar and the server-decided exit variant, retiring the shipped client derivation (INV-C5).
- **INV-R1:** the success screen owns no loading and no error state because it renders from this in-hand payload — there is no fallback fetch to hide a thin response behind.

### Acceptance criteria

1. Release-terminal response carries every §1.2 field; `amount`/`status`/`message` semantics unchanged (`status == 0` still the success sentinel).
2. `confirm_batch_id` is unique per confirm decision and byte-identical everywhere it is echoed (seen-ack path param, push `deep_link`, recent set, analytics).
3. `receipts[]` enumerates **exactly** the confirmed set of that release call — never fewer, never merged across calls (INV-C2). Each row's `reference_display` is display-safe and rendered verbatim without truncation (INV-C3).
4. All money fields ship as `*_display` (server-formatted) + `*_paise` (int64); no client formatting is required or possible.
5. `confirmed_at_display` meets the bound format: ≤16 chars, Devanagari-rendered, reads aloud as one natural phrase; identical format across §1.2 and §1.3 surfaces.
6. `receipts[].validity` is present **only** when the backend asserts plan/validity; `null` otherwise (the client never infers).
7. `ctas.exit.variant` is server-decided (`CONTINUE` when `pending_count > 0`, `DONE` when 0 — decision logic lives server-side); absent `ctas.share` block ⇒ no share CTA renders.
8. `commission.label_key` values come only from the SC §2 key registry; `tone` only from `{positive, neutral}`.

---

## ASK 2 — Confirm-chain semantics + `idempotency_key` (flag SA-ENDPOINT-NEEDED-4 · ledger row 68)

### What exists today

- Two sequential calls with a **user tap between them** (the shipped `CommissionCalculated` dialog): `calculateCommission` then `releaseCommission` — `RechargeApiService.kt:13-26` (CODE_TRUTH row 11).
- No idempotency mechanism exists on either call; a retry after a lost response risks a double commission claim.

### Requested contract (SC_DRAFT §1.2 — request extension, whichever endpoint terminates the chain)

```json
{
  "items": [ { "nasId": 0, "fdmId": 0, "rechargeTicketId": 0 } ],
  "idempotency_key": "uuid — client-generated once per confirm decision, reused verbatim on every retry of that decision"
}
```

- `items[]` — existing `RechargeCommissionItem` shape (VS v1.1 §8.6), unchanged.
- `idempotency_key` — NEW, required.

**Chain-shape decision (yours to make):** the design requires one confirm tap → one continuous `processing` state → terminal outcome, with **no user tap between calculate and release**. Whether you (a) auto-chain release after calculate server-side or (b) merge the two calls into one endpoint is the backend owner's decision (VS v1.1 OQ-5 option b; journey flag J-CALC-RELEASE-MERGE). Either way, the Ask 1 response is the contract of the *terminal* payload. Record the decision — the app's timeout classifier and code-truth verification depend on knowing which shape shipped.

### Why (what rides on it)

- The design's two recovery states are only safe under idempotency (INV-C4): retry from `confirm-failed` re-fires with the **same** `idempotency_key`, and `confirm-unknown` (response lost) offers recheck-then-retry — a retry of the same decision must be exactly-once server-side or the CSP can double-claim. Precedent: wallet SC INV-I2.
- **Copy dependency — state this to whoever answers the ask (copy LOG condition 3, verbatim obligation):** the shipped string `recharge.unknown.safety` — *"हो सकता है यह पहले ही दर्ज हो चुका हो — चेक करने से दो बार कन्फर्म नहीं होगा"* — promises the CSP that rechecking cannot cause a double confirm. **That reassurance is true only while idempotency holds. If the backend declines the `idempotency_key`, this string must go back through a copy re-resolution run before build** — it cannot ship as-is over a non-idempotent chain.
- The contract stays all-or-nothing: the backend cannot express partial success (VS v1.1 G6) and this run models no partial state (INV-C9). If a partial shape ever ships, the design state space reopens upstream first — flag it, don't improvise.

### Acceptance criteria

1. Same `idempotency_key` + same decision ⇒ at most one commission release, ever; replays return the original terminal payload including the **same** `confirm_batch_id`.
2. Keys are scoped per confirm decision; a new decision (new selection commit) uses a new key and produces a new `confirm_batch_id`.
3. Chain shape decided and documented (merge vs auto-chain); no client-visible intermediate step exists between confirm submit and terminal outcome.
4. No partial-success response shape is introduced.
5. If idempotency is **declined**: the decline is routed back to the design run (operator) so the `recharge.unknown.safety` re-resolution is triggered — this is a named ship dependency, not a silent trade-off.

---

## ASK 3 — Recent-confirmations endpoint (flag SA-ENDPOINT-NEEDED-1 · ledger row 65)

### What exists today

**Nothing.** No server surface re-exposes a completed confirm (journey flag J-BACKEND-RECENT). No acknowledgement/receipt artifact exists anywhere in the app; no transaction id is rendered on any success surface (CODE_TRUTH row 19 — greps for receipt/transactionId/txn/invoice/pdf found only NetBox confirm-receipt, a different concept). Once today's success dialog is dismissed, the confirmation is unrecoverable.

### Requested contract (SC_DRAFT §1.3 — `GET /recharge/confirmations/recent`, NEW)

```json
{
  "recent": [
    {
      "confirm_batch_id": "rcb_…",
      "confirmed_at_display": "server-formatted",
      "expires_at": "ISO — retrieval window end",
      "commission": null,
      "receipts": [ "— identical row shape to §1.2 receipts[] —" ],
      "ctas": { "exit": { "variant": "HOME", "label_key": "recharge.success.cta.home" } }
    }
  ],
  "_meta": {
    "cardinality": "list — recency-bounded",
    "window_note": "retrieval window aligns with the bell item's 7-day read persistence (ATTENTION R-3, BSN §1.5). Exact retention is the backend owner's within that ceiling.",
    "refresh_strategy": "on_demand (deep-link arrival)"
  }
}
```

- `commission` is **nullable by contract**: in re-entry mode the commission slot renders only when the block is present — never client-inferred (INV-T2).
- Per-row shared-status is client-local persistence (keyed `confirm_batch_id` × `recharge_ticket_id`); **no server-side share tracking is asked for** — share completion is unknowable to the platform anyway (Android share intents have no result callback).

### Why (what rides on it)

- **Journey E3 — the whole re-entry leg:** app killed during processing, or the customer comes back later the same day asking for proof. Consumers: the bell (B1) deep-link landing, the M2 push deep-link landing, and the recent-affordance entry. All three land on `renewal-success` in re-entry mode rendered from this payload.
- **Recovery metric S2** (success-seen rate, target ≥95% direct and unseen-after-24h ≤2%) is only achievable because B1/M2 re-entry exists — and re-entry needs this endpoint to have something to render.
- The client currently dedupes first-seen with a **local store "until backend recent-set exists"** (MEASUREMENT §3, `is_first_seen`) — this endpoint is the named successor.

### Acceptance criteria

1. Rows carry the **identical** `receipts[]` row shape as Ask 1 (one serializer, not a parallel one).
2. Retrieval window ≤ 7 days (the bell-persistence ceiling); exact retention documented; `expires_at` populated per row.
3. Lookup of an expired/unknown `confirm_batch_id` returns a distinguishable not-found (never a 200 with an empty shell), so the app's route guard can land on `recharge_customer_list` instead of a dead screen (INV-C8).
4. `commission` block omitted/null unless the backend genuinely asserts it for that batch.
5. `ctas.exit.variant` is `HOME` in this mode.
6. `confirmed_at_display` uses the Ask 1 bound format (≤16 chars, Hindi, quotable aloud).

---

## ASK 4 — Seen-ack endpoint + T+5 scheduler (flag SA-ENDPOINT-NEEDED-2 · ledger row 66)

### What exists today

**Nothing.** There is no seen signal of any kind. The analytics pipeline cannot substitute: CleverTap event ingestion is batched and best-effort — **an analytics event is not a cancellation signal** (MEASUREMENT seen-ack transport contract). The push side is equally unbuilt: today `pn_delivered` fires only on the CleverTap-detected path (`WiomFirebaseMessagingService.kt:690`); the BSN data-message handler for this event type does not exist yet (app-side work, flagged CM-ROUTE / ME-EVENT-TRUTH-1 — not yours, but your payload feeds it).

### Requested contract (SC_DRAFT §1.4 — `POST /recharge/confirmations/{confirm_batch_id}/seen`, NEW)

```json
Request:  { "seen_at": "ISO — client timestamp at first renewal-success render" }
Response: 204 (idempotent per confirm_batch_id; repeat calls are no-ops)
```

Fired by the app on first render of `renewal-success` per (`confirm_batch_id` × process), from any entry source. It is one logical moment with two sinks: the `recharge_success_viewed` analytics event (funnel) and this direct ack call (cancellation + latency). Sink (b) — this endpoint — is the only one M2 may key on (INV-C7).

**Backend obligations riding the same flag (SC §1.4):**

- **T+5min unseen-check scheduler** per `confirm_batch_id`: at release + 5 minutes, if no seen-ack has arrived, send **one** M2 recovery push; otherwise send nothing.
- **Cancel-on-seen:** a seen-ack arriving before T+5 cancels the scheduled send.
- Caps: **≤1 M2 per confirm event, ≤2 M2/day per CSP**, 1-hour group-collapse window, **FCM TTL 1h** (COMMS §1.1 M2 row + §2.1). The 5-minute grace is COMMS §2.2's constant; post-launch tuning is observational, not a launch variable.
- **M2/B1 payload** per BSN conventions (SC §1.5): `event_type: "RECHARGE_CONFIRM_RECORDED"`, `attention_level: "2"`, `deep_link: "recharge_success?confirm_batch_id={confirm_batch_id}"`; `title`/`body` are server-composed strings owned by the CM-STRINGS copy owner (not label-bundle keys — do not invent copy).

### Why (what rides on it)

- **M2 exists only because of this endpoint:** the design allows exactly one quiet recovery push for an unseen success, and forbids pushing at people who already saw the screen. Without a synchronous ack, cancel-on-seen is impossible.
- **Recovery sub-funnel instrumentation is backend-side by necessity** (the client that would have fired the ack is dead): R1 = scheduler decision log keyed `confirm_batch_id` (releases with no ack at T+5); R5 = cancellation counter, plus the seen-latency distribution = backend join of release timestamp ↔ seen-ack arrival timestamp (MEASUREMENT §2.2). These logs/counters are part of the ask, not an afterthought.
- Metric S2's "unseen-after-24h ≤2%" is read directly off these backend records.

### Acceptance criteria

1. Endpoint idempotent per `confirm_batch_id`: first call records `seen_at`, repeats are 204 no-ops; unknown id → distinguishable error.
2. Ack at T+4min ⇒ **no push is ever sent** for that batch (verification C12 in the measurement checklist tests exactly this).
3. No ack by T+5 ⇒ exactly one M2 send, with the §1.5 payload including the correct `deep_link`; caps and TTL enforced as listed.
4. Scheduler decisions (send / cancel) are logged keyed by `confirm_batch_id` and queryable — R1 and R5 must be computable from backend records alone.
5. Seen-latency (release ts ↔ seen ts) derivable from stored data.

---

## Priorities

| Priority | Asks | Unblocks |
|---|---|---|
| **P1 — first** | **Ask 1 (release-response extension) + the `confirmed_at_display` format bind**, with **Ask 2** riding the same endpoint work (it is the request side of the same terminal call, and its chain-shape decision gates the app's timeout classifier) | **The build of the shipped strings and the screen itself.** Two resolved Hindi strings are build-blocked solely on the `{when}` format (ledger row 99 / copy LOG condition 1); the whole `renewal-success` screen renders from the Ask 1 payload (INV-R1) and cannot be stubbed client-side because `confirm_batch_id` has no client-side substitute. Decide Ask 2's idempotency **early** — a decline forces a copy re-resolution (LOG condition 3) and that has lead time. |
| **P2 — second** | **Ask 3 (recent confirmations) + Ask 4 (seen-ack + scheduler)** | **The E3/bell leg:** re-entry after app death, bell (B1) and push (M2) deep-link landings, the M2 recovery ladder, and metric S2. The direct-flow screen can ship and be measured (S1, S3, S4) before these land, but the ≤2% unseen-recovery target and every cross-session share are undefined until they do. |

Adjacent flag for the same backend owner (not one of the four, listed for awareness): **SA-IDENTITY-BOUND** (ledger row 71) — the confirm-roster renders `customerName` at one line; SC §1.1 asks the backend to confirm a server-side display-safe name bound so truncation risk never lands on a money-verification surface.

---

## Provenance

Design run **renewal-success-share** (BUILD-READY; package of record `DESIGN_PACKAGE.md` in the same directory). The four asks were routed to the Builder-Mode September cohort backend stream by **Ashish Agrawal** (lock authority) via **PC gate item 13, Aug 31 2026** (`DESIGN_RUN_PLAN.md` §10: "ROUTE VIA BUILDER MODE: package the four asks as one self-contained backend brief"); the `confirmed_at_display` bind is PC gate item 2 of the same sitting. Brief packaged by the run operator per that ruling. Questions route back through the operator to the run's flag ledger (rows 65–68).
