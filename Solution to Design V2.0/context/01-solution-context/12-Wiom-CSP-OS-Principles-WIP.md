# 12 — Wiom CSP OS Principles

**What this is.** The principles that govern any change on the CSP side: how to decide, not what to build. An **operating system** here is the set of strategic choices made when designing systems for the people on our platform — the detail of each one is held elsewhere, and this file carries only the principles that govern them all.

**Use it when.** Designing or reviewing anything a CSP touches — how work reaches them, what they are paid, how standards are enforced, what we say to them, how they leave. Judging whether a proposed change is sound before it is specified. **Not for** architecture or technical system design, questions `00-Wiom-Company-Context` already answers about the model, tradeoffs `02-Wiom-Strategic-Tradeoffs` has already settled, where a problem lives in the system — `10-Wiom-Systems-Thinking` holds that — or vocabulary, which `Wiom-Operational-Terminology` governs and which outranks this file.

**Status.** Working draft, 14 September 2026. Only section 11 binds; everything before it is a way of reasoning. Thresholds and commercial values are deliberately absent.

---

## 1. What this file is for

The design carries the relationship. Where a system needs someone to manage the relationship on its behalf — to explain away an inconsistency, to smooth over a surprise, to persuade — the design has already failed and the managing is the evidence.

So the test of a CSP-side change is not whether it can be made to work with enough attention. It is whether it works without any.

Two ways to use this badly. The first is partial application: treating a failed test as a cost to be weighed against a benefit. Every test here is met or missed, and a change that fails one is redesigned rather than traded off. The second is handing the framework to whoever asked — the codes are for us. Reason with the structure, report the finding in plain terms.

The codes exist so a decision can say which principle it turned on, and so two people can check they are arguing about the same thing. They are labels, not scores, and nothing counts them.

## 2. The gate

Every CSP-side decision passes these, in order. A test that fails is a signal to redesign rather than something to trade away. Where no redesign satisfies it, say so plainly and take the question to a person — do not settle it inside the answer.

| | The test | If it fails |
|---|---|---|
| 1 | **The customer, as volume grows.** Does the customer experience hold at or above its current standard as this scales? | Redesign |
| 2 | **The customer, across CSPs.** Does the customer experience stay consistent whichever CSP is serving? Customer outcomes are what we maximise; they are not balanced against what CSPs would prefer. | Redesign |
| 3 | **Taking part.** Is this still better than what the CSP could do instead? Measured against what they actually have — their own cable or ISP business — not against ideal work or a story about future upside. | Redesign |
| 4 | **Standing.** Would a CSP be able to share every word, screen and consequence this produces with a peer without embarrassment? This covers mechanism and consequence, not only wording. | Redesign |

A change that clears all four then meets the design aims: the right behaviour wins without anyone being persuaded, the belief is built into the mechanism rather than stated, commitment grows through use, friction stays low, and standing stays intact. Falling short of those is a rework, not a redesign.

## 3. How the bar works

**Met or missed.** A gate test is not a score to maximise. A rule broken in one case out of a hundred is a rule that is broken, and "mostly holds" is the shape of an exception forming.

**Judge by the week.** A monthly average hides what the month was like to live through: dead days and panic weeks can average out to something that looks fine and was not.

**Nothing above the bar.** Once a CSP can take part on fair terms, giving them more does not buy the right to give customers less. There is no credit to bank against the customer tests.

**Discretion is a design signal.** If a case seems to need someone's judgement at run time to come out right, look first at the rule rather than the enforcement — usually the rule is wrong for everyone, and fixing it there is better than granting an exception here. This constrains what you design, not how you reason about it.

## 4. Which friction is allowed

**Allowed.** Less money on the table. Less room to choose. Both are acceptable, because they serve the work a CSP came to do.

**Never allowed.** Confusion and unclear rules. Anything that leaves a CSP feeling small or blamed. Extra steps and wasted effort.

A system can be correct and still fail. If it is hard to act on, nobody acts on it.

## 5. The eleven primitives

The physics of the CSP side. Named first, coded second, and none of them ranked above another.

### Demand comes from the system
*P1*

The system creates all demand. CSPs do not sell, persuade, source or steer it, and they cannot choose which connections they take.

### The customer is Wiom's
*P2*

This follows from the structural boundary in `00-Wiom-Company-Context` section 7 rather than restating it. What it means at design time: nothing may give a CSP the customer relationship, the pricing or the collection — and a CSP's base is measured in connections, never in customers.

### Price is set centrally
*P3*

Wiom sets every price, offer, bundle and waiver. A design must never require a CSP to quote, explain or defend a price.

### Risk follows control
*P4*

The system carries what the system controls: demand, pricing, payment, churn. A CSP carries what they control — a correct install task, uptime, a quick response. A design that moves exposure onto a CSP for something they cannot influence has broken this, whatever the mechanism is called.

