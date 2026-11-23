# Unified Attention Framework v1.5

*The CSP has one brain. The app should have one attention system. Everything that asks for attention — tasks, state changes, messages, programs — must pass through the same rules.*

---

## Why read this

If you're building anything that asks for the CSP's attention — notifications, banners, badges, feed items, bell entries — this framework governs it. Without this, the app develops multiple parallel attention systems that compete, duplicate, and overwhelm.

**In 60 seconds**

- **One attention system, multiple surfaces.** Every attention item passes through the same classification, priority, and surface selection rules.
- **Three lifetime classes.** Belief break (once, with mandatory inline quiz). Task correction (repeatable in task context, includes third-party stalls). Permanent guidance (visible while true).
- **Two primary surfaces.** Home feed = doing. Bell = noticing and routing. Push notifications are delivery bridges, not a third surface.
- **Push fires only when surface alone is insufficient.** Every state already has a surface. Push adds delivery when CSP is unlikely to be in-app AND delay harms the outcome.
- **No duplication across surfaces.** Each attention item has ONE owning surface. All others link. Push never duplicates what's already on-screen.
- **Five intensity levels.** Level 1 (feed only), 2a (silent push), 2b (push+sound+vibration), 3a-3b (overlay — one cell active in v1: customer paid, recharge pending).
- **Working hours respected.** PNs deferred outside 9 AM – 9 PM except Priority-1 customer harm.

**What to do**

1. **Product:** Lock belief-break event list (5 rule-based beliefs for v1). (Owner: Yash)
2. **Backend:** Add `occurrence_number` (integer) to all attention-eligible events. (Owner: Devender)
3. **Backend:** Implement threshold timers, quiet hours, PN suppression, delivery fallback. (Owner: Devender)
4. **Frontend:** Implement bell with persistence, grouping, and read mechanics per §5b. Report foreground/background + current screen telemetry. (Owner: Adit/Mukul)
5. **Comms:** Layer-3 Comms Portal for ad-hoc broadcasts with material-change enforcement. (Owner: Comms head)

---

## §1. Objective

The attention system exists to do one thing:

> **Make the CSP notice the right system truth at the right time, in the right place, with the right intensity.**

It is not a notification system, not an onboarding layer, and not a messaging feature.

It must help the CSP:

1. Know what changed
2. Know whether action is needed
3. Know where to go
4. Act without interpretation

---

## §2. Core Principle

> **One attention system. Multiple surfaces.**

Everything that asks for CSP attention must pass through one common framework, whether it comes from:

- Backend / OS state changes
- Task updates
- Belief-breaking system events
- Direct Wiom↔CSP communication
- Policies / program notices
- Ad-hoc broadcasts from comms team

No separate logic for notifications, adoption events, banners, conversations, or alerts. All are part of one system.

### No-duplication rule

Each attention item has exactly ONE owning surface. All other surfaces may link to it but must not duplicate its content. Bell routes. Banner alerts. Only the owning surface explains.

| Item | Owning surface | Other surfaces |
|---|---|---|
| Carry fee | NetBox (Assurance Strip → NetBox drilldown) | Earnings ledger entry links to NetBox |
| CI program | CI detail surface | Home banner links. Quality links. Earnings links. |
| Task state change | Home feed task card | Bell may carry lightweight record |
| Wallet HOLD | Wallet (banner + balance) | — |
| Policy update | Policy page | Bell routes to it |

### Owning surface tie-break

When an item touches multiple domains:

```
If item requires immediate execution on a task → task surface owns it.
Else if item is a governed state → its program/module surface owns it.
Bell may route but never own.
```

### On-screen suppression (G5)

Any push notification whose CTA destination equals the current foreground screen is suppressed at delivery. The no-duplication rule extends to the delivery layer. Do not push someone to a screen they are already on.

---

## §3. Source Classes

Every attention item belongs to one of these source classes:

| # | Source class | What it covers | Example |
|---|---|---|---|
| 1 | **TASK_EVENT** | A task changed in a way that may affect action | New install, slot accepted, customer rescheduled |
| 2 | **SYSTEM_STATE** | A system state changed and the CSP should know | Quality at risk, payout frozen, carry fee started |
| 3 | **HUMAN_CONVERSATION** | Wiom sent or received a message that materially changes action, constraint, or operating context | Ops message about specific task, policy clarification |
| 4 | **PROGRAM_STATE** | A governed system program became active or changed | CI active, CI recovery confirmed |
| 5 | **REFERENCE_CHANGE** | Policy or account information changed | Policy update, payout rule change, TDS change, holiday notice |

