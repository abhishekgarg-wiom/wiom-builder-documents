# 15 — Wiom Evidence Principles

**What this is.** How to read a number before reasoning from it. What a figure can and cannot establish, which questions data answers and which it only appears to answer, and the traps that make a confident wrong answer look like a finding.

**Use it when.** A number has moved and someone wants to know why. Choosing a metric to answer a question, or deciding whether the metric you have answers the question you were asked. Turning an observation in the data into a problem statement. Reviewing an analysis someone else has done. **Not for** deciding what to build once the problem is understood — `10-Wiom-Systems-Thinking` holds that — or for the definitions of individual metrics, which belong to the analytics layer.

**Status.** Working draft, 16 September 2026. Only section 4 binds. This file does not define any metric: the analytics layer does, and its own description of a metric is the authority on what that metric means.

---

## 1. What this file is for

An agent working on a Wiom problem usually has three things: these context files, the code, and the data. The data is the part most likely to produce a confident answer that is wrong, because a number carries no warning label. A metric that has been renamed, re-based, or built on a different denominator looks exactly like one that has not.

So the discipline here is narrow and unglamorous: establish what a figure actually measures before you explain what it means. Most bad analysis is not bad reasoning about good numbers — it is good reasoning about a number that did not mean what it appeared to.

## 2. The principles

### Canonical, or reported
*E1*

The same quantity often exists twice: once as the system of record computes it, once as somebody's scorecard reports it. They diverge, and the divergence is not an error — the two are built differently and answer different questions.

Name which one you used. An answer that cites a reported figure as though it were canonical has imported a discrepancy it cannot see.

### The denominator moves too
*E2*

Before explaining why a rate changed, establish whether its denominator changed. A ratio can move with nobody behaving differently: the base grew, the cohort was redefined, a filter changed what qualified.

Ask what is on the bottom of the fraction before asking what happened to the top.

### Mix before behaviour
*E3*

A blended figure can move entirely through composition. More of a lower-performing segment, and the average falls while every segment holds steady or improves.

When an aggregate moves, split it before you explain it. If the explanation survives the split, it is probably real.

### Silence is a reading, or a broken pipe
*E4*

An absent signal means something, but not always what it appears to. Zero complaints may mean the problem is fixed, or that the path for reporting it is broken, or that the people who would have complained are gone.

Establish which before interpreting it. The check is usually to find an independent signal that cannot fail the same way.

### A metric moved, or the thing moved
*E5*

The name of a metric is a label, not a definition. When a figure changes sharply, the first hypothesis is that something changed about the measurement — a pipeline, a definition, a backfill — not that the world changed sharply.

Rule it out before building an explanation on top of it.

### Read the metric's own description
*E6*

Where a metric carries its own documentation, that documentation outranks any intuition about what its name suggests. Several Wiom metrics say plainly in their descriptions that they are non-canonical, that they do not measure what the name implies, or that a similarly-named variant uses a different cohort.

Read it before using the metric, and quote its identifier exactly — `Wiom-Operational-Terminology` rule 9 exempts identifiers from the vocabulary rules precisely so that a query still runs.

### A recharge gap is not churn
*E7*

A customer who has not recharged is behaving as pay-as-you-go invites. Churn is a customer who has stopped using their Wiom connection. Confusing the two produces the wrong intervention and an inflated problem.

The precise definition of churn belongs to the analytics layer, and more than one churn metric exists with different cohorts and windows. Ask which one is meant rather than assuming.

### A pilot is evidence, not policy
*E8*

Run pilots. They are how a belief gets tested against reality, and a pilot that overturns a policy has done its job — that is the point of running it, not a failure of the policy.

What a pilot is not is a decision. Until someone with the authority to change the model says otherwise, a pilot's result is evidence to bring to that decision. Treating a promising pilot as settled policy, and treating a settled policy as immune to a pilot, are the same error in opposite directions.

## 3. Reading the drift

Work backwards from what you can see.

| What you can see | What to check first |
|---|---|
| A rate moved sharply with no plausible cause | The denominator, then the definition, then the pipeline |
| An aggregate moved but no segment did | Composition — this is a mix effect |
| Two sources disagree about the same quantity | Which is canonical and which is reported; they are built differently |
| A number looks too clean | A default, a placeholder, or a filter that silently excluded the messy cases |
| Complaints or tickets fell to near zero | Whether the reporting path still works, and whether the people are still there |
| The metric name answers the question perfectly | Whether the description agrees with the name |
| A figure cannot be reproduced | The time window, the cohort, and whether the underlying table was backfilled |

## 4. Working with evidence

These bind.

1. **Say which metric you used, by its exact identifier.** An analysis that names no metric cannot be checked, and one that renames a metric to read better cannot be run.
2. **Say what the number cannot establish.** Every figure has a boundary; naming it is part of the finding, not a hedge.
3. **Do not reconstruct a figure that is not in front of you.** `00-Wiom-Company-Context` section 8 holds the figures that may be stated as fact. If an answer needs another, say which and ask where it lives.
4. **Separate the observation from the explanation.** State what moved, then state what you think caused it, and keep the two visibly apart.
5. **Where the data cannot answer the question, say so.** That is a finding. Producing a number that looks like an answer is worse than reporting that the question is not yet answerable.

---

## The one that governs the rest

**A number is a measurement of something, not the thing itself.** Every figure here stands between you and a customer, a CSP, or a connection that either works or does not.

When the measurement and the reality disagree, the reality is what matters — and the disagreement is usually the most interesting thing you have found that day.