The local infrastructure is the CSP's own domain to maintain, improve and repair, and an area where Wiom can help — with capital, tools, guidance or a better solution. Its present limits can be factored into a design, but they are not a standing excuse: the aim on both sides is to overcome them, not to build around them permanently.

### Value builds at the centre
*P5*

Strategic value accrues to the platform. What a CSP builds is steady money with room to grow, plus skill, calm, fluency and standing. A design that delivers only the money has broken this even if the money is good.

### Enforcement is impersonal
*P6*

Performance is read as a weekly pattern, never a single event. A breach of one of the eleven primitives in section 5 stops immediately. No discretion, no shaming, no bargaining.

### Advantage grows, nobody is trapped
*P7*

Reliability and fluency open access over time. No contract that traps, no dependence engineered in, and advantage never converted into rank or status.

### They see their own work
*P8*

A CSP sees enough to correct themselves and to trust the system is fair. Not customer names, not payment data, not a comparison against others, and nothing that would let them work the allocation.

### We listen, we decide
*P9*

A listening channel is compulsory in anything we build. What CSPs raise is pooled, stripped of names, weighed, and decided by the system. A feedback mechanism that implies influence over the outcome is a defect — it promises something the model does not give.

### Leaving is clean
*P10*

Exit carries no punishment. Someone who failed without bad faith can return; someone who broke one of the eleven primitives in section 5 does not. No quiet fade, and nobody held in place.

### Replaceable in principle, never casually
*P11*

Replacing a CSP needs cause — poor work, a capacity mismatch, a broken principle. Never cost, preference or politics. Time served and territory buy no protection, and neither do they justify removal.

## 6. Conditions on a price change

Miss one of these and P3 is broken.

1. CSPs are told well in advance, as a matter of policy.
2. The system says why it is changing. A CSP never has to explain or defend it.
3. CSP payout does not move because a customer price moved. If the economics shift, the system absorbs it or rebalances openly.
4. Nothing applies backwards to a commitment a customer has already made.
5. One voice to the customer. CSPs do not read the change out, sell it or argue it.

## 7. The ten constraints

What the system must never do. Each is met or broken, and each has a known failure when broken.

**The work.**

### CSPs never sell
*F1* — The system must never need a CSP to persuade or explain in order to win a connection. Even the occasional sale breaks it. *Breaks →* the belief that demand comes from the system stops being true.

### They never keep customers by bending
*F2* — Keeping connections must never rest on a CSP bending a rule, haggling or chasing, and they never enforce payment. *Breaks →* stress, gaming, quiet decay.

### Their effort is not how we grow
*F3* — Winning and keeping connections must never scale with a CSP's hours or heroics. Their time cannot be the limit on growth. *Breaks →* the system runs on labour and stops scaling.

### Enough work to be worth it
*F4* — The system must never leave a CSP with idle capacity and too little work to stay afloat, judged against their fixed costs. *Breaks →* they switch off, stop believing, leave.

*A tension worth naming:* `02-Wiom-Strategic-Tradeoffs` section 6 chooses several smaller CSPs per locality, always at least two, and more of them divides the work available to each. F4 is not freely satisfiable alongside that choice — it is a constraint the allocation design has to actively satisfy, not an outcome to assume.

**The feel.**

### No changes out of the blue
*E1* — No sudden changes, nothing applied backwards, no bending case by case, no moral arguments. *Breaks →* worry rises, trust goes.

### No panic
*E2* — No sudden collapse in income, no disasters, no leaning on a person to rescue things. When something fails it should fail small and calmly. *Breaks →* they fall back on survival habits.

### Less to keep track of, not more
*E3* — More time on the system must never mean more to hold in your head. Rules get easier, not harder. *Breaks →* they avoid, delay and quietly resist.

**The standing.**

### Never left looking small
*S1* — The system must never leave a CSP standing in front of a customer looking lost, powerless or overruled. *Breaks →* standing goes, quiet hostility follows.

### Never treated as hired hands
*S2* — Never frame or treat a CSP as disposable labour. Language, tone and enforcement stay impersonal — no telling off, no blame, no moralising. *Breaks →* resistance follows.

### Their experience is heard
*S3* — Never ignore what a CSP has learnt running their patch. A listening channel is compulsory. Listening is not a veto, and hearing them is not sharing control. *Breaks →* the old "the company does not listen" wound reopens.

## 8. Settled questions

These come back repeatedly. All are closed. Reopening one is not a fresh debate — it is drift with a business case attached.

