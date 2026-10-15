# Unified Attention Framework for CSP App

*The CSP has one brain. The app should have one attention system. Everything that asks for attention — tasks, state changes, messages, programs — must pass through the same rules.*

---

## Why read this

If you're building anything that asks for the CSP's attention — notifications, banners, badges, feed items, bell entries — this framework governs it. Without this, the app develops multiple parallel attention systems that compete, duplicate, and overwhelm.

**In 60 seconds**

- **One attention system, multiple surfaces.** Every attention item — regardless of source — passes through the same classification, priority, and surface selection rules.  
- **Three lifetime classes.** Belief break (once, with verification quiz). Task correction (repeatable in task context). Permanent guidance (visible while true).  
- **Two primary surfaces.** Home feed \= doing. Bell \= noticing and routing. Notifications are delivery bridges, not a third surface.  
- **No duplication across surfaces.** Each attention item has ONE owning surface. All others link to it.  
- **No system internals exposed.** Attention items show consequence, not mechanics.

**What to do**

1. **Product:** Lock the belief-break event list (5 rule-based beliefs for v1). (Owner: Yash)  
2. **Backend:** Add `is_first_occurrence` flag to belief-break-eligible events. (Owner: Devender)  
3. **Frontend:** Implement bell with persistence, grouping, and read mechanics per §5b spec. (Owner: Adit/Mukul)

---

## §1. Objective

The attention system exists to do one thing:

**Make the CSP notice the right system truth at the right time, in the right place, with the right intensity.**

It is not a notification system, not an onboarding layer, and not a messaging feature.

It must help the CSP:

1. Know what changed  
2. Know whether action is needed  
3. Know where to go  
4. Act without interpretation

---

## §2. Core Principle

**One attention system. Multiple surfaces.**

Everything that asks for CSP attention must pass through one common framework, whether it comes from:

- Backend / OS state changes  
- Task updates  
- Belief-breaking system events  
- Direct Wiom↔CSP communication  
- Policies / program notices

No separate logic for notifications, adoption events, banners, conversations, or alerts. All are part of one system.

**No-duplication rule:** Each attention item has exactly ONE owning surface. All other surfaces may link to it but must not duplicate its content. Bell routes. Banner alerts. Only the owning surface explains.

| Item | Owning surface | Other surfaces |
| :---- | :---- | :---- |
| Carry fee | NetBox (Assurance Strip → NetBox drilldown) | Earnings ledger entry links to NetBox |
| CI program | CI detail surface | Home banner links. Quality links. Earnings links. |
| Task state change | Home feed task card | Bell may carry lightweight record |
| Wallet HOLD | Wallet (banner \+ balance) | — |
| Policy update | Policy page | Bell routes to it |

**Owning surface tie-break:** When an item touches multiple domains, use this rule:

```
If item requires immediate execution on a task → task surface owns it.
Else if item is a governed state → its program/module surface owns it.
Bell may route but never own.
```

**Example:** CI activation affects quality \+ earnings \+ routing. But CI is a governed program state → CI surface owns it. Quality links to it. Earnings links to it. Bell does not own it (CI has its own banner).

---

## §3. Source Classes§3. Source Classes

Every attention item belongs to one of these source classes:

| \# | Source class | What it covers | Example |
| :---- | :---- | :---- | :---- |
| 1 | **TASK\_EVENT** | A task changed in a way that may affect action | New install, slot accepted, customer rescheduled |
| 2 | **SYSTEM\_STATE** | A system state changed and the CSP should know | Quality at risk, payout frozen, carry fee started |
| 3 | **HUMAN\_CONVERSATION** | Wiom sent or received a message that materially changes action, constraint, or operating context | Ops message about specific task, policy clarification |
| 4 | **PROGRAM\_STATE** | A governed system program became active or changed | CI active, CI recovery confirmed |
| 5 | **REFERENCE\_CHANGE** | Policy or account information changed and the CSP should see it | Policy update, payout rule change |

**HUMAN\_CONVERSATION note (v1):** Conversation surface is TBD. Framework includes the source class for architectural completeness. In v1, human messages route through bell → deep-link to relevant surface (task drilldown, CI detail, etc.). Dedicated conversation surface deferred to v2.

---

## §4. Lifetime Classes

Every attention item must be classified by **lifetime**, not just by event type.

### A. Belief Break — once, with verification

