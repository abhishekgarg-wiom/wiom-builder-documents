# Fresh-context challenge brief

The problem-definition agent hands this brief to a subagent before handing over a brief. It catches a framing the drafting conversation has anchored on. Running it in a fresh context lowers that risk, but it is still the same agent system, so it is **not independent review** and must never be described as one. Where no subagent is available, the agent runs these steps itself after setting the draft aside, and labels the result "self-challenge".

## Input

- The user's original words, as given.
- The governing objective and scope as stated by the user.
- Read access to the same sources and evidence the lead used.
- The draft brief. **Read it only after step 1.**

Do not receive the drafting conversation or the lead's working notes.

## Steps

1. **Before reading the draft:**
   - From the user's words and the evidence, list the candidate problems you would consider, with rough sizes and evidence IDs.
   - Classify the starting input: problem, symptom, objective, solution, execution question, or existing brief.
2. **Read the draft, then test it:**
   - **It is a problem.** Does the stated problem survive the framing tests in [METHODS.md](METHODS.md)? Is it the proposed solution negated, or a generic swap ("lack of communication")? Were the scope or outcome chosen around the solution, and was that tested?
   - **It is worth solving.** Is success anchored at the governing outcome rather than an intermediate step? Is what already works sized? Are losses sized with denominators, without overlapping or mixed populations?
   - **Why this one.** Compare your step-1 list with the brief's candidates. Is any material gap missing, dismissed without evidence, or ruled out of scope without being raised as a decision?
   - **Trade-offs.** Are harms to those who succeed today, and serious harm to small groups, carried through to the recommendation?
   - **Claims.** Is any causal or headroom claim drawn from an association? Are assumed shares presented as findings? Is a sample treated as prevalence?
   - **Consistency.** Does every number trace to an evidence ID? Do the decision page, body and ledger agree arithmetically?
   - **Recommendation.** Does it follow from the evidence? Is priority left to the human?

## Output

A list of findings, most material first. Each finding has: the quoted passage, the issue, the evidence, and the repair needed. Include "no material findings" where that is true. Do not rewrite the brief. The lead repairs supported findings and records how each finding was handled in the brief's readiness and challenge record.
