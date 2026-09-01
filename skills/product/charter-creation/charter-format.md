# The charter — format and authoring guide

**This file is the output format.** Every section below gives the fields the charter must carry, how to write them, and the checks that judge them. Write nothing into the charter that is not a field here.

**The charter is two pages plus the ladder.** It describes work, not process.

**Two marks, used everywhere.**

`[S]` — the agent supplied this, not the builder. Any number, threshold or wording the builder did not say.
`[pending]` — the builder must still find this out, with what it is and who will get it.

**Both are listed in a To confirm block at the foot of the charter**, as a three-column table: the item · what it needs · who will get it. Findings belong to the builder: the gap, the population, the counts, what customers said, and above all the cause. If those carry `[S]`, the agent says plainly that this is its charter and not the builder's.


## Contents

| Section | What it answers |
|---|---|
| [Header](#header) | Whose is this, what state and which zone |
| [§1 · Objective](#1--objective) | Is this worth doing, and is it the right problem |
| [§2 · Measurement](#2--measurement) | Which numbers tell us |
| [§3 · Definition of done](#3--definition-of-done) | When is it solved, reframed or dropped |
| [§4 · Bets](#4--bets) | What we will try |
| [§4b · What we need to find out](#4b--what-we-need-to-find-out) | What we do not know yet |
| [§5 · Boundaries](#5--boundaries) | What we leave alone, and who this lands on |
| [Appendix A · Log](#appendix-a--log) | What changed, and what we learnt |

---

## Header

*Whose is this, and what state is it in?*

A charter is named for the problem, never for the solution. *Plan lapse in Kanpur* is a name; *Renewal reminder redesign* is a solution wearing a name. If the name would have to change when the answer changes, it is the wrong name.

**One builder, named.** Not a team. The builder is the person who frames it, builds it, ships it and reads the numbers.

**Dates.** Opened is the date the interview started. Last changed moves whenever any field or the log changes — not when the charter is merely re-read.

**The zone.** Which kind of problem this is, in the builder's own judgement: `0→1 Invent` where something new is being made under fog, `1→10 Grow` where a working thing has to stick and improve, `10→100 Scale` where a proven flow is being optimised. The builder knows it and says it; the charter records it. Write it as one of those three exactly. It is a label on the document, not a statement about how the work will be reviewed.

**The file is named for the problem too.** `charter-<problem-in-kebab-case>.md` — `charter-plan-lapse-kanpur.md`, not `charter-sms-redesign.md`. If the name would have to change when the answer changes, it is the wrong name.

**Fields — 5**

| | Field | Written from | Checked by |
|---|---|---|---|
|  | Charter name · *named for the problem, never the solution; proposed once 1.1 settles and confirmed by the builder* | *the agent* | — |
|  | Builder | P1.1 | — |
|  | Zone · *one of `0→1 Invent`, `1→10 Grow`, `10→100 Scale`* | P1.30 | CK71 |
|  | Status · *Draft while any error is open, then Active; Solved, Reframed or Dropped when §3 fires* | *the agent* | — |
|  | Opened · Last changed · *opened the day the interview starts; last changed whenever a field or the log changes* | *the agent* | CK19 |

**The To confirm block, at the foot of the charter.**

A three-column table: the item · what it needs · who will get it. It lists every `[S]` and every `[pending]` in the charter. Checked by CK69. The charter stays Draft while it holds an open item.


---

## §1 · Objective

*Is this worth doing, and is it the right problem?*

**This section is the whole job.** A charter with a weak §2 can be fixed in a week. A charter aimed at the wrong problem wastes a quarter, and every later section inherits the error.

**The five ways a builder arrives with the wrong problem.** Name which one, silently, and repair it. Never tell them which they did.

| What arrives | The tell | The repair |
|---|---|---|
| **A solution** | The problem is a missing feature | Ask what the customer cannot do. Then ask what else would fix that. If nothing else would, it was a solution all along |
| **A metric** | Opens with a target — "conversion, 10 to 100" | Take the number away. Ask what is happening to customers that makes it what it is |
| **A cause** | Contains "because", or names a system | Keep the observation as the problem. The cause belongs in 1.7, and 1.7 is not written yet |
| **A symptom** | A number moved | Climb until they can say what a customer could not do |
| **The wrong rung** | Too narrow predetermines the answer; too broad admits every answer | Move rung |

**Why metric-first is the dangerous one.** Pick a number, reason backwards to something that moves it, and nothing in the chain checks that the number causes the outcome. The diagnosis is the only thing that establishes that link, and starting from the metric skips it. The result passes every review and moves nothing.

**1.1, element by element.** Eight things, in one paragraph of four or five lines.

1. **Change or level.** A change charter says something got worse and measures against its own past. A level charter says something has never been good enough and measures against somewhere else — another segment, another place, a standard.
2. **The expected condition, with its source.** Where the comparator comes from, so a reader can judge whether it is fair.
3. **The actual condition.** What is happening now.
4. **The period.** Over what months, so nobody argues about a seasonal quarter.
5. **The gap, as precisely as the evidence allows.** A number where one exists: expected minus actual, and that difference multiplied by the measured population, so the gap is a count of people and not only a percentage — the total affected is not the gap, and confusing the two is the commonest arithmetic error in a charter. **Where no number exists, the gap is the sharpest thing the evidence supports:** "seven of the nine households we spoke to did X, and none of us expected more than two." That is a real gap. What is not allowed is a number nobody can pull, quoted as though it were real.
6. **The normal range**, where there is a number. How far it wanders on its own. A gap inside that wander is not a gap.
7. **What is excluded from the measurement**, and why.
8. **The evidence, with its class and count.** This is the element that does the work when there is no number, and it is never optional.

**Two model sentences, one with a number and one without.**

*"A change charter. Between March and July, 22% of [population] did [thing] against 13% over the same months last year — a gap of 9 points, or about 560 of the 6,200. The metric moves 11–15% in a normal month. The count excludes [group]. Evidence: [source], class B, 18 months; nine conversations, class A."*

*"A level charter, and we cannot yet put a rate on it. Of eleven [population] we sat with between March and May, nine described [thing]; we expected two or three. Nobody has counted it across the base and no report exists that would. Evidence: eleven conversations, class A. Getting the rate is bet #1."*

**1.8, the metric and the causal claim.** Name the one L2 number, then finish the sentence: **we believe moving X moves Y, because Z.** X is that number, Y is the outcome in 1.5, and **Z is the cause from 1.7 — not a second correlation, and not a restatement of X.** If Z reads "because more people will recharge", the claim is circular. If X is not the number 1.1 states the gap in, say here how the two relate in arithmetic, or the charter can be declared solved with the gap in 1.1 untouched.

**The abstraction ladder.** Climb by asking *why does that matter*. Descend by asking *what stops us*.

> Customers do not trust us — too broad, no charter closes it
> ↑
> Homes let the plan lapse rather than recharge ahead of need — **the right rung for most charters**
> ↓
> The expiry banner appears only on the home screen — too narrow, the answer is inside the question

**The right rung is the highest one where all three hold:** one builder can close it · more than one solution exists · the outcome is a customer behaviour. Most solution-first framing is a correct problem stated one or two rungs too low. Climb; do not argue.

**Quantitative and qualitative evidence both count, and the charter says which it has.** A charter built on eleven conversations and no dashboard is a real charter. A charter built on a dashboard nobody has interrogated is often not. What matters is that the reader can see what was actually observed, and how much of it.

**Evidence has four classes, and the class is written next to the claim.** **A** — the builder saw it happen. **B** — behavioural data. **C** — someone reported it. **D** — it seems obvious. A charter resting only on C and D says so in 1.1, and says what will be done about it. Counts matter as much as classes: "six households" is evidence, "customers say" is not.

**1.7 is the part that is skipped.** Three candidate causes, not one. Size each against the gap. Say what makes one thing produce the other, rather than that they move together. Then the symptom test: if this cause vanished tomorrow, would the number move? A cause that fails it is a symptom wearing causal language. Where the evidence behind the chosen cause is thin — under about nine conversations — label it a hypothesis on the page and make the separating test R1 in §4b.

**Decomposition is how a misread number surfaces.** Break the gap into arithmetic parts and check they reconstruct the whole, with an explicit everything-else branch. Over about fifteen per cent sitting in everything-else and the split is not yet useful. Multiply the rate out against the population and ask whether the answer is possible: a monthly lapse rate that would empty the base inside a year means something narrower than its name says.

**The five fields between the problem and the cause.**

**1.2 Who has it.** A group analytics could pull, not a description. "Households on the 30-day plan in these circles" is a group; "frustrated customers" is not. Give its size and its share of the base, so a reader can tell whether this is a corner or the main road. Name who has the same problem and is deliberately outside this charter — that line is what stops the work sprawling. And say whether it bites once or every cycle, because a problem that recurs every month is a different job from one that happens at sign-up.

**1.3 How they cope today.** Nobody sits still. Write what they actually do, including doing nothing, and what is wrong with it — the cost they are already paying. Then the push: the moment that makes someone start looking for something better. The push is almost never the problem itself. A household does not act on an expiry notice; it acts when a call drops during work.

**Two things a customer said, in their words, where you have them.** One or two lines, quoted, not paraphrased. A quote survives being read six months later in a way a summary does not, and it is the cheapest class-A evidence in the document. Skip it without comment where the builder has had no first-hand conversation — do not send them away to get one.

**1.4 The job.** What the customer was trying to get done that this blocks. The test: would this still be the job if our product did not exist? If the answer is no, it is a feature, not a job. Where there is no customer in the charter at all, write the chain instead: "this blocks [job] for [segment] by [mechanism]." A builder who cannot finish that sentence has found something worth saying out loud.

**1.5 What changes if we solve it.** A person doing something differently, and roughly how much. Not "the system will be reliable", not "we will have launched", not "teams will be able to". If the sentence has no human in it, it is not an outcome.

**1.6 Why this, why now.** One company objective, named — not three. The insight is a fact that makes someone believe the problem is movable, not a restatement of the problem: "the 90-day plan lapses at 6%" is an insight; "lapse is high" is the problem again. And the cost of leaving it alone, stated as a flow — so much a month, or a year — because a share sounds small and a flow does not.

**1.9 What would disconfirm this.** The hardest field in §1, and the one most often written as a hedge. It must be a **signal you could see before the output metric could possibly move**, which means it cannot be the output metric. "The metric does not move by October" is not disconfirming; it is just the reading date. "Households who confirmed a handset and received the message on time still let the plan expire, in the first fortnight" is disconfirming, because it says the mechanism reached them and did nothing. Write it against the first two weeks of the first bet, and make it specific enough that a reader could go and look.

**Length: §1 is one page.** 1.1 is four or five lines. 1.7 is four lines, one per element. 1.9 is one line.

**Fields — 29**

| | Field | Written from | Checked by |
|---|---|---|---|
| **1.1** | change or level charter | P1.9 | CK5 |
|  | expected condition, with its source | P1.9 | CK3, CK5, CK6 |
|  | actual condition | P1.8, P1.10, P1.3 | CK2, CK3, CK4, CK15, CK16 |
|  | period | P1.8 | CK3 |
|  | the gap, as precisely as the evidence allows | P1.10, P1.2 | CK1, CK3 |
|  | the metric's normal range | P1.8 | CK3, CK5 |
|  | what is excluded from the measurement | P1.8 | CK3 |
|  | evidence, with class and count | P1.17 | CK3, CK8 |
| **1.2** | measured population, size, share of base | P1.11, P1.12 | CK7 |
|  | who has it and is not in the group | P1.13 | CK7 |
|  | bites once or every cycle | P1.12 | CK7 |
| **1.3** | the current workaround | P1.14 | CK9 |
|  | what is wrong with it | P1.14 | CK9 |
|  | the moment that starts someone looking | P1.15 | CK9 |
|  | one or two things a customer actually said, in their words · *optional; skip where the builder has had no first-hand conversation* | P1.16 | — |
| **1.4** | the job this blocks, or the chain to one | P1.16 | CK10 |
| **1.5** | what changes, as a human behaviour | P1.18 | CK11 |
| **1.6** | which company objective this moves | P1.19 | CK12 |
|  | the insight that makes anyone believe it | P1.6, P1.19 | CK12 |
|  | what it costs to leave alone, as a flow | P1.19 | CK12 |
| **1.7** | three candidate causes | P1.22 | CK20 |
|  | how much of the gap each explains | P1.23, P1.25 | CK21, CK22 |
|  | why the alternatives were set aside | P1.27 | CK24 |
|  | the mechanism behind the chosen cause | P1.26 | CK23 |
|  | the separating test, carried to §4b as R1 | P1.28 | CK25 |
|  | the confidence, the evidence class, and the hypothesis label where it applies | P1.29, P1.28 | CK26, CK18 |
| **1.8** | the single L2 metric | P2.1 | CK13 |
|  | the causal claim | P2.2 | CK14 |
| **1.9** | what would disconfirm this, visible before the metric could move | P5.2 | CK17 |

---

## §2 · Measurement

*Which numbers tell us, at every level?*

**Two rows, usually. Fixed once the charter starts.** Freezing the ladder is what stops a builder whose number will not move quietly switching to one that has.

**A charter may open with no number**, and often should. Write what you know and how you know it, say plainly that the number does not exist yet, and make getting it the first bet. What is not allowed is a number nobody can pull, quoted as though it were real.

**Exactly one output metric, and it counts an outcome rather than an activity.** Usually its subject is a person or a household — that is the form to reach for first, because it keeps the charter pointed at someone. "Households that recharge before expiry, weekly" is an output metric; "reminder open rate" is not.

**Where the subject is not a person, the same test still applies:** is this the result someone gets, or the work we did? "Faults resolved within 48 hours" counts a result and is a fair output metric, even though its subject is a fault. "Visits completed" counts our activity and is not. **A metric whose subject is not a person carries one risk worth naming in §2:** it can improve while the people behind it do not, if the easy cases move and the hard ones do not. Say who could be left behind, and put a guardrail or an integrity check under it.

**One guardrail.** What would get worse if someone chased the output metric cynically. It carries a limit with a direction, not a target. One row, and without it a team optimises one number while breaking another.

**Anything else is optional and prompted, not demanded** — a check on whether the output metric itself is honest, or a rail that could break and mislead you. Take them where the builder has them. Do not send anyone away to find them.

**The definition, four parts.** What it counts, as an event with a timestamp and a system · numerator over denominator, with the denominator being the population from 1.2 and no wider · the source · who can pull it, and it is not the builder alone. **The test:** if that person pulled it tomorrow from what is written, would they get the same number?

**Baselines.** Value and window, or `[pending]` with a date and a bet in §4 to get it. A baseline nobody has read is not a shame; a baseline nobody has read and nobody is getting is.

**Targets carry their reasoning.** Why that value rather than one either side. If the metric wanders three points on its own, a two-point target is not a target — say what its normal wander is inside the reasoning. Mark it **promise** — we expect to hit it — or **stretch** — we expect to miss and learn. Where the baseline is unread, write the target as a movement, not a level.

**Reading dates allow for the delay.** A monthly cycle cannot be read in a fortnight. Say the date the number gets read and a decision taken.

**One line the numbers cannot see.** Something that matters here that no number would show, and that the builder refuses to trade away. Trust, dignity, whether a household feels looked after rather than chased. Specific enough to argue about. It is the line that gets quoted back when a bet is technically a win.

**Length: two or three rows, one summary line each, one short block giving the output metric in full.**

**Fields — 8**

| | Field | Written from | Checked by |
|---|---|---|---|
| **2.1** | ID | *the agent* | CK27 |
| **2.2** | Metric | P2.1, P2.5 | CK13 |
| **2.3** | Role | P2.5 | CK32, CK33, CK35 |
| **2.4** | Definition — what it counts, numerator over denominator, source, and who can pull it | P2.3 | CK28, CK36, CK37, CK38 |
| **2.5** | Baseline — value and window, or `[pending]` with a date | P2.8 | CK29, CK30 |
| **2.6** | Target or limit, with its reasoning | P2.9 | CK31, CK35, CK40 |
| **2.7** | Reading date | P2.10 | CK28, CK47 |
| **2.8** | the one line the numbers cannot see | P2.12 | CK41 |

---

## §3 · Definition of done

*When is the problem solved, reframed, or dropped?*

**This is about the problem ending, not the document.** All three endings are written before the work starts.

**Solved** — the readings, by M-id, at a reading date already in §2, that mean the problem is closed.

**Reframed** — what could be learnt that means this is not the problem we wrote down, and this charter should be replaced by a different one. **This is the ending the section exists for.** A charter that ends because the builder learnt the problem was different has done its job. Without it written in advance, that discovery reads as failure and gets buried.

**Dropped** — two arms, and both are needed. *Cannot work*: the reading or date that says this is not worth continuing even though nothing about the problem changed. *Cannot learn*: the volume or sample below which the metric cannot be read at all, and by when. Plus what it costs to stop.

**Every trigger names an existing bet and a result that bet could return.** A trigger pointing at nothing is the loophole through which a charter runs for ever. If no bet could produce the signal, open one in §4.

**The exit cost.** What stopping costs, whether or not the problem is solved: time already spent, anything left in the schema, anything a team has been asked to do that would have to be undone. It is written now, before anyone is invested, because it will not be written honestly later.

**What survives.** Whichever way it ends, the work leaves something behind — instrumentation, a definition, a cleaned data set, a verified field. Name what it is, name one person who holds it, and name what the next charter on this problem would want. One line.

**Length: four lines and a date each.**

**Fields — 6**

| | Field | Written from | Checked by |
|---|---|---|---|
| **3.1** | Solved — which readings, at which date | P4.6 | CK42, CK44 |
| **3.2** | Reframed — what we could learn that replaces this charter | P4.7, P4.8 | CK43, CK44 |
| **3.3** | Dropped, cannot work — the reading or date that ends it | P4.7, P4.9 | CK44 |
| **3.4** | Dropped, cannot learn — the volume or sample below which the metric cannot be read at all, and by when | P4.9 | CK44 |
| **3.5** | the exit cost | P4.9 | CK45 |
| **3.6** | what survives — what the work leaves behind, who takes it, and what the next charter would need | P4.10 | CK46 |

---

## §4 · Bets

*What will we try, and what does each one test?*

**A bet is something you will do to the product or the operation.** A process change, a feature, a rule change, a parameter change. **Work you do to find something out is not a bet** — it goes in §4b. The distinction is what keeps this table a set of experiments rather than a to-do list.

**One living table, and it changes as the work runs.** The first pass needs one or two real bets, not a plan. **The bets are the releases** — there is no separate release plan in a charter.

**A bet states one assumption, positively, so it could turn out false.** "Households will give a second number at the counter" is an assumption. "Improve the renewal journey" is not.

**Sweep the six risks once, on the first bet, out loud.** Value — will they choose it? Usability — can they work it out? Feasibility — can we build it with what we have? Operational — can the people who carry it out actually do it? Viability — does it work for the rest of the business? Measurement — can we read the number at all? Then open the bet on the shakiest. Sweeping five and taking the worst leaves one unexamined, and the killer is often the one nobody looked at. **Operational risk runs both ways:** the question that gets missed is whether the change takes work, or an earning, away from someone. That produces resistance three months later, and it is a bet to run rather than a note to file. **The sweep sharpens the assumption; it does not become a column.**

**A test costs about a tenth of the build, or it is not a test.** Cheapest first: show them something fake · do it by hand for a few · build the smallest real thing.

**Right if / wrong if carries a number, written before the test runs.**

**A bet needs someone to act differently, or it is a wish.** For each: what they see today, what they are rewarded for today, when they find out the result. Change one of the three and you have a bet. Change none and you have "train them" and "remind them".

**Not everything can be a parameter change.** Turning a number up or down is the weakest place to push. Stronger, in order: shortening a delay so the correcting loop can fire at all · changing what someone sees and when · changing what someone may do without asking · changing what the work is measured on. **A charter whose bets are all parameter changes will report "no significant change" in a quarter.** Ask it once, of the table as a whole.

**Length: one row a bet, one short block beneath.**

**Fields — 8**

| | Field | Written from | Checked by |
|---|---|---|---|
| **4.1** | # | *the agent* | — |
| **4.2** | Bet — a solution to attempt, never research | P3.1, P3.7 | CK64, CK70, CK73 |
| **4.3** | Assumption, stated positively | P3.2, P3.3 | CK48, CK49 |
| **4.4** | Cheapest test | P3.5 | CK53 |
| **4.5** | By — when we decide | P3.11 | CK54, CK60 |
| **4.6** | Right if / wrong if, as a number written before the run | P3.6 | CK51 |
| **4.7** | Owner — one name | P3.7 | CK50 |
| **4.8** | whose behaviour changes — what they see, what they are rewarded for, when they find out | P3.4 | CK56 |

---

## §4b · What we need to find out

*What do we not know yet, who is getting it, and by when?*

**This is the research, and it is not a bet.** Everything the charter needs but nobody has yet: the separating test from 1.7, a baseline that has never been read, a question §2 could not answer. It carries owners and dates like §4, because work with no owner and no date does not happen.

**R1 is the separating test from 1.7** — the single thing that would say which candidate cause is the real one. It sits at the top because until it comes back, the charter is aimed by a hypothesis.

**Every number §2 could not read appears here, dated.** A baseline nobody has read is not a shame; a baseline nobody has read and nobody is getting is.

**Keep it short and keep it closing.** A row that has been open for two months is telling you something — either nobody owns it, or it was never needed.

**Length: one row each.**

**Fields — 5**

| | Field | Written from | Checked by |
|---|---|---|---|
| **4b.1** | # — R1, R2 | *the agent* | — |
| **4b.2** | Question — what we need to find out | P1.28, P2.8, P3.1 | CK25, CK30, CK61 |
| **4b.3** | How — how it gets found out | P1.28, P2.8 | CK18 |
| **4b.4** | By — when we have it | P1.28, P2.8 | CK25, CK30 |
| **4b.5** | Owner — one name | P3.7 | CK25 |

---

## §5 · Boundaries

*What are we leaving alone, what could break elsewhere, and what stops us?*

**Four short answers. This section is where a charter is honest or is not, and it does not need to be long to do that.**

**5.1 What is out, and why.** A real boundary is something a reasonable person would otherwise expect this work to touch. Listing things nobody was going to go near pads the section and hides the two that matter. Two or three lines. The test: if this line were missing, could someone in three months reasonably have changed that thing in this charter's name?

**5.2 What we will not build, and the defect.** Stated as a mechanism, not a feeling — "the message cannot clear approval inside the window", not "it felt clunky". A defect stated as a feeling gets re-proposed in six weeks.

**5.3 What stops this.** Which number, what threshold and which direction, and who can pull it without asking. A threshold inside the number's normal wander will fire on noise. **And separately: what could break with no error message at all, and who would notice.** That second line is the one that catches the failures nobody is watching for — a message path that silently stops, a report that quietly changes shape.

**5.4 The case against.** The strongest argument this charter should not exist, in the builder's own words, first person, and which line of the charter it changed. **If it changed no line, it was not the strongest argument** — send them back once.

**5.5 Who this lands on.** Everyone the change reaches — operations, CX, field, collections, CSP teams, analytics — and when the builder tells them. Telling them is the builder's job, not someone else's. A person or a team per row, and a when. Not a broadcast list: the test is whether that person would be surprised to find this shipped.

| Who | When they hear |
|---|---|
| *person or team* | *before the first bet · at rollout · …* |

**Length: under ten lines in total, and 5.3 within four.** The stakeholder table sits outside that count.

**Fields — 7**

| | Field | Written from | Checked by |
|---|---|---|---|
| **5.1** | 5.1 what is out, and why | P4.1 | CK63 |
| **5.2** | 5.2 what we will not build, and the defect — a mechanism, not a feeling | P3.8, P4.2 | CK62 |
| **5.3** | 5.3 what stops this — which number, what threshold and direction, who can pull it without asking | P4.5 | CK67 |
|  | 5.3 what could break with no error message, and who would notice | P4.5 | CK67 |
| **5.4** | 5.4 the argument, first person | P5.1 | CK68 |
|  | 5.4 which line of the charter it changed | P5.1 | CK68 |
| **5.5** | 5.5 who this lands on — a person or team, and when they hear | P4.11 | CK72 |

---

## Appendix A · Log

*What changed, and what we learnt*

**One row per change: date, what changed, why, who.** Every number that arrives, every bet result, every override, every challenge the builder held against pushback, and anything the interview produced that no field holds — the number they are least confident in, for instance.

**The "why" column is the one that gets written badly.** "Updated 1.1" says nothing. *"1.1's comparator changed from the circle average to this city's own figure last year — the circle average mixes two plan types, so the gap was not comparing like with like"* is what lets a reader six months later see whether the charter was reasoned or merely written.

**Fields — 1**

| | Field | Written from | Checked by |
|---|---|---|---|
|  | Date · what changed · why · who · *every update, override and held challenge* | *the agent* | — |

---

## What the charter does not contain

Metric definitions, baselines or targets in §1 — they live in §2. The solution in §1 — it lives in §4. Research or anything else the builder has to go and find out in §4 — it lives in §4b. What the work will not touch in §1 — it lives in §5. Review process, approvers, sign-off or shipping rules anywhere — they are not part of a charter.

**Nothing else.** A field that is not in the tables above does not go in the charter, however interesting. The charter is two pages; every line added is a line someone stops reading.
