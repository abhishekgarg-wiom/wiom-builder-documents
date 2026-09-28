# One mission, continuous execution

V1 starts with a human-accepted problem. It does not autonomously choose company priorities.
The Mission Agent may inspect evidence, challenge a contradicted premise and return a focused
diagnosis question while continuing independent work. It must not silently redefine the outcome.

## Input and working memory

Accept ordinary language. The agent fills `mission.md`: governing objective and desired outcome separately; evidence and hypotheses;
customer job and relevant executor job; baseline/target/evaluation window; guardrails; scope;
endpoint; authority; source versions; code roots and known gaps. Unknown is a valid initial value.
Read before asking. A target is an owner choice; an agent may propose it but never claim it was agreed.
Record a clear problem, objective, desired outcome, success measure and boundary values before
committing dependent implementation. Link each material boundary to its source, owner, limit
(categorical or numeric as appropriate) and breach response. Unknowns permit exploration, not
fabricated acceptance. Local metric improvement at the expense of the governing objective fails
review. No retrospective objective change to rescue a failed result.

Maintain only three main records: `mission.md`, `design.md`, `verification.md`.
`evidence.json` is the small machine-readable status/evidence ledger used by the helper.
`context-lock.json` records source hashes. Neither replaces readable reasoning or tests.
Add large prototype/spec files only when useful. Record meaningful decisions and interventions,
not every thought or tool call. On resume, read these records, inspect code changes and context
drift, and revalidate only affected decisions/checks. A failed resume check does not require
restarting the mission from scratch.

## Authority

Routine read-only investigation, local design/code edits and tests are within a requested build
scope. Specialist use does not require owner approval. Actual environment/repository permissions
still apply. Never treat the toolkit as authorization to send communications or touch production.

Business-risk actions require their own recorded mandate: customer money, rights, CSP economics,
OS truth ownership, core infrastructure, irreversible state, public communication or scope expansion.
A low-risk reversible release can proceed if its environment, scope, rollout limits and rollback
authority are explicitly delegated. Otherwise prepare a reviewable release and request the missing
decision once. Do not add mandatory human approvals for every screen, copy key or stage.

## Execution loop

### Understand and explore

Load foundation and relevant sources. Inspect actual workflow/code/config before claiming reuse
or absence. Trace customer outcome to the immediate user job; identify emotional/social needs
only where grounded and material. Map affected neighbouring workflows and shared resources.

For recurring system problems or system-building choices, load `context/01-solution-context/10-Wiom-Systems-Thinking.md`.
Use relevant Meadows leverage points to explain the causal mechanism and compare objective
contribution, evidence, cost and risk. Do not rank options by leverage-point number.
A local outcome that compromises the governing objective fails the concept review.

Compare distinct mechanisms when the problem warrants them: remove work, configure existing
capability, improve workflow, automate, or create a new capability. Avoid a fixed option quota.
An already constrained small fix does not need three artificial alternatives. Use the existing
Solution Agent's method as a reasoning capability; its legacy stop-after-spec restriction does
not end a V1 implementation mission. Apply boundaries before polishing.

Recommend, state uncertainty and choose within delegated authority. Prototype to resolve a
specific uncertainty, not as an automatic ceremony. Bring the owner a concrete recommendation
only when the trade-off exceeds authority. Independent concept review checks foundation fit,
alternatives, kill conditions and architecture; reviewer defects return to the agent for repair.

### Design and implement

Read IMPLEMENTATION.md. Design a complete behaviour: entries, states, actions, success, failure,
recovery, copy, accessibility, data ownership and contracts. Realistic copy can expose a flawed
concept early. Use existing components and refine interaction/copy/layout together.

Build in actual code repositories, not this library. Backend schema/config first where sufficient;
new renderer capability only when needed. Cross-repo changes share one mission and contract.
Inspect the running result, not only screenshots/specs. Iterate from implementation discoveries.
Material changes reopen affected concept or verification decisions, not every unrelated artifact.

### Verify, deliver and learn

Use VERIFICATION.md. Review the implementation at a concrete revision and run relevant tests.
Release only within recorded authority. Log deployed revision, exposure, rollback route and
measurement window. Observe outcomes with their denominator and baseline; if evidence has not
matured, report “released, measurement pending,” never “successful.” Future observation requires
an actual scheduled mechanism or named human owner; do not promise background monitoring by prose.

## Endpoints

| Requested endpoint | Complete when |
|---|---|
| Concept | Recommended mechanism, meaningful alternatives, dependencies, boundary/impact review and unresolved uncertainties are explicit |
| Design | Concept plus buildable behaviour, contracts, real copy, applicable states and prototype/inspection evidence or reasoned N/A |
| Implementation | Design plus actual code/config changes, relevant passing tests, running-experience/contract evidence and independent review of the changed revision; mocks clearly separated |
| Release | Verified implementation plus actual authorized deployment and evaluated outcome evidence; inconclusive is a valid evaluated result with next decision |

Completion is relative to requested endpoint, never a claim of business success by default.
Every endpoint carries a verification verdict and residual limitations. No independent reviewer
available → self-review may help progress, but status remains review pending, not independently passed.

## Specialist adapters: reuse expertise without reviving handoffs

| Existing capability | V1 use and process adjustment |
|---|---|
| Product solution method | Compare mechanisms, evidence and trade-offs. Its suite's terminal handoff is replaced by continuous V1 execution. |
| Persona brief | Load canonical person/moment; cite evidence and assumptions. Do not require human ratification of every harmless assumption. |
| Journey / hierarchy / UI / motion / copy | Consult only needed expertise. Allow iteration and provisional wording. Mission Agent can reconcile and edit the integrated design; record substantive rationale. |
| Attention / comms | Required for attention changes; include current cross-workflow occupancy, actual message inventory and suppression. Domain rules still bind. |
| Code truth / insight / measurement | Read-only evidence and measurement design, not fabricated access or metrics. Observation is not proof of causality. |
| Design QA / values | Useful design checks. They do not by themselves certify integrated code, deployment or business success. |
| Design-system steward | Existing token/component amendment ownership remains. Propose additions; do not silently modify vendored canon. |

For V1, do not load V.0 RUN_PROMPT or design-run as orchestration. When a specialist's original
file is consulted, explicitly apply this adapter: exclusive file ownership, immutable stage
artifacts, nine-stage order, per-key synchronous judgment gates and blanket human spec locks
are legacy procedure, not V1 obligations. Existing product restrictions, truthful copy,
company-wide vocabulary and source amendment rights are preserved. Unresolved substantive
conflicts go to the boundary owner; routine implementation decisions belong to the Mission Agent.

## Learning

Log a human-created/materially rewritten artifact, decision override, supplied missing reasoning
or direct fix as an intervention. Record why, whether seen before and proposed capability repair.
Record authorized risk approvals separately from capability failures. Measure intervention effort
and repeat causes with quality, never reward lower intervention alone. Classify misses using
primary and contributing causes: wrong problem, wrong solution, bad execution, reasonable hypothesis
disproved. Compare to a human baseline gathered in parallel before formal pilot evaluation.
First-cohort thresholds are an owner decision; do not manufacture them. Narrow autonomy if humans
still create most important work. Promote only with evidence of maintained quality and less effort.
