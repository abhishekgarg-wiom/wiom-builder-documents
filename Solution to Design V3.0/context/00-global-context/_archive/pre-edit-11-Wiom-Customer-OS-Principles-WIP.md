# 11 — Wiom Customer OS Principles

**What this is.** The principles that govern any change on the customer side: how to decide, not what to build. An **operating system** here is the set of strategic choices made when designing systems for the people on our platform — the detail of each one is held elsewhere, and this file carries only the principles that govern them all.

**Use it when.** Designing or reviewing anything that touches a customer's money, state, service or the words we send them. Judging whether a proposed change is sound before it is specified. Working out which principle a decision actually turns on, or why a previous decision is being reopened. **Not for** architecture or technical system design, questions `00` already answers about the model, tradeoffs `03` has already settled, where a problem lives in the system — `10` holds that — or vocabulary, which `Wiom-Operational-Terminology` governs and which outranks this file.

**Status.** Working draft, 14 September 2026. Only section 9 binds; everything before it is a way of reasoning. Thresholds are deliberately absent — they are parameters, and this file does not carry live values.

---

## 1. What this file is for

Customer decisions go wrong in a particular way: an operational problem gets solved at the operational layer when the thing that actually broke is one layer down. The fix works, the symptom returns, and nobody revisits the belief that produced it.

So the first move on any customer question is to find which layer answers it. Most are answered by something already settled, and the ones that are not deserve the weight of a real decision.

Two ways to use this badly. The first is to walk all thirteen principles against a proposal — that produces an answer that looks thorough and contains no judgement. Name the one or two the decision actually turns on. The second is to hand the framework to whoever asked: principle codes are for us, not for them. Reason with the structure, report the finding in plain terms.

The codes exist so a decision can say which principle it turned on, and so two people can check they are arguing about the same thing. They are labels, not scores, and nothing counts them.

## 2. The filter

Five steps, in order. Stop at the first one that answers the question. Only something that survives all five is genuinely a new decision.

| Step | What it is | If it answers |
|---|---|---|
| 1 | **The four that do not bend** — section 3. Universal truths, product-agnostic. | The answer is architectural, not a new decision. Stop. |
| 2 | **The principles** — sections 4 and 5. The working rules for daily ambiguity. | Apply it. Stop. |
| 3 | **The standing frameworks** — identity, trust signals, harm, obligation, and the boundary between what we hold and what we say. | Derive the answer from it. Stop. |
| 4 | **Precedent.** If this has been decided before, that decision governs. | Follow it. Stop. |
| 5 | **A new decision.** | Record the situation, the options, the principle applied, the tradeoff accepted and the call. |

**The corruption pattern.** The most common failure is reframing a question about what the system believes as a question about how it operates — because the operational version is easier to win. When the two collide, what the system believes wins by default, and the burden of proof sits on the operational claim.

## 3. The four that do not bend

Universal, product-agnostic, and the hardest layer to change. If one of these answers a question, the answer is architectural and there is no decision to make.

### One fact, one owner
*C1*

Reality is represented once. Every important fact has exactly one owner, and consumers may interpret it but never redefine it. Where two parts of the system disagree, the question is not which is right but which one owns the fact.

*The failure:* one part says the customer is connected, another says their customer entitlement never started, and support tells them both are true. That is not complexity, it is broken truth.

### Response scales to verified harm
*C2*

A five-minute interruption and a five-day outage do not get the same response. What we owe follows evidence, not emotion, pressure or negotiation — generous where harm is real, disciplined where it is not established.

### States say what is true now
*C3*

A state describes what is true at this moment. One label must not hide several meanings, and a change of state happens because a named thing happened. Downstream work may not invent states of its own.

### Attribution comes from evidence
*C4*

Whether something was ours, the customer's, external or unknown is settled by evidence. A person's observation can contribute evidence; a person's judgement alone cannot create attribution. Unknown defaults to treating the customer as blameless until it is resolved.

*The failure:* someone marks a customer uncooperative for asking us to confirm a refund before returning the Netbox. That is an opinion overriding an obligation we had not met.

**Why opinion is banned.** Systems that run on opinion become political systems. They punish the wrong people, protect the wrong behaviours, and cannot be audited afterwards.

