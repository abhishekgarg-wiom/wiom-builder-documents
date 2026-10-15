# 10 — Wiom Systems Thinking

**What this is.** How to work out where a problem actually lives, and how much any proposed solution would change. Twelve places to intervene in a system, ordered by how deeply they act, and a way of reading Wiom's own behaviour through them. Scaffolding for analysis, not a procedure.

**Use it when.** Deciding which problem to solve, or judging whether a solution on the table is worth building. Comparing several things that could be done and working out which would matter most. Sizing the likely impact of something before committing to it, or explaining why a previous fix did not hold. Working out why the system behaves as it does. **Not for** questions that already have a known answer, questions a settled tradeoff governs — `02-Wiom-Strategic-Tradeoffs` holds those — or factual lookups.

**Status.** Working draft, 14 September 2026. The twelve points are adapted from Donella Meadows' 1999 essay *Leverage Points: Places to Intervene in a System*; she called her own ordering tentative, and section 3 says how much weight it will bear.

---

## Contents

- [Purpose](#1-what-this-file-is-for)
- [Where to enter](#2-where-to-enter)
- [Reading the order](#3-how-to-read-the-order)
- [The twelve points](#4-the-twelve-points)
- [Limits](#5-the-limits-this-operates-inside)
- [Push to pull](#6-from-push-to-pull)
- [Working rules](#7-working-the-framework)
- [Prioritising system building](#8-prioritising-system-building)

**Owner clarification, 26 September 2026:** Donella Meadows' 12 leverage points are an
explicit Wiom reasoning framework. This guide is the toolkit's detailed adaptation;
the shared organisation context names it and mission routing loads it when relevant.
The original 1999 essay was located locally as `Leverage_Points.pdf`; an archived RESET
text copy was also found. Neither is required at a private machine path to run this guide.

## 1. What this file is for

Every proposal acts somewhere in a system, and most act lower down than whoever proposed them realises. A discount, a reminder and a rule change are not three sizes of the same intervention — they reach different depths, and they fail for different reasons. The twelve points below are a way of naming which depth a proposal is working at, and asking whether a better one was available.

Two ways to use this badly. The first is to walk all twelve against a problem: that produces an answer that looks thorough and contains no thinking. Take the two or three that fit the mechanism and leave the rest. The second is to substitute framework vocabulary for analysis. Name the relevant point when it helps explain the mechanism or the user asks, and always explain what would actually change.

Only section 7 binds. Everything else is a way of thinking, and one that has to be argued with is working correctly.

## 2. Where to enter

Answer this before reading any point below, then go to the points it names. Two is usual, three is plenty.

| If the failure looks like… | Start at |
|---|---|
| A number or threshold is set wrong, and everyone can see it | Parameters · Buffers |
| The system keeps overshooting and correcting, or the same fix keeps being reapplied | Delays · Balancing loops |
| Something is growing or collapsing faster than anyone intended | Reinforcing loops · Balancing loops |
| Someone acts against their own interest, or nobody reacts to something plainly visible in the data | Information flows |
| Everyone is following the rules and the outcome is still wrong | Rules · Goals |
| The people inside the structure cannot change it | Self-organisation · Rules |
| Every part is performing and the whole still produces the wrong result | Goals · Paradigm |

If two rows fit, take both and say which mechanism each one explains. If none fit, the problem probably is not a systems problem, and the answer is the direct one.

## 3. How to read the order

**The order is real but not exact.** Meadows called her ranking tentative and its order slithery: every point has exceptions that move it up or down in a particular system. Treat it as a claim about where to look first, not as a scale to score against. It says that the popular interventions cluster at the weak end, and that the strongest points are the ones a system most resists changing. It does not say that a point further up is the better answer to the question in front of you.

The failure this guards against is rank-chasing — reaching for "this is really a paradigm problem" because paradigm is near the top and sounds profound. A well-aimed parameter change beats a vague appeal to paradigm every time.

## 4. The twelve points

Ordered as Meadows ordered them, weakest first.

### Parameters — the numbers someone can set
*Meadows 12 of 12, counting up towards stronger.*

**The lever.** The numbers that decide how much of a discrepancy turns which tap, how fast: rates, thresholds, standards, subsidies, allowances. Most of them are adjustable, which is exactly why they are the popular intervention point — and why adjusting them usually leaves behaviour where it was.

**Reach for it when.** A number is genuinely set wrong, and the mechanism around it is sound. That happens, and when it does this is the right and cheap answer.

**Fails when.** The number keeps needing to be reset. Then the setting is not the problem and the structure that keeps pulling it off is — look at the loops, or at the rules that let it drift.

### Buffers — the stock that absorbs a shock
*Meadows 11 of 12.*

**The lever.** The size of a stabilising stock relative to the flows through it. A large buffer makes a system steady; that is why a lake floods less often than a river, and why money sits in a bank rather than in a pocket. But a large buffer is slow to respond and expensive to hold, and a small one trades stability for flexibility.

**Reach for it when.** A system is thrashing against ordinary variation it ought to be able to absorb, or is carrying a buffer so large it has stopped reacting to anything.

**Fails when.** The buffer is physical and effectively fixed — which it usually is. Meadows put buffers low for exactly this reason: the leverage is real but rarely reachable. Then it is a constraint to design around, and the work moves to delays or to information.

### Stock-and-flow structure — how the plumbing is laid out
*Meadows 10 of 12.*

**The lever.** The physical arrangement itself: what connects to what, what everything has to pass through, where the bottlenecks sit. A road network that forces all traffic through one city has decided most of its own congestion in advance.

**Reach for it when.** You are designing something, or the bottleneck is genuinely the thing being strained.

**Fails when.** The structure already exists. Rebuilding is the slowest and most expensive change available, so the leverage here is almost entirely in getting the design right the first time. Once it is built, the useful move is to understand its limits and stop pushing volume through a part that cannot take it — which is a question about goals, or about the rules that keep authorising the strain.

### Delays — the gap between acting and seeing
*Meadows 9 of 12.*

**The lever.** How long it takes for an action to show up as a visible consequence, measured against how fast the system itself changes. Delays cause oscillation in both directions: too short and the response chases its own tail, amplifying every jump; too long and the swings get wider each cycle, up to chaos. A system cannot respond to a short-term change while carrying a long-term delay.

**Reach for it when.** A metric keeps overshooting and correcting, or a fix gets reapplied before the previous one could possibly have landed.

**Fails when.** The delay is fixed by something outside the system's control. Then it is a constraint rather than a lever, and the work moves to buffers, or to getting information to arrive earlier than the consequence does.

### Balancing loops — what holds a thing near its target
*Meadows 8 of 12.*

**The lever.** The strength of a self-correcting loop relative to what it is correcting against — a thermostat, an escalation path, a fallback. Strength is the whole chain: how accurately the state is monitored, how fast the signal arrives, how quickly and powerfully the response can act.

**Reach for it when.** Something drifts out of range and nothing pulls it back, or the correction arrives too late or too weakly to matter.

**Fails when.** The loop was removed rather than weakened. The common and costly version of this is stripping a rarely-used safeguard because it looks like idle cost — in the short run nothing happens, and in the long run the range of conditions the system can survive has quietly narrowed. Restoring a missing loop is an information or rules question, not a tuning one.

### Reinforcing loops — what compounds
*Meadows 7 of 12.*

**The lever.** The gain on a self-multiplying loop: the more it runs, the more power it has to run again. These are the sources of growth, and equally of erosion and collapse. Slowing a reinforcing loop is usually more powerful than strengthening the balancing loops fighting it — slow the car rather than fitting better brakes.

**Reach for it when.** Something is growing or decaying faster than anything else can adapt to, and each turn makes the next turn easier.

**Fails when.** The loop is the one the system is meant to run on. Then the question is not how to slow it but what it is compounding towards, which is a goals question.

### Information flows — who can see what
*Meadows 6 of 12.*

**The lever.** Adding, restoring or rerouting a signal so it reaches whoever actually acts. Missing feedback is among the most common causes of a system malfunctioning, and supplying it is usually far cheaper than rebuilding whatever it reports on. Meadows' example: identical houses, identical prices, but the ones with the electricity meter in the front hall where residents could watch it used thirty per cent less power. Nothing changed except who could see what they were doing.

**Reach for it when.** Someone is behaving in a way that looks irrational until you notice they cannot see the consequence of it.

**Fails when.** The signal already arrives and is ignored, or arrives at someone with no power to act on it. Then more information changes nothing, and the lever is rules.

### Rules — scope, boundaries, and what is permitted
*Meadows 5 of 12.*

**The lever.** Incentives, constraints, permissions and penalties — what the system allows, forbids and rewards. Rules set the degrees of freedom everything below them operates in. Power over the rules is real power, which is why it is worth asking not just what a rule says but who can change it.

**Reach for it when.** Everyone is complying and the outcome is still wrong. That gap is the signature of a rules problem: the behaviour is not a failure of effort, it is what the rules pay for.

**Fails when.** The rule you would write is one Wiom has already settled — see section 5 — or when nobody inside the system can change it. The second case is a self-organisation question.

### Self-organisation — the power to change the structure
*Meadows 4 of 12.*

**The lever.** The system's own ability to add, evolve or rearrange its structure: to make new loops, new rules, new parts. This is the strongest form of resilience there is, because a system that can change itself can survive almost anything.

**Reach for it when.** The people closest to a problem can see the fix and have no way to make it, or every adaptation has to route through one point.

**Fails when.** Self-organisation is already available and producing the wrong things. A system free to evolve will evolve towards whatever it is aimed at, so the question moves up to goals.

### Goals — what the system actually optimises for
*Meadows 3 of 12.*

**The lever.** What the whole thing is for. Whole-system goals are not deducible from what anyone says about them; they are read off what the system does. Most analysis finds a sub-goal — a target, a threshold, a number someone is held to — and misses the goal sitting above it that is bending everything else into shape.

**Reach for it when.** Every individual part is performing well and the aggregate is still wrong. That is the clearest signature there is of a goal problem.

**Fails when.** The goal you would change is one Wiom has already chosen. Then it is the boundary of the analysis rather than its subject — section 5.

### Paradigm — the assumptions underneath
*Meadows 2 of 12.*

**The lever.** The shared, mostly unstated assumptions the whole system grows out of. Goals, rules, information flows and structure all descend from them: change what a group takes to be obviously true and everything below rearranges itself to match.

**Reach for it when.** A disagreement keeps reappearing in different forms and never resolves, because the parties are arguing from different unstated premises about what the thing is for.

**Fails when.** You are reaching here because it sounds deeper than the alternatives. That is rank-chasing, and it is the most common way this list gets misused. Most real problems are answered lower down.

### Transcending paradigms — holding the frame loosely
*Meadows 1 of 12.*

**The lever.** Recognising that no framework is the truth, including this one. The practical form is modest: stay able to notice when the model you are reasoning inside has stopped fitting what is in front of you, and say so rather than forcing the problem to match.

**Reach for it when.** The evidence keeps not fitting and the response has been to explain the evidence away.

**Fails when.** It is used as a conversational move rather than a change of mind. In an answer to a working question this almost never earns its place — noticing that a frame is a frame is a reason to check it, not a finding to report.

## 5. The limits this operates inside

Meadows ranks rules, goals and paradigms as the strongest places to intervene. Two of Wiom's five decision tests — cash-flow fit and the platform boundary — are hard limits rather than considerations, and `00-Wiom-Company-Context` section 7 sets a third: the CSP does not own the customer, set pricing or collect payment.

These are not omissions in the leverage analysis. **They are the paradigm Wiom has already chosen, and choosing the paradigm is the highest-leverage act available.** It has been performed. What follows operates inside the result.

So a finding that the strongest available lever would cross one of them is a real finding, and worth saying plainly — but it is an escalation, not a recommendation. Name it, say what would have to have changed to justify it, and take it to a person rather than settling it inside an answer. The three tests that are matters of degree — scale, Bharat, automation — sit inside the analysis and take leverage reasoning normally.

## 6. From push to pull

A worked example of the hierarchy, and the shift it describes.

**The shift.** Demand generated by human effort — persuasion, follow-ups, chasing, reassurance — is demand that stops when the effort stops. Demand generated by the product being right continues without anyone pushing. The move from the first to the second is not a change of campaign or price; it is a move from intervening at parameters and targets to intervening at rules, information and goals.

**What push costs you.** Three things, all of them structural. Signal is corrupted, because you cannot tell whether people wanted the product or were persuaded into it. Dependency forms, because income that arrives through effort stops correlating with whether anything is working. And confidence in fit becomes unreliable, because growth supported by human push looks identical to growth that would have happened anyway.

**Silence is data.** An absent signal is a reading, not a gap to be filled. A quiet locality, a customer who has not come back, a CSP with no volume — each is telling you something, and covering it with outreach destroys the reading before anyone takes it. This only works if the reading is instrumented: interpreting silence has to be built in rather than handed to someone watching a dashboard, or it becomes the standing manual effort the shift was meant to remove.

**Read the slope, not the height.** The absolute number matters less than its direction and rate. Flat and low means the core experience is the problem. Rising from a low base means it is working and needs time. Falling from a high base usually means effort-driven volume burning off, which is expected rather than alarming. Falling from a low base is the one that needs attention now.

**Three questions before acting.** Would this be needed if the product were right? Does it generate signal or suppress it? If it stopped tomorrow, would behaviour change? An action that is only needed because something else is broken is worth recognising as such, even when it is still the right thing to do this week.

## 7. Working the framework

These bind. Everything above is a way of thinking; this is how to use it.

1. **Reach for this when the question is what to do and how much it would change.** Which problem to solve, whether a proposed solution is worth building, why something behaves as it does, why a fix keeps not holding. Not on settled tradeoffs or lookups.
2. **Take two or three points, never all twelve.** An answer that walks the whole list is a scoring exercise wearing the clothes of an analysis.
3. **Escalate rather than recommend when the strongest lever crosses a hard limit.** Say what it would take, and take it to a person.
4. **Name the framework when useful; explain the finding in plain language.** Record relevant leverage points in the mission reasoning. Explicit attribution is appropriate in toolkit guidance, prioritisation discussions and when requested. A label never replaces the causal explanation.
5. **Say when a number is missing.** Leverage reasoning invites reconstruction — "a twelve per cent drop, so roughly this many customers". Do not. `00-Wiom-Company-Context` section 8 holds the figures that may be stated; ask for anything else rather than deriving it.
6. **If no lens fits, answer directly.** Declining to apply this is a correct use of it.

---

## The one that governs the rest

**When people have to keep intervening for something to work, read it as information about the system rather than about the people.** Repeated manual effort is the most reliable locator there is for a missing loop: it marks the exact place where the system is failing to correct itself, and someone is absorbing the difference by hand.

That is a diagnosis, not a verdict. Some work genuinely needs judgement and is right to keep, and saying so is a legitimate finding. What is not legitimate is leaving the effort unexamined, or treating the people carrying it as the explanation.

## 8. Prioritising system building

This is Wiom application guidance, not a new claim about Meadows' original ranking.

1. State the governing objective, observed problem, desired outcome, success measure and
   boundary values. A local outcome achieved at the expense of the objective is a failure.
2. Map the mechanism: actors, relevant stocks/flows, feedback, delays, information and rules.
   Separate observed facts from assumptions. Use first principles to question inherited design.
3. Select the relevant two or three leverage points. Compare how feasible interventions would
   alter the mechanism, including a small repair where it is sufficient.
4. Prioritise by expected contribution to the objective, evidence, reach, recurring effort
   removed, cost, time, dependencies, reversibility and risk. Do not convert leverage numbers
   into scores or assume a paradigm change is always preferable to a parameter correction.
5. Record the selected intervention, why it should work, what could disprove it and what
   neighbouring outcomes must not deteriorate. Independent review checks this reasoning.

Example: reducing Cost per App Install may worsen Cost per Home Installed if it attracts
less suitable demand. Inspect the goal (3), incentive/routing rules (5) and downstream
information (6), as relevant. A cheaper acquisition parameter alone does not establish success.
Changing the governing Wiom objective or boundaries requires the appropriate owner; diagnosing
misaligned sub-goals does not confer that authority.

V1 applies this within the accepted problem to choose a solution. V2 can extend it to diagnosis;
V3 to portfolio prioritisation, as those decision rights are delegated. The method itself is shared.
