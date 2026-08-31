# Screen Hierarchy — renewal-success-share

Stage: hierarchy (WITHIN-SCREEN). Scope: which content slots exist on each screen and in what
order — nothing about which screens exist (journey-agent), containers/components
(ui-elements-agent), motion (motion-agent), or strings (copy pipeline).

Inputs read: `JOURNEY_MAP.md` (screen list + §4 states + §8 routed fears), `PERSONA_BRIEF.md`
(§5 fears, §7 constraints), `ATTENTION_SPEC.md` (R-2: the success moment earns **zero**
interrupting surfaces — no attention slot is placed on any screen below), `TERM_RULING.md`
(feature term रिचार्ज, artifact term रसीद — cited as terms only, never as copy),
`CODE_TRUTH_REPORT.md` (read-only), wiom-design-ux doctrine (F-pattern, Headline → Support →
Benefit → CTA, benefit-before-ask, one primary action / max 2 CTAs, trust table, error doctrine,
character-limit envelopes).

**Frame budget:** 360×720. Above-fold = visible on first render without scrolling; it is scarce
and every occupant is justified in the rationale.

**R1 note:** every intent below is English meaning, NOT copy. No slot intent is a string in any
language. Devanagari appears only as term citations from TERM_RULING (रसीद, रिचार्ज) in prose,
never in an intent cell.

**Scope rulings (within my lane):**
1. `recharge-customer-list` states `loading` / `error` / `empty` / `loaded` are inherited from
   the LOCKED VS v1.1 — this run adds **no slots and no re-ordering** there. Re-specifying locked
   content would amend the LOCKED spec beyond what J-SPEC-AMEND already covers. Each state is
   still named below (design-qa matches by name) with its inheritance recorded.
2. `recharge-education` and `home` are journey pass-through / external anchor — no slot tables
   (Journey §2/§4 explicitly does not open their content to this run).
3. The E3 "recently confirmed" affordance is a **bell item** per ATTENTION_SPEC R-3 — a routing
   record, not a screen of this journey. Its content is BSN/comms/spec-author lane; no slots here.
4. State names of sub-sections match Journey Map §4 exactly; `default` = the screen's normal
   render (for `renewal-success`, Journey §4 "success (unshared)").

---

