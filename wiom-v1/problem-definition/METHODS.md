# Optional investigation methods

Choose a method for the uncertainty it resolves. These are reasoning aids, not executable tools or required steps. Data/code access must actually be available and permitted.

| Method | Useful when | How to use it and avoid misuse |
|---|---|---|
| Framing tests | The input names an action, feature, channel or process, or asks how to make one happen | Apply the tests in [Problem or solution?](#problem-or-solution) below. Explain the specific assumption you separated out. Do not rewrite the input silently or challenge a problem that is already established |
| Success/failure contrast | Only failures have been studied | Size who reaches the intended outcome today and under what conditions, next to who does not. Name what to preserve. Measure success at the customer outcome, not only at an intermediate step |
| Outcome-chain sizing | It is unclear whether the user's step is where the outcome is lost | Use the [sizing brief](SIZING.md): size the loss at each step with its denominator and confidence, look up, down and across, and compare growing what works with reducing what fails |
| Five Whys | An observed failure has an unclear cause | Follow causal explanations, branching when needed; seek evidence at each link. Stop when evidence runs out or a useful cause is established, not at a fixed count. Do not turn user guesses into facts |
| Competing explanations | One persuasive story dominates | State plausible rivals, predictions that distinguish them and evidence needed. Seek disconfirmation as well as support; do not invent an option quota |
| Journey/workflow inspection | The reported symptom may originate elsewhere | Follow the person's job across touchpoints, actors and dependencies. Inspect actual behaviour and relevant code/runtime rather than assume documentation is current |
| Causal mapping | Several actors, delays or feedback loops interact | Map observed relationships and hypothesised links separately. Distinguish correlation, mechanism and verified causation |
| Metric tree | A local metric may displace the objective | Connect business objective to desired outcome and candidate leading indicators. Name denominators, cohorts, windows, data sources and guardrails; validate predictive links |
| Interviews/observation | Experience or intent cannot be inferred from data | Ask for concrete incidents and counterexamples. Do not ask people to endorse the proposed solution or invent emotional/social jobs |
| Read-only data/code inspection | Evidence exists in accessible systems | Check permitted sources, revisions and provenance; distinguish implemented from deployed behaviour. Missing access means unknown, not permission to simulate evidence |
| Independent challenge | Initial framing or causal certainty is fragile | Ask a qualified reviewer to test evidence and alternatives when available. No invented specialist invocation or independence claim |

## Meadows' 12 leverage points

Use the existing [Wiom systems-thinking guide](../../context/01-solution-context/10-Wiom-Systems-Thinking.md) for detailed reasoning and source status. The conventional numbering runs from 12 (parameters) through buffers, stock/flow structure, delays, balancing feedback, reinforcing feedback, information flows, rules, self-organisation, goals and paradigms to 1 (transcending paradigms). The numbering is not a score.

In problem definition, identify what appears to sustain the observed pattern and where intervention might matter. Explain the mechanism and evidence; allow several candidate points or unknown. Do not select a solution merely to assign a label. In conceptual design, compare actual interventions for expected contribution to the objective, evidence, cost, delay, feasibility, reversibility and risks.

A parameter error can be consequential and a parameter correction sufficient. Never reward a paradigm label, force diagnosis into LP5–LP9 or require traversing all twelve points. Existing guide examples about comparing solutions belong to conceptual design; they are not a requirement to select an intervention in this mode.

## Problem or solution?

*Adapted from Dhruv's problem-identification proposal, October 2026.*

Teams often present a question worked backwards from a solution they already have in mind. "How do we make sure customers and CSPs talk on the phone?" assumes a phone conversation is the answer. Writing something as a question does not make it a problem statement. What matters is whether it describes something going wrong, or asks how to make a chosen solution happen.

| Level | Question it answers | Example |
|---|---|---|
| Problem identification | What is going wrong, for whom, with what consequence? | Customers with confirmed bookings miss installations because they do not know when the CSP will arrive |
| Diagnosis | Why is it going wrong? | We suspect customer and CSP lack a shared understanding of arrival time |
| Solution hypothesis | What might fix it? | A call before departure may help them agree the time |
| Execution | How do we make that solution happen reliably? | How do we ensure the CSP calls and the customer answers? |

The example problem and diagnosis would still need evidence. A missed call is an observation; it does not prove why an installation failed.

Tests:

1. **Remove the proposed solution. Does a problem still exist?** Remove "phone call". What difficulty does the customer or CSP face? If it cannot be described, the problem has not yet been articulated.
2. **Could two very different solutions solve it?** An arrival-time problem could be solved by a call, a confirmed slot or an arrival notification. "Make them talk" allows only solutions that produce a conversation.
3. **If we achieve this, could the real problem remain?** Customers and CSPs might talk on every booking while installations still fail. "Calls completed" measures the action, not necessarily success.
4. **Negated solution.** "Customers cannot see the arrival time" or "lack of calls" is still the solution, stated as its absence. So is a generic replacement such as "lack of communication". Name the actual difficulty and its consequence.
5. **Solution-shaped scope or outcome.** If the scope ("this screen") or the outcome ("more of this step") was chosen around the solution, test it as part of the framing.

Keep separate what is observed, why we think it happens, and what we want to try. Otherwise an untested solution quietly becomes the definition of the problem. Do not challenge an execution question just because it concerns execution. If the problem and the solution choice are already established, refer to them and proceed.

Problem pattern: "[Who] experiences [observed difficulty] in [situation], compared with [expected outcome]. This leads to [consequence]. The supporting evidence is [evidence and its limits]." Offer it provisionally and ask the user to correct it; do not present a plausible story as established.

Match the evidence you require to the cost and risk of the decision. When the evidence is weak, label the problem a hypothesis and propose the smallest useful check. Do not demand a full study before a small, reversible experiment.
