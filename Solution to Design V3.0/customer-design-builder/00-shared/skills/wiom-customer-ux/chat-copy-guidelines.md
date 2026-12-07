# Chat Copy Guidelines — customer-app chat surfaces

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design). **Sitting record:** §11 (empty).

**Scope.** Every customer-read surface inside the in-app chat thread: chat bubbles, pinned context blocks, in-chat text-link CTAs, in-chat nudge copy once admitted. Out of scope: out-of-app channels (customer-comms-agent), whether a nudge may enter the thread at all (customer-attention-agent), final Hindi string resolution (customer-copy-agent, under BELIEF_REVIEW §4 envelopes), CSP/technician chat surfaces (CSP builder — Lane Map handoff row).

**Sources and how Status is assigned.** Per-row Status = the status of the row's SOURCE, not of this file:

- **DRAFT** — Rukmum's working chat-copy guidelines, in force on their work since early 2026, never through a sitting. The bulk of this file.
- **PRECEDENT** — the recorded rendering ruling of Aug 13 2026 (basic native bubbles, never promo cards), flagged by the maintainer multiple times on real deliverables and applied since.
- **LOCKED / BINDING** — where a row coincides with the LOCKED Customer Adoption Doctrine (vendored: `skills/wiom-customer-ux/customer-adoption-doctrine.md`), the LOCKED glossary (`skills/wiom-customer-ux/glossary.md`), or a BINDING WF-row (CSP builder `workflow-funnel-doctrine` @ bbca195, inherited through the customer extract `skills/wiom-customer-ux/workflow-funnel-doctrine.md`), the citation is given and the overlapping CONTENT carries the stronger status. The wording here stays DRAFT until a sitting locks it.

**Honesty note.** Nothing in this file describes what the shipped customer-app chat does today. The chat states in §5 are design doctrine — the states messages are authored FOR — not a claim that the shipped thread implements them. Any claim about current thread behavior is `[ASSUMPTION — verify via customer-code-truth-agent]` unless it cites a code-verified profile from the CSP inventory (↻ @ its commit).

---

## §1 What chat IS / What chat is NOT

| # | Rule | Status | Source |
|---|---|---|---|
| CH-01 | Chat is a **belief-stabilization and execution interface**. Its only purposes: eliminate uncertainty about what the system is doing, and help the customer execute the next step without pressure. | DRAFT | Working guidelines §"What Chat IS" |
| CH-02 | Chat is **NOT** sales, education, persuasion, feature explanation, or brand storytelling. Each of those has a home elsewhere (dedicated screens, onboarding flow, out-of-app comms); the thread is never that home. | DRAFT | Working guidelines §"What Chat is NOT". Coincides with Adoption Doctrine §7 "Teacher, not salesperson" + "Information before offers" (LOCKED) |
| CH-03 | **Existence test:** a message that does not reduce uncertainty or move execution forward should not exist. Delete it; do not soften it. | DRAFT | Working guidelines. Coincides with Doctrine 10 Trust Through Transparency — decision test "Does this reduce uncertainty?" (LOCKED, Adoption Doctrine §2) |

The thread is the customer's running answer to "is this company doing what it said?" Every bubble either strengthens that belief with facts or erodes it with noise. There is no neutral message (Doctrine 1 Paradigm Integrity, LOCKED: no interaction is neutral).

## §2 The three permitted jobs

| # | Job | The customer question it answers | What a passing message does | Status | Source |
|---|---|---|---|---|---|
| CH-04a | **Confirm system state** | "अभी क्या हो रहा है?" | States what the system has actually recorded — payment received, slot booked, complaint registered — as fact, not hope. Mirrors pinned context; never invents state. | DRAFT | Working guidelines §"Chat can ONLY do 3 things" |
| CH-04b | **Clarify next action** | "मुझे अब क्या करना है?" | Names the single next step (the customer's or the system's), who performs it, and when. One step, not a roadmap. | DRAFT | Working guidelines |
| CH-04c | **Reduce anxiety** | "अगर कुछ गलत हुआ तो?" | Pre-answers the failure fear: what happens on delay, on no-show, on refund — only with commitments that are operationally true (Doctrine 4 Promise Integrity, LOCKED). | DRAFT | Working guidelines |

**CH-04 (the gate):** every chat message does exactly one of these three jobs. A message doing none fails CH-03. A message trying to do a fourth job (sell, teach, delight, brand) fails CH-02 — route the content to its owning surface instead.

