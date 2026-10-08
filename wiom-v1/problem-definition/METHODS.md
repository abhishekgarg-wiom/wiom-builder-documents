# Optional investigation methods

Choose a method for the uncertainty it resolves. These are reasoning aids, not executable tools or required steps. Data/code access must actually be available and permitted.

| Method | Useful when | How to use it and avoid misuse |
|---|---|---|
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
