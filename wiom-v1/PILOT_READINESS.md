# V1 pilot readiness — working tracker

**8 October rollout update:** [problem-definition package](problem-definition/README.md) now supplies the dedicated entry point, mandate, optional methods, review standard and synthetic evaluation cases. Operational setup still needs a supported application, agreed private review location and real-user trial, anchored by Mukul. The historical tracker below describes the broader implementation pilot; full build/release wiring does not block evidence-bounded problem-definition work.

Updated 30 September 2026. This is the single current setup tracker; existing source/conflict registers retain history. No pilot has yet been selected through the starter. “Ready” is scoped to the item, not a claim that the overall agent is production-ready.

## Progress across the five areas

| Area | Current state | Evidence / next dependency |
|---|---|---|
| 1. Redundancy and helper consistency | Ready for use; local validation passed | One active process contract; legacy principle path redirects. Starter creates one record; custom record names work; core + relevant-source locks replace all-library mission locks |
| 2. Short natural-language request | Ready to use | [START.md](START.md): problem, objective, endpoint, special limits. User will submit pilot in this format; shared boundaries are retrieved by the agent |
| 3. Source authority and shared gaps | Specific requests prepared; owner confirmation pending | A01–A06 below. Resolve once at shared source, not separately for every mission. Only affected decisions are gated |
| 4. Code/runtime/data wiring | Partial read-only verification complete | Seven candidate repositories checked: six root trees readable; no app build or deployed-state verification. Current CSP repo/runbook and analytics access still needed |
| 5. Verification and trial | Local helper checks and create/track/resume smoke trial passed; independent/real pilot pending | [Reviewer handoff](evaluations/REVIEW_HANDOFF.md), [wiring evidence](systems/REPOSITORIES.md), actual test results in evaluations/RESULTS.md |

## What Satya needs to do

**S01 — Submit the pilot through [START.md](START.md).** Include the problem and affected user, objective, endpoint and any special limits. Unknown targets are fine. No need to list global/system rules or choose agents. This is the only immediate task-selection input requested from Satya.

If a later tradeoff changes the governing objective or exceeds delegated authority, the agent will bring a concrete decision. No blanket form or repeated approvals are required.

## Team requests: shared authority

Suggested routing is by responsibility, not an assignment of authority to a named person. The team can nominate the right owner. Replies should link the existing source and specify status/version; no need to rewrite it or upload secrets.

| ID | Exact request | Source / evidence for the gap | Needed when | What closes it |
|---|---|---|---|---|
| A01 CSP primitive canon | Which source governs CSP primitives today: March architecture v1.1.5 or September reasoning file? Is the latter an amendment or a reasoning layer? Who owns that decision? | [Organisation register D01/R08](../context/organisation/SOURCES_AND_DECISIONS.md), [CSP OS](../context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md) | Pilot changes CSP structure/state/ownership | Approved source/version, scoped mapping or supersession, owner and date |
| A02 Customer state/primitive canon | Which current document/repo defines customer states, obligations and primitive names? How are unknown/degraded states represented? | Organisation register D02/D03/R09; [Customer OS](../context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md) | Pilot changes customer state, entitlement or attribution | Governing source, applicable contracts, approved treatment and owner |
| A03 Brand/copy authority | Are the writing playbook, glossary and Wiom's Way current for customer, CSP and technician surfaces? Which sections are binding versus examples, and who approves amendments? | [Writing playbook](../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/writing-playbook.md), [glossary](../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/glossary.md), [Wiom's Way](../Wiom%20Design%20Builder%20V.0/agents/wioms-way.md) | Pilot changes user-facing copy/visual tone | Current source/sections, audience scope and owner. Clarify sample refund/safety reassurance: it must never imply unverified money state |
| A04 Attention/escalation parameters | Confirm current attention version/amendments, ratified escalation sections and authoritative parameter/config owner. Which draft numbers must not be used? | [UAF](../Wiom%20Design%20Builder%20V.0/doctrines/Unified_Attention_Framework_v1_5.md), [escalation draft](../Wiom%20Design%20Builder%20V.0/doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md), ratification capture | Pilot changes reminders, queues, call actions or escalation | Applicable approved source and actual parameter namespace/version; don't paste credentials |
| A05 Architecture/platform policy | Confirm the governing backend-rendering contracts and where current build/security/platform requirements live. Are technical skill version pins current or historical examples? | [Architecture](../skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md), [backend skill](../skills/code-generation/Backend%20Skills/architecture/SKILL.md) | Relevant implementation | Current repo instructions/contracts and named technical owner; no general exemption from safety rules |
| A06 Customer promise/serviceability | Which source governs serviceability promises and degraded/no-promise behaviour? Is the older neighbour-based experiment superseded? | Organisation register D05/R20 | Only if pilot touches promise/serviceability | Explicit governing source and decision; no inferred bypass |

