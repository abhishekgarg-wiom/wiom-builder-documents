# Unified Attention Framework — Amendment v1.5

**Status:** READY FOR LOCK
**Amends:** v1.3 + v1.4 amendment
**Date:** 2026-04-30
**Principle:** v1.3 + v1.4 content unchanged except where explicitly replaced below.

---

## Change 1: A1 belief-break trigger — relocates to consequence moment

### Why

v1.3 + v1.4 fired A1 on "first NetBox assigned" (Day 1). Field reasoning suggests this misses the teaching window — at Day 1, the carry fee is abstract and 15 days away. CSPs internalize the rule and forget by Day 13. Information arrived when urgency was zero.

**Better moment for the rule to land:** when the consequence first hits the CSP's wallet — i.e., the first carry fee debit (typically Day 16, after the 15-day grace expires). At this moment:

- The pain is real but bounded (one day's fee, small amount)
- The CSP's attention is at its peak (money just left their account)
- Both action paths (install / return) are still fully available
- Behavior change is most likely to take

### Doctrine deviation acknowledged

This change explicitly amends **§4a "What this does NOT become"** which previously prohibited:

> "Outcome events as belief breaks — Teach the rule BEFORE the consequence, not after"

And amends **§17 prohibitions:**

> "Never let outcome events become belief breaks"

**v1.5 reason for deviation:** the heuristic "teach before consequence" is sound for most rules, but for asset-cost rules with a defined grace period (where the CSP has already had 15 days to learn from the inform body) the teaching is more durable when paired with the actual moment of loss. The pain is small, the lesson is precise, and the CSP retains agency to prevent further loss.

**This deviation is scoped to A1 only.** The general rule (outcome events ≠ belief breaks) remains in force for A2–A5 and any future belief breaks. A2–A5 still fire pre-consequence.

### Replace §4a A1 entry with

```
| 1 | Idle NetBox costs daily after 15 days |
    Old: "Idle device has no cost / fee will auto-clear" |
    New: "Stop the fee by installing OR returning" |
    Quiz: "इस शुल्क को रोकने के लिए क्या करना है?" |
    Correct: "NetBox install करें या Wiom को वापस भेज दीजिए" |
    Fires when: First carry fee debit posts to CSP account
```

### Replace §4a "Proof moments" table — REMOVE B1

B1 (First carry fee debit → highlighted ledger entry) is **removed** from the proof-moments list. A1 now owns the teaching moment for this event. Per §2 no-duplication rule, two attention surfaces cannot fire on the same event.

The earnings ledger may still display the debit as a normal transaction row, but **without** the proof-moment side-bar decoration that PC-5 specified for other proof moments.

Updated proof-moments list (5 → 5, with B1 swap):

| Proof moment | What CSP sees | Where |
|---|---|---|
| ~~First carry fee debit~~ | ~~Highlighted ledger entry~~ — **NOW A1 BELIEF BREAK** | ~~Earnings ledger~~ |
| First ₹300 credit | Highlighted ledger entry: "+₹300 रिचार्ज" | Earnings ledger |
| First ₹50 pickup credit | Highlighted ledger entry: "+₹50 पिकअप" | Earnings ledger |
| First blocked withdrawal | Disabled CTA + reason | Wallet |
| First bonus = 0 or reduced | Earnings bonus block shows outcome | Earnings drilldown |
| First routing reduction | "नया काम अभी कम मिलेगा" | CI banner / quality |

### Trigger contract for backend (engineering note)

```
Event:    attention.belief_break.first_carry_fee_debit
Fires:    Once per CSP, on the first carry-fee debit transaction
Payload:  occurrence_number = 1 (per v1.4 Change 1 schema)
          + standard inform/quiz payload
Carries:  Optional `fee_amount_paise` for use in title
          (e.g. "₹20 कैरी शुल्क लगा" if backend supplies; else generic title)
Surface:  Foreground belief-break (per PC-3 — fires when app foregrounded after debit)
```

### Updated A1 strings (Hindi) — body now uses bulleted list format

| Slot | Locked Hindi |
|---|---|
| Title | Carry fee लगना शुरू हो गया है |
| Body (bullet 1) | आज से हर दिन ₹2/दिन carry fee कटना शुरू हो गया है |
| Body (bullet 2) | एक NetBox आपके पास 15 दिन से ऊपर से रखा हुआ है |
| Body (bullet 3) | वो NetBox Wiom को वापस भेजें |
| Question | इस शुल्क को रोकने के लिए क्या करना है? |
| Option `passive_wait` | कुछ नहीं — Wiom अपने आप रोक देगा |
| Option `install_or_return` ✓ | NetBox install करें या Wiom को वापस भेज दीजिए |
| Option `only_install` | सिर्फ़ install करना है |
| Correction | सही जवाब: शुल्क रोकने के दो रास्ते हैं — NetBox ग्राहक के घर install करें या Wiom को वापस भेज दीजिए। दोनों ही काम करेंगे — कोई भी एक कीजिए, शुल्क आज ही रुक जाएगा। |

**Format note:** A1 introduces the **bulleted body** pattern — diagnostic structure (state → cause → action). Each bullet is a single short statement; CSP can scan in 2–3 seconds. ₹2 amount in bullet 1 should be data-driven from backend payload (`fee_amount_paise`) once API contract is implemented; hardcoded for v1 mock.

**Body ↔ Quiz inconsistency to resolve:** The body now points only to "send to Wiom" as the action, while the quiz tests "install OR return" as the correct option. This needs alignment in the next pass — see "Open inconsistency" below.

### What the new options test

Doctrine intent of belief-break options (per §4a) is to surface and reject specific misconceptions. New options:

| Option | Misconception being tested |
|---|---|
| `passive_wait` (wrong) | "Wiom will reverse this on its own" — passivity, deference |
| `install_or_return` (correct) | The full rule — both action paths |
| `only_install` (wrong) | Partial knowledge — CSP remembers install but forgets return-to-Wiom |

The third option is the more important distractor — it tests whether the CSP retains *both* paths. Forgetting the return path in real life means the CSP keeps paying the fee while waiting for an install opportunity.

---

---

## Change 2: A4 belief-break trigger — relocates to consequence moment

### Why

Same field reasoning as Change 1: A4 fired on "first pickup task assigned" was anticipatory teaching. CSP gets a task, hasn't done it yet, the ₹50 is abstract. Many CSPs may not even complete the first pickup, in which case the inform was wasted.

**Better moment for the rule to land:** when the consequence first lands in the CSP's wallet — i.e., the first successful pickup completion. At this moment:

- The ₹50 has just arrived in their account — the rule is no longer theoretical
- The CSP's instinct is to wonder "wait, do I always get this?" — perfect teaching window
- The misconception risk shifts from "is pickup paid?" to "was that a one-time bonus or the actual rule?" — which is what the new quiz tests
- Behavior change is most likely to take when paired with the lived experience

### Doctrine deviation acknowledged (same scope as Change 1)

Same §4a + §17 deviation as Change 1. v1.5 amends the "outcome events ≠ belief breaks" rule for **A1 + A4 only**. A2, A3, A5 still fire pre-consequence.

### Replace §4a A4 entry with

```
| 4 | NetBox pickup is paid (auto-credit) |
    Old: "First payment was a one-time bonus" / "I have to claim it" |
    New: "Every successful pickup → ₹50 auto-credit, going forward" |
    Quiz: "अगली pickup पर भी ₹50 मिलेंगे?" |
    Correct: "हाँ — हर successful pickup पर automatic" |
    Fires when: First successful NetBox pickup completion (₹50 has just credited)
```

### Replace §4a "Proof moments" table — REMOVE B3

B3 (First ₹50 pickup credit → highlighted ledger entry) is **removed** from the proof-moments list. A4 now owns this teaching moment for the same reason A1 owns the carry-fee moment after Change 1. Per §2 no-duplication rule, two attention surfaces cannot fire on the same event.

The earnings ledger may still display the credit as a normal transaction row, but **without** the proof-moment side-bar decoration.

Updated proof-moments list (now 4 entries; B1 + B3 both removed):

| Proof moment | What CSP sees | Where |
|---|---|---|
| ~~First carry fee debit~~ | **NOW A1 BELIEF BREAK** (Change 1) | — |
| First ₹300 credit | Highlighted ledger entry: "+₹300 रिचार्ज" | Earnings ledger |
| ~~First ₹50 pickup credit~~ | **NOW A4 BELIEF BREAK** (Change 2) | — |
| First blocked withdrawal | Disabled CTA + reason | Wallet |
| First bonus = 0 or reduced | Earnings bonus block shows outcome | Earnings drilldown |
| First routing reduction | "नया काम अभी कम मिलेगा" | CI banner / quality |

### Trigger contract for backend

```
Event:    attention.belief_break.first_pickup_credit
Fires:    Once per CSP, on the first ₹50 pickup credit transaction
Payload:  occurrence_number = 1 (per v1.4 Change 1 schema)
          + standard inform/quiz payload
Carries:  fee_amount = 50 (constant for v1; future amendments may vary)
Surface:  Foreground belief-break (per PC-3)
```

### Updated A4 strings (Hindi) — body now uses single-bullet rule format

| Slot | Locked Hindi |
|---|---|
| Title | Pickup पूरी हुई, ₹50 मिल गए |
| Body (bullet 1) | अब NetBox के हर pickup पर ₹50 मिलेंगे |
| Question | अगली pickup पर भी ₹50 मिलेंगे? |
| Option `one_time` | नहीं — पहली बार का bonus था |
| Option `always_auto` ✓ | हाँ — हर successful pickup पर automatic |
| Option `on_request` | हाँ, लेकिन Wiom से माँगने पर |
| Correction | सही जवाब: हर successful NetBox pickup पर ₹50 automatic आपके account में आ जाएँगे। माँगने की ज़रूरत नहीं — Wiom खुद हर बार जोड़ देता है। आज जो आए, वो हर बार आएँगे। |

**Format note:** A4 uses a **single-bullet rule statement** (vs A1's 3-bullet diagnostic). Title carries the situational confirmation ("Pickup पूरी हुई, ₹50 मिल गए"), body just states the going-forward rule. This is the simpler shape for confirming/positive belief breaks. ₹50 hardcoded for v1 mock; backend payload should provide once API contract lands.

### What the new options test

| Option | Misconception being tested |
|---|---|
| `one_time` (wrong) | "First payment was a special one-time gift" — failure to generalize the rule |
| `always_auto` (correct) | The full rule — recurring + automatic |
| `on_request` (wrong) | Claim-based payment culture — CSP reverts to "ask Wiom" instinct |

The first distractor is the more important one — it tests whether the CSP locks the rule for *future* pickups, not just confirms the past one. This is the core risk after a positive proof moment: assuming it was special, not the norm.

---

---

## Change 3: A3 copy alignment + consequence-trigger

### Why

v1.4 mockup copy for A3 had a terminology bug: trigger said "first successful connection activation" but body talked about "recharge". These are not the same event:

- **Connection activation** = one-time event per customer; CSP brings the customer onboard, the NetBox goes live for the first time. The ₹300 payout is tied to this event.
- **Recharge** = recurring monthly (or other interval) payment by an existing customer. CSP does not earn ₹300 per recharge.

The copy was misleading the CSP — telling them they earn ₹300 every time a customer pays, when actually they earn it once per customer brought onboard. Fixing this corrects an honesty failure.

### Apply same v1.5 consequence-trigger pattern as A1 + A4

Since the trigger ("first successful connection activation") is already at the consequence moment (₹300 lands at activation), A3 fits the same v1.5 reactive frame:
- Tone: confirming + future-rule (same as A4)
- B2 (proof-moment "First ₹300 credit") removed since A3 now owns this surface
- Doctrine deviation scope expanded from {A1, A4} to {A1, A4, A3}

### Replace §4a A3 entry with

```
| 3 | NetBox connection activation = ₹300 (auto-credit, recurring per customer onboarded) |
    Old: "Activation was a special bonus" / "Customer pays me" |
    New: "Every successful activation → ₹300 auto-credit, going forward" |
    Quiz: "अगला connection activate करने पर भी ₹300 मिलेंगे?" |
    Correct: "हाँ — हर successful activation पर automatic" |
    Fires when: First successful connection activation (₹300 has just credited)
```

### Replace §4a "Proof moments" table — REMOVE B2

B2 ("First ₹300 credit" → highlighted ledger entry) is **removed** from the proof-moments list. Same logic as B1 and B3: A3 now owns this teaching moment, no duplicate surfaces (§2).

Updated proof-moments list (now 3 entries; B1 + B2 + B3 all removed):

| Proof moment | What CSP sees | Where |
|---|---|---|
| ~~First carry fee debit~~ | **NOW A1 BELIEF BREAK** (Change 1) | — |
| ~~First ₹300 credit~~ | **NOW A3 BELIEF BREAK** (Change 3) | — |
| ~~First ₹50 pickup credit~~ | **NOW A4 BELIEF BREAK** (Change 2) | — |
| First blocked withdrawal | Disabled CTA + reason | Wallet |
| First bonus = 0 or reduced | Earnings bonus block shows outcome | Earnings drilldown |
| First routing reduction | "नया काम अभी कम मिलेगा" | CI banner / quality |

### Trigger contract for backend

```
Event:    attention.belief_break.first_connection_activation
Fires:    Once per CSP, on the first successful connection activation
Payload:  occurrence_number = 1 (per v1.4 Change 1 schema)
          + standard inform/quiz payload
Carries:  amount = 300 (constant for v1)
Surface:  Foreground belief-break (per PC-3)
```

### Updated A3 strings (Hindi) — body now uses single-bullet rule format + PayG plan specificity

| Slot | Locked Hindi |
|---|---|
| Title | Connection सही से लगा — ₹300 मिल गया |
| Body (bullet 1) | PayG plan के हर successful connection पर आपको ₹300 fixed मिल जाएँगे |
| Question | अगला connection activate करने पर भी ₹300 मिलेंगे? |
| Option `one_time` | नहीं — पहले activation का bonus था |
| Option `always_auto` ✓ | हाँ — हर successful activation पर automatic |
| Option `on_request` | हाँ, लेकिन Wiom से माँगने पर |
| Correction | सही जवाब: हर successful connection activation पर ₹300 automatic आपके account में आ जाते हैं। माँगने की ज़रूरत नहीं — Wiom खुद हर बार जोड़ देता है। आज जो आए, वो हर बार आएँगे। |

**Format note:** A3 follows A4's pattern — single-bullet rule statement. Title carries the situational fact ("Connection सही से लगा — ₹300 मिल गया"), body states the going-forward rule.

**New rule clarification — PayG plan scope:** ₹300 applies to **PayG plan activations only**. Other plan types may have different payouts (or none) — currently undefined in v1. This must be reflected in:
- Future FAQ / settings surfaces describing CSP earnings
- Any onboarding material for new CSPs
- Backend payload should carry plan type so app can verify the trigger event qualifies

**Body ↔ Quiz inconsistency to resolve:** The body now says "PayG plan के हर successful connection" (PayG-specific), but the quiz correct option says "हर successful activation पर automatic" (abstract). Same alignment question as A1 (body says "send to Wiom" but quiz tests "install OR return"). Needs decision in next pass — see "Open inconsistencies" tracker below.

### Critical clarification — v1 scope

**A3 is about activation payouts, not recharge payouts.** The CSP earns ₹300 once per customer brought onboard via successful activation. Subsequent recharges by that same customer do not trigger additional ₹300 payouts. This rule must be reflected in any future copy / FAQ / settings surfaces — replacing all instances of "recharge" with "activation" for this earning event.

If a future amendment introduces per-recharge payouts (separate from activation), it would be a NEW belief break (A6+), not a redefinition of A3.

---

## Amendment Summary

| # | Change | Type | Impact |
|---|---|---|---|
| 1 | A1 trigger relocates from "NetBox assigned" → "first carry fee debit" | Behavioral + doctrine deviation | A1 now consequence-triggered. New inform/quiz/correction copy. B1 removed from proof-moments list. |
| 2 | A4 trigger relocates from "first pickup task assigned" → "first successful pickup completion" | Behavioral + doctrine deviation | A4 now consequence-triggered. New inform/quiz/correction copy. B3 removed from proof-moments list. |
| 3 | A3 copy aligned to "activation" (not "recharge") + consequence-trigger pattern | Bug fix + doctrine deviation | A3 now consequence-triggered. New inform/quiz/correction copy. B2 removed. Recharge/activation distinction documented. |

**Doctrine deviation scope:** §4a "outcome events ≠ belief breaks" + §17 prohibition amended for A1 + A3 + A4 only. A2 + A5 still fire pre-consequence per original doctrine.

---

*Unified Attention Framework Amendment v1.5*
*Amends v1.3 + v1.4. Three scoped changes (A1 + A4 + A3 trigger relocations to consequence moments). All other rules in v1.3 + v1.4 remain in force.*
