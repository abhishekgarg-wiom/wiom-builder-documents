# Recharge Belief Model — days, not bills

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design). **Sitting record:** §7 (empty).

**What this file is.** The customer's money-and-days mental model, as doctrine: what the customer already believes about recharge, what Wiom's model asks them to believe differently, what may be taught when, and how value is denominated on customer surfaces. It is the model file; the enforcement rules live in its companion `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md`. **Consumers:** customer-recharge-understanding-agent cites §1–§3 for its `RECHARGE_TEACHING_REVIEW.md` verdicts (RU- flags); customer-payment-flows-agent cites §2 framing rules at the 4→5 checkpoint (PF- flags); customer-hierarchy-agent reads §4 when ordering day-denominated surfaces; customer-copy-agent and customer-language-agent read §1's vocabulary rows; customer-measurement-agent reads §3's comprehension line. This file never names screens, slots, components, or strings — those are other lanes.

**How to read Status.** Per authoring convention (`_build/DECISIONS.md` conv. 2), each row's Status is the status of its SOURCE — LOCKED / BINDING / PRECEDENT / DRAFT / ADVISORY — with the source cited. A DRAFT row guides; it cannot HOLD a run on its own authority. Nothing in this file self-locks. Sitting rulings are cited as "CSP builder workflow-funnel-doctrine §13 sitting record, Sep 8 2026"; their verbatim text is homed there — this file carries only the gloss this bundle records (`RUN_PROMPT.md`), never a from-memory paraphrase. **Honesty rule:** no row states what the customer app does today unless it cites a code-verified profile ("[per CSP inventory @ bbca195]"); everything observed only in Figma or in design-stage prototypes is marked DESIGN-STAGE, and shipped-behavior claims carry `[ASSUMPTION — verify via customer-code-truth-agent]`.

**Terminology note.** This file writes नेट per `glossary-customer-overlay-PROPOSAL.md` — a GLOSSARY_CHANGE_PROPOSAL, DRAFT, awaiting Ashish; the base glossary (LOCKED) still maps Internet → इंटरनेट. Nothing here treats the overlay as decided.

---

## §1 The paradigm — the customer buys days of नेट, not a monthly bill

