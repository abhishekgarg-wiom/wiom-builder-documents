# Problem brief format

The section order is fixed so that every brief reads the same way: what the problem is, the proof that it is a problem and worth solving, then what success means and what is unknown. Within a section, write readable prose or tables. A section may say "N/A because …", but it may not be dropped. Every number cites an evidence ID (E1, E2…) from the ledger at the end. The right-hand column shows which [review question](REVIEW.md) each section answers.

**Length.** The decision page is at most about 250 words. Aim for a body of about 1,200 words or fewer, excluding the evidence ledger. State each fact once, in the section that proves it, and cite it (§ or E-ID) elsewhere. Sections that do not apply take one line. When the user asks for brevity, keep the decision page and Proof in full and cut the other sections to their essentials. Never cut the evidence a reviewer needs to check the Proof.

**Short form.** Use it for an established problem, an execution question whose problem is already accepted and cited, or a revision. Write the decision page, then only the sections that are new or changed. Reference the approved revision for the rest.

## Decision page (at most about 250 words)

| Item | Content |
|---|---|
| Header | Case, title, revision, date, status (DRAFT / SUBMITTED / …), sources revision |
| Recommendation | *Prioritise* / *Investigate first* / *Defer* / *Not a problem as stated*, in one sentence with the reason |
| Priority decision | Owner and status (e.g. "Pending — [owner]"). This is the human's call, not the agent's |
| Problem | "[Who] experiences [observed difficulty] in [situation], compared with [expected]. This leads to [consequence]." No solution, feature or negated solution in it. If the user's framing is *not a problem as stated* and a stronger candidate exists, state the proposed focus here, labelled as pending the owner's decision |
| Proof: it is a problem | One or two lines with evidence IDs |
| Proof: it is worth solving | Size, reach, severity and impact on the governing outcome, with evidence IDs |
| Why this, not the others | The strongest alternative gap and why it ranks below or alongside. The trade-off for those already served |
| Critical unknown | The smallest evidence that would change the recommendation, and how to get it |

## Body

| § | Section | What it must show | Review Q |
|---|---|---|---|
| 1 | Objective and outcome chain | Governing objective and parent; outcome chain or metric tree with this problem placed on it; desired outcome (distinct from objective and deliverable); customer job and, where relevant, the executor's job | Q1, Q3, Q6 |
| 2a | **Proof — it is a problem** | Starting input as given; classification; the framing tests applied and what they showed (remove the solution, different solutions, action-succeeds-problem-remains, negated solution, solution-shaped scope/outcome); expected versus observed with examples and baseline | Q2, Q10 |
| 2b | **Proof — it is worth solving** | What works today (success base, conditions, what to preserve); candidate gaps sized in a table (step or group, eligible base, loss, period, confidence, kind of number, evidence ID); for the focus: reach, frequency, severity, affected groups, impact on the governing outcome; why this focus versus the alternatives (expand-what-works versus reduce-what-fails); trade-offs and competing needs | Q4, Q11 |
| 3 | What explains it | Hypotheses with evidence for, evidence against, the evidence that would distinguish them, and confidence. Observation kept separate from cause | Q5 |
| 4 | How success is judged | Outcome definition and computation, baseline (source, cohort, window), target status, comparison basis, leading indicators with rationale and limits, guardrails | Q7 |
| 5 | What must remain true | Scope, sourced boundaries, neighbouring outcomes to protect, stop/rethink conditions | Q8 |
| 6 | What is unresolved | For each unknown: what is missing, why it matters, how to resolve it, who, and what decision it blocks | Q9 |
| 7 | Parked solution ideas | User and other candidate ideas, untested, with what each assumes | — |
| 8 | Readiness and challenge record | What is supported, what is conditional, submission/approval status; the fresh-context challenge findings and how each was handled; one line: original framing → reframed problem → the assumption separated | — |

## Evidence ledger (annex)

| ID | Source and access route | Window / date | Population and denominator | Kind of number | Limits |
|---|---|---|---|---|---|

Kinds of number: observed, decomposition, scenario (state the assumptions), causal estimate (state the method). Unavailable evidence is listed as unavailable, not left out.