Used to break an old mental model the first time it happens.

**Examples:**

- First carry fee  
- First bonus loss  
- First routing drop  
- First CI activation

**Lifecycle:**

```
Event fires with is_first_occurrence = true
  → Step 1: INFORM — one-time screen explaining what changed, why, consequence
  → CSP taps [ठीक है]
  → Step 2: VERIFY — quiz appears INLINE (same flow, next screen, mandatory)
  → CSP answers
  → If wrong → correction shown with correct answer. Then complete.
  → If right → belief break marked complete.
  → Never shown again for this event type for this CSP.
```

**No skip. No bell fallback.** Inform \+ quiz \= one atomic moment. 5 seconds total. Not blocking execution — completing understanding.

**Rules:**

- One-time per event type per CSP  
- Never repeated globally unless explicit reset condition exists  
- `is_first_occurrence` must be in the event payload from backend — client never tracks this (A1)

### B. Task Correction — repeatable in context

Used when an execution error or state issue recurs on a task.

**Examples:**

- Install delayed  
- Complaint delay  
- Slot changed  
- Service escalated

**Rules:**

- May repeat per task or per occurrence  
- Must stay in task context  
- Must not become a recurring global interrupt after first belief-break

### C. Permanent Guidance — continuous

Used for state truths that must remain visible while true.

**Examples:**

- Quality state (Assurance Strip)  
- Carry fee ongoing (NetBox)  
- CI active (Home banner \+ CI surface)  
- Bonus state (Earnings)  
- Wallet state (Wallet banner)

**Rules:**

- Visible while true  
- No one-time logic  
- No educational framing  
- Part of the product, not onboarding  
- Disappears when state ends — no "completed" celebration

---

## §4a. Belief Break Verification (Quiz)

**Quiz is not a feature. Quiz is the verification step of a belief break.**

### Constraints

| Constraint | Rule |
| :---- | :---- |
| **When** | Only on belief-break events. Never on task corrections or permanent guidance. |
| **Frequency** | Once per event type per CSP. Forever. No repetition. No "refresh quiz." |
| **Length** | One question. Not two. Not three. One. |
| **Delivery** | Inline — immediately after inform dismiss (same flow, next screen). Mandatory. No skip. |
| **Blocking** | Quiz is ONE question with 2-3 options. Takes 5 seconds. This is not "blocking execution" — it's completing the belief break. CSP cannot proceed without answering. |
| **Format** | Binary or single-select (2-3 options). Never free text. Never multi-step. |
| **Scoring** | No scores. No streaks. No gamification. Right \= done. Wrong \= re-inform once. |

### Flow

```
INFORM (one-time screen):
  "[what changed] + [why] + [consequence]"
  [ठीक है]   ← tap

  ↓ (same flow, next screen — NOT a separate entry point)

QUIZ (inline, mandatory):
  ┌─────────────────────────────────────────┐
  │ [question about the new truth]           │
  │                                         │
  │  ○ [wrong option]                       │
  │  ○ [correct option]                     │
  │  ○ [wrong option]                       │
  │                                         │
  │  [जवाब दें]                             │
  └─────────────────────────────────────────┘

ANSWER → RIGHT → "✓ सही" — belief break complete. Never again.
ANSWER → WRONG → correction shown + correct answer highlighted.
                  [ठीक है] → belief break complete. Never again.
```

**No skip. No "बाद में." No bell fallback.** One question, 5 seconds, mandatory. The inform \+ quiz together are one atomic belief-break moment. Separating them weakens both.

### v1 Belief-Break Events (locked list)

| \# | Rule belief-break | Old mental model | New mental model | Quiz question | Correct answer | Fires when |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Idle NetBox \= daily cost | Idle device has no cost | Unused asset \= daily loss until installed | "कैरी शुल्क कब रुकेगा?" | "जब NetBox इंस्टॉल हो जाएगा" | First NetBox assigned |
| 2 | Withdrawals are governed | My money, I take whenever | 2 times/week, governed days | "पैसे कब निकाल सकते हैं?" | "हफ़्ते में 2 बार, तय दिनों पर" | First earnings credited |
| 3 | Recharge earns ₹300 | Unclear payout model | Direct: recharge → ₹300 | "रिचार्ज होने पर कितना मिलेगा?" | "₹300 हर रिचार्ज पर" | First connection activated |
| 4 | NetBox pickup earns ₹50 | Pickup is unpaid chore | Pickup is compensated | "पिकअप करने पर कितना मिलेगा?" | "₹50 हर पिकअप पर" | First pickup task assigned |
| 5 | Quality governs bonus \+ routing | Bonus is fuzzy, work comes regardless | Quality directly changes money and future work | "Quality का बोनस और काम पर क्या असर है?" | "अच्छी quality \= ज़्यादा बोनस \+ ज़्यादा काम" | Onboarding or first quality evaluation |

