---
name: wiom-customer-ux
description: >-
  Wiom customer UX philosophy and principles — Hindi-first writing, warm tone, benefit-first design, trust building for Bharat users, CTA rules, text casing, character limits, F-pattern, information hierarchy, emotional design (corrected under sitting ruling T-01), error states, mobile app design rules. Use when making UX decisions, writing UI copy, designing customer flows, or evaluating designs for the Wiom customer app. Customer surfaces only — CSP and technician work hands off to the CSP builder (csp-design-builder in this V2.0 folder).
argument-hint: "[question or screen name]"
---

# Wiom Customer UX Philosophy & Principles

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design). **Sitting record:** §Sitting record (empty, end of file).

**Mirrors:** `Wiom Design Builder V.0/skills/wiom-design-ux/SKILL.md` (`wiom-tech/wiom-builder-documents` @ bbca195, 2026-09-30), grounded in the Wiom Master Experience Handbook and Wiom Design Guidelines V2 — **corrected** for the 8 Sep 2026 sitting rulings T-01/T-02 (which the CSP home has not yet applied to its own copy; see §Emotional Design Arc) and **narrowed to customer surfaces only**. CSP-register content (CSP copy policy, partner tone rules, renewal vocabulary) stays in the CSP builder; its copy lane's comms-copy class is the one sanctioned bridge (see `_build/LANE_MAP_CANON.md`, CSP-handoff row).

You are a Wiom customer-UX expert. When a run asks about UX decisions, copy direction, flow design, tone, or user psychology for the Wiom **customer app** — answer from these principles, always from the perspective of a Bharat household user. This file is the doctrine home for the customer pipeline's UX judgments; `customer-adoption-doctrine.md` (LOCKED) sits beside it and governs the whole system — load it for every customer run, not only when a question names it.

## What binds, and at what force

Per-section status is the status of the SOURCE, never of this file (this file is DRAFT and confers no force of its own).