**HUMAN_CONVERSATION (v1):** Conversation surface TBD. Messages route through bell → deep-link to relevant surface. Dedicated conversation surface deferred to v2.

**REFERENCE_CHANGE — ad-hoc broadcasts (G10):** Non-state-driven messages (TDS changed, holiday notice, maintenance) flow through the Layer-3 Comms Portal. Templates enforce material-change test, single CTA, cold copy, deadline-as-time. Portal publishes via same FCM infrastructure as state-driven PNs. No engineering involvement for publishing.

---

## §4. Lifetime Classes

Every attention item must be classified by **lifetime**, not just by event type.

### A. Belief Break — once, with mandatory verification

Used to break an old mental model the first time a new rule becomes relevant.

**Lifecycle:**

```
Event fires with occurrence_number == 1
  → Step 1: INFORM — one-time screen explaining what changed, why, consequence
  → CSP taps [ठीक है]
  → Step 2: VERIFY — quiz appears INLINE (same flow, next screen, mandatory)
  → CSP answers
  → If wrong → correction shown with correct answer. Then complete.
  → If right → belief break marked complete.
  → Never shown again for this event type for this CSP.
```

**No skip. No bell fallback.** Inform + quiz = one atomic moment. 5 seconds total.

**Rules:**
- One-time per event type per CSP
- Never repeated globally unless explicit reset condition exists
- `occurrence_number` must be in the event payload from backend — integer, 1-indexed, tracked per CSP per event type. Client never tracks this (A1).

**Backgrounded delivery (G11):** When a belief-break event fires and CSP is not in the app, a Level-2a silent push bridges them in. Push deep-links to the inform screen. Quiz remains mandatory inline once CSP enters. No bell fallback.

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

#### B1. Third-Party Stall sub-class (G3)

When a non-CSP actor (customer, system, delegate) stalls, the CSP retains accountability and may need to act.

**Rule:** PN fires when (a) the non-CSP actor exceeds the expected response window AND (b) CSP intervention can change the outcome. Intensity defaults to Level 2a (silent push).

**Examples:**
- Customer not picking a slot as proposal expiry approaches → silent push nudges CSP to call customer
- Technician (delegate) hasn't started within 30 min → silent push to CSP with reassign CTA (G8)

#### B2. Delegated-Actor Bridging (G8)

When work is delegated (CSP → technician), the original CSP retains accountability. Threshold-gated silent push to original CSP when delegate exceeds idle or progress threshold. CTA leads to reassignment or take-over.

**Rule:** Mirror of B1 applied to delegated states. Active only when delegation feature exists.

### C. Permanent Guidance — continuous

Used for state truths that must remain visible while true.

**Examples:**
- Quality state (Assurance Strip)
- Carry fee ongoing (NetBox)
- CI active (Home banner + CI surface)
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
|---|---|
| **When** | Only on belief-break events. Never on task corrections or permanent guidance. |
| **Frequency** | Once per event type per CSP. Forever. No repetition. |
| **Length** | One question. Not two. Not three. One. |
| **Delivery** | Inline — immediately after inform dismiss (same flow, next screen). Mandatory. No skip. |
| **Format** | Binary or single-select (2-3 options). Never free text. Never multi-step. |
| **Scoring** | No scores. No streaks. No gamification. Right = done. Wrong = correction shown, then done. |

### Flow