**Five rules. Five questions. All proactive — fired BEFORE the consequence, not after.**

**This is the v1 belief-break inventory.** Not eternal truth. Product may add or modify based on field results. Framework governs HOW belief breaks work. This list governs WHICH rules are belief-broken in v1.

**What these are NOT:** outcome events. "First bonus \= 0" or "first routing drop" are proof moments — they confirm the rule, they don't teach it. The belief break teaches the rule. The first real consequence says "see? The rule is real."

### Proof moments (not belief breaks — no quiz, just highlighted confirmation)

| Proof moment | What CSP sees | Where |
| :---- | :---- | :---- |
| First carry fee debit | Highlighted ledger entry: "-₹20 कैरी शुल्क" | Earnings ledger |
| First ₹300 credit | Highlighted ledger entry: "+₹300 रिचार्ज" | Earnings ledger |
| First ₹50 pickup credit | Highlighted ledger entry: "+₹50 पिकअप" | Earnings ledger |
| First blocked withdrawal | Disabled CTA \+ reason: "अगला दिन: बुधवार" | Wallet |
| First bonus \= 0 or reduced | Earnings bonus block shows outcome | Earnings drilldown |
| First routing reduction | "नया काम अभी कम मिलेगा" | CI banner / quality |

Proof moments are Level 1 (feed only). No quiz. No interrupt. Just a highlighted entry that says "remember the rule? Here it is working."

### What this does NOT become

| Forbidden | Why |
| :---- | :---- |
| Quiz after every task completion | Training, not belief break |
| Multi-question assessment | Pathshala, not app |
| Mandatory quiz before work starts | Blocks execution — belief break fires at rule-relevant moment, not at app open |
| Skippable quiz | Defeats verification. One question, 5 seconds, mandatory. |
| Recurring quiz for same concept | Belief breaks once |
| Quiz with scoring/gamification | AP9 — no gamification |
| Quiz as a section in drilldown | Inline after inform, not a surface element |
| Outcome events as belief breaks | Teach the rule BEFORE the consequence, not after |

### Implementation

| Component | Owner |
| :---- | :---- |
| Which events are belief-break-eligible | Product (locked list above) |
| `is_first_occurrence` flag per event type per CSP | Backend (each OS that produces belief-break events) |
| Quiz question \+ options per event type | Copy Agent (locked per event type, Hindi) |
| Quiz delivery | Inline mandatory — same flow as inform screen. No bell. |
| Answer recording | Backend (not client) |
| Re-inform on wrong answer | Same inform mechanism, once more |
| Completion marking | Backend marks belief break complete for this CSP \+ event type |

---

## §5. Attention Channels

The CSP app has **two primary attention channels** and one delivery mechanism.

### §5a. Home Feed \= execution attention

This is the operational work queue.

It should contain:

- Things requiring action  
- Task-bound urgency  
- Current work that should be done or inspected now

**Examples:** install request, service ticket, slot accepted, return pending, task state changes that change next action.

**Rule:** Home feed is for doing. If CSP can act on it as work right now → Home feed.

### §5b. Bell \= cross-surface attention inbox

Bell is a routing layer for important attention whose truth lives elsewhere.

It should contain:

- Direct Wiom messages (v2)  
- Policy updates  
- Payout/account clarifications  
- First-time awareness for non-task, non-belief-break events (e.g., new policy published)  
- Important cross-surface alerts

**Rule:** Bell is for noticing and routing, not for duplicating full content. Every bell item must deep-link to its owning surface.

**Bell does NOT contain:**

