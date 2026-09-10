# Journey Map — renewal-success-share

Stage: journey (CROSS-SCREEN). Scope: which screens and states exist and how they connect —
nothing about within-screen order (hierarchy-agent), containers/components (ui-elements-agent),
motion (motion-agent), or strings (copy-agent).

Grounding read before this map: `PERSONA_BRIEF.md` (§5 fears are structural obligations here),
`CODE_TRUTH_REPORT.md`, `TERM_RULING.md`, the locked flow spec
`wiom-csp-app-jul28/docs/features/recharge-batch-flow/ISP_Recharge_Visual_Spec_v1.1_LOCKED.md`
(cited as VS §n), its `FEATURE_STATUS.md` (v1.2 education screen), and the renderer doctrine at
`wiom-csp-app-jul28/.claude/skills/android-rendering/SKILL.md` (found — no J-NO-SCHEMA-DOC).

**Scope ruling (routed implication 2):** this journey serves the **manual STANDARD_FLOW**
return-from-portal moment only. **AUTO_RECHARGE_FLOW is out of scope — N/A with reason:** its
success is an in-flow step inside `RechargeAutomationInProgressScreen` (CODE_TRUTH row 15), reached
without a portal app-switch and without the CSP claiming out-of-band work — a different sequence
with a different truth-anchor. It does NOT route into this structure. The acknowledgement job
(रसीद) exists there too; that convergence is a follow-up run — see flag J-AUTO-ACK.

**Naming note:** screen-ids below use `renewal-*` to match the run slug and the server schema
vocabulary (`RENEWAL_DUE`, `renewal_flow_type`). Per TERM_RULING boundary note, ids are technical
identifiers, not user-facing vocabulary — the surface term is रिचार्ज, the artifact term रसीद.

---

## 1. Entry points

| # | Entry | Trigger | Lands on | Attention ruling |
|---|---|---|---|---|
| E1 | **Warm return from portal app-switch** | CSP switches back via OS task switcher / recents after performing the renewal on the third-party ISP portal | `recharge-customer-list` exactly as left (same back-stack entry; VM survives within the graph per VS R-09) | Not an arbitrated surface — OS-level return, no ruling needed |
| E2 | **Cold re-entry after process death** | Low-RAM eviction during the portal round-trip (PERSONA §3); relaunch from launcher | `home` → tap RECHARGE batch card / COLLECT_RECHARGE item CTA (VS §2) → `recharge-education` (frequency-gated pass-through, FEATURE_STATUS v1.2) → `recharge-customer-list`. Selections are lost — see §6 EC-1 | Home batch card is an attention-arbitrated surface (home card). Constitution v2.1 L183 gives renewal Level-3 "continuity maintenance, never suppressed" — a precedence ruling exists in doctrine, but **no ATTENTION_SPEC.md exists** → flag **J-ATTN-UNRULED** (formal ruling, not a blocker: shipped behavior is being reused, not changed) |
| E3 | **Re-entry to a recent acknowledgement** (new) | (a) confirm chain succeeded but the app died / CSP navigated away before seeing `renewal-success` (§6 EC-2); (b) customer asks for the रसीद minutes–hours later, same day | A server-driven "recently confirmed — share receipt" affordance surfaces the CSP back into `renewal-success` in **re-entry mode** for that confirmed set | Requires backend state (recently-confirmed set + reference ids, unexpired) → flag **J-BACKEND-RECENT**. If it surfaces on Home rather than inside the module, that placement is attention-arbitrated → folds into J-ATTN-UNRULED |
| — | No push, deep link, drawer, or tab entry exists for this module (VS §2) and this run creates none. If comms-agent later wants a push into this journey, it lands on E2's path and needs its own attention ruling. | | | |

E3 is the structural answer to "no dead ends" for the interrupted-proof case — without it, an
interrupted confirm permanently loses the customer's रसीद moment. It is presented as required
structure; humans may descope it consciously via the flag.

## 2. Screen inventory