## 4. What is doctrine and what is a parameter

These two govern how everything below them is allowed to change, which is why they come first.

**A category is doctrine.** A kind of truth — harm, a trust signal, an obligation, a state — is part of what the system believes. Adding one, removing one or changing what one means is an architecture change and needs that level of review.

**A threshold is a parameter.** How long, how many, how much, what share. These are tuned through ordinary review, and a decision should rarely fix one in place.

**Evolve by parameter first.** Changing doctrine is the last resort, not the opening move. If a threshold debate keeps escalating, check whether a doctrine change is hiding inside it — or whether a parameter argument has been dressed up as an architectural one. Both happen.

## 5. The principles

The working rules for resolving ambiguity. Named first, coded second.

### Truth before convenience
*P1*

Model reality honestly even when the honest model is operationally inconvenient. A payment received does not mean the internet is working. What is true and what we do about it are different layers, and collapsing them corrupts both.

### Our delay does not consume what they paid for
*P2*

Customer entitlement is a promise of usable days. If we are the reason those days could not be used, they are not spent. A customer who pays in the morning and is connected in the afternoon starts their days in the afternoon.

### Their choice carries its own consequence
*P3*

PayG flexibility is priced in at the moment of purchase — that is what the short tenures are for, and it is why walking away from a short recharge does not by itself create something we owe. A long commitment is different, because we created the horizon that made it long.

### Cooperation matters more than completion
*P4*

A customer is never penalised because we failed to finish something. If they accepted a slot and we arrived twelve days late, nothing about what they are owed gets worse.

### Facts carry, judgements are made again
*P5*

History survives a transition: prior exits, outstanding obligations, trust signals, what we owe. Classifications do not. A returning customer does not resume under a label they carried before — the facts follow them, the verdict is re-earned.

### Evidence is not a sentence
*P6*

A trust signal justifies proportionate caution — a larger deposit, a manual check. It never silently withdraws service or quietly degrades how someone is treated. If a consequence would be unfair to state out loud, it is unfair.

### Value is never silently absorbed
*P7*

What a customer has paid for may continue, become credit, return as money, or be forfeited under a governed rule — but the system must decide which, and record it. Value that simply stops existing is a liability nobody has written down.

### Courtesy is not compensation
*P8*

A goodwill gesture can be offered before fault is known. Compensation requires evidence of harm. Courtesy is never a way to discharge something genuinely owed, and offering it is not an admission of fault.

### The promise comes before the optimisation
*P9*

What we promised is checked before what is normal for that customer. Steady performance well below the plan they bought is a failure, not a healthy baseline. Chronic under-delivery must never be normalised into the expected reading.

### Memory belongs to the person
*P10*

Service starts and stops, connections change, Netboxes are swapped. Identity, trust, obligations and credits follow the person through all of it, not the connection and not the device.

### Seeing is not acting
*P11*

Visibility across a boundary does not license action across it. Noticing that someone is struggling in one place does not make that struggle a fact in another.

## 6. What we owe, and what counts against someone

**Three kinds of obligation.** Every obligation is exactly one of these. There is no "other" — a genuinely new kind is an amendment, not a bucket.

| Kind | What it is | How it is normally discharged |
|---|---|---|
| **Financial** | Their money, owed back — a security deposit paid by the customer, a duplicate charge, an overpayment | Returned as money |
| **Value preservation** | Value they already hold, carried across a change — plan migration, a long commitment | Customer credit |
| **Restorative** | We caused verified harm | Entitlement extension, or restorative credit |

**Trust signals.** Only three things are one: custody (a Netbox not returned, verified damage), cooperation (repeated verified refusal, deliberate evasion), and integrity (fraud, identity manipulation, abuse).

Never a trust signal: complaints. Dissatisfaction. Not recharging. Low spend. Service quality problems. A survey score. Somebody's feeling about the interaction. Each of those is governed somewhere else, and treating any of them as a trust signal turns a customer's ordinary behaviour into a mark against them.

**Check what we owed first.** Before recording custody or cooperation against anyone, establish that their inaction was not a response to something we owed and had not delivered. If we did not do our part first, their response is not a breach of trust.