## §3 Hard exclusions

**CH-05.** The verbatim list, from the working guidelines (Status: DRAFT except where the locked citation is noted — the overlapping content is then LOCKED):

Never:
- **pitch plans** — (coincides with Adoption Doctrine §7 "Information before offers", LOCKED)
- **compare speeds** — (coincides with Experience Philosophy: the app does not teach Mbps, LOCKED, Adoption Doctrine §3)
- **repeat pillar language**
- **say "best/fast/amazing"**
- **upsell**
- **create urgency** — (coincides with Doctrine 5 Operational Honesty + §7 no-pressure list: no "Limited Time", no "Only Today", no countdowns — LOCKED)
- **say "offer/limited/benefit"** words

These are exclusions on the THREAD, not on the product: an offer may exist, a reward may exist — they live on dedicated screens and reward pages. When an admitted in-chat nudge must reference one, it does so in system-state language ("आपके रिचार्ज पर 14 दिन जुड़े हैं" is a state; "limited offer!" is a pitch) — the admission decision itself is customer-attention-agent's lane, bound by the LOCKED no-pressure list.

## §4 Precedence — Pinned Context > Chat > Human Agent

| Layer | Role | Properties |
|---|---|---|
| **Pinned context** | Authoritative system truth | Always visible, stable, single source of truth for current state |
| **Chat** | Interpretation + exception handling | Reactive, human, contextual — explains and extends the pinned truth, never replaces it |
| **Human agent** | Last-resort exception handling | Inherits both; never contradicts pinned context either |

| # | Rule | Status | Source |
|---|---|---|---|
| CH-06 | The precedence order is **Pinned Context > Chat > Human Agent**. Lower layers interpret; they never outrank. | DRAFT | Working guidelines §"Rule of Precedence" |
| CH-07 | Chat must **never override, contradict, or disagree with** pinned context. If chat and pinned context would diverge, the pinned context is wrong or stale — fix the state, not the copy. A bubble papering over a stale pinned block is a defect (BS- flag), not a workaround. | DRAFT | Working guidelines §"Pinned Context vs Chat" |
| CH-08 | Chat must **not re-state full status repeatedly**. The pinned block carries the status; bubbles carry the delta — what changed, what's next, what to do. A bubble that reads like the pinned block is redundancy, fails CH-03. | DRAFT | Working guidelines |

Division of labor: pinned context answers CH-04a permanently; bubbles mostly do CH-04b and CH-04c, plus CH-04a at the moment of a state CHANGE. Which slots exist inside a pinned block is customer-hierarchy-agent's lane; whether the ladder of states is right is customer-journey-agent's lane; this file governs what the words may claim.

## §5 The chat-state frame — the four recorded states

**CH-09.** Every chat message is authored FOR a named chat state, with that state's belief job. A message with no state is unanchored copy — reject at review. The four recorded states (working guidelines, Status: DRAFT):

| State | Belief job | What messages do | What messages must NOT do |
|---|---|---|---|
| **S1 Post-payment / pre-assignment** | Stabilize belief + set timeline | Confirm money is received and safe (Doctrine barrier: Risk — "will I lose my money?"), state what happens next and by when. The highest-anxiety window: the customer has paid and holds nothing yet. | Celebrate, market, or go silent. Silence here is the defect. |
| **S2 Assignment confirmed** | Create predictability | Name the concrete next event (who comes, when, what they do). Make tomorrow boring. | Introduce new commercial information (coincides with WF-18 no-new-information logic, BINDING, for money surfaces). |
| **S3 Day-of installation** | Operational coordination | Logistics only: timing, access, what the customer needs ready. Short, actionable, present-tense. | Explain the product, pitch anything, or pre-sell the recharge. |
| **S4 Post-install day 0–2** | **Confirm normalcy, NOT delight** | Confirm the system sees the connection working; tell the customer what normal looks like and what to do if it doesn't. | Manufacture delight ("amazing!", confetti-register copy). Normal working internet is the promise kept — state it flatly. The delight surfaces (rewards, Welcome Internet moments) live outside the thread. |

### §5b Post-install life states — DRAFT extension

These states were not in the recorded four; they are the maintainer's extension for the post-install life of the thread. Status: DRAFT throughout except the cited constraint rows. The persona ground under all of §5b is itself a marked gap: post-install moments are U5 extrapolations (see `skills/customer-persona-brief/` — zero walkthrough coverage).

