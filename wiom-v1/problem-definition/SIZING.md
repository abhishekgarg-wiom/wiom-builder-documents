# Sizing helper brief

The problem-definition agent hands this brief to a subagent when pulling or coding evidence would crowd its own context. Where no subagent is available, the agent runs the same steps itself. The helper sizes; it does not choose the problem, recommend a solution or talk to the user.

## Input from the lead

- Governing objective and its outcome chain, as far as it is known.
- Scope, plus any part of that scope still under test.
- Candidate gaps to size, including the user's framing.
- Accessible sources and permitted tools. Say what is unavailable.
- The question the sizing must answer, e.g. "where on the chain is most of the outcome lost?"

## Method

- **Lay out the chain.** Take it from the governing outcome to the user's step, at the granularity the evidence supports. Size the success and the loss at each relevant step, then look up, down and across. See *Check that this is the right problem* in `skills/product/define-objective/SKILL.md`.
- **Size what works.** For the success base, give how many reach the intended outcome and under what conditions. Measure it at the customer outcome, not only at an intermediate step.
- **Segment proposed levers.** Where a lever is proposed, segment by relationship to it: not using it, using it without effect, using it with effect. Evidence from users describes users, not non-users.
- **Check each denominator.** Name the eligible population, period, cohort and definition for every number. Follow *The denominator moves too*, *Mix before behaviour* and *Working with evidence* in `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`.
- **Label the kind of number.** Each one is observed burden, arithmetic decomposition, an illustrative scenario under stated assumptions, or a causal estimate (only where supported). See the distinction in `skills/product/wiom-agents/reference/rca_agent_instructions.md`. Matching the best group's rate is not an attainable ceiling.
- **Treat qualitative evidence honestly.** Samples, calls and interviews show that something happens and how it is experienced. They do not show prevalence unless the sample represents the population. Self-selected callers are not all drop-offs.
- **Never invent a number.** Where a needed number is unavailable, name the source, query or owner that would supply it.

## Output to the lead

1. A sizing table: chain step or group, eligible base, success, loss, period, source, confidence, kind of number, evidence ID.
2. Overlaps, and populations that must not be added together.
3. What works and the conditions behind it.
4. The largest uncertainty in the sizing, and the smallest check that would reduce it.
5. A list of sources used, with dates and access limits, ready for the evidence ledger.