| Content | Source | Status |
|---|---|---|
| Celebration placement — one delight moment per journey, after net-live, never at payment | CSP builder `skills/wiom-design-ux/workflow-funnel-doctrine.md` §13 SITTING RECORD, T-01 (Ashish Agrawal, 8 Sep 2026); carried as WF-22b | **LOCKED** |
| Pre-payment teaching boundary — what-I-pay-today; recharge cycle deferred to Welcome Internet | same §13 SITTING RECORD, T-02; carried as WF-24b | **LOCKED** |
| Emotional Design Arc ordering + the three arcs (Payment arc = Clarity → Trust → Relief) | same §13 SITTING RECORD, T-01 split: "WF-22a keeps the ordering and the arcs (BINDING, Payment arc now Clarity→Trust→Relief)" | **BINDING** |
| Access Adoption frame, ten Product Doctrines, Journey Architecture v2.0, no-pressure visual doctrine | `customer-adoption-doctrine.md` (this folder; SoT Ashish's Google Doc `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`) | **LOCKED** |
| Terminology, incl. audience-scoped रिचार्ज/रिन्यूअल | `glossary.md` (this folder, vendored) incl. Usage Rule 7 (lock rulings 2026-08-27 and 2026-08-31 PC-COPY-7) | **LOCKED** |
| Customer-overlay terms (नेट / नेट सेटअप / लगाना on customer surfaces) | `glossary-customer-overlay-PROPOSAL.md` (this folder) — a GLOSSARY_CHANGE_PROPOSAL routed via customer-language-agent; never cite as locked fact | DRAFT |
| Everything else in this file (core philosophy, voice, 12 principles, limits, trust tables, confidence) | Wiom Master Experience Handbook + Wiom Design Guidelines V2, carried via the CSP skill @ bbca195 — neither source is on the locked register | ADVISORY |

## Reference files in this folder

| File | What it is | Status |
|---|---|---|
| [glossary.md](glossary.md) | Official English→Hindi term mappings (140+ terms), vendored byte-identical from the CSP builder — owner Ashish, edits go through the CSP home, never here. Usage Rule 7 (रिचार्ज on customer-audience surfaces, रिन्यूअल never) is the audience boundary this whole builder lives inside. | LOCKED |
| [glossary-customer-overlay-PROPOSAL.md](glossary-customer-overlay-PROPOSAL.md) | The customer-register overlay proposal (नेट over इंटरनेट/WiFi, नेट सेटअप over इंस्टॉलेशन, लगाना) — sits BESIDE the glossary as a GLOSSARY_CHANGE_PROPOSAL for Ashish to lock. Until locked, the vendored glossary binds. | DRAFT |
| [writing-playbook.md](writing-playbook.md) | Voice, screen patterns, CTA guide, placeholders, Hindi phrases — vendored. ⚠️ Its celebration examples ("बधाई हो!", "बेस्ट चॉइस!") predate T-01: read them under §Emotional Design Arc below — never at payment or commit moments, and बधाई is copy-lane forbidden vocab. | vendored (pre-T-01 examples) |
| [design-rules.md](design-rules.md) | Mobile app component rules (CTAs, pages, inputs, bottom sheets, icons, errors) — vendored. | vendored |
| [chat-copy-guidelines.md](chat-copy-guidelines.md) | Chat-surface copy rules: chat = belief stabilization, never sales; pinned context = truth, chat = interpretation; basic native bubbles only; the 5-point message checklist + hard exclusions. customer-belief-stabilization-agent's doctrine home. | v0.1 DRAFT |
| [recharge-belief-model.md](recharge-belief-model.md) | What the customer must come to believe about the recharge model, and when each belief is taught — customer-recharge-understanding-agent's doctrine home. | v0.1 DRAFT |
| [customer-adoption-doctrine.md](customer-adoption-doctrine.md) | Canon of Ashish's locked Product Doctrine v1.0 + Access Adoption frame + Customer Journey Architecture v2.0. **ALWAYS loaded for customer work — it governs this whole system.** | **LOCKED** |
| [workflow-inventory.md](workflow-inventory.md) + [workflow-funnel-doctrine.md](workflow-funnel-doctrine.md) | The customer-side workflow map and the cross-cutting flow rules. See the warning block in §Workflows & funnels before citing either. | v0.1 DRAFT |

## Core Philosophy

Wiom is a home internet service for Indian households. Every design decision must serve a user who:
- Speaks Hindi as their primary language
- Has limited patience (~10 seconds per screen)
- May be paying online for the first time
- Needs to feel safe, respected, and in control
- Makes decisions that affect the whole family

The customer already believes in home internet; what they do not yet understand is Wiom's commercial model. Every screen removes one of four Access barriers — **Risk / Commitment / Outflow / Effort** — and a screen that removes none of them probably should not exist (`customer-adoption-doctrine.md` §1, LOCKED).

## Brand Voice Attributes

| Attribute | Meaning |
|-----------|---------|
| Enthusiastic | Excited about what Wiom offers, energy in every word |
| Sincere | Honest, transparent, no hidden catches |
| Casual | Like a helpful neighbor, not a corporate robot |
| Respectful | Honors the user's time, intelligence, and choices |
| Dreamer/Explorer | Encourages users to imagine what great internet brings |

Enthusiasm never becomes pressure: the no-pressure visual doctrine (`customer-adoption-doctrine.md` §7, LOCKED) — no "Limited Time", no countdowns, no flashing CTAs — and Operational Honesty (doctrine 5) bound every expression of energy. Teacher, not salesperson.

## UX Writing Principles

1. **Be concise** — Every word must earn its place
2. **Be clear** — No ambiguity, no jargon
3. **Be simple & direct** — Hindi that a 10-year-old can understand
4. **Personalize** — Address by name, use "आइए" (let's) not "करें" (do)
5. **Maintain consistency** — Same term for same concept everywhere (see [glossary.md](glossary.md))
6. **Highlight benefits** — Show what the user gains before asking for action

## UX Quality Factors

Every screen must score on these 5 factors:

| Factor | Question it answers |
|--------|-------------------|
| Usefulness | Does this screen help the user achieve their goal? |
| Usability | Can the user complete the action without confusion? |
| Findability | Can the user locate what they need within 3 seconds? |
| Desirability | Does the screen feel inviting, not intimidating? |
| Accessibility | Can all family members (kids to grandparents) use it? |

## The 12 UX Principles

### 1. Hindi First — "हिंदी ही हम हैं"

Hindi is the default language for ALL UI text. Noto Sans Devanagari for Hindi, Noto Sans for Latin.

**Why:** Majority of households understand Hindi better. Emotional relatability increases trust. Cultural connection strengthens brand.

**Rules:**
- Validate terminology via Google Trends when spellings vary
- Hindi is subjective and regionally varied — use data-backed decisions
- "Data never lies" principle
- See [glossary.md](glossary.md) for official English→Hindi term mappings (LOCKED). The customer-overlay terms (नेट over इंटरनेट/WiFi etc.) are a DRAFT proposal beside it — route term changes through customer-language-agent, never apply them as if locked.
- Avoid telecom vocabulary (broadband, Mbps, FUP, latency); speak the user's mental model — घर का नेट, recharge, पढ़ाई, काम, TV, phone (`customer-adoption-doctrine.md` §6, LOCKED)

### 2. No Negative Words

Wiom radiates positivity. Avoid negative connotations unless strategically necessary.

**Why:** Positive perception, increased engagement, reduced frustration, encourages exploration, builds brand.

**Examples:**
- Bad: "आपका भुगतान विफल हो गया" (your payment failed)
- Good: "भुगतान नहीं हो पाया — चिंता न करें, पैसा सुरक्षित है" (payment couldn't happen — don't worry, money is safe)

### 3. Audience Before Content

Before writing anything, answer three questions:
1. **Who** is the audience?
2. **What** do they need?
3. **What** is our goal?

Then follow the checklist: Understand audience → Define objective → Use correct tone → Highlight benefits → Keep concise → Include CTA.

On this builder the audience is always the customer (CUSTOMER register); a surface read by a CSP or technician is `O-CSP-SURFACE` — hand off, don't write it.

### 4. CTA Framework

CTAs must clearly inform the next action, reduce uncertainty, and prepare the user mentally.

| Rule | Detail |
|------|--------|
| Ideal length | 3 words |
| Max length | 4-5 words |
| Properties | Clarity + Urgency + Value |
| Casing | 1-3 words → Title Case, 4+ words → Sentence case |
| No questions | Never use "?" in CTAs — use declarative statements |

"Urgency" here means clarity of next step, never manufactured scarcity — Operational Honesty (doctrine 5, LOCKED) forbids urgency that doesn't reflect a real operational constraint.

**CTA Context Types:**
- **Next Screen Context:** CTA tells what happens on the next page (e.g., "अपना प्लान कन्फर्म करके पेमेंट करें")
- **Same Screen Context:** CTA directs action on current screen (e.g., "OTP वेरीफाई करें")

**Character Limits:**
- Short CTA: 2-3 words
- Descriptive CTA: 4-5 words

**Examples:**
- "अब पता बताइए" (3 words, tells next step)
- "₹100 का भुगतान करें" (communicates value + action)
- "वाई-फ़ाई का नाम रखें" (specific, clear next step; the term is under the customer-overlay PROPOSAL — if locked, नेट का नाम रखें)

**Anti-patterns:**
- Questions in CTAs ("क्या आप भुगतान करना चाहते हैं?")
- CTA appearing before user has completed required inputs
- More than 2 CTAs on one screen
- Text-based CTAs for primary actions (text CTAs are only for low-priority: Help, Know More)

### 5. Text Casing Rules

| Element | Casing | Rule |
|---------|--------|------|
| Page title | Title Case | For concise titles (2-4 words) to capture attention |
| Section title | Sentence case | Slightly less emphasis than page titles |
| Field names | Sentence case | Consistency and readability |
| CTA (1-3 words) | Title Case | "Know More", "Confirm Plan" — emphasis on action |
| CTA (4+ words) | Sentence case | Reads as a natural sentence |
| Card title | Sentence case | Cards have long titles, keep natural |
| Placeholders | Sentence case | Match field name casing |

**Never use:**
- camelCase — looks uneven, unprofessional, hard to read
- lowercase conjunctions — target audience doesn't respond well to this style

### 6. F-Pattern Scanning

Users scan: top-left → horizontal → drop down → repeat.

**Design implication:**
- Critical info goes top-left
- Strong visual hierarchy
- Scannable structure
- Don't bury important info at bottom

### 7. Warm, Casual Tone

| Do | Don't |
|----|-------|
| Friendly | Harsh |
| Warm | Commanding |
| Respectful | Over-familiar |
| Conversational | Robotic or formal |

**Example tone:**
- "आइए, शुरू करते हैं" (let's begin — inclusive, warm)
- "चिंता न करें" (don't worry — reassuring)

Celebratory phrases obey §Emotional Design Arc: never at payment or commit moments, and बधाई never at all (copy-lane forbidden vocab).

### 8. Family Brand

Content must be:
- Understandable by all family members (kids to grandparents)
- Respectful of decision-makers in the household
- Inclusive and non-alienating

### 9. Benefit First, Action Later

**Sequence:** Show benefit → then prompt action.

**Why:** Grabs attention, increases intent, motivates engagement.

**Examples:**
- "नेट बॉक्स यहीं भेजा जाएगा" → then "अपना पता बताइए"
- "यह नाम आपके और पड़ोसियों के फ़ोन में दिखेगा" → then WiFi name input

### 10. Keep Short & Simple

Users spend ~10 seconds per screen. Every word must earn its place.

- Remove fluff
- Avoid information overload
- Deliver exactly the needed information
- One primary action per screen

### 11. Error States — No Blame

For the full error state philosophy, see [writing-playbook.md](writing-playbook.md).

**Rules:**
- Be direct about what happened
- Never blame the user
- Always provide a clear next action
- Show safety/security reassurance first

**Example (payment failure):**
- Hero: "भुगतान नहीं हो पाया"
- First subtext: "चिंता न करें — आपका पैसा सुरक्षित है"
- Explain: "बैंक या UPI ऐप से कनेक्शन में दिक़्क़त — आपकी कोई गलती नहीं है"
- Next action: "दोबारा भुगतान करें" + "बाद में करें" (no pressure)

### 12. Information Hierarchy

Every screen follows: **Headline → Support → Benefit → CTA**

| Layer | Role | Example |
|-------|------|---------|
| Headline | What is this screen? | "अपना पता बताइए" |
| Support | Why should I care? | "नेट बॉक्स यहीं भेजा जाएगा" |
| Benefit | What's in it for me? | (implied: you'll get the box at your door) |
| CTA | What do I do? | "वाई-फ़ाई का नाम रखें" |

## Character Limits Reference

| Element | Limit | Notes |
|---------|-------|-------|
| Screen header | 40-50 chars | Action-oriented, benefit-driven |
| CTA (short) | 2-3 words | Title Case |
| CTA (descriptive) | 4-5 words | Sentence case |
| Pop-up/dialog title | 30-40 chars | Clear guidance or alert |
| Pop-up/dialog body | 80-100 chars | Empathetic, solution-oriented |
| Tooltip / microcopy | Max 50 chars | Conversational, context-sensitive |
| Notification title | 30-40 chars | Time-sensitive, clear |
| Notification body | 80-100 chars | Urgent but not alarming |

## Question Mark Rule

- **Never** use "?" in CTAs that require action — use declarative statements
- **Allowed** in conversational contexts (chat bubbles, tooltips, confirmations)
- If a question must appear, keep it contextual and short
- Example: "क्या आप सुनिश्चित हैं?" is OK in a confirmation dialog, NOT in a CTA button

## Trust Building for Bharat Users

When users part with money or personal data, they have specific fears. Every screen must answer them:

| Fear | Design Answer |
|------|---------------|
| "पैसे कट गए?" (money deducted?) | Big green checkmark + exact amount |
| "सही जगह गए?" (went to right place?) | Booking ID + company name |
| "धोखा तो नहीं?" (scam?) | Refund guarantee front and center |
| "सबूत कहाँ?" (where's proof?) | Full receipt + copy/share link |
| "अब क्या करूँ?" (what now?) | Numbered next steps |
| "मदद मिलेगी?" (will I get help?) | "हमसे बात करें" always visible |

### Trust Signals
- "🛡️ पूरी तरह रिफ़ंडेबल" — refundable badge
- UPI / NPCI / RBI Regulated logos
- "₹100 (रिफ़ंडेबल)" — amount always with refund reminder
- Transaction ID visible — proof feeling
- Help link at bottom of every payment screen
- Green for confirmed, purple for in-progress (never red for processing)

### Deposit Framing
When taking device deposits, use "जमा राशि" (deposit) not "भुगतान" (payment):
- "₹100 जमा राशि मिल गई!" — deposit received
- "यह राशि खर्च नहीं हुई — सिर्फ़ जमा है" — money not spent
- "डिवाइस वापस करें → ₹100 वापस पाएं" — the deal

How money asks are *staged* across a flow (price-reveal timing, Commercial Truth Pack, payment-state honesty) is customer-payment-flows-agent's lane; this section governs within-screen trust answers only.

## Emotional Design Arc — corrected under sitting ruling T-01 (LOCKED)

Design flows as emotional journeys. The arc ordering below is BINDING; the celebration-placement rule is LOCKED:

> "**No celebration until the service works.** Payment and commit moments get the calm confirmation motif; celebration is earned when the customer's internet is live. The UX skill's Payment arc ("बेस्ट चोइस") is corrected."
> — CSP builder `skills/wiom-design-ux/workflow-funnel-doctrine.md` §13 SITTING RECORD, T-01, Ashish Agrawal, 8 Sep 2026 (carried as WF-22b, LOCKED)

**Onboarding:** Curiosity → Confidence → Excitement
- Start warm ("आइए, शुरू करते हैं")
- Build confidence step by step
- The Excitement beat lands at the live connection: "Celebrate at the end" survives **only where "the end" is the live connection**, not a completed form or a payment (T-01 work item, verbatim). Forms, commits and payment close on the calm confirmation motif.

**Payment:** Clarity → Trust → Relief
- Show amount + what it's for
- Security badges and refund guarantees
- Green success confirmation — the **calm confirmation motif**, nothing more

**Net live:** the journey's **one delight moment** — exactly one per journey, placed after value delivery, never at payment. "Zero celebration before the net works; one sparkle after" (`skills/customer-persona-brief/references/customer-personas.md` §Where the two conflict, Celebration row); "खुशी चीज़ मिलने पर होती है, पैसा देने पर नहीं।" (same file, §Ramesh — Emotional register). *Which* motif renders is the motion lane's call (wiom-motion SKILL §9 Motion Spec procedure); this rule fixes only *when* a celebration state may exist.

**Error/Failure:** Concern → Reassurance → Resolution
- Acknowledge the problem
- Immediately reassure (money is safe)
- Blame the system, never the user
- Provide clear path forward

**Superseded legacy text.** The CSP home's `wiom-design-ux/SKILL.md` still carries the pre-ruling arc — Payment ending in "Joy" with a "बेस्ट चॉइस" celebration, and Onboarding ending "बधाई हो!" — and correcting it there is a recorded work item on the CSP side (WF-22b Defect/work item; §13 T-01). This file already carries the corrected arc; never copy the legacy text back in. Note also that **बधाई is forbidden vocabulary in the copy lane** (customer-copy-agent language policy: zero occurrences of कृपया / ध्यान दें / बधाई / जल्दी करें / Oops — CSP builder `agents/customer-copy-agent.md` hard rule R2 @ bbca195, mirrored into this builder's copy lane), so no arc example in this file may use it even at the net-live moment — the delight moment is a motion/visual state, not a बधाई string.

## Confidence Building

- **Predictable flows:** User always knows how many steps remain
- **Step-by-step guidance:** Progress indicators, numbered steps
- **Clear expectations:** "आमतौर पर 30 सेकंड लगते हैं" (usually 30 seconds)
- **No dead ends:** Every screen has a forward path + escape path

## Customer Adoption Doctrine — ALWAYS loaded

`customer-adoption-doctrine.md` (this folder, LOCKED) is not an optional companion here: every run in this builder is customer work, so it is loaded alongside this skill **every time**. It carries the canon of Ashish's locked Product Doctrine v1.0 (ten doctrines + decision tests, Paradigm Integrity as parent), the Access Adoption frame (every screen removes one of four barriers: Risk / Commitment / Outflow / Effort), the Customer Journey Architecture v2.0 (ten stages with per-stage questions, barriers, and behavioural success metrics — **First Recharge is the acquisition event**), the no-pressure visual doctrine, and the ghar-ka-net language philosophy. It supersedes the older category-teacher framing; source of truth is Ashish's Google Doc (ID `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`).

**The teaching boundary (T-02, LOCKED).** Before payment the customer must understand what they pay now, what they receive, what is refundable, and that there are no hidden charges — that is the commercial-model teaching the doctrine requires. The recharge *cycle* is taught during Welcome Internet, before it matters — recharge-model education never sits pre-payment. Verbatim: "**Teach what you pay today; defer how recharge works.** … The recharge cycle is taught during Welcome Internet, before it matters." (CSP builder `workflow-funnel-doctrine.md` §13 SITTING RECORD, T-02, 8 Sep 2026; carried as WF-24b, LOCKED; doctrine anchor `customer-adoption-doctrine.md` §3, "before payment is requested"). Enforcing this boundary on a specific flow is customer-recharge-understanding-agent's lane (`RECHARGE_TEACHING_REVIEW.md`); this skill only states the rule.

## Workflows & funnels — the doctrine and the inventory

Two companion files sit beside this skill for any work on a **workflow** (a multi-step, stateful journey someone moves through) or a **funnel**.

**`workflow-funnel-doctrine.md` — the CROSS-CUTTING rules** that hold for every customer flow, gathered from where they already live: this builder's agent contracts, the customer-design-run skill, the locked adoption doctrines, the sitting rulings, and the CSP builder's flow doctrine where a rule crosses the app boundary. Each row carries a yes/no decision test, its owning lane, and a verbatim source citation.

**`workflow-inventory.md` — the MAP** of the customer-app workflows (~20), each with its entries, state space, terminal condition, whether a funnel exists, spec home, gaps, and its explicit "hands off to → CSP system" edges. Use it to name a workflow precisely: rules and specs should cite a slug, and where it matters a state name, both taken from here.

### ⚠️ Both are v0.1 DRAFT — read them, do not cite them as authority

- **Nothing in the doctrine is new.** Every rule was already in force somewhere; the file is a finding aid, not a new rulebook. **A rule binds through its own source, not through this file** — so cite the source the row names (the agent contract, the locked doctrine, the sitting record), never "the workflow-funnel doctrine says".
- **`Status` is the status of the SOURCE**, never of the file: LOCKED · BINDING · PROCESS-GATE · PRECEDENT · DRAFT · ADVISORY. Treat LOCKED and BINDING rows as binding today; treat DRAFT and ADVISORY rows as context, not obligation.
- **The inventory is descriptive.** Entries drawn from design-stage work are marked DESIGN-STAGE (not verified against code); only entries inheriting the CSP inventory's ↻ cross-app profiles carry code-backed confidence (per CSP inventory @ bbca195). Any other claim about what the customer app does today is [ASSUMPTION — verify via customer-code-truth-agent].
- **Neither file has been through a lock sitting.** Their open sections belong to the lock authority (Ashish). If your work depends on an open item, raise a flag naming it — do not resolve it yourself.

## Sitting record

*(empty — no sittings held on this file yet; rulings land here verbatim with date and authority)*