```
INFORM (one-time screen):
  "[what changed] + [why] + [consequence]"
  [ठीक है]   ← tap

  ↓ (same flow, next screen)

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

### v1 Belief-Break Events (inventory — not eternal)

| # | Rule | Old mental model | New mental model | Quiz question | Correct answer | Fires when |
|---|---|---|---|---|---|---|
| 1 | Idle NetBox = daily cost | No explicit cost | Daily loss until installed | "कैरी शुल्क कब रुकेगा?" | "जब NetBox इंस्टॉल हो जाएगा" | First NetBox assigned |
| 2 | Withdrawals governed | My money, I take whenever | 2 times/week, governed days | "पैसे कब निकाल सकते हैं?" | "हफ़्ते में 2 बार, तय दिनों पर" | First earnings credited |
| 3 | Recharge earns ₹300 | Unclear payout model | Recharge → ₹300 | "रिचार्ज होने पर कितना मिलेगा?" | "₹300 हर रिचार्ज पर" | First connection activated |
| 4 | Pickup earns ₹50 | Unpaid chore | Compensated | "पिकअप करने पर कितना मिलेगा?" | "₹50 हर पिकअप पर" | First pickup task assigned |
| 5 | Quality governs bonus + routing | Fuzzy, work comes regardless | Quality changes money + future work | "Quality का बोनस और काम पर क्या असर?" | "अच्छी quality = ज़्यादा बोनस + ज़्यादा काम" | Onboarding or first evaluation |

**This is the v1 inventory.** Product may add or modify based on field results. Framework governs HOW. This list governs WHICH.

**All proactive — fired BEFORE the consequence, not after.** Teach the rule, then the first real consequence becomes a proof moment.

### Proof moments (not belief breaks)

| Proof moment | What CSP sees | Where |
|---|---|---|
| First carry fee debit | Highlighted ledger entry | Earnings |
| First ₹300 credit | Highlighted ledger entry | Earnings |
| First ₹50 pickup credit | Highlighted ledger entry | Earnings |
| First blocked withdrawal | Disabled CTA + reason | Wallet |
| First bonus = 0 | Bonus block shows outcome | Earnings |
| First routing reduction | Banner message | CI / quality |

Proof moments are Level 1. No quiz. No interrupt. Highlighted entry = "remember the rule? Here it is working."

### What quiz does NOT become

| Forbidden | Why |
|---|---|
| Quiz after every task | Training, not belief break |
| Multi-question assessment | Pathshala, not app |
| Mandatory before work starts | Blocks execution |
| Skippable | Defeats verification |
| Recurring for same concept | Belief breaks once |
| Scoring/gamification | AP9 |
| Outcome events as triggers | Teach rule BEFORE consequence |

---

## §5. Attention Channels

Two primary channels + one delivery mechanism.

### §5a. Home Feed = execution attention

The operational work queue.

Contains: things requiring action, task-bound urgency, current work.

**Rule:** Home feed is for doing. CSP can act on it as work right now → Home feed.

**Rule (G13) — nothing execution-based rides ON TOP of Home.** No communication surface layered over the Home page — top banner, overlay, CT in-app, pop-up, or any interrupt — may carry execution-based content: no task lists, no "prioritise these" prompts for new connection, service, ISP recharge, or device pickup. The feed's queue IS the execution surface; a communication above Home that restates or re-prioritises task work duplicates the queue (§2 no-duplication) and claims attention the work already holds. Execution priority is expressed only by the queue's own deterministic ordering — never by a second voice above it. *(Added Sep 16 2026, Ashish Agrawal — v1.6 amendment.)*

### §5b. Bell = cross-surface attention inbox

Routing layer for important attention whose truth lives elsewhere.

Contains:
- Direct Wiom messages (v2) — only if they pass material-change test (§15)
- Policy updates
- Payout/account clarifications
- Ad-hoc broadcasts from comms portal (G10)
- First-time awareness for non-task, non-belief-break events
- Delivery fallback entries (G12)

**Bell does NOT contain:**
- CI awareness (banner IS the mechanism)
- Task work (that's Home feed)
- Permanent guidance states (owning surfaces)
- Belief-break quizzes (mandatory inline)

**Rule:** Bell is for noticing and routing. Every bell item deep-links to its owning surface.

#### Bell specification

| Property | Rule |
|---|---|
| **Badge count** | Unread items only. Per-item, not per-source-class. |
| **Persistence** | Items persist until: (a) tapped/read, AND (b) underlying state resolved. Policy items persist until tapped. |
| **Grouping** | Same event type within 1 hour → grouped. Different event types → separate. |
| **Read/unread** | Tap marks read. Badge decrements. Item stays (greyed) until state resolves or 7 days. |
| **Max items** | 50. Oldest auto-archived. |
| **Ordering** | Latest first. Always. |
| **Empty state** | "कोई नई सूचना नहीं" — neutral. |

### §5c. Push / Notification = delivery bridge

Push notifications are NOT a third logic layer. They are delivery outputs.

#### Surface-vs-PN discriminator (G1)

**Every state already has a surface. Push fires only when surface alone is insufficient.**

A push notification fires only if BOTH:

```
(a) CSP is unlikely to be in-app at the moment of state change
AND
(b) latency until next natural app open meaningfully harms the outcome
```

If either condition fails → state communicates via surface only. No push.

**Example:** Install state INSTALL_SUBMITTED — CSP just submitted in-app. Surface drilldown is sufficient. PN here would re-tell them what they just did. No push.

#### On-screen suppression (G5)

Any PN whose CTA destination equals the current foreground screen → suppressed at delivery. App reports current screen; backend checks before dispatch.

#### Backgrounded recovery (G4)

If a state requires action AND app is backgrounded for more than threshold (parameterized, default 30 min):
- Fire Level-2a recovery push
- App-foreground always suppresses recovery PNs
- Threshold is server-parameterized, tunable without engineering

**Example:** Wallet credit landed while app is closed. Silent push delivers credit confirmation.

#### Delivery fallback (G12)

Every PN has a bell-fallback flag. If FCM ack does not return within configured window:
- Bell entry created automatically
- Comm reaches CSP at next app open
- Backend contract; not visible in the notification itself

---

## §6. Surface Selection Rules

For every attention item, ask:

> **Can the CSP act on this as work right now?**

| Answer | Surface | Example |
|---|---|---|
| Yes | **Home feed** | New install task, service ticket |
| No, but should notice | **Bell** | Policy update, Wiom message about payout delay |
| Permanent state truth | **Owning surface** | Quality chip, Wallet HOLD, CI banner |
| Both action + notice | Primary in Home feed. Bell may carry lightweight record for persistence. | Urgent service task |

**CI-specific:** CI uses Home banner, NOT bell. Banner is non-dismissible while active.

---

## §7. Notification Intensity Ladder

### Level 1 — Feed only

No push, no sound, no haptic.

Use for: passive updates, low-stakes task state changes, ongoing states already visible in product surfaces.

### Level 2a — Push / silent

Notification appears in tray. No sound, no vibration.

Use for:
- Slot accepted by customer
- Task status update (routine)
- Policy update
- Install deadline approaching (not imminent)
- Third-party stall nudge (G3)
- Backgrounded recovery (G4)
- Belief-break delivery when app backgrounded (G11)

### Level 2b — Push / sound + vibration

Phone pings and buzzes. CSP hears it in pocket.

Use for:
- New task arrival (install, service, pickup)
- Customer rescheduled
- SLA breach approaching (reminder)

### Level 3 — Screen overlay (ONE CELL ACTIVE in v1)

Reserved for when CSP must stop current activity and respond.

**What Level 3 adds beyond Level 2b:** Heads-up notification overlaying other apps.

**What Level 3 does NOT own:** Sound and vibration alone. Those belong to Level 2b.

**v1 activation:** One scenario activates Level 3 in v1: customer paid, recharge pending (3b-ND). All other cells remain provisioned. The test for Level 3 is NOT "are we a dispatch platform?" The test is: "has the customer already committed money and is waiting for fulfillment?" If yes → overlay justified.

#### Level 3 sub-levels (2×2 matrix)

Two axes. Each use case picks one cell.

```
                    Dismissible              Non-dismissible
                ┌─────────────────────┬──────────────────────┐
