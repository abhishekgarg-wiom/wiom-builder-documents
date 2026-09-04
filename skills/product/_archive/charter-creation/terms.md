# Terms

Every word the interview and the charter use, defined once.

## The measurement levels

| Level | What it is | In the charter |
|---|---|---|
| **L0 · System integrity** | Whether the machinery is telling the truth — messages delivered, payments reconciled, a sync current | Defined |
| **L1 · Operating signals** | The daily rails — queue depth, response time, error rate | Defined, optional |
| **L2 · Stock and flow** | What a person or household does, or the outcome they get, counted. **The output metric sits here** | Defined |

**A charter names one L2 output metric and one L2 guardrail.** L0 and L1 are prompted where the builder has them, not demanded. Levels above L2 belong to the company's scorecard, not to a charter.

## Metric roles

**Output metric** — the one number this charter moves. Exactly one, at L2. It counts an outcome, not an activity: usually what a person or household does, and where it is not, still the result someone gets rather than the work we did.
**Guardrail** — what would get worse if someone chased the output metric cynically. Carries a limit, not a target.
**Integrity check** — the number that says whether the output metric can be trusted at all. Sits under the output metric itself.
**Operating signal** — a rail that could break and mislead you. Optional.

## Evidence classes

**A** — the builder saw it happen. **B** — behavioural data. **C** — someone reported it. **D** — it seems obvious.

Every factual claim in the charter carries its class and its count. "Six households, class A" is evidence. "Customers say" is not.

## Four ways a number stops meaning what it says

**Chasing an extreme**, where the relationship that made the number useful breaks down.
**Optimising the measure** rather than the thing the measure stood for.
**No causal link** — the number moves and the outcome does not, because the link was never there.
**Gaming** — someone moves the number deliberately without doing the work.

## Charter terms

**Change charter** — the problem is that something got worse. The gap is measured against the metric's own past.
**Level charter** — the problem is that something has never been good enough. The gap is measured against a comparator that is not this metric's history: another place, another segment, a standard.
**Comparator** — what the actual condition is measured against. It must be one the builder can defend as fair.
**Measured population** — the group with the problem, defined so that analytics could pull the list.
**The push** — the moment that makes someone start looking for something better. Not the same as the problem.
**The job** — what the customer was trying to get done that this blocks.
**Candidate cause** — one of the three explanations offered in 1.7 before any is chosen.
**Separating test** — the single thing you could find out that would say which candidate cause is the real one. It becomes R1 in §4b.
**Symptom test** — if this cause vanished tomorrow, would the number move? A cause that fails it is a symptom.
**Causal claim** — "we believe moving X moves Y, because Z." Z is the cause from 1.7.
**Hypothesis** — the label a cause carries when fewer than about nine conversations sit behind it.
**Baseline** — what the number is today, with the window it was read over.
**Reading date** — the date on which the number gets read and a decision is taken.
**Promise** — a target we expect to hit. **Stretch** — a target we expect to miss and learn from.
**Bet** — one thing we will change, testing one assumption, with a date, an owner and a number that would say we were wrong. A change to the product or the operation — never work done to find something out, which is §4b.
**Zone** — which kind of problem this is: `0→1 Invent`, `1→10 Grow` or `10→100 Scale`. A label on the charter, written as one of those three exactly.
**Stakeholder** — a person or team the change lands on when it ships, and when the builder tells them.
**Assumption** — what has to be true for a bet to work, stated so it could turn out false.
**Right if / wrong if** — the number, written before the test runs, that decides it.
**Where it pushes** — which level of the system a bet acts on: a parameter, a buffer, a delay, an information flow, a rule, or the goal.
**Solved · Reframed · Dropped** — the three ways a charter ends. Reframed means the problem turned out to be a different one, and this charter is replaced.
**Exit cost** — what it costs to stop.
**To confirm** — the block at the foot of the charter listing every `[S]` and every `[pending]`, what each needs, and who will get it.
**Not yet** — the ending where no charter is written, because the problem cannot yet be stated, owned or diagnosed. The output is a short note, not a charter.
**Triage gate** — the first question, which decides whether there is a problem here at all or only a thing somebody wants built.
**The alternatives test** — asking what else would give the customer the same thing. If nothing else would, the builder arrived with a solution.
**The chain** — the ladder read back as one sentence, bottom to top, checking that each level plausibly produces the one above it.
**The reader's test** — deleting §4 and reading §1 again. If the problem stops making sense, it was reverse-engineered from the solution.
**The two-people test** — whether the verifier, working only from what is written, would get the same number.

## Words the questions and the checks use

**Metric ladder** — the levels above, read as one chain: L0 says the machinery is honest, L1 that the rails are running, L2 that people behave differently. Not to be confused with the **abstraction ladder** in §1's guidance, which is about how broadly the problem is stated.
**M-id** — the label a metric carries in §2 — M1, M2, M3 — used everywhere else in the charter instead of repeating its name.
**Grain** — the unit each row of the number counts: one household, one order, one visit.
**Window** — the stretch of time a reading covers: a week, a month, a quarter.
**Snapshot** — the number as it stands on a date. **Cohort** — the number followed for one group of people over time. The same name can mean either, and they move differently.
**Normal wander** — how far a number moves on its own, week to week, when nothing is happening. A target inside it is not a target.
**Everything-else branch** — the part of the gap the named causes do not explain, measured rather than assumed.
**Sizing** — how much of the gap one candidate cause explains.
**Instrumented** — the number can actually be pulled today. A metric that is not instrumented carries a dated bet to make it so.
**Stub** — a short charter opened for the second problem when one turns out to be two: its 1.1 and why it was split out, nothing else.