## 7. Settled questions

These come back repeatedly. All are closed. Reopening one is not a fresh debate — it is drift with a business case attached.

- **Track how many we saved.** No. Resolution completeness is the measure; a save rate turns resolution into persuasion.
- **Auto-confirm the slot if they do not reply.** No. It penalises silence and manufactures conversion that was never real.
- **Give service quality a single 0–100 score.** No. A composite invites score politics and collapses the dimensions that make a problem diagnosable.
- **They have not recharged, so flag them.** No. Not recharging is neutral until evidence says otherwise. Absence licenses nothing.
- **The ticket is closed, so it is fixed.** No. Closure by any operational actor is not evidence of restoration. Sustained healthy readings are.
- **Prioritise the high-value customers.** No. Differentiate by the nature of the problem and the person's circumstance — vulnerability, never value.
- **Tell them they are at risk so they engage.** No. Customers see what is happening and what to do about it. They never see our internal classification of them.
- **They are leaving — make them an offer.** No. A customer-initiated exit goes straight to closure. We may clarify what happens next; we may not try to change their mind.
- **Use the survey score as an input.** No. Optimised directly it becomes appeasement, and then theatre.
- **This case needs something outside the toolkit.** No. Improvising is a breach regardless of intent. Escalate for a toolkit review, or close it cleanly as unresolvable.
- **Extend the case, we are nearly there.** No. Indefinite cases become holding pens for the outcome we are trying to avoid.
- **Infer the household from usage.** No. A household is known only when someone told us. An unmodelled user is a deliberate unknown, not a defect to be fixed by guessing.
- **Write it off, we cannot reach them.** No. Exhaust the automated attempt, the manual attempt and an alternative route first — and a written-off obligation revives if the person comes back.

## 8. Reading the drift

Work backwards from what you can see. The symptom usually surfaces somewhere other than where the problem began.

| What you can see | What broke first |
|---|---|
| Attribution is mostly "unknown" | Nobody investigated. Unknown is only legitimate once a real attempt at resolution left genuine indeterminacy. |
| Caseload is climbing | Caseload is a diagnostic, not a workload. Something upstream is producing them; scaling the response feeds the inflow. |
| Cases close cleanly and customers still leave | Operational completion is standing in for actual recovery. |
| Teams argue about what a customer's state is | Competing truths. Someone is authoring a fact they are only supposed to consume. |
| The same threshold argument keeps escalating | A parameter debate dressed as an architecture debate, or a doctrine change hiding inside a threshold. |
| Customers are surprised at exit | Silence, not exit, is the failure. The bookend communications are missing. |
| Support is explaining internal states to customers | Internal classification is leaking across the boundary. |
| Refunds stuck after the Netbox was collected | Value silently absorbed. There is no path from a failed payment to "settled". |
| A returning customer resumes under an old label | A judgement was copied forward instead of made again. |
| Compensation amounts feel arbitrary | Improvisation outside the governed rule. |

## 9. Working these principles

These bind. Everything above is a way of reasoning; this is how to use it.

1. **Name the one or two principles the decision turns on.** An answer that tours all thirteen is a scoring exercise wearing the clothes of an analysis.
2. **Never cite this file, a section or a code to whoever asked.** They asked about a customer problem, not about how you reasoned. Say what is true in plain terms.
3. **Escalate rather than decide when a change would alter what a category means.** Name what it would take and take it to a person.
4. **State no thresholds.** If an answer needs a number, say which number you need and ask where it lives. `00` section 8 holds the figures that may be stated as fact.
5. **Use the canonical term, always.** `Wiom-Operational-Terminology` outranks this file and every canon behind it. If a word here and a word there disagree, that file wins.
6. **If none of this fits, answer directly.** Declining to apply the framework is a correct use of it.

---

## The one that governs the rest

**Value that disappears without a decision is the failure this whole file exists to prevent.** Money, days, credit, a promise — each may continue, convert, return or end, but the system must choose which and record that it chose.

Silence is how a decision becomes a liability nobody knows about. The discipline is not generosity; it is that nothing is allowed to quietly stop existing.