Silent          │ 3a                  │ 3a-ND                │
                │ Recovery deadline   │ Critical system state │
                ├─────────────────────┼──────────────────────┤
Sound +         │ 3b                  │ 3b-ND                │
vibration       │ Priority service    │ Express install       │
                │                     │ Competing dispatch    │
                └─────────────────────┴──────────────────────┘
```

#### Activation rules

Level 3 activated PER USE CASE, not globally. Each activation requires:

1. Product decision: "This use case is dispatch-critical because ______"
2. Cell selection: which of the 4 sub-levels
3. Timeout behavior: what happens if CSP doesn't respond in N seconds
4. Fallback: where item goes after overlay dismissed/expired

| Future use case | Cell | Timeout | Fallback |
|---|---|---|---|
| **Customer paid, recharge pending (ACTIVE v1)** | **3b-ND** | **5 min → escalate to ops + auto-notify customer of delay** | **Feed + bell** |
| Express install (customer waiting) | 3b-ND | 2 min → auto-decline, reassign | Feed + bell |
| Priority service (same-hour SLA) | 3b | 5 min → escalate | Feed |
| Device recovery hard deadline | 3a | 30 min → bell reminder | Bell |
| Competing dispatch (multi-CSP) | 3b-ND | 60 sec → next CSP | Gone |
| Critical system state (wallet frozen) | 3a-ND | None — persists | Bell on dismiss |

**One cell active in v1:** 3b-ND for recharge-pending. Customer paid money. CSP must recharge. Every minute without recharge = broken promise. This isn't dispatch — it's fulfillment urgency.

### §7.1 Threshold-triggered PNs (G2)

Some PNs require a wait, not immediate fire.

**Rule:** Each threshold-triggered PN has a named, server-controlled timer parameter. Default OFF until ops/data justify a value. Comms Portal can tune without engineering.

| Scenario | Timer parameter | Default |
|---|---|---|
| Wizard idle recovery | `wizard_idle_threshold_min` | 30 min |
| Customer slot selection stall | `customer_response_threshold_min` | Per proposal expiry |
| Delegate idle | `delegate_idle_threshold_min` | 30 min |
| SLA breach reminder | `sla_reminder_before_min` | 15 min |

### §7.2 Quiet hours (G7)

PNs respect partner working hours.

**Rule:** Working hours are 9 AM to 9 PM, uniform across all zones. PNs outside this window are deferred to 9 AM next morning.

**Exception:** Priority-1 customer-harm events bypass quiet hours and fire immediately:
- New Restore (customer offline)
- Customer denial
- Delegated SLA breach

All other PNs hold until morning.

---

## §8. Task Family Notification Rules

### Install

| Scenario | Level | Sound | Repeat |
|---|---|---|---|
| New install request | 2b | ✅ | ❌ |
| Slot accepted | 2a | ❌ | ❌ |
| Customer rescheduled | 2b | ✅ | ❌ |
| Install deadline approaching | 2a | ❌ | ❌ |
| Subsequent status updates | 2a | ❌ | ❌ |

### Service

| Scenario | Level | Sound | Repeat |
|---|---|---|---|
| New service request | 2b | ✅ | ❌ |
| SLA breach approaching | 2b | ✅ | ✅ (once, 15 min before) |
| Customer rescheduled | 2b | ✅ | ❌ |
| Subsequent status updates | 2a | ❌ | ❌ |

### Pickup

| Scenario | Level | Sound | Repeat |
|---|---|---|---|
| New pickup task | 2b | ✅ | ❌ |
| Subsequent updates | 2a | ❌ | ❌ |

### Recharge

| Scenario | Level | Sound | Repeat | Overlay |
|---|---|---|---|---|
| Customer paid, recharge pending | **3b-ND** | ✅ | ❌ | ✅ non-dismissible |

**Why Level 3 for recharge:** Customer has paid money. They expect internet NOW. Every minute CSP doesn't recharge = broken promise + customer calls + trust lost. This isn't scheduling convenience — this is fulfillment of a financial commitment. Overlay justified.

**Timeout:** 5 minutes without action → escalate to ops + auto-notify customer of delay.

### Rule

```
New work arrival = Level 2b (CSP must hear it)
Updates to existing work = Level 2a (CSP sees when they check)
SLA breach imminent = Level 2b + one repeat
Customer paid, recharge pending = Level 3b-ND (overlay, non-dismissible)
All other overlay scenarios = provisioned, not v1
```

---

## §8a. Notification Reference Table

| Scenario | Level | Push | Sound | Vibration | Overlay | Repeat | Tap destination |
|---|---|---|---|---|---|---|---|
| New install request | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| New service request | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| New pickup task | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| Customer rescheduled | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| Slot accepted | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Service SLA breach imminent | 2b | ✅ | ✅ | ✅ | ❌ | ✅ (once, 15 min) | Task drilldown |
| Install deadline approaching | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Task status update (routine) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Third-party stall (G3) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Delegate stall (G8) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown (reassign CTA) |
| Backgrounded recovery (G4) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Owning surface |
| Belief-break delivery (G11) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Inline inform + quiz |
| Policy update | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Policy page via bell |
| Ad-hoc broadcast (G10) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Bell → owning surface |
| Wiom message (material) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Owning surface via bell |
| Wallet credit/debit | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (feed only) |
| CI activated | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (banner on next Home visit) |
| Quality state change | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (chip on next Home visit) |
| **Customer paid, recharge pending** | **3b-ND** | **✅** | **✅** | **✅** | **✅ ND** | **❌** | **Recharge screen. 5 min timeout → escalate.** |
| | | | | | | | |
| **PROVISIONED (not v1)** | | | | | | | |
| Express install | 3b-ND | ✅ | ✅ | ✅ | ✅ ND | ❌ | Task. 2 min timeout. |
| Priority service | 3b | ✅ | ✅ | ✅ | ✅ D | ❌ | Task. 5 min timeout. |
| Device recovery deadline | 3a | ✅ | ❌ | ❌ | ✅ D | ❌ | Task. 30 min timeout. |
| Competing dispatch | 3b-ND | ✅ | ✅ | ✅ | ✅ ND | ❌ | Accept/decline. 60 sec. |
| Critical system state | 3a-ND | ✅ | ❌ | ❌ | ✅ ND | ❌ | Owning surface. No timeout. |

**This table is the single engineering reference.** No scenario gets behavior not listed here. New scenarios require product decision + table update.

---

## §9. Full-Screen vs Heads-Up

**Default:** Heads-up for dispatch-level (when Level 3 activated).

**Do NOT auto-launch full-screen by default.** Full-screen only when:
1. Action immediately required
2. Delay causes real harm
3. Heads-up not enough
4. Event class deliberately dispatch-critical

---

## §10. Outside Notification Pattern

Notification should feel like the same task object as Home feed.

Use: same identity line, same latest attention line, compact form, tap → exact owning surface.

**Rule:** Notification is an attention bridge into the same object, not a second workflow.

---

## §11. Stable Layout Integration

**Scope:** Task drilldowns and module execution surfaces only. Home feed, bell, banners follow their own rules.

**For drilldowns:**

> **Stable spine, elastic payload.**

Core section structure always present, always same order. Content density varies by family and state. Sections never appear, disappear, or reorder. CTA bar is the only exception (hides when zero actions).

The specific rules for section visibility and empty-state handling are owned by the drilldown template doctrine, not this framework.

---

## §12. Memory Rules

### occurrence_number tracking

Backend tracks `occurrence_number` (integer) per CSP per event type in the event payload. Belief break fires when `occurrence_number == 1`. Future rules may use `occurrence_number > N` for escalated behavior.

| occurrence_number | Current behavior | Future capability |
|---|---|---|
| == 1 | Belief break (inform + quiz) | — |
| == 3 | (not used in v1) | Escalated messaging |
| > 5 | (not used in v1) | Repeat offender pattern |
| Any > 1 | (not used in v1) | "फिर से" prefix on repeat events |

### Task occurrence memory

For task correction events: per task / per occurrence. Backend tracks per task_id.

### State persistence

Permanent guidance: shown while true. Disappears when state ends. No completion celebration.

### Quiz completion memory

Backend records: csp_id + event_type + answered + correct/wrong. Wrong = correction shown inline, then marked complete. Once complete → never resurfaces. Client reads completion status from backend, never stores locally.

---

## §13. Priority Resolution

| Priority | Category | Example |
|---|---|---|
| 1 | Immediate customer/service harm | Urgent service, active customer pain |
| 2 | New work arrival | New install, service, pickup |
| 3 | Blocking money / system state | Wallet HOLD, payout frozen |
| 4 | Program / policy / communication | CI, policy update, ad-hoc broadcast |
| 5 | Low-stakes updates | Task status change, history |

Only highest-priority gets interruptive treatment. Others enter feed, bell, or owning surface.

---

## §14. Capability Intervention (CI) in the Framework

### Touchpoints

1. **Home banner** = awareness (support-first: "Wiom मदद करेगा")
2. **CI surface** = state + support + what to do + what happens next
3. **Earnings ledger** = support money truth (visually distinct from earnings)

### Rules

- Appears only when `ci_state = INTERVENTION_ACTIVE`
- No drawer item, no bell item, no permanent placeholder
- Banner is support-first, not punishment-first
- Quality links to CI, CI links back, Earnings links to CI
- On terminal state: all CI UI disappears

### CI in the attention framework

CI is NOT a belief-break event. It's a program state — permanent guidance (banner while active, CI surface for details). No quiz. No belief-break treatment.

**Reference:** CI Frontend Implementation Note v1.2.

---

## §15. Direct Wiom↔CSP Communication

### Task-specific conversation

→ Attach to task context → may create feed update

### Non-task but important conversation

→ Bell item → deep-link to owning surface

### Admission rule

**Human messages enter bell only if they materially change action, consequence, or operating context.**

| Enters bell | Does NOT enter bell |
|---|---|
| "आपका payout KYC issue से रुका है" | "Hi, hope you're doing well" |
| "NB-4821 का customer cancel कर रहा है" | "Monthly update: everything looks good" |
| "नई policy: carry fee rate change" | Generic motivational messages |

**v1:** Conversation surface TBD. Messages route via bell to existing surfaces. Dedicated surface deferred to v2.

---

## §16. Ad-Hoc Broadcasts (G10)

Non-state-driven messages (TDS changed, holiday notice, maintenance) flow through the Layer-3 Comms Portal.

### Rules

| Gate | Rule |
|---|---|
| Material-change test | Does this message change action, consequence, or operating context? If no → don't publish. |
| Frequency | Max 1 ad-hoc PN per day. More → product decision. |
| Ownership | Every broadcast has an owning surface (policy page, bell entry). Not fire-and-forget. |
| Copy | Cold copy doctrine. No marketing. No "exciting update!" |
| Delivery | Same FCM infrastructure as state-driven PNs. |
| Format | Templates enforce single CTA, deadline-as-time, cold copy at publish time. |

### What changes for comms team

- Comms Portal is the authoring surface
- Portal validates format at publish
- Comms publishes bell entries, banners, pushes without engineering
- All governed by same framework as system-driven attention

---

## §17. Help

Help is never an interruptive attention surface.

**Rules:**
- Where included in drilldowns, appears in stable tertiary position (collapsed)
- Whether a specific drilldown includes help = product decision per surface
- Task-specific help belongs near action
- Global support lives in app shell (drawer → सहायता)
- No push help notifications. No help banners. No help as belief-break.

---

## §18. What the System Must Never Do

- Never let the client decide event truth
- Never let Firebase or notification transport define policy
- Never make bell a second work queue
- Never duplicate the same explanation across surfaces
- Never use sound/haptic for everything
- Never repeat first-time belief-break interrupts forever
- Never expose internal mechanics CSPs can optimize against
- Never create separate attention systems for system events and human messages
- Never show/hide drilldown sections based on attention state (stable layout)
- Never let quiz become training, gamification, or recurring assessment
- Never make belief-break quiz skippable
- Never admit human messages to bell without material-change test
- Never push someone to a screen they're already on (G5)
- Never fire PNs outside working hours except Priority-1 (G7)
- Never hardcode threshold timers — all server-parameterized (G2)
- Never let ad-hoc broadcasts bypass cold copy doctrine (G10)

---

## §19. Implementation Architecture

```
OS / backend state change
  → event trigger check
  → source classification (§3)
  → lifetime classification (§4)
  → occurrence_number check (belief break at ==1)
  → priority resolution (§13)
  → surface decision: feed / bell / banner / owning surface (§6)
  → PN discriminator: surface sufficient? (G1)
  → threshold timer check (G2)
  → quiet hours check (G7)
  → on-screen suppression check (G5)
  → intensity decision: 1 / 2a / 2b / 3x (§7)
  → dispatch via FCM
  → delivery ack check → fallback to bell on failure (G12)
