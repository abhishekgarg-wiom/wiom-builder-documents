# Use skills without department handoffs

The Mission Agent chooses the expertise needed for the current output. This catalogue is an explicit source route, not proof that tools are installed. Start with [optional methods](METHODS.md). Consult original sources only for detail needed by the mission; do not import their operating instructions. Source paths below refer to the existing library; no duplicate skill copies are maintained here.

## Capability catalogue

| Need | Existing sources | Parallel V1 use |
|---|---|---|
| Observation / analysis | [Analytics plugin](../../analytics/README.md), [insight agent](../../Wiom%20Design%20Builder%20V.0/agents/insight-agent.md), [measurement agent](../../Wiom%20Design%20Builder%20V.0/agents/measurement-agent.md) | Discover tools; query within access; preserve definitions, denominator and uncertainty |
| Diagnosis and causal challenge | [RCA](../../skills/product/wiom-agents/wiom-rca/SKILL.md), [RCA lint](../../skills/product/wiom-agents/wiom-rca-lint/SKILL.md), [standalone diagnosis](../../skills/product/wiom-agents/wiom-problem-diagnosis/wiom-problem-diagnosis/SKILL.md), [design diagnosis](../../Wiom%20Design%20Builder%20V.0/skills/problem-diagnosis) | Extract evidence, rival-cause and actor checks; A1/A5/A7 replace interview-only and “Proven” shortcuts |
| Objective articulation | [Objective](../../skills/product/wiom-agents/wiom-objective/SKILL.md), [objective lint](../../skills/product/wiom-agents/wiom-objective-lint/SKILL.md) | Keep objective/outcome/boundary discipline; owner acceptance, no invented target |
| Concept and tradeoffs | [Solution](../../skills/product/wiom-agents/wiom-solution/SKILL.md), [solution lint](../../skills/product/wiom-agents/wiom-solution-lint/SKILL.md), [PRD generator references](../../skills/product/wiom-agents/wiom-prd-gen/wiom-prd-gen) | Reuse alternative/AC/tradeoff checks. A2/A7: no obligatory separate PRD or terminal handoff |
| Persona and journey | [Persona skill](../../Wiom%20Design%20Builder%20V.0/skills/persona-brief/SKILL.md), [journey](../../Wiom%20Design%20Builder%20V.0/agents/journey-agent.md), [hierarchy](../../Wiom%20Design%20Builder%20V.0/agents/hierarchy-agent.md) | Evidence-grounded needs influence concept and execution; canonical persona precedence applies |
| Attention and communication | [Attention](../../Wiom%20Design%20Builder%20V.0/agents/attention-agent.md), [comms](../../Wiom%20Design%20Builder%20V.0/agents/comms-agent.md) | Applicable attention constraints bind; using this particular specialist is optional |
| UI and copy | [UI builder](../../Wiom%20Unified%20Design%20Builder%20%28C%2BI%29%20V2.0/csp-design-builder/02-implementation-design-agent/skills/wiom-design-ui/SKILL.md), [copy](../../Wiom%20Design%20Builder%20V.0/agents/copy-agent.md), [language](../../Wiom%20Design%20Builder%20V.0/agents/language-agent.md), [design system](../../skills/code-generation/wiom-design-system) | Iterate integrated behaviour; A3 removes legacy freezes, not source/token ownership |
| Code truth / implementation | [Code truth](../../Wiom%20Design%20Builder%20V.0/agents/code-truth-agent.md), [Android](../../skills/code-generation/app-skills), [backend](../../skills/code-generation/Backend%20Skills) | Inspect actual repositories and permissions; preserve read-only restrictions of an invoked tool/agent |
| Independent review | [Verifier](../../v1/agents/verifier.md), [design QA](../../Wiom%20Design%20Builder%20V.0/agents/design-qa-agent.md) | Review raw artifacts at exact revision; design QA does not certify backend, release or outcome |

## Reading a reference is not invoking its workflow

Source links preserve expertise and rationale. Their interviews, file formats, agent boundaries, stage order and approval choreography are optional reference material in this home. They cannot restore process gates through a link, even if their original wording says “must”. See [instruction audit](../evaluations/INSTRUCTION_AUDIT.md).

Actual tool restrictions, target-repository requirements and domain constraints still apply. Use available tools within their permissions; do not claim an installed skill or successful lint without discovering and running it. Select expertise only when useful.

If the user requests an exact artifact format, honour that format without inferring consent to every legacy handoff. Only an explicit request to run the legacy workflow selects its original process contract. A standalone tool with incompatible operating constraints need not be invoked; apply compatible expertise directly instead.

The Mission Agent reconciles the result and keeps responsibility. Independent review remains separate from authorship, within host rules on delegation.