Other historical conflicts remain in the organisation register. We will ask about them only if the actual pilot depends on them. Source-family classification is not a claim that all rules are fully ratified.

## Team requests: access and execution

| ID | Exact request | What is already checked | What closes it |
|---|---|---|---|
| W01 Current code | Confirm pilot lead app/backend repos and working branches. For CSP, is it wiom-csp-app-apr09 or CspApp, or another repo? Which associated services own the changed behaviour? | Candidate repositories and root trees are readable; see system map | Canonical repo/branch pointers and owner. Agent then clones only relevant repos and reads their instructions/contracts |
| W02 Run/test environment | Provide the existing setup/runbook, staging target, synthetic test account/data route and expected build/test commands. Explain any required VPN/device/emulator/container setup | Python, Node, Java 21 and ADB run locally; Docker/emulator not on PATH, no target app run | Agent executes relevant build/test and inspects the running flow. Share access through normal secure channels |
| W03 Analytics | Provide the metric/dashboard definition and connect Wiom Analytics + Metabase in the pilot environment, or an approved equivalent query/export route | Analytics plugin requires semantic layer + Metabase DB 113; tools not exposed in this session | One permitted read-only query/export with provenance, cohort/denominator/time window; never a copied secret |
| W04 Independent review | Nominate a qualified reviewer or provide an independently operated agent session; confirm where the review package and findings go | Review contract and packet prepared; no independent review performed | Reviewer can inspect raw brief/source/diff/tests at exact revision and return evidence-backed verdict |
| W05 Release and follow-up | Only for release endpoint: confirm environment, authorised actor, exposure limit, stop/rollback runbook, measurement window and follow-up owner/mechanism | Nothing deployed or authorised by this setup | Recorded mandate plus exercised deployment/rollback/observation route appropriate to risk |

## Smallest useful team reply

For the selected pilot, reply with: canonical app/backend repo + branch; run/test guide; metric/data route; reviewer; and governing source/owner for only the affected A-items. Existing links are enough. Do not send every workflow, restate Wiom's philosophy or provision all production access.

## Definition of pilot-ready

Accepted request + relevant sources/authority + actual code/runtime/data dependencies needed for the endpoint + independent review route. A shared gap blocks only the dependent commitment. Local toolkit tests alone do not establish this state.

## Validation recorded this pass

15 helper tests passed, covering flexible records, safe creation, source selection, drift/deletion, schema-1 compatibility and refusal to silently reset malformed locks. Existing 31-test V1 suite, 43-source doctor and starter JavaScript tests also passed. A CLI smoke run created one record, added one relevant source, renamed the record and resumed with zero source drift. Its lock contained 14 shared-core sources plus one selected source, not all 376 former sources.

Prior synthetic behaviour-fixture assertions were rerun; they are not a new independent agent evaluation. No app was built/deployed and no real business metric was queried. A03/W01–W04 replies and the selected pilot determine subsequent work, not additional folder design.

Validation handoff: Mukul is asked to execute [the case guide](problem-definition/VALIDATION.md), confirm application/access/review routing and arrange a fresh-user trial. Case definitions are ready. A machine-graded comparison of the October 2026 redesign (Proof section, sizing, fixed brief format) is recorded in [results](evaluations/RESULTS.md); human-graded behavioural results remain pending.
