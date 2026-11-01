# Unified Attention Framework: decision rules for comms design

**Contents:** Five tests · Step 1 source class · Step 2 lifetime class (A–D) · Step 3 surface · Step 4 intensity, incl. the §8a table · Step 5 priority · Step 6 bell mechanics · Step 6a touch cap · Customer app mapping · Step 7 payload rules · Absolute prohibitions

Condensed from the locked doctrine so the procedure can cite it. **This is a digest, not the source.** If a ruling depends on the exact wording, read the source first:

- **Consolidated v1.5, including the §8a table:** `Wiom Design Builder V.0/doctrines/Unified_Attention_Framework_v1_5.md` in `wiom-tech/wiom-builder-documents`. Its base and amendments (v1.3, v1.4, v1.5) are in `doctrines/attention-framework/` next to it. If you're running from the repo or ROS, start here.
- Live dashboard: https://ashishagrawal-iam.github.io/unified-attention-framework/ (v1.3 + v1.4, locked). Its source repo is `ashishagrawal-iam/unified-attention-framework`.
- v1.5 amendment: **treated as locked** (DQ-7), though the dashboard still shows v1.4. The original lives at `docs/features/attention-framework/` on the CSP app repo's release-03 line, not on `master`.

Cite rulings as `UAF §n`. Where the UAF was silent, the Design team decided nine questions on 29 Oct 2026, pending Ashish's ratification (`doctrine-questions.md`, DQ-1 to DQ-9). Cite those as `DQ-n`; this digest already includes them, marked **[DQ-n]**.

**Scope:** the UAF is written for the **CSP app**. It also governs the **customer app** through the mapping in *Customer app mapping* below [DQ-2]. There, the Customer Adoption Doctrine wins on any conflict.

**Doctrine vs what ships:** the UAF describes the target. On CSP `master` (29 Oct 2026):
- the belief-break screen and proof-moment rows are dormant
- there's no silent push channel, so 2a can't be delivered
- the bell's endpoints and links drift from the backend contract

`csp-app-surfaces.md` has the details. Rule by the doctrine, then list the gap as a build item. Never quietly downgrade a ruling to fit the code, and never promise the doctrine's behaviour as if it were live.

## The five tests every communication must pass (UAF "In 60 seconds", §2, §17)

1. **One system.** No separate logic for this campaign. It goes through the same classification, priority and surface rules as everything else.
2. **One owning surface.** The item has exactly one surface that explains it. Others may only link there. *Bell routes. Banner alerts. Only the owning surface explains.*
3. **Consequence, not mechanics.** Show what changed and what to do. Never the rule engine, the cron, the flag, or anything a partner could game.
4. **Backend decides truth.** The client renders. Eligibility, first occurrence, priority, payload strings and deep link are server-owned (§18). A design that needs the app to decide "is this the first time?" is a defect (A1, §12).
5. **Material change (§15).** Does this change what the user *does*, what *consequence* they face, or what they need to know to *operate*? If no, it doesn't earn attention. Say so and send it back.

## Step 1: source class (§3)

| Class | Covers | Example |
|---|---|---|
| TASK_EVENT | A task changed in a way that affects action | New install, slot accepted, customer rescheduled |
| SYSTEM_STATE | A system state changed and the user should know | Quality at risk, payout frozen, carry fee started |
| HUMAN_CONVERSATION | Wiom message that materially changes action or context. v1 routes it through the bell only | Ops message about a task, policy clarification |
| PROGRAM_STATE | A governed program became active or changed | CI active, CI recovery |
| REFERENCE_CHANGE | Policy or account information changed | Policy update, payout rule change |

## Step 2: lifetime class (§4, §4a)

