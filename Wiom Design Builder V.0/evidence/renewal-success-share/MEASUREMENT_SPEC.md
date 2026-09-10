# Measurement Spec — renewal-success-share

Stage: measurement (WHAT PROVES IT). Scope: funnel definitions, event + property contracts,
gates, and the instrument-before-ship checklist for this design. Nothing here analyzes results
(insight-agent), implements tracking (build side), or alters the design (owning lanes).

Inputs read: `JOURNEY_MAP.md` (states/edges; flags J-*), `COMMS_SPEC.md` (M1/M1a/M1b, M2, B1;
CM-SEEN-ACK routed here), `PERSONA_BRIEF.md` (§6 success intents), `ATTENTION_SPEC.md` (R-2/R-3
ceilings), `CODE_TRUTH_REPORT.md`, and the shipped event registry
`wiom-csp-app-jul28/core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsTracker.kt`
(≈269 constants; the `// Recharge actions` block is the one this spec extends).

**Event-truth method note.** Every "existing — verified" claim below was verified against the
jul28 local copy with file:line evidence in this run; all such citations inherit **CD-STALE**
(re-verify anchors before build). Existing events this spec could NOT verify to fire on the
paths this design needs are flagged ME-EVENT-TRUTH, never assumed.

**Tracker reality (verified, load-bearing for every "tracker(s)" cell):** the bound
`AnalyticsTracker` implementation is `CleverTapAnalyticsTracker` — events go to **CleverTap
only**, mirrored as Crashlytics breadcrumbs (`CleverTapAnalyticsTracker.kt:25-47`).
`FirebaseAnalyticsTracker` is implemented but **not bound in DI** — dormant by design, per its
own doc comment (`FirebaseAnalyticsTracker.kt:8-15`, `AnalyticsModule.kt:17-20`). All funnels
in this spec are therefore CT funnels; property types stay FA-safe (String/Int/Long/Boolean,
no nesting) so a future FA multi-binding needs no contract change. `pn_delivered` /
`pn_clicked` bypass the tracker entirely (raw `CleverTapAPI.pushEvent` —
`WiomFirebaseMessagingService.kt:690`, `MainActivity.kt:358`) — CT-only today.

---

## 1. Success definition

**Denominator ruling (the per-batch vs per-customer-row question, decided):** the design's job
is per-customer — "Customer ke paas saboot pahunch gaya" (PERSONA §6) is true or false one
customer at a time, and the share loop on `renewal-success` is per-customer (Journey §3). So
the **primary metric is per-customer-row**. The M-1 rewiring and the EC-2 recovery ladder
(B1/M2) are batch-mechanics, so the **seen metric is per-confirm-event** (one release call =
one confirm event = one batch-day submission). Both denominators are stated explicitly below;
no metric in this spec ships without one.

**Cohort (all metrics):** STANDARD_FLOW manual recharge only — events fired from
`module=recharge` surfaces. AUTO_RECHARGE_FLOW is out of scope (Journey scope ruling) and its
flow fires none of these events (separate feature module). Owner and Admin both count
(PERSONA P-SEGMENT); no role split at launch.

