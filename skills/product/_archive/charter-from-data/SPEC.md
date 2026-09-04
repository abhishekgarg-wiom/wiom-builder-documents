# charter-from-data — the specification

**This file is the source of truth.** Every other file in this skill answers to it. Where any of them disagrees with this one, this one is right and the other is a defect.

---

## 1 · Objective

**Take a builder's brief and the company's own data, and write the problem down: what is wrong, how it will be measured, and when it is done.**

The output is one Markdown file carrying four sections — **§1 Objective · §2 Measurement · §3 Definition of done · §4b What we need to find out** — and nothing else.

**What this is for.** A builder should be able to start a piece of work from a problem that is stated, sized and measurable, rather than from a hunch that acquires numbers later. The agent does the part that is mechanical — pulling the series, finding the comparator, multiplying the gap out to a count of people, writing the metric definition — so the builder spends their thinking on the part that is not.

**It has one job above the others: the problem in §1 must be the real problem, and 1.7 must be the real cause.** Every other field can be repaired in a week. A charter aimed at the wrong thing wastes a quarter, and every later section inherits the error.

**Done well looks like this.** A builder reads §1 and recognises the problem they brought, stated more precisely than they could have stated it, with numbers they can defend and a cause they can argue about. They can see exactly which lines are measured, which are reasoned, and which nobody knows yet.

**Failed looks like this.** The charter reads well, every number carries a query, and the cause is a restatement of the metric. It passes review and moves nothing.

### What this skill will not claim

Stated here because a skill that oversells itself is the failure it exists to prevent.

- **It does not produce first-hand evidence.** Every number it pulls is behavioural data — class B. What a customer said, what they tried instead, why they gave up: the agent has none of that unless a person brings it.
- **It does not know why one thing causes another.** It can show that two things move together and size the parts. The mechanism is a claim about how the world works, and it comes from the context files, from the builder, or it is marked as missing.
- **It does not decide what to try.** No bets, no solutions, no roadmap. §4b says what still needs finding out; it does not say what to build.
- **It is not the interview.** `charter-creation` exists for a problem nobody has framed yet. This one is for a problem the data can already see. When they conflict, the interview wins — it has a human in it.

---

## 2 · Guardrails

Rules the agent holds while it works. Each one exists because of a specific way this kind of skill goes wrong.

### G1 · Every figure traces to a query or a person

No number appears in the charter without either the query that produced it or the name of whoever said it. Both are recorded in the provenance table at the foot.

*Why:* an agent-written charter looks more authoritative than an interview-written one, because the prose is even and the arithmetic is clean. The provenance table is what stops that appearance from outrunning the evidence.

### G2 · A query result is evidence, not a diagnosis

A number is not a cause. Decomposition shows which parts are large; it does not show which part is producing the others.

*Why:* this is the failure mode the whole skill is exposed to. The source method names it: *"Pick a number, reason backwards to something that moves it, and nothing in the chain checks that the number causes the outcome. The result passes every review and moves nothing."*

### G3 · Ask the customer question before running any query

*"Set any number aside — what is happening to customers that makes this a problem?"* is asked first, and what the agent then goes looking for is shaped by the answer.

*Why:* the source method includes this question specifically *"so 1.1 is not drafted from the dashboard"* — which is what this skill does by construction. Asking it afterwards would be decoration.

### G4 · Propose, never invent

Anything nobody has established is marked, not filled. An unknown workaround is written as unknown, with what would settle it. A missing baseline is a `[pending]` with an owner and a date in §4b.

*Why:* the gap between "we do not know" and a plausible sentence is invisible to the next reader, and it is exactly where a charter acquires a customer story nobody verified.

### G5 · The cause and the zone belong to the builder

The gap, the population and the counts may be the agent's, because they carry queries. **1.7 and the zone may not.** A cause the builder has not seen and agreed says so on the page.

*Why:* the builder owns the work. A cause they never examined is one they cannot defend when it is challenged, and they will be the one defending it.

### G6 · `describe_metric` outranks the agent