| Class | Behaviour | Use for | Never for |
|---|---|---|---|
| **A · Belief break** | Once per event type per user, **ever**. Inform screen, then a mandatory one-question quiz (2–3 options), inline, no skip, no "later". Fires in the **foreground only** (PC-3). Backend sends `occurrence_number == 1` (v1.4 C1) | Breaking an old mental model the first time a rule becomes relevant. **Only events on the locked list** (5 in v1). Adding one is a Product decision (Yash) | Nudges, promos, reminders, recurring messages, outcome events (except A1/A4 under v1.5) |
| **B · Task correction** | Repeatable per task or occurrence, stays in the task's context | Delays, slot changes, escalations | Becoming a recurring global interrupt |
| **C · Permanent guidance** | Visible while true. Disappears when the state ends, with **no completion celebration**. No one-time logic, no teaching tone | Quality state, carry fee running, CI active, wallet HOLD, bonus state | Anything time-boxed or promotional (that's D) |
| **D · Time-boxed notice** [DQ-1] | Per eligibility episode. Ends when the state ends, the user completes a one-shot action, or the end date passes, whichever comes first. No teaching tone, no quiz. Touches capped (Step 6a) | Campaigns, incentives, "your Welcome Internet ends in 2 days", policy notices with a deadline | Rules that need a belief break (A), task fixes (B), ongoing states (C) |
| **Proof moment** | Level 1 only: a highlighted ledger or wallet row with a 3dp side bar, 7-day decay (PC-5). No quiz, no interrupt | The first time a rule visibly plays out (first ₹300 credit, first blocked withdrawal) | Events that already own a belief break (no duplication) |

**Belief-break challenge:** if the request asks for a full-page blocker on something with low consequences, refuse it. Belief breaks are for rules, not reminders, and the quiz is not a feature (§4a, "What this does NOT become").

Locked v1 belief-break list (§4a, amended by v1.5): A1 carry fee (now fires on the *first carry-fee debit*), A2 governed withdrawals (first earnings credited), A3 recharge → ₹300 (first connection activated), A4 pickup → ₹50 (now fires on the *first successful pickup*), A5 quality governs bonus and routing (onboarding or first quality evaluation).

## Step 3: surface (§5, §6, §14)

Ask: **can the user act on this as work right now?**

| Answer | Surface |
|---|---|
| Yes | **Home feed** (task card) |
| No, but they should notice | **Bell** |
| A permanent state truth | **Owning surface** (Assurance Strip, Wallet, CI surface) plus its banner where the Banner Spec allows one |
| Both action and notice | Home feed is primary. The bell may keep a light record *only* if it helps retrieval |

**Owning-surface tie-break (§2):** needs immediate execution on a task → the task surface owns it. Otherwise a governed state → its program or module surface owns it. **The bell may route but never owns.**

**Campaigns and incentives** [DQ-5]: the module surface that already shows that money or rule owns it. For CSP install incentives, that's the Earnings drilldown's Installation block. For the customer app, it's the chat message. If no module can carry it, that's a build item, never the bell. (This adds a *Campaign / incentive* row to the §2 table.)

**Surfaces in systems that don't share state** [DQ-6]: a backend surface (bell, banner, chat) and a CleverTap surface (in-app, push) can't clear each other on their own. Pairing them is acceptable only when the bell item is a passive, read-only record and neither surface explains. Otherwise the backend owns eligibility and writes it to the CleverTap profile, so acting removes the user from the segment.

**Bell admits (§5b):** Wiom messages (v2), policy updates, payout and account clarifications, first-time awareness for non-task, non-belief-break events, important cross-surface alerts.
**Bell refuses:** CI (its banner is the mechanism), task work (feed), permanent guidance states (their owning surface), human messages that fail the §15 material-change test.

**Push is not a surface (§5c, §10).** It is a delivery bridge into the same object for when the app is in the background: same identity line, same latest attention line, compact form, tap goes to the exact owning surface. Never design a push as a separate workflow.

**Full-screen (§9):** never auto-launched by default. Only if all four hold: action is required immediately, delay causes real harm, heads-up isn't enough, and the event class is deliberately treated as dispatch-critical.

**Help (§16):** never an interruptive surface. No help pushes, help banners or help modals.

## Step 4: intensity (§7, as amended by v1.4 C2/C3)

| Level | Behaviour | Use for |
|---|---|---|
| **1** Feed only | No push, sound or haptic | Passive updates, low-stakes state changes, history, ongoing states already visible |
| **2a** Push, silent | Notice without interruption | Routine task updates, slot accepted, deadline approaching, policy updates, material Wiom messages (per §8a) |
| **2b** Push with sound and vibration | The partner is in the field; a silent push means missed work | **New work arrival** (install, service, pickup), SLA breach |
| **3** (3a / 3a-ND / 3b / 3b-ND) | Heads-up over other apps, sound × dismissibility | **GATED, none active.** Needs dispatch mode to be a deliberate product decision. Until then the maximum is Level 2 |

Escalation is a ladder, not a jump. Going above an event's class needs the doctrine's own conditions, cited. "It feels important" is not a condition. A designer can't approve a level above the class; that's an `AT-CONFLICT` for the doctrine owner.

**In-app interrupt (CleverTap in-app modals)** [DQ-3]: its own level, between 1 and 2a. It interrupts the screen even though it makes no sound.
- Cap it at **once per user per campaign**.
- Only band 4 or 5 items may use it. It yields to anything in bands 1–3.
- Never use it for a task or for permanent guidance; those have their own surfaces.

**CSP 2a without a silent channel** [DQ-4a]: no push for 2a items until a silent channel ships. That channel is on the roadmap; list it as a build item. A designer can't approve 2b for a 2a item.

**WhatsApp and SMS** [DQ-8]: delivery bridges like push (§5c), at most 2a, pointing to the owning surface, and counted in the touch cap. They're not used until users give a real opt-in. Today both apps force the opt-in at login, so propose neither yet.

**SLA breach (v1.4 C4/C6):** 2b plus **one** repeat, 15 minutes before the deadline, server-gated (skipped if the partner already acted).

### §8a notification reference table (v1.4 C5): the engineering source

Source: `Unified_Attention_Framework_Amendment_v1_4.md`, in `Wiom Design Builder V.0/doctrines/attention-framework/`, or on the CSP repo's release-03 line. Where §7's examples and §8a disagree, **§8a wins**. For example, §7 lists belief-break delivery under Level 2, but §8a sets it at 2b.

| Scenario | Level | Push | Sound + vibration | Repeat | Tap destination |
|---|---|---|---|---|---|
| New install request | 2b | yes | yes | no | Task drilldown |
| New service request | 2b | yes | yes | no | Task drilldown |
| New pickup task | 2b | yes | yes | no | Task drilldown |
| Customer rescheduled | 2b | yes | yes | no | Task drilldown |
| Slot accepted | 2a | yes | no | no | Task drilldown |
| Service SLA breach imminent | 2b | yes | yes | once, 15 min before | Task drilldown |
| Install deadline approaching | 2a | yes | no | no | Task drilldown |
| Task status update (routine) | 2a | yes | no | no | Task drilldown |
| Belief-break inform | 2b | yes | yes | no | Inline inform + quiz |
| Policy update | 2a | yes | no | no | Policy page via bell |
| Wallet credit / debit | 1 | no | no | no | Feed only |
| Wiom message (material) | 2a | yes | no | no | Owning surface via bell |
| CI activated | 1 | no | no | no | Banner on next Home visit |
| Quality state change | 1 | no | no | no | Chip updates on next Home visit |

Five Level-3 scenarios (express install, priority service, device recovery deadline, competing dispatch, critical system state) are provisioned but not active.

| **Campaign / incentive** [DQ-4b] | 1 | no (now) | no | no | Owning surface + bell item + optional one-time in-app |
| — after a silent channel ships | 2a | one per campaign, only if miss cost is "misses a gain" or worse | no | no | Owning surface |

**Order for the campaign row.** This follows from Step 2's "the owner goes live first" and the escalation check in Step 9:
1. The owning surface goes live.
2. The bell item, once the owner is confirmed live.
3. The optional in-app, **at least 48 hours after the bell**, only for users who haven't reached the owner yet. Skip it if its prerequisites (CSP: the backstop-FPN suppression fix) haven't shipped by the second half of the window.
4. Everything stops at the end date.

Firing the bell and the in-app at the same moment is an escalation failure (Step 9).

**Rule (§8a):** *no scenario gets a notification behaviour not listed here. New scenarios require a product decision and a table update.* The campaign / incentive row above was added by DQ-4b. Any other scenario not in the table is `AT-GAP` and needs a product decision first.

## Step 5: priority when things collide (§13)

1. Immediate customer or service harm
2. New work arrival
3. Blocking money or system state (wallet HOLD, payout frozen)
4. Program, policy or communication (CI, policy update, **most campaigns land here**)
5. Low-stakes updates

Only the highest-priority item gets interruptive treatment at a given moment. The rest go to the feed (if actionable work), the bell (if notice), or stay on their permanent state surface. For banners specifically, the Banner System Spec's precedence ranking decides (see `csp-app-surfaces.md`).

## Step 6: bell mechanics (§5b, PC-1/2/6/8)

- Icon in the top app bar, **home shell only**. The badge shows unread items, per item.
- **Persistence:** an item stays until it has been tapped **and** its underlying state has resolved. Policy items stay until tapped.
- **Tap-only marks read**; opening the bell changes nothing. Tapped items turn grey, then auto-archive after 7 days or when the state resolves, whichever comes first.
- **An unread item can outlive its truth.** Time-boxed items need an end: the producer removes them at the end date, or the copy carries the date.
- The same event type within 1 hour is **grouped** ("5 नए रिचार्ज"). Different types never group.
- Latest first, always. Priority decides whether an item *enters* the bell, not where it sits.
- 50 items max. Empty state: "कोई नई सूचना नहीं", neutral.

## Step 6a: touch cap [DQ-9]

- **One touch per surface per user per eligibility episode.** "Per user" means per account: CSP id or customer mobile number.
- **A second touch** is allowed only if all of these hold:
  - the brief's miss cost is "loses service" or "loses money they have"
  - it's at least 24 hours after the first
  - eligibility is re-checked at send time
  - the spec justifies it
- **Never more than two.**
- WhatsApp and SMS count as surfaces. The §8a SLA-breach repeat stays as §8a sets it.

## Customer app mapping [DQ-2]

The UAF governs the customer app through this mapping. **The Customer Adoption Doctrine wins on any conflict:** no fake urgency, no discounts, no testing or blocking the customer, and every promise must be operationally true.

| UAF concept | Customer app |
|---|---|
| Owning surface (§2) | The **chat message** for almost everything. The status header owns service state but isn't server-controlled |
| Home feed + bell (§5) | The chat thread does both jobs |
| Lifetime classes (§4) | A belief break doesn't apply (the doctrine forbids testing the customer). B, C and D apply |
| Priority bands (§13) | **1** active service failure (outage, fault) · **2** imminent loss of service or money · **3** account or payment state (refund, deposit, AutoPay) · **4** promotions and education · **5** low-stakes updates |
| Loudness (§7) | One channel, which always makes a sound and has no heads-up. A push is allowed only for bands 1–3, or when the brief's miss cost is "loses service" or "loses money they have". Otherwise the comm stays in chat (Level 1) |
| Full screen (§9) | Never for comms. The doctrine rules out aggressive pop-ups |

Cite these rulings as `UAF §n, DQ-2`.

## Step 7: payload and render rules (§10, §18, PC-7)

- Push and heads-up: **identity line in full** from the backend, **attention line truncated to 60 characters** by the app.
- The backend sends display strings, not enums, plus the deep link.
- The quiz payload carries `correction_text_hi` (nullable). The UI falls back to "सही जवाब: {correct option}".

## Absolute prohibitions (§17), quick list

The client never decides event truth · Firebase or transport never defines policy · the bell is never a second work queue · no explanation duplicated across surfaces · no sound or haptic for everything · belief breaks never repeat · no internal mechanics exposed · no separate system for human messages · drilldown sections never shown or hidden by attention state · the quiz never becomes training, scoring or gamification · the quiz is never skippable · no human message enters the bell without the §15 test · Help is never interruptive.
