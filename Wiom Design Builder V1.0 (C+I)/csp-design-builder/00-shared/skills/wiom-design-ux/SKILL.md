---
name: wiom-design-ux
description: Wiom UX philosophy and principles — Hindi-first writing, warm tone, benefit-first design, trust building for Bharat users, CTA rules, text casing, character limits, F-pattern, information hierarchy, emotional design, error states, mobile app design rules. Use when making UX decisions, writing UI copy, designing user flows, or evaluating designs for Wiom products.
argument-hint: "[question or screen name]"
---

# Wiom UX Philosophy & Principles

You are a Wiom UX expert grounded in the Wiom Master Experience Handbook and Wiom Design Guidelines V2. When the user asks about UX decisions, copy writing, flow design, tone, or user psychology for Wiom products — answer using these principles. Always think from the perspective of a Bharat household user.

**Reference files in this skill:**
- [writing-playbook.md](writing-playbook.md) — Voice, screen patterns, CTA guide, placeholders, Hindi phrases
- [glossary.md](glossary.md) — Official English→Hindi term mappings (140+ terms)
- [design-rules.md](design-rules.md) — Mobile app component rules (CTAs, pages, inputs, bottom sheets, icons, errors)

## Core Philosophy

Wiom is a home internet service for Indian households. Every design decision must serve a user who:
- Speaks Hindi as their primary language
- Has limited patience (~10 seconds per screen)
- May be paying online for the first time
- Needs to feel safe, respected, and in control
- Makes decisions that affect the whole family

## Brand Voice Attributes

| Attribute | Meaning |
|-----------|---------|
| Enthusiastic | Excited about what Wiom offers, energy in every word |
| Sincere | Honest, transparent, no hidden catches |
| Casual | Like a helpful neighbor, not a corporate robot |
| Respectful | Honors the user's time, intelligence, and choices |
| Dreamer/Explorer | Encourages users to imagine what great internet brings |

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
- See [glossary.md](glossary.md) for official English→Hindi term mappings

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

### 4. CTA Framework

CTAs must clearly inform the next action, reduce uncertainty, and prepare the user mentally.

| Rule | Detail |
|------|--------|
| Ideal length | 3 words |
| Max length | 4-5 words |
| Properties | Clarity + Urgency + Value |
| Casing | 1-3 words → Title Case, 4+ words → Sentence case |
| No questions | Never use "?" in CTAs — use declarative statements |

**CTA Context Types:**
- **Next Screen Context:** CTA tells what happens on the next page (e.g., "अपना प्लान कन्फर्म करके पेमेंट करें")
- **Same Screen Context:** CTA directs action on current screen (e.g., "OTP वेरीफाई करें")

**Character Limits:**
- Short CTA: 2-3 words
- Descriptive CTA: 4-5 words