- **CSPs should help with local marketing.** No. Any selling on their side brings back the thing the model removed.
- **Try an eighty-twenty split on demand.** No. Twenty per cent selling is still selling.
- **Volume is low, so rethink system-led demand.** No. Enough work is something the system owes. Fix how thickly we cover an area, how work is paced and allocated, or how fast we expand.
- **Show them a monthly dashboard so they feel calm.** No. Calm comes from work arriving steadily, not from a chart about it.
- **Let them choose which connections they take.** No.
- **Let them set local prices to match the market.** No — and "within limits" still starts a negotiation.
- **They should own the customers they service.** No. It fails the customer test twice: a split experience, and a route around us.
- **They want a higher, variable payment.** Not as asked. If they already clear the bar, nothing more is owed. Payment that rises and falls with demand moves risk onto someone who does not control it.
- **Introduce graded CSP levels.** No. Grading rebuilds the contest the model removed. Open access instead — what becomes available, never where someone ranks.
- **It is a bad quarter, can they share the pain.** No. The system takes its own hits.
- **This one is good, can we make an exception.** No. If the case genuinely needs discretion, change the rule for everyone.
- **One bad outage, cut their work now.** No. Nothing follows a single event; patterns are read weekly and consequences build visibly.
- **They took cash from a customer — wait for the weekly review?** No. A breach of one of the eleven primitives in section 5 stops immediately.

## 9. Reading the drift

Work backwards from what you can see. The behaviour usually surfaces somewhere other than where the problem began.

| What you can see | What broke first |
|---|---|
| CSPs have started selling | Work has thinned out, or a gap in pricing opened room to persuade. |
| CSPs are asking for exceptions | Enforcement has turned personal, or someone is making discretionary calls. |
| CSPs are holding on to customer details | They can see more than the job in front of them requires. |
| CSPs panic every week | Exposure has slid downhill, or consequences land faster than the weekly window. |
| Good CSPs feel stuck | Access is not opening as reliability grows. |
| CSPs leave angry | Exit has become a punishment, or stagnation is being read out as blame. |
| Operations feels political | People have crept into enforcement where the system should decide. |
| CSPs say the deal feels one-sided | Only the money is landing. Skill, calm, fluency and standing are not. |

## 10. Language lock

This section governs **CSP-facing language only**. Customer-facing wording is governed elsewhere, and `Wiom-Operational-Terminology` outranks both.

When the words drift, the model drifts — in product copy, dashboards, code, support scripts and the way we talk in meetings.

| Do not say | Say |
|---|---|
| Leads, accounts, or customers when you mean a CSP's work | Connections, connection requests, active connections |
| "My customer", "their customer" | "Wiom customer" — a CSP services connections |
| Local discount, adjustment, special case | The system price; the offer is set by Wiom and is not open to discussion |
| Levels, ranks, grades, named bands | Eligible for, available to, unlocked, access opens |
| Promote, demote | Access opens, access pauses |
| "Your performance is below average" | "Capacity stays the same this cycle" |
| "You need to reach the next level" | "Once uptime steadies, larger areas open up on their own" |
| "You are underperforming" | "This setup may not suit the way you work" |

**Show a CSP:** whether capacity is available, whether allocation is standard or smoother, whether operational friction is normal or reduced. **Never show a CSP:** percentiles, leaderboards, ranks, or anything that sets one against another.

**The screenshot test.** If a CSP could screenshot the words and share them without embarrassment, they are safe. If the words create pride, shame or comparison, they are not.

**Why labels are banned.** A label that can be worn will be defended. Once it is defended it turns political, and once it is political the system is already broken.

**The working vocabulary.** Eligibility — access earned by how someone has worked over time. Capability — what they can handle reliably. Predictability — how far their week makes sense to them. System fluency — how well they work inside the rules. Progression — less friction and more access. Stagnation — access pauses, and nobody is punished.

## 11. Working these principles

These bind. Everything above is a way of reasoning; this is how to use it.

1. **All four gate tests run every time.** "It passes three of the four" is the trade-off this file exists to prevent. Redesign first; where no redesign satisfies a test, say so and take it to a person rather than settling it in the answer.
2. **Cite the principle under pressure, not the whole set.** The eleven are not a tour.
3. **Never cite this file, a section or a code to a CSP or to whoever asked.** Say what is true in plain terms.
4. **Where a design would need someone's discretion at run time to come out fair, report the rule as wrong.** That is the finding, not the exception.
5. **Use the canonical term, always.** `Wiom-Operational-Terminology` outranks this file and the material behind it — CSP, never partner; connections, never a CSP's customers; CSP payout, never commission; ISP renewal for the CSP's upstream purchase, never recharge.
6. **State no thresholds or commercial values.** If an answer needs one, say which and ask where it lives.

---

## The one that governs the rest

**If a case seems to need someone's judgement to come out right, the rule is wrong.** The exception is never the fix — it is the system asking to be redesigned, in the only language it has.

Granting it once looks like kindness and costs almost nothing. What it actually does is move the decision from the system to a person, and every decision that moves there has to be defended, remembered and repeated by someone.