| # | metric | numerator | denominator | target | decides |
|---|---|---|---|---|---|
| S1 | **Proof-in-hand rate** (primary) | Confirmed customer rows with ≥1 `recharge_receipt_shared` (any `share_channel`) within **7 days** of release (the bell-persistence window that scopes E3; after it retrieval is J-HISTORY's problem). Report `share_channel=whatsapp` separately as the headline cut | All customer rows submitted on successful release calls = Σ `customer_count` over `recharge_completed` events in the cohort window | **≥60% at D+14** (design bet — no baseline exists; the artifact is new. Humans re-tune after the first fortnight read) | Whether the screen's reason-to-exist (the रसीद job, Journey §2 merge test) actually happens |
| S2 | **Success-seen rate** | Confirm events with a `recharge_success_viewed` (`is_first_seen=true`, any `entry_source`) within 24h of release | All `recharge_completed` events | **≥95%** direct (`entry_source=flow`); **unseen-after-24h ≤2%** after B1/M2 recovery | Whether M-1's terminal rewiring works and EC-2's recovery ladder closes the gap |
| S3 | **Failure attributability** (funnel hygiene — closes the shipped silent-collapse blindspot, VS G1–G5) | `recharge_initiated` events followed in-session by exactly one of `recharge_completed` / `recharge_confirm_failed` / `recharge_confirm_unknown` | All `recharge_initiated` events | **≥98%** (≤2% allowance for app-death mid-processing, which resolves via EC-2) | Whether every drop in the money step is attributable to a named state instead of vanishing |
| S4 | **Batch-flow guardrail** | Median interval `recharge_success_viewed` → next `recharge_initiated`, same session, `pending_count > 0` | All continue-loop transitions | **≤ baseline + 30s**, where baseline = today's median `recharge_completed` → next `recharge_initiated` interval — **measurable pre-launch from already-firing events; operator should pull this baseline before ship** | Whether the रसीद moment taxes the batch loop (H-6: n>1 must stay fast). A regression here is a hierarchy/ui-elements problem, not a reason to cut the share job |

**Not a metric:** raw share-tap counts, screen views, time-on-screen, WhatsApp opens — vanity
without these denominators. **Truth limit on S1 (share-completion truth, stated once, binding
everywhere):** see §3 note under `recharge_receipt_shared` — S1 measures *proof put in motion*,
not *proof delivered*. No instrument can close that gap (WhatsApp gives no send/delivery
callback to the sending app); any dashboard claiming "receipts delivered" from these events is
misreading the contract.

---

## 2. Funnel

Every step maps to a Journey Map state/edge; every drop between adjacent steps is attributable
to exactly one design element (attribution column).

### 2.1 Main funnel (E1/E2 entry → share)

| step | entry definition (Journey state/edge) | event | notes / drop attribution |
|---|---|---|---|
| F1 | `recharge-customer-list` entered (E1 cold part, E2; state `loading→loaded`) | `screen_viewed` with `screen=recharge_customer_list` — existing, verified (fires via MainActivity nav listener for `recharge_*` routes; recharge is NOT in the workflow-modules exclusion set: `MainActivity.kt:169-189`, `RouteScreenMapper.kt:66`) | **E1 warm return fires nothing** (no destination change on task-switcher resume) — F1 undercounts warm returns; acceptable because F2+ carries the funnel. Drop F1→F3 = list/selection UX (hierarchy H-1) |
| F2 | Row selection (state `loaded`, select edge) | `recharge_customer_selected` — existing, verified (`RechargeViewModel.kt:90`) | **Diagnostic only, never a funnel step or denominator**: fires per individual check only — NOT on uncheck, NOT on select-all (`toggleSelectAll`, `RechargeViewModel.kt:94-100`, fires nothing). A select-all user is invisible to this event |
| F3 | Confirm decision confirmed (edge `confirm decision → processing`) | `recharge_initiated` — existing, verified (`RechargeViewModel.kt:130`; carries `customer_count`) | The irreversibility gate crossed. Retries re-fire with `attempt_number` ≥2 (contract §3). Drop F3→F4 = backend outcome, split by F4f/F4u below — after M-1, no user tap sits between calculate and release, so this drop is *pure outcome*, no longer confounded with dialog abandonment (today a drop here could be the user declining the `CommissionCalculated` dialog) |
| F4 | Release success (edge `processing → renewal-success`) | `recharge_completed` — existing, verified fires **only** on `release.isSuccess` (`RechargeViewModel.kt:178`) | Fires bare today (module only) — property extension in §3. This is the funnel's money-truth anchor |
| F4f | `confirm-failed` state entered (NEW journey state) | `recharge_confirm_failed` — **NEW** | Today this path fires nothing (Error dialog state, `RechargeViewModel.kt:160,186,191` — no track call). S3 depends on this event |
| F4u | `confirm-unknown` state entered (NEW journey state) | `recharge_confirm_unknown` — **NEW** | Classification is client-side timeout logic (J-CLIENT-LOGIC); the event fires when the state renders, whatever the classifier decides. Resolution is read by joining subsequent events: `recharge_initiated attempt_number+1` (retried) or `recharge_success_viewed entry_source=recent_affordance/bell` (was actually registered, EC-4) |
| F5 | `renewal-success` rendered (state `success`, any entry E1-chain or E3) | `recharge_success_viewed` — **NEW; this is the seen-ack (CM-SEEN-ACK)** | Must fire on first render **regardless of implementation** — if the screen ships as a dialog-state swap instead of a nav route, `screen_viewed` will never cover it (today's whole dialog chain is invisible to `screen_viewed`: `RechargeDialogState` is not a route — same defect class as the wizard `screen_viewed` gap; never lean on `screen_viewed` for this step). Drop F4→F5 = EC-2 app-death, recovered by §2.2 |
| F6 | Per-customer share (share edge, loop) | `recharge_receipt_shared` — **NEW**, once per launched share intent per customer row | Drop F5→F6 = the share affordance itself (hierarchy H-2/H-5/H-6, ui-elements). `share_channel` splits WhatsApp vs fallback; `is_reshare` keeps re-shares out of S1's numerator dedup |
| F7 | Exit (edges `continue → list` / `done → home` / back) | Continue: `screen_viewed screen=recharge_customer_list` re-fires on nav return (destination change → listener re-emits). Done/back: `screen_viewed screen=home` | Not a gated step; feeds S4 only. No new event — do not instrument exits that carry no decision |

### 2.2 Recovery sub-funnel (EC-2: unseen success → B1 / M2)

Per COMMS §2.1. Steps 2–3 are contract-dependent (flags below); the sub-funnel is defined now
so the instruments land with the feature, not after it.

| step | definition | instrument | notes |
|---|---|---|---|
| R1 | Release success with no seen-ack at T+5min | **Backend log** (the M2 scheduler's own decision record, keyed `confirm_batch_id`) | Backend-side by necessity — the client that would have fired the ack is dead. Contract row → spec-author (with CM-SEEN-ACK) |
| R2 | M2 push sent / delivered | Sent: backend send log. Delivered: `pn_delivered` fired **through `AnalyticsTracker`** by the BSN data-message handler once built | **ME-EVENT-TRUTH-1:** today `pn_delivered` fires only on the CT-detected push path (`WiomFirebaseMessagingService.kt:141,690`); the BSN non-CT data path routes into FPN payload handling and fires no delivery event. Whether/where M2's payload lands in the handler is exactly COMMS CM-ROUTE's open verification. No funnel step may be claimed on this event until code-truth confirms the wiring |
| R3 | M2 opened | `recharge_success_viewed` with `entry_source=push` | Arrival attribution is the truth of "opened" — deep-link tap that renders the screen. `pn_clicked` (`MainActivity.kt:342-358`) fires on the CT `page_name` route parse and is **unverified for a BSN `deep_link` payload** — folded into ME-EVENT-TRUTH-1; treat as bonus telemetry, not the step |
| R4 | B1 bell tap → रसीद | `recharge_success_viewed` with `entry_source=bell` | Bell is mock/debug-only, gated off prod (AT-NOTE-2); bell-item render/tap instrumentation belongs to the bell system's own spec — this funnel claims only the arrival. **ME-EVENT-TRUTH-2** at bell go-live |
| R5 | M2 cancelled on seen | Backend counter (scheduler cancellations, keyed `confirm_batch_id`) | Proves the cancel-on-seen contract works; also the denominator for tuning the 5-min grace (COMMS §2.2): seen-latency distribution = backend join of release timestamp ↔ seen-ack arrival timestamp. Post-launch tuning read = insight-agent, not this spec |

---

## 3. Event contracts

Naming extends the registry's `// Recharge actions` block (`AnalyticsTracker.kt:151-154`):
module-prefixed, past-tense, snake_case English code identifiers (R3 — outside
language-agent's lane). No renames anywhere in this spec, so no migration annotations are
needed; the two hygiene promotions below keep wire names identical.

`module=recharge` + `screen` auto-attach via `ScreenContextHolder` on every tracked event
(`CleverTapAnalyticsTracker.kt:30-34`); listed properties are the callsite-supplied ones.

| event name | new/existing | properties (name : type : source) | fires where | tracker(s) |
|---|---|---|---|---|
| `screen_viewed` | existing — verified (`MainActivity.kt:188`) | auto context only | Nav destination change to any `recharge_*` route. Known non-coverage: dialog states, warm E1 return | CT (live); FA dormant |
| `recharge_customer_selected` | existing — verified (`RechargeViewModel.kt:90`); unchanged | auto context only | Individual row check (not uncheck, not select-all) | CT |
| `recharge_initiated` | existing — verified (`RechargeViewModel.kt:130`); **extend properties** | `customer_count` : Int : selected rows (existing ad-hoc key — promote to `EventProps.CUSTOMER_COUNT`, same wire name); `attempt_number` : Int : 1 on first confirm, +1 per retry from confirm-failed/confirm-unknown (reuses `EventProps.ATTEMPT_NUMBER`) | Confirm tap in the confirm decision moment (edge to `processing`) | CT |
| `recharge_completed` | existing — verified (`RechargeViewModel.kt:178`); **extend properties** | `customer_count` : Int : items on the release call; `confirm_batch_id` : String : server-issued release reference (**contract-dependent** — ME-DENOMINATOR-1); `commission_paise` : Long : release response total (internal analytics only — never a customer-facing surface, per COMMS A4 privacy rule which governs surfaces, not trackers) | Release success only (`release.isSuccess`) | CT |
| `recharge_confirm_failed` | **NEW** | `failure_stage` : String : `calculate` \| `release` \| `offline`; `failure_reason_code` : String : backend code when present (reuses `EventProps.FAILURE_REASON_CODE`); `customer_count` : Int; `attempt_number` : Int | `confirm-failed` state entry (definite failure: `isSuccess=false`, error, or offline-at-submit) | CT |
| `recharge_confirm_unknown` | **NEW** | `customer_count` : Int; `attempt_number` : Int; `timeout_ms` : Long : elapsed at classification | `confirm-unknown` state entry (request sent, response lost) | CT |
| `recharge_success_viewed` | **NEW — the seen-ack (answers CM-SEEN-ACK)** | `entry_source` : String : `flow` \| `bell` \| `push` \| `recent_affordance` (reuses `EventProps.ENTRY_SOURCE`); `customer_count` : Int : confirmed rows rendered; `pending_count` : Int : server-derived remaining; `confirm_batch_id` : String : see ME-DENOMINATOR-1; `is_first_seen` : Boolean : first render ever for this `confirm_batch_id` (dedupe key; local store until backend recent-set exists) | First composition of `renewal-success` per (`confirm_batch_id` × process), **whatever the implementation** (route or dialog-state) — once per arrival, not per recomposition | CT **+ backend ack call** — see seen-ack contract below |
| `recharge_receipt_shared` | **NEW** | `share_channel` : String : `whatsapp` \| `copy`; `share_form` : String : `image_text` \| `text_only` (M1 vs M1a/M1b degraded forms); `fallback_reason` : String (only when `share_channel=copy`) : `whatsapp_missing` \| `intent_failed`; `execution_id` : String : `rechargeTicketId` of the shared row (registry-canonical ticket UUID semantics, `EventProps.EXECUTION_ID`); `connection_id` : String : customer-side key, no PII (reuses `EventProps.CONNECTION_ID`); `is_reshare` : Boolean (parallels the shipped `is_resend` precedent); `entry_source` : String : same value set as above; `confirm_batch_id` : String | Share intent **successfully launched** (startActivity returned without `ActivityNotFoundException`) on `renewal-success`, per customer row — including the M1b clipboard path (`share_channel=copy` fires on copy action) | CT |
| `pn_delivered` | existing wire name — **promote to `Events` const, extend fire-path** (today raw-string, CT-path-only: `WiomFirebaseMessagingService.kt:690`) | `pn_type` : String : the B1/M2 `event_type` (value = spec-author's naming, e.g. `RECHARGE_CONFIRM_RECORDED`); `target_route` : String; `execution_id` / `confirm_batch_id` : String | M2 BSN data-message receipt in the (to-be-built) handler — **route through `AnalyticsTracker`**, not raw `pushEvent`, so context attaches | CT — **ME-EVENT-TRUTH-1 until the handler path is code-truth-verified** |
| `pn_ignored_logged_out` | existing — verified (`WiomFirebaseMessagingService.kt:121-130`); unchanged | as shipped | Logged-out M2 arrivals — the delivered-vs-ignored guard on R2 | CT |

**Seen-ack transport contract (the part a tracker cannot carry):** M2's cancel-on-seen must be
observable by the backend scheduler within the 5-minute grace. CT event ingestion is batched
and best-effort — **an analytics event is not a cancellation signal.** The seen-ack is one
logical event with two sinks: (a) `recharge_success_viewed` to the tracker (funnel), (b) a
direct backend ack call carrying `confirm_batch_id` + client timestamp (cancellation + latency
distribution). Sink (b)'s API shape, retry, and the T+5 scheduler are spec-author's contract →
**ME-SEEN-ACK-TRANSPORT** (jointly closes CM-SEEN-ACK).

**Share-completion truth (binding interpretation rule):** `recharge_receipt_shared` proves the
CSP *initiated* the hand-over and the OS accepted the intent. It does **not** prove the
WhatsApp message was sent (the CSP can abandon inside WhatsApp's picker), delivered, or read —
Android's share intent has no result callback for any of that, and return-to-app is not
evidence (returning ≠ sent). Measurable: intent launched, channel, form, per-row identity,
re-shares. Not measurable, by platform fact: send, delivery, read, correct-recipient
(EC-7's mitigation is artifact design, not measurement). Dashboards must label S1
"share initiated," never "receipt delivered."

---

## 4. Comprehension gates

**N/A — with reason.** This design teaches nothing: COMMS §3 rules the campaign
education-free (M1 = proof artifact, M2 = bridge, B1 = record), and the module's education
surface (`recharge-education` v1.2) is untouched by this run — its gate, if ever wanted,
belongs to that feature's own spec. No Samajh Funnel mapping exists to build because there is
no comprehension claim in the design to prove.

One boundary made explicit (per R4): COMMS §3 hands over the question "does the **customer**
comprehend the रसीद as proof — does the ref id register as the thing to quote?" That is a real
Samajh question, but the customer is **not an app user** — no event this app can fire reaches
the receiver's comprehension, and no in-app proxy (share counts, re-share rate, dwell) may
be dressed up as a comprehension instrument. If humans want this gate, it is a field-research
/ VoC instrument (dispute tickets citing ref ids would be the post-launch signal —
insight-agent's mine, not a forward gate) → **ME-SAMAJH-OFFAPP**.

---

## 5. Instrument-before-ship checklist

Each row must be demonstrated on a debug build (mock login + Home Debug Panel scenario drive)
with the event visible in the **CleverTap console** (or logcat/Chucker where noted) before
launch. My obligation ends at naming the rows; **verifier: operator** on every row (build side
may execute via the debug-api skill).

| # | must demonstrably fire | how to force it | verifier |
|---|---|---|---|
| C1 | `recharge_initiated` with `customer_count` AND `attempt_number=1` | Normal confirm on mock batch | operator |
| C2 | `recharge_completed` with extended properties (`customer_count`, `confirm_batch_id` if landed, `commission_paise`) | Mock release success | operator |
| C3 | `recharge_success_viewed` fires on `renewal-success` first render with `entry_source=flow`, `is_first_seen=true` — **explicitly re-test whichever implementation ships (nav route vs dialog-state); do not accept `screen_viewed` as a stand-in** | Complete the confirm chain | operator |
| C4 | Backend seen-ack call observed (sink b) ≤ seconds after C3 | Chucker/logcat + backend log | operator |
| C5 | `recharge_receipt_shared` `share_channel=whatsapp`, correct `execution_id`/`connection_id`, `share_form=image_text` | Share on device with WhatsApp installed | operator |
| C6 | `recharge_receipt_shared` `share_channel=copy` + `fallback_reason=whatsapp_missing`; `share_form=text_only` degraded path | Device/profile without WhatsApp; artifact-render failure scenario | operator |
| C7 | `is_reshare=true` on second share of the same row | Re-share same customer | operator |
| C8 | `recharge_confirm_failed` with `failure_stage` for each of: calculate failure, release `isSuccess=false`, offline-at-submit | Debug panel failure scenarios; airplane mode before confirm | operator |
| C9 | `recharge_confirm_unknown` on response-lost | Airplane mode after request dispatch (or debug timeout scenario) | operator |
| C10 | Retry from failure re-fires `recharge_initiated` with `attempt_number=2` | Retry from confirm-failed | operator |
| C11 | S3 hygiene end-to-end: one `recharge_initiated` session shows exactly one terminal event in CT | Review CT event stream for the test session | operator |
| C12 | M2 sub-funnel (gated on CM-ROUTE/J-BACKEND-RECENT landing): backend send log at T+5 unseen; `pn_delivered` from the BSN handler; tap → `recharge_success_viewed entry_source=push`; **cancel-on-seen: no push when the screen was seen at T+4** | Kill app during processing; watch scheduler + device | operator |
| C13 | Bell arrival (gated on bell go-live): bell tap → `recharge_success_viewed entry_source=bell` | Debug bell build | operator |
| C14 | S4 baseline pulled pre-launch: today's median `recharge_completed` → next `recharge_initiated` interval from live CT data | CT funnel export | operator |

---

## 6. Open flags

| flag | what | routed to |
|---|---|---|
| **ME-EVENT-TRUTH-1** | M2's delivery/open events are unverifiable today: `pn_delivered`/`pn_clicked` fire only on the CT-detected push path; the BSN non-CT data path routes into FPN handling with no delivery event, and no handler exists for a `RECHARGE_CONFIRM_RECORDED`-class payload. No R2/R3 funnel step is real until the handler + wiring are verified/built. Pairs with COMMS CM-ROUTE | code-truth-agent (verification) + spec-author (handler/payload contract) |
| **ME-EVENT-TRUTH-2** | Bell v1 is mock/debug-only, gated off prod (AT-NOTE-2); bell-item tap instrumentation unknown. R4 arrival attribution (`entry_source=bell`) is speccable now; the bell's own item events are its spec's problem — verify at go-live | code-truth-agent at bell go-live; orchestrator (sequencing) |
| **ME-EVENT-TRUTH-3** | Dual-tracker doctrine vs code truth: only CleverTap is bound; Firebase Analytics tracker is dormant-by-design. All funnels are CT-only until a multi-binding decision. Not a defect in this design — recorded so nobody builds an FA dashboard on events that never arrive. CD-STALE inherited on all file:line anchors in this spec | operator awareness; build side owns any FA binding decision |
| **ME-DENOMINATOR-1** | `confirm_batch_id` does not exist: the release response is `amount, status, message` only (VS §8.5) — no batch reference, no per-row enumeration. Same-session funnels survive on client-held items (the screen renders from in-hand data anyway), but **cross-session joins (E3/bell/push re-entry shares → S1; M2 scheduler keys; seen-latency) are undefinable without it**. Needs the release response / recent-set contract to issue and echo the id. Pairs with J-BACKEND-RECENT | spec-author (surface contract) |
| **ME-SEEN-ACK-TRANSPORT** | The seen-ack's backend sink (direct ack API, not analytics pipeline) + T+5 scheduler + cancel semantics. The event contract (§3) is mine; the transport/API is not. Jointly closes CM-SEEN-ACK | spec-author |
| **ME-SAMAJH-OFFAPP** | Customer-side comprehension of the रसीद (COMMS §3 hand-off) is unmeasurable by app events — receiver is not an app user. If wanted: field research / VoC instrument; post-launch dispute-ticket signal is insight-agent's | orchestrator |
| **ME-CALENDAR** | **None open.** No experiment ships with this design (no variants, no holdout); the 5-min grace tuning is post-launch observational (R5 distribution), not a test needing a calendar slot. Recorded so the absence is auditable | — |
| **ME-NAMING** | **None open.** All new names extend the `// Recharge actions` block's convention; no renames, so no migration annotations; the two wire-name promotions (`customer_count`, `pn_delivered`) change no emitted string | — |

---

*Answers CM-SEEN-ACK (event contract half), the share-completion-truth question, and the
funnel for Journey §3's rewired terminal edge. This spec adds five genuinely new instruments
(two failure states, one seen-ack, one share action, one BSN delivery wiring) and otherwise
extends four events that already fire — verified at the lines cited, on the jul28 copy.*
