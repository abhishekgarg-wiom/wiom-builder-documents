# Start Wiom agent missions: owner checklist

You do not need to write a new PRD, rebuild the context or fill every field before trying a concept. **First send the five items below.** The longer checklist is for the person helping connect and verify the system.

## Contents

- [Send these first](#send-these-first)
- [What is already available](#what-is-already-available)
- [Before committing to implementation](#before-committing-to-implementation)
- [Before release and measurement](#before-release-and-measurement)
- [Complete the company context](#complete-the-company-context)
- [Sources already found](#sources-already-found)
- [Later V2 and V3 readiness](#later-v2-and-v3-readiness)
- [What the agent does for you](#what-the-agent-does-for-you)

## Send these first

1. **One real problem:** what is going wrong, for whom, the outcome to improve, and who can accept the problem. Include an existing dashboard or evidence link if available.
2. **Actual code locations:** relevant app and backend repository URLs or local folders, plus the person who can provide access. Indicate what is deployed if known.
3. **Current rules index:** the approved CSP/customer OS, parameter registry, architecture and amendments—or the person who knows which versions govern. Especially resolve the two CSP primitive lists below.
4. **A safe place to run and inspect:** existing development/test environment instructions, appropriate test accounts/data and required tool access. Use the normal access process; do not paste passwords or production keys into the brief.
5. **Owners and authority:** outcome owner, domain/architecture owner, independent reviewer, and what the agent may build or release. Existing delegated authority can be reused; no new approval ceremony is required.

Copy this and answer only what you know:

```text
Problem and affected customer:
Governing objective:
Desired outcome / existing metric or evidence link:
Boundary values or source:
Problem owner:
App and backend repos/folders:
Current approved OS/architecture/parameter links or owner:
Test setup link or owner:
Independent reviewer:
Requested endpoint: explore / design / build / release and learn
Authority already granted and any special limits:
```

For each source, the useful answer is **link/location + owner + version/effective date + approved/draft/unknown**. “Ask this person” is a valid gap response. The agent should extract details from the source, not make you retype them.

## What is already available

| Item | Status on 25 September 2026 | Remaining need |
|---|---|---|
| Shared vision, PayG, model, tradeoffs and working methods | Synthesised in [WIOM_ORG_CONTEXT.md](WIOM_ORG_CONTEXT.md) from repository, selected chats and Drive sources | Confirm current company targets and resolve listed conflicts |
| CSP primitives | Both March structural canon and September reasoning list identified | Confirm governing version; P5/P7/P11 and F/E/S codes differ |
| CSP and customer personas | Repository personas read; customer acquisition framing supplemented | Current field evidence, particularly post-install customer and technician/admin contexts |
| Customer/CSP OS reasoning | Available, scoped and source-linked | Current detailed specifications, amendments and deployed contracts |
| CSP/customer app rationale | Both source philosophies inspected; CSP snapshot bundled | Confirm current version and real implementation |
| Attention and escalation | Bundled doctrine and partial ratification context available | Current trigger/channel inventory, implemented controls and approved timing |
| V1 workflow and capabilities | Mission skill, specialist routing, evidence helper, independent verification contract | Real connected tools/code/data and representative end-to-end pilot |
| Actual app/backend code and current IA | **Not connected/verified** | Repo access; agent derives IA and capability inventory |
| Production outcome or all-project chat coverage | **Not established** | First measured mission; additional authoritative decisions by exact source link |

## Before committing to implementation

Only items relevant to the mission must be resolved. An unavailable unrelated OS should not block the entire pilot.

- [ ] **Accepted problem and causal evidence.** Name the owner accepting the V1 problem. Separate observations from diagnosis. Record what would disprove it; if evidence contradicts it, return the decision rather than build around a false premise.
- [ ] **Metric contract and baseline.** Link the exact metric/query/dashboard, numerator/denominator, cohort, geography and window. Record a meaningful target and guardrails. If missing, instrument or measure before claiming an accepted quantitative mission.
- [ ] **Current CSP structural canon.** Resolve March versus September primitive/constraint meaning. Confirm whether replacement, growth, territory and enforcement differences are amendments or distinct scopes.
- [ ] **Affected customer/CSP OS authority.** Link approved state machines, obligations, transition/event contracts and amendment log. Include one fact/one writer, proof, contested/unknown/degraded handling and cross-OS consumption where relevant.
- [ ] **Live parameter authority.** Point to current approved prices, offers, grace periods, liabilities, payout/settlement rules, eligibility, caps and clocks needed by the mission. Do not copy all values into the shared foundation.
- [ ] **Actual repositories and deployment mapping.** Customer/CSP/technician client as applicable; renderer/schema/backend/domain service; shared UI; allocation/promise; messaging; config/flags; analytics. Supply locations and current deployed revision if known. The agent maps the dependencies.
- [ ] **Architecture contract.** Confirm authoritative architecture, API/schema version, compatibility expectations, event ownership and any migration underway. Identify client business logic that contradicts intended backend ownership rather than assuming migration is complete.
- [ ] **Existing IA and design system.** Give code and any maintained design source. The agent inventories navigation, task surfaces, components, role differences and language patterns. Screenshots or Figma alone cannot establish current behaviour.
- [ ] **Shared attention and channel behaviour.** Access to existing push, SMS, WhatsApp, in-app, support and call/task rules as relevant. Determine duplicate suppression, priority, resolution, stale messages and escalation owners. Confirm which UAF/escalation provisions are approved and implemented.
- [ ] **Run instructions and representative test cases.** Build/test commands, dependencies, CI, development environment and sample roles/states; weak-network/offline and supported device/language requirements where relevant. Existing instructions are enough—agent should repair setup problems it can resolve.
- [ ] **Known regressions and adjacent journeys.** Link current bug list/incidents, prior decisions, high-value tests and shared consumers. Include money, service restoration, install, pause/return/exit or asset flows only where affected.
- [ ] **Evidence access.** Appropriate read access to operational events, API traces, research and representative support/field cases. Prefer the minimum necessary scoped or de-identified data. Document gaps between logged action and real-world completion.
- [ ] **Decision rights and reviewer.** Name domain/architecture escalation owner and an independent reviewer with access to the evidence. A second agent can review if truly separate and suitably equipped; a self-written PASS is insufficient.

## Before release and measurement

- [ ] **Reviewable implementation.** Actual code/contract/config changes, meaningful tests, runtime evidence and cross-flow review. Link the independent verdict and unresolved limitations.
- [ ] **Release mandate.** Record the permitted environment, cohort, rollout scope, money/customer/CSP risk limits and deployment owner. Broad authorisation can cover repeated low-risk steps; changes beyond it need a concrete decision.
- [ ] **Stop and rollback.** Define threshold, observation window, responsible actor and action for each material guardrail. Verify rollback/disable and relevant migration recovery; do not merely write “rollback available.”
- [ ] **Measurement plan.** Actual telemetry, denominator/cohort checks, comparison method where useful, evaluation date/window and who will inspect results. A future date in a document does not schedule monitoring.
- [ ] **Operational handover.** Necessary support/field communication, exception routing and incident ownership. Sending messages requires the appropriate authorisation; preparation can proceed beforehand.
- [ ] **Outcome and learning record.** Classify wrong problem, wrong solution, bad execution or sound hypothesis disproved; record contributing causes, interventions and repairs to capability.

## Complete the company context

These items improve the shared foundation. They are not all prerequisites for a bounded first mission.

- [ ] **Current goals and strategic horizon:** approved vision/annual or quarterly outcomes, unit-economic constraints, investment limits and explicit non-goals. Confirm whether the recorded 2030 ambition remains current.
- [ ] **Brand execution sources:** current brand/voice guidelines, approved expressions of “Don't settle” and examples across audiences. The owner has already clarified the fair-world belief and information-sachet strategy; no reconfirmation of that belief is needed. Guidelines should help agents express it faithfully.
- [ ] **Current customer reality:** research across adoption, first usable experience, service failure, repeat restoration, pause, recharge, return and exit; language/accessibility/device constraints; what is observed versus hypothesised.
- [ ] **CSP reality and viability:** current economics versus actual alternatives; role boundaries; evidence of predictability, dignity and workload; technician/admin coverage. Do not infer these from an owner persona alone.
- [ ] **Canonical customer primitive/ownership map:** final approved taxonomy, if any; authoritative customer state, service state, intent, obligations, identity and history. Confirm which earlier B2I/architecture proposals survived.
- [ ] **Current geo and promise model:** atom/zone versions, address serviceability, demand/supply maturity definitions, CSP-zone caps, threshold authority, and current production adoption.
- [ ] **Competitive and economic evidence:** current evidence supporting the internal competitive thesis, contribution model and utilisation/operating leverage. Historical presentations are not current verified facts.
- [ ] **Source and context ownership:** owner for company context, each domain and parameter registry; correction/version process; notification of changes to affected agents and missions.
- [ ] **Additional key chats and project files:** exact links to later decisions in Design, Epic, CSP, Customer or other projects. Current synthesis is selective; linked decisions or scoped exports are more useful than undirected account-wide history.
- [ ] **Human baseline and pilot cohort:** comparable 10–15 initiatives where recoverable, baseline owner, initial missions and the charter's promotion-threshold decision point. A missing programme baseline need not delay initial evidence collection, but must be resolved before formal cohort evaluation.

## Sources already found

You do **not** need to recreate these. Confirm the current governing versions or point to their replacements. The following detailed OS items were discovered by metadata; their contents have **not** been audited in this context build. Titles and version labels do not certify currency.

| Domain | Candidate source |
|---|---|
| Master OS index | [Master OS document](https://docs.google.com/document/d/1mRFpql-g_tmuLHeGVQ4Z85oxLfiggLAif7QxpBphHXk/edit) |
| Demand & Allocation | [v1.2 candidate](https://drive.google.com/file/d/1GC70I3TPpUl7TaBx4I6Pya7c7AYSx7YJ/view) |
| Capacity & Coverage | [v1.1 candidate](https://drive.google.com/file/d/1Dfi3iURHrW0aTh64C_bXw2OVjmS04F5a/view) |
| Connection Lifecycle | [v1.1 candidate](https://drive.google.com/file/d/1VkQNhSsg1ALQi-cohOuwY_dzR2MaQdrt/view) |
| Visibility | [v1.1 candidate](https://drive.google.com/file/d/1XdlFYrqLgCXNvSem0rpLTBst0okXI9WN/view) |
| Quality | [v1.6 candidate](https://drive.google.com/file/d/1P9r228AsAA8Bhm_KTTZPooFO555U-JEl/view) |
| Enforcement & FPV | [v1.4 candidate](https://drive.google.com/file/d/1W2OezwSjCjWIBKLV5mxcEGzpPg-fSt5V/view) |
| Compensation | [v1.5 candidate](https://drive.google.com/file/d/1LVUTkxD3VKdjUvgq3j1aCsLmV_cV2Haw/view) |
| Payment & Settlement | [v1.4 candidate](https://drive.google.com/file/d/1LcHgqwKPtVm_FFP_c-5ZRlj4lFgJ8wWW/view) |
| Asset Custody | [v1.3 candidate](https://drive.google.com/file/d/1nPmIl79yX_UPjobaIynicisd--JlYdGM/view) |
| Exit | [v1.6 candidate](https://drive.google.com/file/d/1zm9OYZEwV2fkeUTfOIMUAAE-vonOVNJb/view) |
| Customer state | [v1.1 candidate](https://docs.google.com/document/d/1DN58EAxPeQy8uhFW8QmWOF6uVu4b5n7m7aYhxiW0YU4/edit) |
| Customer stock/flow | [v1.2 candidate](https://drive.google.com/file/d/1bjUwTnBzPDQtTA8q9FS6XL0-gK5x7OYP/view) |
| Customer ownership | [Owner one-pagers](https://docs.google.com/document/d/1TJjZA665KEfq9QmkCYhHfaPQjTRAvyvQ2unAT2YJvfI/edit) |
| Escalation | [July doctrine candidate](https://docs.google.com/document/d/1QQqvljEHbsdiHul3mJ2t9bfSDaMZnGPiqGYyfMA1wyc/edit) |

The [source register](SOURCES_AND_DECISIONS.md) separately identifies documents actually inspected, including both app philosophies, architecture, diagnosis template, geo proposal and Agentic Wiom V1 charter.

## Later V2 and V3 readiness

- [ ] **V2:** representative diagnostic cases, accessible ground truth, tests of causal alternatives, calibration/error criteria, independent review and delegated authority to accept diagnoses. V1 evidence should justify the expanded surface.
- [ ] **V3:** current company objectives, portfolio/resource limits, tradeoff rules, opportunity-cost evidence, prioritisation evaluations and explicit investment/risk decision rights. Do not infer these from generic autonomy instructions.
- [ ] **Both:** demonstrated quality/outcome versus baseline, lower human effort, fewer repeat interventions, monitored failure modes and a way to narrow authority when performance falls short.

## What the agent does for you

Once access and governing owners are known, the agent reads the code, derives current IA and workflow/message inventory, maps affected OS contracts, assembles the mission brief, compares concepts, implements in the real repositories, runs appropriate checks, obtains independent verification and reports evidence. It asks you for decisions or unavailable facts—not for work it can perform itself.

The library currently provides one **Wiom Mission** skill, existing specialist capabilities used on demand, and an independent verifier contract. It is not a hosted service with automatic access to all Wiom apps, chats, code or data. The coding agent and connected tools perform the work; the helper creates records and checks evidence consistency.