## renewal-success  (state: default — Journey §4 "success (unshared)")

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | renewal-success.headline | headline | Confirm that the claim for the N confirmed customers is now recorded on Wiom's side — claim scoped strictly to what Wiom can attest (never portal success on the portal's behalf, H-4); carries the count | above-fold | always |
| 2 | renewal-success.commission-status | trust-signal | Reassure the CSP's own money question (fear #3): commission amount and state exactly as the release response asserts — nothing more, no delivery-time promises the backend did not make (OQ-5 discipline; claim availability per state is server schema) | above-fold | always |
| 3 | renewal-success.share-benefit | benefit | State the gain before the ask (fear #5, H-5): sending the receipt puts proof in the customer's hand and leaves a durable record in both chat threads for any later dispute — legible before any exit to reduce EC-6 abandons | above-fold | always |
| 4 | renewal-success.receipt-card | proof | The per-customer receipt artifact itself, rendered on-screen — one unit per confirmed customer (fear #2, H-2). Internal content order: customer identity → recharge amount → reference number → date-time. Identity first so a wrong-thread send is self-evident (EC-7). Must stand alone at customer-baseline literacy (Bharat household, ~10s) because the artifact travels via share | above-fold (unit 1); units 2..n below-fold by necessity | always |
| 5 | renewal-success.receipt-reference | trust-signal | The system reference number for this customer's recharge, verbatim — the first reference ever surfaced to the CSP (CODE_TRUTH row 19); answers the went-to-the-right-place question (H-4) and gives the proof-feeling doctrine names | above-fold (unit 1; nested within its receipt-card unit) | always |
| 6 | renewal-success.receipt-share-action | primary-action | Send this customer's receipt to that customer over the habitual channel — one tap, per unit, repeatable; offered as benefit, never gated or forced (EC-6) | above-fold (unit 1) | always |
| 7 | renewal-success.batch-context | status | How many customers remain pending today (server pendingCount) — feeds the continue-vs-done decision and the pending-to-zero finish-line motivation (Persona §6) | below-fold (adjacent to exit-action; may ride with it if that is realized as a persistent bar — ui-elements' call) | always |
| 8 | renewal-success.exit-action | secondary-action | Advance: continue the batch while customers remain, close to Home when the batch is done — one slot, variant decided by server-derived pendingCount (Journey §7); the low-pressure escape, must be reachable without hunting | above-fold | always |

Ordering rationale: F-pattern puts the recorded-fact headline top-left — relief first, the
absorbed dialog's confirmation intent (M-1). The CSP's own stake (commission, fear #3) resolves
in slot 2 before the customer-facing job begins; benefit-before-ask (slot 3) legitimizes the
share ahead of the artifact + action zone (fear #2). For n=1 slots 1–6 and 8 all sit above the
fold — the doorstep fastest path (H-6: glance, share, continue). Exactly one primary (per-unit
share) and one secondary (exit) — R3 and the 2-CTA rule hold; per ATTENTION_SPEC R-2 no
interrupt/attention slot exists on this screen.

## renewal-success  (state: success (per-customer shared))

Delta over default — one slot inserted per shared unit; all other slots and their order unchanged:

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 4a | renewal-success.receipt-share-status | status | Mark on a shared unit that its receipt has reached the customer (and when) — the unit reads as completed work at a glance; that unit's share action remains available as a re-send (harmless, idempotent per Journey §4) | within the shared unit, above its share action; fold follows the unit's position | always (on shared units only) |

Ordering rationale: status-before-action inside the unit so a shared unit is legible as done and
the F-scan lands next on the first unshared unit. Unit order itself is the server-given order and
does **not** reshuffle on share — the persona will not protect fragile UI state (§7), and a list
that reorders itself mid-doorstep breaks predictability.

## renewal-success  (state: share-unavailable)

Scoped to the unit whose share attempt failed; the rest of the screen is unchanged. This state's
fallback action **substitutes** the unit's share action, so the screen still carries one primary
and one secondary (R3).

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | renewal-success.share-fallback-status | status | Say plainly that the usual send route did not open — no blame, and explicitly not a money event: the claim is already recorded, only the proof's delivery needs another route | at the affected unit, first in the state's reading order | always (in this state) |
| 2 | renewal-success.share-fallback-action | primary-action | Hand over the same receipt another way (system-level share / copy — mechanism is ui-elements/comms lane, per shipped precedents CODE_TRUTH row 17); replaces the unit's share action as this state's primary | same position as the replaced share action | always (in this state) |

Ordering rationale: reassurance precedes the alternative per the no-blame error doctrine; the
state never dead-ends (Journey §4) and never re-frames a delivery hiccup as a money problem.

## renewal-success  (state: artifact-degraded (partial))

No slot additions, removals, or re-ordering. `renewal-success.receipt-card` renders its
content-complete text form (same internal content order); `receipt-reference` and
`receipt-share-action` are unchanged. Deliberately **no degradation-notice slot**: the screen
never blocks on artifact richness (Journey §4), the text form is fully valid proof, and a notice
would demand interpretation the persona will not do (Persona §7).

Ordering rationale: identical hierarchy is the point — degradation is invisible as a decision;
the proof job and share job are untouched.

## renewal-success  (state: re-entry mode)

Same slot-ids as default (R6 — no renames across states); deltas only:

| # | slot-id | delta in this state | priority | disclosure |
|---|---------|---------------------|----------|------------|
| 1 | renewal-success.headline | Intent adds a recency anchor: this set was recorded, and when — the CSP arrives minutes–hours later, often with the customer asking; claim scope unchanged (Wiom-side only) | above-fold | always |
| 2 | renewal-success.commission-status | Conditional: renders only if the E3 contract (J-BACKEND-RECENT) returns commission fields for the set — never inferred client-side (flag H-REENTRY-CLAIMS) | above-fold when present | always (when server provides) |
| 3–6 | share-benefit / receipt-card / receipt-reference / receipt-share-action | Unchanged — units are the recently confirmed set from the E3 contract; share loop identical | as default | always |
| 7 | renewal-success.batch-context | **Absent** — Journey §4: re-entry mode exits to Home only; no continue decision exists to feed | — | — |
| 8 | renewal-success.exit-action | Single variant: return Home (no pendingCount branch in this state) | above-fold | always |

Ordering rationale: identical scan order to default preserves the learned screen (same slot =
same place); only the exits differ, exactly as Journey §4 rules. The recency anchor answers the
retrieval moment without adding a new slot.

---

## recharge-customer-list

Existing screen; this run touches only the states below the inheritance block. Slot-ids created
here exist only for the delta states.

### recharge-customer-list  (state: loading)
Inherited unchanged from LOCKED VS v1.1 §4.5 (shimmer mirrors loaded layout per design doctrine).
No slots added or re-ordered by this run.

### recharge-customer-list  (state: error)
Inherited unchanged from LOCKED VS v1.1 §4.6 (list-fetch error; retry + back). No slots added or
re-ordered by this run.

### recharge-customer-list  (state: empty)
Inherited unchanged from LOCKED VS v1.1 §13 (including the Home-card race). No slots added or
re-ordered by this run.

### recharge-customer-list  (state: loaded)
Inherited unchanged from LOCKED VS v1.1 §4. No slots added or re-ordered by this run. **EC-1
note (Journey H-1):** after a cold re-entry, lost selections cannot be restored by within-screen
ordering — the verification half of H-1 is answered at the confirm decision state below
(confirm-roster); the restoration half needs contract-level selection memory or an amendment to
this locked state → flag **H-RESELECT**.

### recharge-customer-list  (state: confirm decision)

The irreversibility gate (VS §6.1 retained; container is ui-elements' call). Renders within the
360×720 frame; all slots carry above-fold priority — for large n the roster scrolls internally
while both actions keep above-fold priority (realization is ui-elements' lane).

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | recharge-customer-list.confirm-headline | headline | Name what is about to be committed and its scope: claiming commission for the N customers whose collected cash is in hand — the benefit (claim proceeds) lives here, keeping the surface lean | above-fold | always |
| 2 | recharge-customer-list.confirm-roster | proof | The verification surface (fear #4, H-1): every selected customer by identity with amount, plus the total when n>1 — a scannable check-before-commit; the structural answer to the penalty memory | above-fold; scrolls internally for large n | always |
| 3 | recharge-customer-list.confirm-consequence | support | State calmly that this cannot be undone once confirmed — stakes visible before commit, with no threat or penalty framing (retired-penalty history; tone is copy/wioms-way lane, placement is here) | above-fold | always |
| 4 | recharge-customer-list.confirm-commit-action | primary-action | Commit the claim for exactly the listed set | above-fold | always |
| 5 | recharge-customer-list.confirm-cancel-action | secondary-action | Step back with selections kept (VS T6) — the no-pressure escape | above-fold | always |

Ordering rationale: verification sits between headline and consequence so the eye path is
what → who exactly → what it means → commit. The money-screen trust duty is discharged by
roster + consequence together: nothing irreversible can happen before the user has seen exactly
who and how much (fear #4). One primary, one secondary — R3 holds.

### recharge-customer-list  (state: processing)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | recharge-customer-list.processing-status | status | The claim is being recorded — presented as ONE continuous state covering the whole backend chain (M-1: calculate + release, no intermediate surface; dialog retired), with an expectation cue so waiting never reads as stuck (Persona §7: will not wait without feedback) | above-fold | always |

Ordering rationale: a single slot is deliberate — this state offers no decision and no actions
(back is uninterruptible here per Journey §3); its only job is feedback during the wait. R3 is a
maximum, not a minimum: zero actions is correct for an uninterruptible money commit.

### recharge-customer-list  (state: confirm-failed)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | recharge-customer-list.fail-headline | headline | The claim did not go through — direct and factual, zero user blame | above-fold | always |
| 2 | recharge-customer-list.fail-safety | trust-signal | Safety first (H-7): nothing was recorded, there is no double-claim risk, and the selections are kept (EC-3) — retry costs one tap, not a re-selection under a watching customer | above-fold | always |
| 3 | recharge-customer-list.fail-cause | support | Plain-language cause without blame: network/system trouble — framed wide enough to also cover "these were already confirmed by someone else" (EC-5) without accusing anyone | above-fold | always |
| 4 | recharge-customer-list.fail-retry-action | primary-action | Retry the same claim with the preserved selection set | above-fold | always |
| 5 | recharge-customer-list.fail-dismiss-action | secondary-action | Return to the list without retrying (selections kept) | above-fold | always |
| 6 | recharge-customer-list.fail-help | help | Reach a human about this money failure — last-resort placement (Persona §7: will not call support routinely); destination unresolved → J-ESCALATION-TARGET / flag H-HELP-DEST | above-fold, lowest visual priority | always |

Ordering rationale: error-doctrine order — what happened → money-is-safe reassurance → cause →
forward path (H-7, no-blame). Help is a help-role slot, not a CTA-bar occupant: the two real
choices (retry / dismiss) stay a clean pair, so the 2-CTA discipline holds.

### recharge-customer-list  (state: confirm-unknown)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---------|------|-------------------|----------|------------|
| 1 | recharge-customer-list.unknown-headline | headline | The outcome is not known yet and is being checked — a checking frame that must never read as failure (H-7): the confirm may have registered | above-fold | always |
| 2 | recharge-customer-list.unknown-safety | trust-signal | Why we do not simply resubmit: the claim may already be recorded; checking first protects against confirming twice (fear #4, EC-4) | above-fold | always |
| 3 | recharge-customer-list.unknown-recheck-action | primary-action | Check with the server now — reload truth; if the rows are gone it registered and the receipt is reachable (E3 path) | above-fold | always |
| 4 | recharge-customer-list.unknown-help | help | Human path for the unresolved money state — same last-resort placement and same open destination as confirm-failed | above-fold, lowest visual priority | always |

Ordering rationale: the distinct headline frame IS this state's reason to exist (H-7 — checking,
never failed). Safety explains the single recovery move before offering it (reason-before-ask);
only one action exists by journey design, so this state is the simplest of the four deltas.

---

## recharge-education  (pass-through — out of scope)
States and content owned by shipped v1.2 (Journey §4); this run asserts nothing within-screen.

## home  (external anchor — out of scope)
Not owned by this journey; batch-card content is Constitution/attention-governed (ATTENTION_SPEC
R-1). No slots.

---

## Hand-off notes

Length envelopes use the wiom-design-ux element classes (screen header 40–50 chars; dialog title
30–40; dialog body 80–100; microcopy ≤50; short CTA 2–3 words; descriptive CTA 4–5 words; card
≤5 fields per Constitution ~L304). Envelopes are for copy via the SoT pipeline; component/casing
realization is ui-elements/copy lane. Ruled terms (TERM_RULING): feature term रिचार्ज; artifact
term रसीद (advisory until glossary lock — run plan gates stage 7 on it).

| slot | envelope (element class) | answers |
|---|---|---|
| renewal-success.headline | screen-header class, 40–50 chars incl. count token | absorbed confirmation intent (M-1); fear #1 by **scoping** — Wiom-side recorded only, never portal-success overclaim (H-4) |
| renewal-success.commission-status | microcopy ≤50 chars + amount value; content = server display-ready fields only (spec-author); no client-side time promises | fear #3 (H-3, OQ-5 discipline) |
| renewal-success.share-benefit | microcopy ≤50 chars | fear #5 (H-5); benefit-before-ask for the share |
| renewal-success.receipt-card | card class, ≤5 fields; field labels sentence case; readable standalone at customer baseline (simple Hindi, ~10s) — customer is co-audience; the out-of-app payload mirrors this content (structure = comms-agent) | fear #2 (H-2); EC-7 via identity-first |
| renewal-success.receipt-reference | label ≤20 chars + full id verbatim — **never truncated or abbreviated** (proof value dies with truncation); source: surfacing existing `rechargeTicketId`/`rechargeReferenceId` (CODE_TRUTH row 19 → spec-author) | fear #1 comfort ("right place", H-4) |
| renewal-success.receipt-share-action | short CTA 2–3 words, per unit | H-2; H-6 one-tap doorstep path |
| renewal-success.receipt-share-status | microcopy ≤50 chars incl. when-shared | durable-record legibility (H-5) |
| renewal-success.batch-context | microcopy ≤50 chars incl. count | continue-vs-done context; finish-line motivation |
| renewal-success.exit-action | descriptive CTA ≤4–5 words; server-decided variants (continue / done; re-entry = home only) | no dead ends; low-pressure escape |
| renewal-success.share-fallback-status | body class ≤80 chars; no-blame, not-a-money-event framing | share-unavailable never reads as money failure |
| renewal-success.share-fallback-action | short CTA 2–3 words | no dead end (Journey §4) |
| recharge-customer-list.confirm-headline | dialog-title class 30–40 chars incl. count token | fear #4 setup (H-1) |
| recharge-customer-list.confirm-roster | per-row: identity + amount (2 fields), total row when n>1; no prose | fear #4 verification (H-1); EC-1 verification half |
| recharge-customer-list.confirm-consequence | dialog-body class 80–100 chars; calm; **no penalty vocabulary** (retired-penalty history — wioms-way sensitive) | fear #4 stakes-visibility |
| recharge-customer-list.confirm-commit-action / confirm-cancel-action | short CTA 2–3 words each | commit / no-pressure escape (VS T6) |
| recharge-customer-list.processing-status | microcopy ≤50 chars incl. expectation cue | Persona §7 no-feedbackless-wait; M-1 single-state presentation |
| recharge-customer-list.fail-headline | dialog-title 30–40 chars; no blame | H-7 |
| recharge-customer-list.fail-safety | dialog-body 80–100 chars; safety sentence first in reading order | H-7 money-safe-first; EC-3 |
| recharge-customer-list.fail-cause | dialog-body 80–100 chars; framing must cover EC-5 without blame | H-7 |
| recharge-customer-list.fail-retry-action / fail-dismiss-action | short CTA 2–3 words each | EC-3 one-tap retry |
| recharge-customer-list.fail-help / unknown-help | text-level, 2–3 words; destination pending (H-HELP-DEST) | journey hard rule R3 (human path for money failure) |
| recharge-customer-list.unknown-headline | dialog-title 30–40 chars; **forbidden frame: failure vocabulary** (H-7) | fear #4; EC-4 |
| recharge-customer-list.unknown-safety | dialog-body 80–100 chars | EC-4 no-blind-retry |
| recharge-customer-list.unknown-recheck-action | short CTA 2–3 words (descriptive 4–5 allowed if next-step context needs it) | EC-4 recovery |

**Notes to ui-elements-agent:**
- Per-unit share for n>1: the share affordance is unit-scale, the exit is the only screen-level
  CTA — realization must keep the max-2-CTA screen discipline (unit-row actions are not CTA-bar
  occupants).
- `exit-action` must be visible without scrolling on default render (marked above-fold); if
  realized as a persistent bar, `batch-context` may ride with it.
- Shared units keep their list position (no reshuffle on share).
- Containers for confirm decision / confirm-failed / confirm-unknown / share-unavailable are
  your call; the slot order within each state is fixed here.
- `receipt-reference` requires a realization that preserves the full id (copyable-feel; no
  ellipsis).

**Fear coverage check (Journey §8):** fear #1 → headline scoping + receipt-reference (answered
by scoping, not claiming — no Wiom surface can attest portal-side success); fear #2 →
receipt-card + receipt-share-action; fear #3 → commission-status; fear #4 → confirm-roster +
confirm-consequence (+ unknown-safety); fear #5 → share-benefit (+ receipt-share-status);
competence-performance (H-6) → n=1 all-above-fold ordering; H-7 → fail-*/unknown-* ordering.
No routed fear is without an owning slot.

## Open flags

| Flag | What | Routed to |
|---|---|---|
| H-RESELECT | EC-1 (Journey H-1, restoration half): lost selections after cold re-entry cannot be restored by within-screen ordering; the verification half is answered at confirm-roster, but restoring the selection set needs contract-level selection memory or an amendment to the LOCKED loaded state (pairs with J-SPEC-AMEND / shipped OQ-11) | spec-author (contract/amendment draft); journey-agent awareness |
| H-REENTRY-CLAIMS | In re-entry mode, `commission-status` (and the confirmed-set data behind the receipt units) renders only from what the E3 contract returns — commission fields are unspecified today; slot marked conditional, never client-inferred | spec-author (with J-BACKEND-RECENT) |
| H-HELP-DEST | `fail-help` / `unknown-help` slots are placed per journey hard rule R3, but their destination is unresolved (J-ESCALATION-TARGET open; A0–A5 ladder dormant) — slots exist, target pending | orchestrator |

No H-OVERLOADED: every state holds at one primary action (or zero, for processing) and at most
one secondary. No missing state content: every Journey §4 state is either given a slot ordering
above or explicitly inherited/N-A with its journey reason.