| screen-id | Purpose (one line of intent) | Why it must exist (merge test) |
|---|---|---|
| `recharge-customer-list` | CSP marks which customers' cash they have collected and submits the claim | EXISTS (VS §4). Retained unchanged as a screen; this run only re-wires its terminal edge and adds two failure states (§4). Internal content is hierarchy's lane. |
| `renewal-success` | **NEW.** CSP sees that the confirmed set is recorded on the Wiom side and puts a shareable रसीद for each confirmed customer into the customer's hand | **Merge test vs the 2026-04-14 deletion (routed implication 1):** `CommissionReleasedScreen` died because it shared one intent with `CommissionSuccessDialog` — "confirm the money moment" — and added nothing but a tap (VS §6 lineage note). This screen carries a second, distinct job no surface has ever done: produce and share a per-customer acknowledgement artifact (CODE_TRUTH row 19: ABSENT). Two intents would normally mean two surfaces — but stacked adjacently (dialog → page) they would recreate the killed redundancy. So the page **absorbs** the dialog's confirmation intent and becomes the single terminal surface for this flow: `CommissionSuccessDialog` is **retired for STANDARD_FLOW** (see merge M-1 below). Tap-count check against the deletion rationale: today = confirm → processing → dialog tap → processing → auto-exit; new = confirm → processing → success screen → one exit tap. Same forced-tap count; the tap now buys the रसीद moment — mid-batch is exactly when the customer is standing there (PERSONA §2). |
| `recharge-education` | Existing v1.2 frequency-gated PayG brief the CSP may pass through on module entry | EXISTS, pass-through only. Listed because E2 traverses it; not touched by this run. |
| `home` | Anchor surface where the batch lives and every exit lands | EXISTS, external anchor — not owned by this journey. |

**Merge M-1 — `CommissionCalculated` surface folds into the flow (state merge, not a screen):**
today the user-visible chain is Confirm → Processing → `CommissionSuccessDialog` ("बढ़िया!",
non-dismissable, single CTA) → Processing → invisible `CommissionReleased` (VS §6.3–§6.4). The
intermediate dialog offers **no decision** — it cannot be declined, its only CTA fires
`releaseCommission`. A forced tap with no decision and the same intent as the terminal surface is
the textbook merge case (R1). Merged user-visible state space: **confirm → processing (covers the
calculate+release chain) → `renewal-success` on release success**. This also closes shipped gap
OQ-5 structurally: the terminal surface now renders **after** release, so its claims can anchor to
what has actually happened (PERSONA §5 fear "कमीशन पक्का मिलेगा?"). Whether backend keeps two
calls or merges endpoints is not this lane's call → flag **J-CALC-RELEASE-MERGE**. Retiring a
surface from a LOCKED spec needs a spec amendment → flag **J-SPEC-AMEND** (spec-author).

**Rejected screens (merge-test failures, recorded):**
- *Acknowledgement preview screen* — the रसीद is system-generated, not editable (Constitution: no
  free text; PERSONA §7). "Review before send" is not a distinct decision; it merges into
  `renewal-success` as the artifact being visible on the surface itself.