| State | Belief job | Rule | Status / Source |
|---|---|---|---|
| **S5 Net down / slow** | **Transfer-of-problem belief** | The customer's JTBD is not "fix it now" — it is "believe the problem is now Wiom's, not mine." The message confirms the complaint is registered as a system fact (ticket id / pinned state change), states who acts next and the honest window, and removes the need to call to re-transfer the problem. A chat that collects the complaint but leaves the burden on the customer to call has done nothing. | DRAFT — maintainer's net-down call-deflection diagnosis (2026). That the shipped chat today routes net-down to a CC call is `[ASSUMPTION — verify via customer-code-truth-agent]`; the ~1050 calls/day evidence is design-stage, not code-verified. |
| **S6 Expiry / grace** | Neutral state, no pressure | Expiry and grace messages are **neutral state confirmations**: days remaining / state entered, the next action available, nothing else. No urgency language, no loss-framing, no countdown theatrics — expiry is a normal state of a recharge-shaped product (Doctrine 3, LOCKED), not a failure to monetize. | Neutrality constraint: **WF-27 (BINDING** — CSP builder workflow-funnel-doctrine @ bbca195, inherited via the customer extract). State framing here: DRAFT. |
| **S7 Pause ("ब्रेक")** | Neutral, never punished | A declared pause is acknowledged in the customer's frame — "ब्रेक" — as an accepted, reversible state (Doctrine 7 Flexibility, LOCKED: the customer constantly feels "I remain in control"). No guilt copy, no win-back pressure in the thread, no penalty tone. Welcome-back on return confirms state, not gratitude theater. | DRAFT — pause declaration design work (spec v1.1, design-stage, not verified against code). The term "ब्रेक" over "pause" on customer surfaces is a customer-language-agent item, not yet a glossary row — strings using it carry a PC until ruled. |

## §6 CTA rule

| # | Rule | Status | Source |
|---|---|---|---|
| CH-10 | In-chat CTAs read **as if the customer is writing back** — conversational reply style, first-person where natural ("इनाम देखें", "रिचार्ज करके रिडीम करें" shapes — illustrative, not canonical strings). A chat CTA is the customer's next utterance, not a marketing button label. | DRAFT | Working guidelines §"CTA Rule" |
| CH-11 | The screen-CTA rules in `design-rules.md` (declarative, sticky bar, max-2, enabled-gating) govern SCREEN CTAs. In-thread CTAs are governed by CH-10 + §8 (text-link form) instead; applying the screen CTA component inside a bubble is a §8 violation. | DRAFT — boundary note authored here, not yet ruled | This file; rendering form per the Aug 13 2026 ruling (PRECEDENT) |

## §7 The 5-point checklist

**CH-12.** Every chat message must pass **ALL FIVE**. Verbatim (working guidelines, Status: DRAFT; items 1–2 coincide with Doctrine 10 and Doctrine 4, LOCKED):

1. Does this reduce uncertainty?
2. Does this reflect real system state (not hope)?
3. Does it avoid creating obligation or pressure?
4. Could user misinterpret as sales push? (If yes → reject)
5. Can user now correctly narrate "what happens next"?

One failure rejects the message — there is no 4-of-5 pass. Point 2 is a system-truth gate: if the backend cannot assert the state, the message may not claim it (`[ASSUMPTION — verify via customer-code-truth-agent]` on any state the run has not verified). Point 5 is the test of CH-04b done right: the customer can retell the plan to someone else without the app open.

## §8 Rendering rule — basic native bubbles only

| # | Rule | Status | Source |
|---|---|---|---|
| CH-13 | Chat messages render as **basic native bubbles**: a plain bubble with plain text, an optional hero image inside the bubble, a timestamp, and — only when an action is needed — a **subtle text-link CTA** (divider line + brand-colored text link). **Never**: gradient or colored promo backgrounds, shimmer/shine/wobble animations, bordered "card" containers, or filled CTA buttons inside a chat message. | **PRECEDENT** — maintainer ruling, recorded Aug 13 2026, flagged multiple times on real deliverables; carried in the Lane Map's ui-elements row (`_build/LANE_MAP_CANON.md`) |
| CH-14 | Flashy treatments (reward reveals, celebration moments, offer visuals) live on **dedicated screens, modals, and reward pages** — reached FROM the thread via a text-link CTA, never rendered IN it. | PRECEDENT — same ruling |