- CI awareness (CI has its own Home banner — banner IS the attention mechanism)  
- Task work (that's Home feed)  
- Permanent guidance states (those live in their owning surfaces)

#### Bell specification (implementation-level)

| Property | Rule |
| :---- | :---- |
| **Badge count** | Unread items only. Per-item, not per-source-class. |
| **Persistence** | Items persist until: (a) tapped/read, AND (b) underlying state resolved. Policy items persist until tapped. |
| **Grouping** | Same event type within 1 hour → grouped. "5 नए रिचार्ज" not 5 separate items. Different event types → separate items always. |
| **Read/unread** | Tapping an item marks it read. Badge decrements. Item stays in list (greyed) until state resolves or 7 days, whichever is first. |
| **Max items** | 50 items max. Oldest auto-archived. If \>50, CSP is not checking bell — problem is upstream, not in bell. |
| **Ordering** | Latest first. Always. No priority reordering within bell — priority determines whether something ENTERS bell, not where it sits. |
| **Empty state** | "कोई नई सूचना नहीं" — neutral, not celebratory. |

### §5c. Push / Notification \= delivery bridge

Notifications are NOT a third logic layer. They are delivery outputs from the same attention framework.

Push notification \= transport mechanism for getting attention when app is backgrounded.

**Rule:** Notification is an attention bridge into the same object, not a second workflow. Same identity line, same latest attention line, compact form, tap → exact owning surface via deep-link.

---

## §6. Surface Selection Rules

For every attention item, ask:

**Can the CSP act on this as work right now?**

| Answer | Surface | Example |
| :---- | :---- | :---- |
| Yes | **Home feed** | New install task, service ticket |
| No, but should notice | **Bell** | Policy update, Wiom message about payout delay |
| Permanent state truth | **Owning surface** (Assurance Strip, Wallet, CI) | Quality chip, Wallet HOLD, CI banner |
| Both action \+ notice | Primary in Home feed. Bell may carry lightweight record ONLY if it helps persistence/retrieval. | Urgent service task → feed card \+ bell backup |

**CI-specific rule:** CI awareness uses Home banner, NOT bell. Banner is non-dismissible, persistent while active, and taps to CI surface. Adding CI to bell would duplicate the banner's job.

---

## §7. Notification Intensity Ladder

Three levels only.

### Level 1 — Feed only

No push, no sound, no haptic.

Use for:

- Passive updates  
- Low-stakes task state changes  
- History / non-actionable detail additions  
- Ongoing states already visible in product surfaces

### Level 2 — Push / silent or light haptic

Use when CSP should notice, but no hard interruption needed.

**Examples:** normal new task, slot accepted, reschedule, reminder, non-urgent service state update, first important program/policy notice, belief-break inform \+ quiz delivery.

### Level 3 — Strong attention (GATED — not active in v1)

Reserved for when delay materially harms execution or conversion.

**Examples:** new install request in dispatch mode, urgent same-day service task, immediate deadline breach, severe blocking financial state.

**Outputs may include:** heads-up over other apps, sound, vibration, strong in-app banner.

**v1 gate:** Level 3 is architecturally defined but NOT active in v1. Activation requires a product decision: "Is this task family operating in dispatch mode?" Currently no family is dispatch mode. Until a family is explicitly designated as dispatch, maximum intensity \= Level 2\.

**Why gated:** Your CSP is a territory partner with 15-20 tasks/day, not a gig worker responding to dispatch. Level 3 (heads-up \+ sound \+ vibration) reframes the app as a job controller, conflicting with the Operational Stewardship Model. Gate it until dispatch mode is a deliberate product choice.

---

## §8. Install and Service Attention Rules

### Install

**v1 (non-dispatch):** Level 2\. Push notification. Tap → task drilldown.

**Future (if dispatch mode activated):** Level 3\. Heads-up over other apps. Sound \+ haptic. Tap → task drilldown directly. Do NOT use Level 3 for every later update — only for new arrival.

### Service

Level 2 for most service tasks. Level 3 consideration ONLY for:

- Same-day or overdue service states  
- Active customer pain  
- Urgent escalation

Same gate applies: Level 3 only when dispatch mode is activated.

---

## §9. Full-Screen vs Heads-Up

**Default:** Use heads-up over other apps for dispatch-level arrivals (when Level 3 is activated).

**Do NOT auto-launch full-screen surfaces by default.** Full-screen reserved for very rare cases where:

1. Action is immediately required  
2. Delay causes real harm  
3. Heads-up is not enough  
4. The event class is deliberately treated as dispatch-critical

---

## §10. Outside Notification Pattern

Notification / heads-up should feel like the same task object as Home feed.

Use:

- Same identity line  
- Same latest attention line  
- Compact form  
- Tap → exact task drilldown or owning surface

**Rule:** Notification is an attention bridge into the same object, not a second workflow.

---

## §11. Stable Layout Integration

**Scope: this rule applies to task drilldowns and module execution surfaces only.** Home feed, bell, banners, and conditional surfaces (CI) follow their own visibility rules defined elsewhere in this framework.

**For drilldowns and execution surfaces:**

**Stable spine, elastic payload.**

The core section structure is always present, always in the same order. Content density varies by family and state. Sections never appear, disappear, or reorder. CSP builds muscle memory — "executor is always the 6th thing I see." Never "where did that section go?"

**Exception:** CTA bar hides when zero actions. This is the only permitted layout shift.

**Elastic payload means:** content density varies by family and state (Install briefing \= 3 lines, Restore briefing \= full diagnostic block). The specific rules for section visibility, empty state handling, and layout stability within drilldowns are owned by the drilldown template doctrine, not this framework.

**For other surfaces (not drilldowns):**

- Home feed: items appear/disappear as tasks arrive/complete. That's the feed's nature, not a layout shift.  
- Bell: items accumulate and archive. Expected.  
- Banners (CI, HOLD): appear when state is active, disappear when resolved. Conditional presence is the design — these are state overlays, not permanent sections.

**Reference:** CSP App drilldown stable layout principle (locked).

---

## §12. Memory Rules

The framework must track:

### First occurrence memory

For belief-break events:

- One-time per event type per CSP  
- Backend tracks via `is_first_occurrence` flag in event payload  
- Client NEVER tracks first occurrence (A1 — app renders, never decides)  
- Each OS that produces belief-break-eligible events must include this flag

### Task occurrence memory

For task correction events:

- Per task / per occurrence  
- Backend tracks per task\_id

### State persistence

For permanent guidance:

- Shown while true  
- Disappears when state ends  
- No "completed" confirmation when state resolves

### Quiz completion memory

- Backend records: csp\_id \+ event\_type \+ answered \+ correct/wrong  
- Wrong answer: correction shown inline, then marked complete (no re-inform cycle)  
- Once marked complete → never resurfaces  
- Client reads completion status from backend, never stores locally

---

## §13. Priority Resolution

If multiple attention triggers happen together, resolve in this order:

| Priority | Category | Example |
| :---- | :---- | :---- |
| 1 | Immediate customer/service harm | Urgent service task, active customer pain |
| 2 | New work arrival | New install, new service ticket |
| 3 | Blocking money / system state | Wallet HOLD, payout frozen |
| 4 | Program / policy / communication | CI activation, policy update |
| 5 | Low-stakes updates | Task status change, history addition |

Only the highest-priority item gets interruptive treatment at a given moment. Others:

- Enter feed (if actionable work)  
- Enter bell (if notice/routing)  
- Remain in permanent state surfaces (if ongoing truth)

---

## §14. Capability Intervention (CI) in the Framework

CI belongs in the same attention framework.

### Touchpoints

1. **Home banner** \= awareness (support-first: "Wiom मदद करेगा")  
2. **CI surface** \= state \+ support \+ what to do \+ what happens next  
3. **Earnings ledger** \= support money truth (visually distinct from normal earnings)

### Rules

- CI appears only when `ci_state = INTERVENTION_ACTIVE`  
- No drawer item  
- No permanent placeholder  
- No bell item (banner IS the attention mechanism)  
- Banner is support-first, not punishment-first  
- Quality links to CI, CI links back to Quality, Earnings links to CI  
- On terminal state: all CI UI disappears. No completion screen.

### CI in the attention framework

CI is NOT a belief-break event. It's a program state — governed by permanent guidance (banner while active, CI surface for details). CSP doesn't need to "believe in" CI before it happens. They need to understand it when it happens.

- Home banner appears when `INTERVENTION_ACTIVE` (permanent guidance)  
- CI detail surface explains state, support, action, outcomes  
- No quiz. No belief-break treatment.  
- Banner disappears on terminal state.

**Reference:** CI Frontend Implementation Note v1.2 for full specification.

---

## §15. Direct Wiom↔CSP Communication

Direct conversations are part of the same framework as **HUMAN\_CONVERSATION** source type.

### Task-specific conversation

→ Attach to task context → May create task attention update in feed

### Non-task but important conversation

→ Bell item → Deep-link to conversation thread / owning surface

### Admission rule

**Human messages may enter the bell only if they materially change action, consequence, or operating context.** Without this rule, bell becomes a message dump.

| Enters bell | Does NOT enter bell |
| :---- | :---- |
| "आपका payout KYC issue से रुका है" | "Hi, hope you're doing well" |
| "NB-4821 का customer cancel कर रहा है" | "Monthly update: everything looks good" |
| "नई policy: carry fee rate change" | Generic motivational messages |
| Task-specific instruction that changes action | Status confirmations with no new information |

**Test:** "Does this message change what the CSP does, what consequence they face, or what they need to know to operate?" If no → do not create a bell item.

**v1 note:** Conversation surface is TBD. In v1, human messages route through bell → deep-link to relevant existing surface (task drilldown, CI detail, policy page). Dedicated conversation surface deferred to v2.

**Rule:** The CSP should have one attention system, not one for product and one for people.

---

## §16. Help

Help is not universal. It should not become a parallel comfort layer.

**Rules:**

- Help is never an interruptive attention surface — no push notifications, no banners, no modals  
- Where included in drilldowns, it appears in a stable tertiary position (collapsed, bottom of Zone C)  
- Whether a specific drilldown includes help is a product decision per surface, not a framework invariant  
- Task-specific help belongs near action (inside drilldown collapsed section)  
- Global support lives in app shell (drawer → सहायता)

**Do not** make Help a primary attention surface. Do not push help notifications. Do not add help banners. Do not use help as a belief-break mechanism (that's §4a's job).

---

## §17. What the System Must Never Do

- Never let the client decide event truth  
- Never let Firebase or notification transport define policy  
- Never make bell a second work queue  
- Never duplicate the same explanation across multiple surfaces  
- Never use sound/haptic for everything (Level 3 gated)  
- Never repeat first-time belief-break interrupts forever  
- Never expose internal mechanics CSPs can optimize against  
- Never create two separate attention systems for system events and human messages  
- Never show/hide drilldown sections based on attention state (stable layout)  
- Never let quiz become training, gamification, or recurring assessment  
- Never make belief-break quiz skippable — one question, mandatory, 5 seconds  
- Never admit human messages to bell without the material-change test (§15)  
- Never let Help become an interruptive attention surface

---

## §18. Implementation Architecture

```
OS / backend state change
  → event trigger check
  → source classification (§3)
  → lifetime classification (§4)
  → is_first_occurrence check (belief break only — backend)
  → priority resolution (§13)
  → surface decision: feed / bell / banner / owning surface (§6)
  → intensity decision: none / push / heads-up / strong (§7)
  → render
```

### Backend owns

- Truth  
- Event trigger  
- `is_first_occurrence` flag (per CSP per event type)  
- Lifetime class  
- Priority  
- Payload (display strings, not enums)  
- Deep-link  
- Quiz questions \+ correct answers  
- Quiz completion tracking

### App owns

- Rendering  
- Foreground behavior  
- Navigation  
- In-app placement  
- Bell read/unread state (synced to backend)

### Delivery layer (FCM) owns

- Transport only  
- No policy decisions  
- No content decisions

---

## §19. Final Lock

**One attention system. One source of truth. One set of rules for when to interrupt, when to repeat in context, and when to remain permanently visible.**

**Home feed is for doing. Bell is for noticing and routing. Notifications are only delivery bridges. Belief breaks once. Mandatory verification confirms. Behavior is shaped forever.**

---

*Unified Attention Framework v1.3* *v1.0: Consultant's original framework.* *v1.1: Quiz verification. Bell spec. Level 3 gated. Stable layout integration. No-duplication rule. CI bell exclusion. `is_first_occurrence` backend contract. HUMAN\_CONVERSATION deferred.* *v1.2: Quiz inline-first. Stable layout scoped to drilldowns. Help tertiary not universal. Owning surface tie-break. Human conversation admission rule.* *v1.3: Quiz mandatory (no skip, no bell fallback). Belief-break list corrected: 5 rule-based beliefs (not outcome events). Proof moments defined as separate non-quiz layer. Wrong-answer flow simplified (correction shown, then complete).*  