The product is sold on a mobile-recharge model: no contract, recharge any number of days — the persona canon records the booking-era ladder as "₹23/1 day … ₹565/28" with a ₹10 booking token (`skills/customer-persona-brief/references/customer-personas.md`, product context; today's shipped price ladder is `[ASSUMPTION — verify via customer-code-truth-agent]`). The paradigm shift Wiom asks of the customer is **not** "learn what a recharge is" — it is "apply the recharge model you have used for fifteen years to a home connection, denominated in days you choose."

| # | Rule | Detail | Source | Status |
|---|---|---|---|---|
| RB-01 | **The unit of purchase is the day.** | Money is the price of a chosen number of days (day / week / month shapes: 1–2 / 7 / 14–28), never a recurring monthly liability. A surface that frames the ask as a bill teaches the wrong product. | Adoption doctrine 1 — Wiom teaches "Flexible, Safe, Honest, Recharge-shaped" (`customer-adoption-doctrine.md` §2, this folder, vendored @ bbca195); persona canon product context. | LOCKED (doctrine 1; the day-ladder composition itself is product config, not doctrine) |
| RB-02 | **The inherited mental model is mobile recharge — never re-teach it.** | Ramesh: *"मैं पंद्रह साल से रिचार्ज कर रहा हूँ।"* He knows the recharge model "completely. Explaining it reads as condescension, not education." The walkthrough canon's standing resolution on recharge-model education: "Cut — built for ourselves, not for either." Teach only what is NEW: days of home नेट, chosen duration, no lock-in. | Persona canon, Ramesh "Already knows" row + conflict table (`skills/customer-persona-brief/references/customer-personas.md`, vendored, owner Ashish). | BINDING (persona SoT for the customer lane) |
| RB-03 | **Recharge ≠ payment mechanism.** | Verbatim, doctrine 3: "Recharge is part of the product, not a payment mechanism. Every promotional benefit requires a recharge action." Decision test: "Does this strengthen recharge behaviour, or bypass it?" Auto-extending validity and auto-credited promotional days are named violations. | Adoption doctrine 3 (Recharge Doctrine), LOCKED per the doc's register (`customer-adoption-doctrine.md` §2). | LOCKED |
| RB-04 | **Month is one option, not the default.** | The customer arrives asking "कितना लगेगा?" with a monthly frame; the model must present day/week/month as peer shapes — "month नहीं ज़रूरी." A picker that visually privileges the monthly option re-imports the bill. | Maintainer record `project_recharge_understanding_page.md` (Jul 2026, design-stage); evidence pointer `evidence/payment-psychology/`. | DRAFT |
| RB-05 | **The paradigm's vocabulary: रिचार्ज, never रिन्यूअल, never बिल.** | Glossary Usage Rule 7 (lock ruling 2026-08-27): customer-audience surfaces say रिचार्ज; रिन्यूअल is CSP/technician-only. Separately, naming the recharge ask a बिल contradicts RB-01 — the recorded copy-bug `बिल की अवधि` → `नेट की अवधि` is the canonical example (DESIGN-STAGE finding, Figma frame 178-43895). The glossary's Bill → बिल mapping survives for genuine bill contexts only. | `glossary.md` Usage Rule 7 (LOCKED); maintainer record `project_plan_page_vs_payment_page.md` (Aug 2026) for the बिल finding. | LOCKED (Usage Rule 7) / DRAFT (the no-बिल corollary) |

---

## §2 Anchor rules (DRAFT)

**The anchor, as recorded fact.** Legacy customers paid ₹500/month fixed. The PAYG migration is FORCED at recharge expiry — no opt-out — and the price increase is masked: real 28-day = ₹565, a WLCM coupon renders ~₹500 at payment (≈ the old monthly price, but for 28 days, an effective ~7% increase). Recorded product decisions, 2026-05-21 (maintainer record `project_payg_migration.md`) — Status PRECEDENT (recorded product decision, never sitting-reviewed → tension T-5, §6). Whether this flow ships today in this form is `[ASSUMPTION — verify via customer-code-truth-agent]`.

The rows below are the design consequences. All DRAFT: distilled from the maintainer's payment-psychology explorations (`evidence/payment-psychology/`), locked with the maintainer at design stage only.

| # | Rule | Detail | Source | Status |
|---|---|---|---|---|
| RB-06 | **Price-first presentation re-triggers bill thinking.** | Any number visible on load is instantly compared against the ₹500/month anchor, and the comparison is lost before the paradigm is seen. Hide price until the customer interacts; the first screen teaches the day/week/month shape, numbers reveal on interaction. | `project_recharge_understanding_page.md` (Jul 2026): "any visible number instantly gets compared to their old ₹500/month bias… Price reveals only on interaction." All three explored designs (tap-card / days-slider / reveal-all) lead with the paradigm hero, no price on first paint. | DRAFT |
| RB-07 | **Duration drives; price follows.** | The customer's first choice is days, not rupees. A flow that opens with an amount and derives days from it has inverted the model. | Same exploration; consistent with RB-01. | DRAFT |
| RB-08 | **Total-for-duration framing.** | Show the TOTAL for the chosen days. Never only a per-day rate — it invites arithmetic suspicion (the customer multiplies and distrusts the answer; cf. Sunil: "Any figure that collapses on first check kills every other figure on the same table," persona canon). Never a monthly equivalent — it re-anchors ₹500 and resurrects the bill. Chosen explicitly over per-day and over both-at-once in the design exploration. | `project_recharge_understanding_page.md`, decision recorded as locked with maintainer (design-stage): "Price framing = total for the chosen duration (not per-day)." | DRAFT |
| RB-09 | **Longer-is-cheaper stays implicit.** | Duration economics (longer = cheaper per day) may be baked silently into the ladder (the days-slider design does this "quietly") but is never advertised as a per-day comparison on customer surfaces until the lock authority rules on per-day visibility (→ §6 T-1). | Same record, design B notes. | DRAFT |
| RB-10 | **Escape the anchor by changing the unit — never by discounting the category.** | The LOCKED boundary under every anchor tactic: doctrine 2 (Price Integrity) — "Increasing value, never decreasing price. Never discount the category. ✓ extra recharge days… ✗ percentage discounts, reduced prices, 'today only' pricing." The sanctioned answer to "₹500 feels like a bill" is days and flexibility, not a smaller number. | Adoption doctrine 2, LOCKED (`customer-adoption-doctrine.md` §2). | LOCKED |

---

## §3 The teaching boundary (LOCKED)

The one question this section answers for every run: **is this flow teaching the right thing at the permitted moment?** Every row here is LOCKED or BINDING; customer-recharge-understanding-agent's verdicts cite these rows directly.

| # | Rule | Detail | Source | Status |
|---|---|---|---|---|
| RB-11 | **Before payment, teach ONLY the commercial truth set.** | What I pay today · what I receive · what's refundable · hidden charges (none) · what happens after Welcome Internet — "before payment is requested." Sitting ruling T-02, as this bundle records it: "teach what you pay today; defer how recharge works." No new information at payment (adoption §4 stage 6). | Adoption doctrine §3 (LOCKED); T-02 — CSP builder workflow-funnel-doctrine §13 sitting record, Sep 8 2026 (LOCKED precedent; verbatim text homed there, gloss per `RUN_PROMPT.md`). | LOCKED |
| RB-12 | **The recharge CYCLE is taught during Welcome Internet — not before.** | How recharging works as a rhythm — remaining days, what happens when they run out, how to extend — is deferred to stage 7, where the customer learns by experiencing it: "reinforce remaining days, recharge rhythm, control, next steps" (adoption §4 stage 7); Welcome Internet's purpose is "experiencing flexibility, not free internet — 'make the first recharge feel inevitable'" (adoption §3, principle 4). | WF-24b — CSP builder workflow-funnel-doctrine (LOCKED; gloss per `skills/customer-design-run/SKILL.md`: "what-you-pay-today before payment; the recharge cycle deferred to Welcome Internet"); adoption doctrine §3–§4 (LOCKED). | LOCKED |
| RB-13 | **First Recharge = pure decision.** | Stage 9, verbatim: "No new concepts, no education, only decision." Stage 8's exit condition is that "nothing at First Recharge may feel surprising" — all teaching debt is settled during Guided Adoption or earlier. First Recharge is the acquisition event, not installation (doctrine 8, Experience Before Revenue). | WF-21 — CSP builder workflow-funnel-doctrine (BINDING; "First Recharge = pure decision"; verbatim row homed there); adoption doctrine §4 stages 8–9 + doctrine 8 (LOCKED). | LOCKED / BINDING (WF-21) |
| RB-14 | **Comprehension is verified behaviourally, never assumed.** | "Commercial-model understanding is a measurable milestone, not an assumption" (adoption §3); "the product should never assume psychological progress without evidence" (adoption §5). Stage 4 verifies by clarify-and-continue — "never test intelligence, never block." Teaching claims in a run must name their observable proof; that proof's event contract is customer-measurement-agent's lane. | Adoption doctrine §3, §4 stage 4, §5 (LOCKED). | LOCKED |

**The boundary as a timeline** (normative summary of the rows above — carries their statuses, adds nothing):

| Journey moment (adoption §4) | May teach | Must NOT teach |
|---|---|---|
| Stages 3–6 (model → payment) | The commercial truth set (RB-11), total-for-duration (RB-08) | The recharge cycle; any new fact at payment |
| Stage 7 (Welcome Internet) | The cycle: days, rhythm, control (RB-12) | — |
| Stage 8 (Guided Adoption) | Recharge readiness; settles every remaining surprise | New commercial concepts |
| Stage 9 (First Recharge) | **Nothing. Decision only** (RB-13) | Everything |

---

## §4 Days as the value unit — one event log, two projections

**Scope honesty:** every row in this section is design-stage doctrine distilled from the maintainer's explorations — nothing below is code-verified, and no row asserts shipped behavior. The underlying surface observations are Figma-verified at best (file `8OMg9BTNhVDJxQ5ii10OWj` frames; Splash node 3001:20042 in CA Sep Sprint 2026 — already titled "रिचार्ज वाला घर का नेट") and carry `[ASSUMPTION — verify via customer-code-truth-agent]` as claims about today's app.

| # | Rule | Detail | Source | Status |
|---|---|---|---|---|
| RB-15 | **One event log, two projections.** | The customer keeps a ledger of days; the company keeps a ledger of rupees. These are two projections of one event history, never two content sets: मेरा नेट = destination, present tense, denominated in days (days remaining + end date as hero; no rupee is ever the hero there); भुगतान और रसीदें = archive, past tense, denominated in rupees. रिचार्ज is the only event on both surfaces, projected differently. | Maintainer records `project_plan_page_vs_payment_page.md` + `project_value_architecture_v2.md` (Aug 2026, design-stage). | DRAFT |
| RB-16 | **₹0 is never rendered.** | Service events with no money (free days, इनाम days, मुआवज़ा) are day-ledger events; a rupee ledger either hides them or renders a suspicious "₹0" — so they never appear as rupee rows. | Same records: "₹0 events correctly never appear"; "No ₹0 is ever rendered." | DRAFT |
| RB-17 | **Every value-thing has one home unused, one landing once used — never two at once.** | इनाम lives in मेरे इनाम → becomes days in history. कूपन lives in मेरे कूपन, auto-applies inside the recharge flow → becomes a discount on a receipt. मुआवज़ा has no holding state → becomes days/hours in history. The merged "मेरे पास क्या है" wallet is DEAD (maintainer rejection, 21 Aug 2026: a designer's abstraction that made मेरा नेट do four jobs) — do not reintroduce. | `project_value_architecture_v2.md`, v3 ruling (21 Aug 2026, design-stage). | DRAFT |
| RB-18 | **मुआवज़ा (owed) ≠ इनाम (earned/gifted).** | Compensation for Wiom's own failure is owed, never framed as a gift, never conditional on customer behavior; hours are shown as hours, not rounded into days, and never claimed to move the end date until the system question is answered (→ §6 T-6). Three different things all called इनाम in one chat bubble is the recorded anti-pattern. | Same record (the chat-compensation-message finding + v2/v3 split). | DRAFT |
| RB-19 | **The pinned chat card states truth; it carries no day-funnel.** | Maintainer ruling, emphatic (21 Aug 2026): "sticky states truth · chat does the nudging · header holds the doors." The day-denominated destination hangs off the header door, not the pin. Enforcement on chat surfaces is customer-belief-stabilization-agent's lane; slot order is customer-hierarchy-agent's — this row only records where days do NOT live. | `project_value_architecture_v2.md` v3 (design-stage); `chat-copy-guidelines.md` (DRAFT) for the pinned-truth frame. | DRAFT |
| RB-20 | **The day-calendar is the home mental-model surface.** | A filled day-range calendar reads as one picture of "कब तक चलेगा" — it teaches days-not-bill by looking, not reading (adoption §4 cross-cutting: "understand by looking before reading"). Eleven DESIGN-STAGE explorations exist (three families; range-sweep animation, 1→2→7→14→28 cycle); Jio's calendar-month validity is the recorded precedent for making the END DATE the hero (V6). No variant is chosen; this row licenses the surface class, not a component. | Maintainer record `project_home_recharge_day_calendar.md` (Sep 2026); evidence pointer `evidence/recharge-calendar-iterations/` (shared artifact "ग्यारह रिचार्ज कैलेंडर"). | DRAFT (DESIGN-STAGE explorations) |

---

## §5 Offer tagging conventions — recorded product decisions, 2 Sep 2026

**Status of this whole section: PRECEDENT — recorded product calls (MoM: maintainer `Documents/MoM-recharge-offer-tagging.md`; record `project_recharge_offer_tagging_decisions.md`), taken 2 Sep 2026. They are NOT sitting-locked; Ashish has not reviewed them; they guide runs but cannot HOLD on their own authority.** Doctrine conformance: the construct is extra-days generosity tied to a recharge action — conformant with doctrine 2 (✓ "extra recharge days") and doctrine 3 (benefit requires recharge), both LOCKED.

| # | Convention | Detail | Status |
|---|---|---|---|
| RB-21 | Headline offer = **"up to 14 days free net"** | Free days match the recharge duration 1:1, capped at 14 (2-day → 2 free, 7 → 7, 14 → 14). That 1:1-capped ladder IS the meaning of "up to 14." | PRECEDENT (2 Sep 2026) |
| RB-22 | **1-day recharge carries NO offer tag** | A deliberately bare entry point — it must not look broken next to tagged siblings. | PRECEDENT (2 Sep 2026) |
| RB-23 | **All other durations carry a generic "offer" tag** | Two-tier tagging, lower tier. | PRECEDENT (2 Sep 2026) |
| RB-24 | **14-day carries a distinct "best offer" tag** | Visually differentiated — the strongest offer in the ladder. (Which component/variant realizes "visually differentiated" is customer-ui-elements-agent's lane; the Hindi tag strings are undecided and belong to customer-copy-agent.) | PRECEDENT (2 Sep 2026) |
| RB-25 | **Non-14-day selection → nudge toward 14-day** | Nudge, never block. Nudge mechanics are bounded by the LOCKED floor regardless of this row: adoption §7 no-pressure list + doctrine 5 Operational Honesty (no manufactured urgency). Frequency cap undecided → §6. | PRECEDENT (2 Sep 2026); LOCKED floor cited |
| RB-26 | **Earned reward always visible in the offer section** | On renewal/new recharge the customer's reward is a persistent surface — a standing reason to return — never a one-time confirmation. | PRECEDENT (2 Sep 2026) |

**Recorded open edges of these calls** (carried into §6): the BLOCKING decision on 28/56/84-day durations (MoM options A: all get the 14-day cap / B: long durations get nothing / C: different benefit); reward state on renewal (earned vs balance vs available); zero-reward empty state; interaction with the ₹300 ज़मानत welcome construct and the forced PAYG migration. The persona canon's booking-era product context records "one bounded offer (14+14, first full recharge only)" — whether the 2 Sep per-duration ladder supersedes or generalizes that bounded offer is unreconciled in writing.

---

## §6 Open questions for the lock authority

Rulings table — **EMPTY. Rows are written only by Ashish Agrawal (or a sitting he convenes); the maintainer adds candidate questions below, never rulings.**

| # | Question put to the lock authority | Raised by | Ruling | Date |
|---|---|---|---|---|
| — | — | — | — | — |

**Known tensions** (candidate questions, with sources — ADVISORY until ruled):

- **T-1 · Per-day rate visibility.** RB-08 forbids per-day-only pricing; RB-09 keeps longer-is-cheaper implicit. Is an explicit per-day figure EVER permitted on a customer surface — e.g., against Ramesh's ₹300+/month mobile-data spend (persona canon), where ₹/day is his native arithmetic? Unruled; today's answer is "implicit only."
- **T-2 · The ₹23-message vs ₹10-token tension (persona canon, experiment I1 — unresolved).** ₹23 is the flagship *message*; the booking token is ₹10. Ramesh reads ₹23 as a real purchase ("₹23 मेरी जेब में बड़ी रकम नहीं है…"); Sunil reads too-cheap as a tell. The belief model inherits the question: which number is the paradigm's front door, and does the day-unit teaching (RB-01) ride on ₹23 even where the ask is ₹10?
- **T-3 · 28/56/84-day offer coverage — BLOCKING the recharge-screen design.** MoM options A/B/C (§5). Also: reconcile the 2 Sep ladder with the persona canon's bounded "14+14, first full recharge only."
- **T-4 · Monthly-equivalent framing.** RB-08 bans monthly equivalents, yet the migration reminder strategy (recorded 2026-03-27) anchored the 28-day option as "पूरे महीने का रिचार्ज." Is a duration-word frame ("a full month's recharge") distinct from a price-equivalent frame (₹X/month), or does it re-import the bill the same way?
- **T-5 · The coupon-masked migration price vs the doctrine register.** Real 28-day ₹565 presented as ~₹500 via the WLCM coupon (recorded product decision, 2026-05-21) sits uneasily against doctrine 10 (Trust Through Transparency: "Trust = eliminating surprises") and doctrine 2's ✗-list ("reduced prices"). The doctrine's own rule: "If a proposal violates a doctrine, the proposal should change — not the doctrine." This collision has never been put to a sitting.
- **T-6 · मुआवज़ा hours and the end date.** Do compensation hours extend the end date, and if so must the day-hero read "18 दिन 4 घंटे" (never rounded)? Design-stage prototypes deliberately surface rather than hide this (`project_value_architecture_v2.md` open Q2). Also upstream and unanswered: does the system emit an activation event or only payment-success — without the former, "28 दिन जुड़े" is a promise the app cannot keep (`project_plan_page_vs_payment_page.md` open Q) `[ASSUMPTION — verify via customer-code-truth-agent]`.
- **T-7 · Nudge frequency cap (RB-25).** Unset. Until ruled, any nudge cadence beyond once-per-selection needs an customer-attention-agent ruling (expect AT-GAP) and must clear the §7 no-pressure list.

---

## §7 Sitting record

*Empty. No sitting has reviewed this file. Entries are appended only from a sitting convened by the lock authority, in the CSP builder's §13 format: date · ruling id · verbatim ruling · rows whose Status changes.*

| Date | Ruling id | Ruling (verbatim) | Rows affected | Status change |
|---|---|---|---|---|
| — | — | — | — | — |