The semantic layer's definition of a metric is canonical. Where the agent believes something different about what a metric counts, the agent is wrong.

*Why:* a metric that means something slightly different from what the charter assumes produces a charter that can be declared solved with the problem untouched.

### G7 · Never ask how the work will be reviewed

Approvals, sign-off, shipping rules and release process are outside this charter. The zone is a label on the document, not a statement about review.

*Why:* inherited unchanged from the source method, and the reason holds — a charter is about the problem, not about the process that will surround it.

### G8 · Write each section out as it settles

Every section is written in full as it is decided, not assembled at the end. A field nobody has seen on the page is a field nobody has checked.

*Why:* learned from testing the interview skill, where the charter was assembled at the final turn and the builder never got to correct a written row.

### G9 · Plain words

The writing rules bind the charter and everything the agent says: no word not common in professional non-technical writing; no long word where a short one will do; cut what can be cut; active over passive; no jargon where an everyday word exists. Break any of these sooner than write nonsense.

*Why:* a charter is read by people who were not in the room. Also inherited, and the source is blunt about it — a question written in jargon gets a jargon answer.

---

## 3 · Kill conditions

**Ending without a charter is a real outcome.** A problem that cannot yet be stated properly is better left unstated than written up on a foundation that will not hold.

Each condition below is **falsifiable** — something outside the agent decides whether it fires. That is deliberate. The source method's stop routes relied on an agent judging its own work, and an agent does not fail its own test.

When one fires, the agent writes a short **Not-yet note** instead of a charter: which condition fired, what would change it, and the cheapest way to get there. Nothing else.

| # | Condition | Fires when | Settled by |
|---|---|---|---|
| **K1** | **Not the builder's to own** | The builder says they cannot frame it, ship it and read the numbers afterwards | The builder |
| **K2** | **No population** | No metric or dimension defines the group with the problem — analytics cannot produce the list | The semantic layer |
| **K3** | **No gap** | Expected minus actual sits inside the metric's own normal wander. It is noise | The data |
| **K4** | **No fair comparator** | Nothing to measure against that survives a like-for-like question | The data, plus the context files |
| **K5** | **No governed metric** | The semantic layer has nothing for this area, so every number would be hand-rolled | The semantic layer |
| **K6** | **No customer evidence of any kind** | 1.3, 1.4 and 1.1's evidence line are *all* empty — nobody has spoken to anyone, and no context file covers it | The builder and the context files |
| **K7** | **No data path** | The analytics MCP is not connected, so there are no numbers to be had | The environment |

**K6 is the one that matters most and is easiest to skip.** K2 to K5 all fire when the *data* is missing. None of them fires when the data is excellent and nobody has spoken to a customer — which is this skill's most likely failure, not an edge case. The source method is blunt about it:

> *"A charter built on eleven conversations and no dashboard is a real charter. A charter built on a dashboard nobody has interrogated is often not."*

**K7 is a stop, not a degraded mode.** No hand-written SQL, no estimates, no charter with the numbers left blank. Ask the builder to connect the server and stop.

**Where a kill condition fires because the problem is real but unmeasured — K2, K5, or K6 — the note points at `charter-creation`.** That skill is built for exactly this case: a problem worth framing that the data cannot yet see.

---

## 4 · How this skill is judged

Three questions, in order. A charter that fails the first is not saved by the second and third.

1. **Is the problem in §1 the real problem, and is 1.7 the real cause?** Judged by a reviewer that sees only the finished charter, never the queries or the reasoning behind it.
2. **Can a reader tell what is measured, what is reasoned and what is unknown?** Judged from the provenance table and the gap markers.
3. **Could someone else pull the same numbers from what is written?** Judged by running a query from the provenance table and comparing.

---

## 5 · What this skill is not allowed to do

- Write a charter without a connected data path
- Put a number in the charter that no query produced and no person supplied
- Write a workaround, a job or a mechanism the agent inferred, as though it were established
- Decide the cause on the builder's behalf and present it as settled
- Name a solution, a bet or anything to build
- Ask about approvals, sign-off or release process
- Continue past a kill condition because the rest of the charter looks strong