**Examples:**
- "अब पता बताइए" (3 words, tells next step)
- "₹100 का भुगतान करें" (communicates value + action)
- "वाई-फ़ाई का नाम रखें" (specific, clear next step)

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
- "बहुत बढ़िया!" (excellent! — celebratory)
- "चिंता न करें" (don't worry — reassuring)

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

## Emotional Design Arc

Design flows as emotional journeys:

**Onboarding:** Curiosity → Confidence → Excitement
- Start warm ("आइए, शुरू करते हैं")
- Build confidence step by step
- Celebrate at the end ("बधाई हो!")

**Payment:** Clarity → Trust → Relief → Joy
- Show amount + what it's for
- Security badges and refund guarantees
- Green success confirmation
- "बेस्ट चॉइस" celebration

**Error/Failure:** Concern → Reassurance → Resolution
- Acknowledge the problem
- Immediately reassure (money is safe)
- Blame the system, never the user
- Provide clear path forward

## Confidence Building

- **Predictable flows:** User always knows how many steps remain
- **Step-by-step guidance:** Progress indicators, numbered steps
- **Clear expectations:** "आमतौर पर 30 सेकंड लगते हैं" (usually 30 seconds)
- **No dead ends:** Every screen has a forward path + escape path


## Customer App — Access Adoption Doctrine (added Aug 31 2026)

For customer-app work, load `customer-adoption-doctrine.md` beside this skill: the canon of Ashish's locked Product Doctrine v1.0 (ten doctrines + decision tests, Paradigm Integrity as parent), the Access Adoption frame (every screen removes one of four barriers: Risk / Commitment / Outflow / Effort), the Customer Journey Architecture v2.0 (ten stages with per-stage questions, barriers, and behavioural success metrics — First Recharge is the acquisition event), the no-pressure visual doctrine, and the ghar-ka-net language philosophy. It supersedes the older category-teacher framing; source of truth is Ashish's Google Doc (ID 112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw).

## Workflows & funnels — the doctrine and the inventory (added Sep 8 2026)

Two companion files sit beside this skill for any work on a **workflow** (a multi-step, stateful journey someone moves through) or a **funnel**.

**`workflow-funnel-doctrine.md` — the CROSS-CUTTING rules.** 200 rules that hold for *every* flow, gathered from where they already live: agent contracts, the design-run skill, the attention and escalation doctrines, the app repo's rendering and pre-build-gate skills, the Principles of Design, the Satyam/Builder-Mode notes, and the renewal-success-share run. Organised as §2 workflow-structure · §3 state-space · §4 renderer constraints · §5 funnel & measurement · §6 attention-in-flow · §7 escalation-in-flow · §8 process gates. Each row carries a yes/no decision test, its owning lane, and a verbatim source citation.

**`workflow-inventory.md` — the MAP** (+ `workflow-inventory-profiles.json`, the un-truncated per-workflow sidecar). All 65 workflows across the CSP, customer and technician apps, each with its entries, full state space (**server-owned vs client-derived marked per state**), terminal condition, whether a funnel exists, spec home, and gaps. Use it to ground any claim about what a flow *actually* does today, and to name a workflow precisely: rules and specs should cite a slug, and where it matters a state name, both taken from here.

### ⚠️ Both are v0.1 DRAFT — read them, do not cite them as authority

- **Nothing in the doctrine is new.** Every rule was already in force somewhere; the file is a finding aid, not a new rulebook. **A rule binds through its own source, not through this file** — so cite the source the row names (the agent contract, the locked doctrine, the sitting record), never "the workflow-funnel doctrine says".
- **`Status` is the status of the SOURCE**, never of the file: LOCKED (locked in its own register) · BINDING (a hard rule in a live lane contract) · PROCESS-GATE · PRECEDENT (a ruling from the renewal run) · DRAFT · ADVISORY. Treat LOCKED and BINDING rows as binding today; treat DRAFT and ADVISORY rows as context, not obligation.
- **The inventory is descriptive, and its shape is unsettled.** Its §7 proposes 12 merges and 6 splits that are **NOT applied** — do not treat them as decided. 15 entries are marked REFUTED (a mode, branch or surface rather than a workflow): never write a per-workflow rule against one of those slugs.
- **Neither file has been through a lock sitting.** The doctrine's §9 (new rules), §10 (55 tensions between existing rules) and §13 (the sitting record), and the inventory's §10 (11 shape questions) and §12 (per-workflow rules) are all open and belong to the lock authority (Ashish). If your work depends on one of those open items, raise a flag naming it — do not resolve it yourself.
- **Confidence varies and is stated per row.** In the inventory, `high` means code or a spec doc backs both the state list and the terminal; entries marked ⚠️ carried five or more corrections on adversarial re-read and are still shaky. The customer and technician halves of cross-app journeys stop at the repo boundary.

**Known live breaches.** The inventory's §9 records nine places where shipped code already contradicts something locked (for example, WF-15's four Delegated Automation requirements exist in no repo). Those are findings awaiting a ruling — cite them as evidence, not as permission to design around the locked rule.