```

### Backend owns

| Responsibility | Details |
|---|---|
| Truth | All state, event, occurrence data |
| Event trigger | Which events fire attention |
| `occurrence_number` | Integer per CSP per event type |
| Lifetime class | Belief break / task correction / permanent |
| Priority | Resolution order per §13 |
| Payload | Display strings (Hindi), not enums |
| Deep-link | Per-event destination |
| Quiz content | Questions + correct answers (per event type) |
| Quiz completion | Tracking per CSP per event type |
| PN discriminator (G1) | Both conditions evaluated server-side |
| Threshold timers (G2) | Named parameters, server-controlled, tunable via Comms Portal |
| Third-party stall detection (G3) | Response window tracking per task |
| Quiet hours (G7) | Hold + defer logic. Bypass flag per event type. |
| On-screen suppression (G5) | Check current screen against CTA destination before dispatch |
| Delivery fallback (G12) | FCM ack monitoring → bell entry creation on failure |
| Ad-hoc broadcast publishing (G10) | Comms Portal → comms-service → FCM |
| Delegate stall tracking (G8) | Idle threshold per delegated task |

### Frontend owns

| Responsibility | Details |
|---|---|
| Rendering | All surfaces, cards, banners, bell, quiz |
| Foreground/background telemetry | Reports app state to backend (for G4, G5) |
| Current screen telemetry | Reports active screen to backend (for G5) |
| Belief-break deep-link handling | Push tap → inline inform + quiz flow (G11) |
| Bell UI | Persistence, grouping, read/unread, badge per §5b |
| Navigation | Deep-links from push/bell to owning surfaces |

### Frontend does NOT own

| Does not own | Why |
|---|---|
| Whether to fire a push | Backend decides (G1 discriminator) |
| Threshold timing | Backend parameters (G2) |
| Quiet hours | Backend holds/defers (G7) |
| Delivery fallback | Backend creates bell entry (G12) |
| Quiz completion tracking | Backend records (§12) |
| occurrence_number | Backend tracks (§12) |
| Ad-hoc broadcast content | Comms Portal authors (G10) |
| Any business logic | A1 — app renders, never decides |

### Delivery layer (FCM) owns

Transport only. No policy decisions. No content decisions.

### Comms Portal owns (G10)

| Responsibility | Details |
|---|---|
| Ad-hoc broadcast authoring | TDS changes, holiday notices, maintenance |
| Template enforcement | Material-change test, single CTA, cold copy, deadline-as-time |
| Publishing | Portal → comms-service → FCM |
| Threshold tuning | G2 timer parameters adjustable without engineering |
| Quiet hours tuning | G7 working hours adjustable without engineering |

---

## §20. New Backend Parameters Required

| Parameter | Default | Owner | Tunable by |
|---|---|---|---|
| `working_hours_start` | 09:00 | Backend | Comms Portal |
| `working_hours_end` | 21:00 | Backend | Comms Portal |
| `wizard_idle_threshold_min` | 30 | Backend | Comms Portal |
| `customer_response_threshold_min` | Per proposal expiry | Backend | Comms Portal |
| `delegate_idle_threshold_min` | 30 | Backend | Comms Portal |
| `sla_reminder_before_min` | 15 | Backend | Product |
| `recharge_pending_overlay_timeout_min` | 5 | Backend | Product |
| `backgrounded_recovery_threshold_min` | 30 | Backend | Product |
| `fcm_ack_fallback_window_sec` | 60 | Backend | Engineering |
| `bell_item_max` | 50 | Backend | Product |
| `bell_item_retention_days` | 7 | Backend | Product |
| `bypass_quiet_hours` | Per event type (boolean) | Backend | Product |
| `ad_hoc_pn_daily_max` | 1 | Backend | Product |

---

## §21. What Is Active vs Not Active in v1

### Active in v1

| Feature | Cell | Scenario |
|---|---|---|
| Level 3 overlay — 3b-ND | Sound + vibration + non-dismissible | Customer paid, recharge pending. 5 min timeout → escalate. |

### Not active in v1

| Feature | Status | Activation trigger |
|---|---|---|
| Level 3 overlay (remaining 4 cells) | Provisioned | Product designates a use case as dispatch-critical |
| Cross-event rate limiter (G6) | Deferred | 3 months production data |
| First-occurrence intensity boost (G9) | Not adopted | Belief breaks + occurrence_number handle this |
| Dedicated conversation surface | Deferred to v2 | Product decision |
| Delegation feature (G8 active) | Provisioned | When delegation is built |

---

## §22. Final Lock

> **One attention system.
> One source of truth.
> One set of rules for when to interrupt, when to repeat in context, and when to remain permanently visible.**

> **Home feed is for doing.
> Bell is for noticing and routing.
> Push fires only when surface alone is insufficient.
> Overlay fires when customer has paid and is waiting.
> Belief breaks once. Mandatory verification confirms. Behavior is shaped forever.
> Working hours respected. Delivery failures caught. Ad-hoc broadcasts governed.**

---

*Unified Attention Framework v1.5*
*Consolidates: v1.0 (original) → v1.3 (quiz, bell spec, no-duplication, CI exclusion) → v1.4 amendment (occurrence_number, Level 2a/2b, Level 3 matrix, notification table, SLA repeat) → comms head addendum (G1-G5, G7-G8, G10-G12).*
*v1.5 activation: Level 3b-ND active for recharge-pending (customer paid, CSP must fulfill). All other Level 3 cells remain provisioned.*

*v1.6 amendment (Sep 16 2026, Ashish Agrawal): G13 added to §5a — no execution-based communication on any surface layered above Home; the feed's queue is the only execution voice.*
*22 sections. One system. Three lifetime classes. Five intensity levels. Backend decides, frontend renders, FCM delivers.*

### §22.1 Lock register

*Added 9 September 2026. This section exists because the framework was being cited as LOCKED across the design system while carrying no register entry to evidence it — §22 above is a statement of intent, not a lock record. The gap was found during the Workflow & Funnel Doctrine lock sitting and closed by ruling R-3.*

| Item | Record |
|---|---|
| **What is locked** | Unified Attention Framework v1.5 in full — the intensity model, the admission rules, the surface contracts, quiet hours and the delivery-truth requirements — as the governing attention doctrine for Wiom. |
| **Locked by** | Ashish Agrawal, Solution Design (the lock authority for design doctrine). |
| **Date** | 9 September 2026, ruling R-3 of the Workflow & Funnel Doctrine sitting. |
| **Why recorded here** | Roughly 56 rules in `skills/wiom-design-ux/workflow-funnel-doctrine.md` carry status LOCKED solely because they cite this file. Under that doctrine's D-10, a LOCKED row can block a ship — so the standing needed evidence in the file itself, not custom. |
| **Consistency note** | The same objection was upheld at T-08 against the Technician Positioning doctrine, whose lock lives only in a Google-Doc capture; those rows are held at ADVISORY until an equivalent entry exists. This entry closes the equivalent gap here. |

**What this entry does NOT lock.** The framework's own open items stay open and are not swept up by it:

- **Belief-break event list** — §Open actions item 1 (line 23): *"Product: Lock belief-break event list (5 rule-based beliefs for v1). (Owner: Yash)"*. Still owned by Product.
- **Conversation surface** — HUMAN_CONVERSATION's dedicated surface is explicitly *"TBD… deferred to v2"* (lines 103, 684); messages route via bell in v1.
- **Provisioned-but-inactive Level 3 cells** — v1 activates exactly one (3b-ND, customer paid / recharge pending). Every other cell remains provisioned, and activating one is a product decision, not an inheritance (see AT-17d in the workflow doctrine).

A rule citing one of those three carries the grade of its own evidence, not LOCKED.