- *Per-customer success screen when n>1* — one parameterized `renewal-success` handles n=1
  (doorstep rhythm: share directly) and n>1 (a "which customer's रसीद" decision moment on the same
  surface — the moment, not its container, which is ui-elements' call). More screens ≠ more clarity.
- *Standalone receipt-history screen* — real need behind PERSONA fear "बाद में customer वापस आया
  तो?" but a different journey (durable records). Interim structural answer: a completed WhatsApp
  share is itself a durable record in both parties' threads. Full history → flag **J-HISTORY**.

## 3. Flow graph

```
E1: OS task-switcher return ─────────────────────────┐
E2: launcher → home → batch-card tap                 │
      → [recharge-education]* → recharge-customer-list
E3: recently-confirmed affordance (J-BACKEND-RECENT) → renewal-success (re-entry mode)

recharge-customer-list
 ├── select rows → confirm decision moment      (forward; irreversibility gate — VS §6.1 retained)
 │     ├── cancel → loaded, selections kept     (escape; VS T6)
 │     └── confirm → processing                 (forward; covers calculate + release chain, M-1)
 │           ├── release success → renewal-success            (forward)
 │           ├── definite failure → confirm-failed state      (in-screen; closes VS G1–G5)
 │           │     ├── retry → processing       (selections preserved — §6 EC-4)
 │           │     ├── dismiss → loaded         (escape)
 │           │     └── help/human → escalation path           (J-ESCALATION-TARGET)
 │           └── timeout / unknown outcome → confirm-unknown state
 │                 ├── recheck → reload list (rows gone ⇒ it registered ⇒ E3 path to रसीद)
 │                 └── help/human → escalation path
 └── system back / header back → home           (escape; VS R-07 — always Home, never previous)

renewal-success
 ├── share रसीद (per confirmed customer) → WhatsApp app-switch → returns here
 │                                         (loop; customer marked shared; repeatable)
 ├── share-unavailable → fallback share path → returns here    (no dead end; §4)
 ├── continue batch (pendingCount > 0) → recharge-customer-list (reloaded)   (forward)
 ├── done (pendingCount == 0) → home                                          (forward exit)
 └── system back → home                          (escape; module rule VS R-07; batch card
                                                  persists on Home — Level-3 never suppressed —
                                                  so an abandoned batch is always re-enterable)

*recharge-education: pass-through when its v1.2 frequency gate fires; back from it → home (shipped).
```

System back per screen: `recharge-customer-list` → Home (shipped, VS §2); `renewal-success` → Home
(consistent with module rule; back here is a legitimate low-pressure escape — sharing is offered,
never forced, per wiom-design-ux no-pressure doctrine); `recharge-education` → Home (shipped v1.2).
Back during `processing` must NOT abandon an in-flight irreversible confirm invisibly — the
processing state is uninterruptible-by-back (matches shipped VS E7/E8 posture); if the user
force-exits anyway, recovery is §6 EC-2.

## 4. State space

### `recharge-customer-list` (existing screen; delta states marked NEW)

| State | Cause | Goes next |
|---|---|---|
| loading | Entry, refresh, retry (VS §4.5) | loaded / error / empty |
| error (list fetch) | Network/exception on fetch (VS §4.6) | retry → loading; back → home |
| empty | Server returns zero pending customers — including the Home-card-vs-empty-list race (VS §13) | back → home |
| loaded | Fetch success with customers | select → confirm decision; back → home |
| confirm decision | CTA tapped with ≥1 selected (VS §6.1 — the irreversibility gate; container is ui-elements' call) | cancel → loaded (selections kept); confirm → processing |
| processing | Confirm chain in flight (M-1: calculate + release as one user-visible state) | success → `renewal-success`; definite failure → confirm-failed; no response → confirm-unknown |
| **confirm-failed (NEW)** | Either backend call returns `isSuccess=false` or errors, or the device is offline at submit — today all of these collapse silently to nothing (VS G1–G5); a silent money failure violates the persona's calm/no-interpretation constraint (PERSONA §7) | retry → processing (selections preserved); dismiss → loaded; help/human → escalation (money failure must reach a human — hard rule R3; target unresolved → J-ESCALATION-TARGET) |
| **confirm-unknown (NEW)** | Request sent, response lost (timeout on field network). Distinct from confirm-failed because the irreversible confirm may have registered — telling the CSP "failed, try again" when it succeeded invites double-confirm (PERSONA §5 "गलत दबा दिया तो?") | recheck → reload list (rows absent ⇒ registered ⇒ रसीद via E3); rows present ⇒ safe retry (idempotency needed → J-IDEMPOTENT); help/human → escalation |
| blocked | **N/A** — no permission/readiness gate in the module (VS §7.4); Owner and Admin both operate it (PERSONA §1) |
| partial apply | **N/A with reason** — backend contract carries no partial-success shape (VS G6); if some rows succeed and some fail, today's contract can only express all-or-nothing. Recorded as a contract gap → J-PARTIAL, not modeled as a state until the contract can express it |
| offline | **N/A as distinct state** — offline at fetch surfaces as error; offline at submit surfaces as confirm-failed. No separate offline surface introduced |

### `renewal-success` (NEW)

| State | Cause | Goes next |
|---|---|---|
| success (unshared) | Arrival from processing on release success; renders entirely from the payload already returned by the confirm chain — **structural requirement: no fresh network fetch may gate this screen** (the customer is standing there; the field network just proved flaky) | share → WhatsApp loop; continue → list; done/back → home |
| success (per-customer shared) | Return from a completed share intent; each confirmed customer carries an unshared/shared sub-state; re-share always allowed (harmless, idempotent artifact) | same exits |
| share-unavailable | WhatsApp missing or intent fails (rare — PERSONA §3 says habitual — but must exist) | fallback share path (system share / copy — shipped precedents, CODE_TRUTH row 17; mechanism is ui-elements/comms lane) → back to success. Never a dead end |
| artifact-degraded (partial) | Rich artifact (e.g. image render) unavailable — low-RAM device or missing asset | text-form रसीद share still available; screen never blocks on artifact richness |
| re-entry mode | Arrival via E3 for a recently confirmed set | same share loop; exits → home |
| loading | **N/A with reason** — screen renders from in-hand data (requirement above). If E3 re-entry needs a fetch, that fetch belongs to the E3 affordance's surface, not to this screen |
| error | **N/A with reason** — no owned network call. Failures upstream never reach this screen (they resolve in list states) |
| empty | **N/A with reason** — unreachable with zero confirmed customers; guarded by the upstream confirm (VS E3/E5 guards) |
| blocked | **N/A** — same as list |
| offline | **Tolerated, not a distinct state** — screen renders from in-hand data; WhatsApp queues sends offline. Share proceeds; no offline banner needed here |

### `recharge-education` (existing pass-through)

States owned by shipped v1.2 (FEATURE_STATUS) — not re-specified here; this journey only asserts
its pass-through position on E2 and that its back exits to Home (shipped).

## 5. Exits & escapes

| Exit | From | Where it lands |
|---|---|---|
| Success — batch finished | `renewal-success` (pendingCount == 0), done CTA or back | Home; the day's loop (Home → batch → field → portal → app, PERSONA §2) closes |
| Success — batch continues | `renewal-success` (pendingCount > 0), continue CTA | `recharge-customer-list` reloaded (shipped pendingCount loop, VS §6.4, preserved) |
| Share loop | `renewal-success` → WhatsApp → back | Returns to `renewal-success`; a completed share is also the durable record answering "बाद में customer वापस आया तो?" |
| Abandon | Any list state, `renewal-success`, `recharge-education` via back | Home. Nothing is lost structurally: the batch card is Level-3 never-suppressed, so re-entry is always available (unshared रसीद after leaving `renewal-success` depends on E3 → J-BACKEND-RECENT) |
| Escalation (money failure) | confirm-failed, confirm-unknown | Human/help path — required by hard rule R3; the CSP "will not call support for routine confirmation" (PERSONA §7), so this is a last-resort edge, never the primary recovery. Target surface unresolved → J-ESCALATION-TARGET |

Dead-end audit: every state in §4 reaches at least one exit. The two shipped dead ends this journey
removes: (a) silent collapse on confirm failure (VS G1–G5 → confirm-failed/confirm-unknown), and
(b) proof unreachable after an interrupted confirm (→ E3, flagged).

## 6. Edge cases & recovery

| # | Case | Journey behavior |
|---|---|---|
| EC-1 | **Interrupted during portal round-trip** (app evicted mid-switch) | E2 cold path. Selections are lost (VM does not survive re-entry, VS R-09; shipped hazard OQ-11). No confirm was submitted, so nothing is inconsistent — the CSP re-selects. Reducing re-selection pain is a within-screen concern → hierarchy hand-off H-1 |
| EC-2 | **Interrupted after confirm registered but before seeing `renewal-success`** (kill during processing, or force-exit) | On next list load the rows are gone (server truth). Without E3 the रसीद moment is unrecoverable — E3 exists precisely for this. Until J-BACKEND-RECENT lands, this remains a known gap, not a silent one |
| EC-3 | **Retry after definite failure** | confirm-failed preserves the selection set (structural requirement — contradicts the shipped wipe-on-reload behavior, OQ-11; noted in J-SPEC-AMEND) so retry is one tap, not a re-selection under a watching customer |
| EC-4 | **Retry after unknown outcome** | Never blind-retry: recheck (reload) first; absent rows = success = route to रसीद. Present rows = retry, which must be server-idempotent for the same ticket set → J-IDEMPOTENT |
| EC-5 | **Concurrent change** — another Admin confirms the same rows, or a ticket is withdrawn while the CSP is selecting (Owner+Admin both operate, PERSONA §1) | Confirm chain returns failure → confirm-failed → reload shows server truth (rows gone). The state's framing must allow "already done by someone else" without blame — copy's lane, structure only here |
| EC-6 | **Abandon at `renewal-success` without sharing** | Allowed escape (share is benefit-offered, never gated). Consequence: no durable रसीद unless E3 exists. The screen may make the benefit legible before exit — hierarchy/copy lane, noted in H-2 |
| EC-7 | **Share to the wrong customer's chat** | WhatsApp target choice is outside app control. Structural mitigation: the share decision moment is per-customer (n>1 chooser), so the artifact carried always names its customer; wrong-thread sends are self-evident and re-share is free |
| EC-8 | **Re-entry next day for an old रसीद** | Out of this run's structure (E3 is same-day/recent by definition). Long-term record → J-HISTORY |
| EC-9 | **AUTO_RECHARGE_FLOW customer appears in the same Home feed** | Routing by `renewal_flow_type` happens on Home (CODE_TRUTH row 13) before this journey begins; no collision inside this structure. Convergence of the रसीद job → J-AUTO-ACK |

## 7. Renderer notes

Doctrine: `wiom-csp-app-jul28/.claude/skills/android-rendering/SKILL.md` (state-driven renderer;
app never decides what comes next).

- **Schema-drivable (server decides):** whether `renewal-success` appears at all for a given flow
  (extends the existing server-side `renewal_flow_type` routing); the full content of the screen —
  confirmed-customer set, amounts, reference id (`rechargeTicketId`/`rechargeReferenceId` already
  exist data-side, CODE_TRUTH row 19), the रसीद artifact content and share payload text, which
  claims may be made at this state (the OQ-5 truth discipline lives in server-returned
  display-ready fields, not client copy), CTA set (share / continue / done), and the E3
  recently-confirmed affordance. The current release response (`amount, status, message` — VS §8.5)
  carries none of the acknowledgement fields → surfacing contract is spec-author's draft (already
  routed by CODE_TRUTH).
- **J-CLIENT-LOGIC (unavoidable client-side, platform plumbing not business logic):**
  (1) launching the share intent (WhatsApp targeting + fallback chooser + return handling);
  (2) app-switch resume vs cold-start handling on E1/E2; (3) timeout detection that distinguishes
  confirm-failed from confirm-unknown. Flagged for transparency; none of these decide *what* is
  shown — only *how the platform executes* a server-declared action.
- **Inherited non-conformance, not expanded:** the existing recharge module hardcodes its state
  machine client-side (predates the doctrine; VS §7). This journey re-wires its terminal edge
  without adding new client-decided branching: the success screen's one client branch
  (continue-vs-done) reuses the server-derived pendingCount the flow already carries.

## 8. Hand-off notes

For hierarchy-agent to place (by reference to PERSONA_BRIEF §5) — not solved here:

**`renewal-success`**
- H-2 *"सबूत कहाँ?"* — the रसीद artifact and its share action are this screen's reason to exist;
  the customer (Bharat-baseline reader, ~10s patience) is a co-audience of the artifact itself.
  Artifact payload structure for the out-of-app message → comms-agent; artifact term रसीद is ruled
  (TERM_RULING).
- H-3 *"कमीशन पक्का मिलेगा?"* — the screen sits post-release (M-1), so commission claims must
  anchor to exactly what the release response asserts and no more (shipped OQ-5 gap must not be
  reproduced). Claim wording → copy-agent; claim *availability per state* → server schema
  (spec-author).
- H-4 *"Portal pe sach me ho gaya?"* — the Wiom side can attest only to the confirm being
  recorded, never to the portal's own success; the screen must not overclaim on the portal's
  behalf. Reference id surfacing answers "सही जगह गए?".
- H-5 *"बाद में customer वापस आया तो?"* — the share action is the durable-record move; making that
  benefit legible before exit reduces EC-6 abandons.
- H-6 *Performing competence before a watching customer* — mid-batch, this screen is on the
  critical path of a live doorstep interaction; n=1 must be the fastest path (share, continue).

**`recharge-customer-list` (delta states only)**
- H-1 *"गलत दबा दिया तो?"* — the confirm decision moment must let the CSP verify who is selected
  before the irreversible submit (shipped जुर्माना memory, PERSONA §5); EC-1 re-selection pain also
  lands here.
- H-7 *confirm-failed / confirm-unknown* — no-blame, money-is-safe-first ordering per
  wiom-design-ux error doctrine; confirm-unknown must read as "checking," never as "failed."

## 9. Open flags

| Flag | What | Routed to |
|---|---|---|
| J-ATTN-UNRULED | Entry E2 (Home batch card) and E3's placement ride attention-arbitrated surfaces; Constitution L183 (Level-3 never suppressed) is the only standing precedence ruling; no ATTENTION_SPEC.md exists | attention-agent |
| J-BACKEND-RECENT | E3 needs backend state: recently-confirmed set with reference ids, queryable after the fact; today nothing server-side re-exposes a completed confirm to the app | spec-author (contract draft) + orchestrator (scope confirm) |
| J-CALC-RELEASE-MERGE | M-1 removes the user-visible `CommissionCalculated` surface; release must follow calculate without a user tap (or endpoints merge — OQ-5 option b). Feasibility/side-effects need verification | code-truth-agent (feasibility) + spec-author |
| J-SPEC-AMEND | Retiring `CommissionSuccessDialog` for STANDARD_FLOW, adding confirm-failed/confirm-unknown, and preserving selections through failure (vs shipped OQ-11 wipe) all amend the LOCKED VS v1.1 | spec-author (amendment draft for human lock) |
| J-IDEMPOTENT | Retry of the confirm chain after timeout must be idempotent per ticket set, or confirm-unknown's retry edge is unsafe | code-truth-agent + spec-author |
| J-PARTIAL | Backend contract cannot express partial success (VS G6); §4 lists partial apply as N/A until it can | spec-author |
| J-ESCALATION-TARGET | Money-failure states require a human path (hard rule R3); no shipped escalation surface exists to point at (A0–A5 ladder is a plan, dormant skeleton per prior audit) | orchestrator |
| J-CLIENT-LOGIC | Share-intent mechanics, resume/cold-start handling, timeout classification — platform-side logic the renderer doctrine cannot absorb (§7) | ui-builder awareness via spec-author |
| J-AUTO-ACK | AUTO_RECHARGE_FLOW success is out of scope here but has the same unanswered रसीद job (and a shipped confetti/doctrine conflict already flagged by CODE_TRUTH) | orchestrator (follow-up run) |
| J-HISTORY | Durable in-app record of past acknowledgements (fear #5 beyond same-day) is a separate journey; WhatsApp-thread persistence is the interim answer | orchestrator (backlog) |