Why this is doctrine and not styling taste: a promo card in the thread makes the system voice read as marketing, which collapses CH-01 (the customer stops believing status messages because the same voice also sells). The bubble form IS the belief claim. Which DS component/variant/token realizes the bubble is customer-ui-elements-agent's lane; this section fixes only the class of form.

## §9 Copy style

| # | Rule | Status | Source |
|---|---|---|---|
| CH-15 | Language: **Hindi and English** as the surface demands. Every message is **USEFUL, CONCISE, PRECISE**. No repetition, no redundancy — across the message and across the thread (see CH-08). | DRAFT | Working guidelines §"Copy Style" |
| CH-16 | Term choice defers to the shared glossary (**LOCKED**, owner Ashish): रिचार्ज on customer surfaces, रिन्यूअल never (Usage Rule 7, lock ruling 2026-08-27); prefer "सिर्फ" over "मात्र" in chat (Usage Rule 5); स्टेटस over स्थिति in app UI (Usage Rule 4). The customer-overlay terms (नेट / नेट सेटअप / लगाना) are a **DRAFT glossary change proposal** (`skills/wiom-customer-ux/glossary-customer-overlay-PROPOSAL.md`) — advisory until Ashish rules; strings they would change carry a PC. | Glossary rows LOCKED; overlay DRAFT | `skills/wiom-customer-ux/glossary.md`; DECISIONS.md convention 3 |

Register: the LOCKED teacher-not-salesperson register (Adoption Doctrine §7) plus §6 language philosophy — the customer's mental model (घर का नेट, recharge, पढ़ाई, काम), never telecom vocabulary. Final string resolution is customer-copy-agent's lane under the CUSTOMER register; this file constrains what those strings may claim and sound like.

## §10 How the lanes consume this

- **customer-belief-stabilization-agent** — the VERDICT lane for this file. Reviews chat-surface structure and intent against §1–§8; produces `BELIEF_REVIEW.md` (REQUIRED at stage 7 when the key set contains chat-surface keys; on-demand after stage 2 on chat-heavy journeys). Violations flag **BS-**. It never writes final Hindi strings.
- **customer-copy-agent** — resolves every chat-surface key under BELIEF_REVIEW §4 envelopes and **logs the §7 checklist per chat key** (all five, pass/fail, in its output) — a chat key shipped without its checklist record is a design-qa finding. Illustrative shapes in this file are not canonical strings.
- **customer-ui-elements-agent** — enforces §8: bubble class, text-link CTA, no promo-card components in the thread (its Lane Map row already carries the clause). Component gaps route GAP → ds-steward.
- **customer-journey-agent / customer-hierarchy-agent** — §5's state list is doctrine input: the thread's state ladder is journey structure (new or merged states are J- territory, not a copy edit); pinned-block slot order is hierarchy's. Neither lane may add a state that has no belief job.
- **customer-attention-agent** — decides whether a nudge ENTERS the thread (LOCKED admission constraints: Adoption Doctrine §7 no-pressure list + Operational Honesty). This file governs only what an admitted message says and how it renders. Unruled event classes stay AT-GAP.
- **customer-comms-agent** — out-of-app ladders are out of scope here, but a push/WhatsApp message that deep-links into the thread must land on a state whose pinned context already tells the truth it promised (CH-07).
- **customer-wioms-way** — tone/values verdict on everything above; its pass gates ship of customer-read values (W-10).
- **customer-design-qa-agent** — cites this file **at DRAFT status**: conformance findings against DRAFT rows are advisory and cannot HOLD a run on this file's own authority (customer-design-run R8); findings against rows carrying LOCKED/BINDING/PRECEDENT sources (CH-05's locked overlaps, S6's WF-27, CH-13/14) cite those sources directly.

Relationship to the chat doctrine: `doctrines/Belief_Stabilization_Doctrine_v0.1_DRAFT.md` is the lane doctrine (what the belief-stabilization lane rules on); this file is the working copy guideline the doctrine absorbs. On conflict, the doctrine file wins and this file is amended in the same change.

## §11 Sitting record

*(Empty — entries are made only by a sitting with Ashish Agrawal. Nothing in this file is locked until recorded here.)*

| Date | Ruling | Rows affected | Status change |
|---|---|---|---|
| — | — | — | — |
