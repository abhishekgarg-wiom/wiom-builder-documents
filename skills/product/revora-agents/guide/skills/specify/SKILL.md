---
name: specify
description: Writes the PRD from the approved concept to the contract 13 standard, drafting behaviour from code facts and having the owner confirm product choices in plain words. Use when started with Next guide:specify after Gate 1 said go, or when the owner answers the behaviour questions specify asked.
---

# Specify

Output: `prd-vN.md` (format `formats/prd.md`), last line `Next: none`. In the same run, `design-brief` writes `design-brief-vN.md` (same N, `Next: none`). The run state ends `Next: review:prd`.

Steps in `## Steps run`, in order: `read-inputs`, `stories-requirements`, `acceptance-criteria`, `flows-states`, `edge-cases`, `values-terms`, `nonfunctional`, `scope-bound`, `standard-walk`, `check`.

The PRD says why and what, never how to build. It cites no code: no repo paths, file names, field names or endpoints, and no CF IDs except in the `## Review answers` Evidence column. Code facts travel beside it.

**Two phases.** Phase 1 drafts everything and lists the product choices only the owner can make. If there are any, ask them in one Linear comment through `post-to-linear` (kind `owner-questions`), set Stage `prd`, `Waiting on: owner — specify: <OI IDs>`, run state `Next: wait`. Phase 2 (the owner's reply, `guide:input` at Stage `prd`) writes the PRD. If there are no such choices, run both phases in one run.

## 1. Read inputs (`read-inputs`)

1. The approved concept (the version Gate 1 approved), the gate-1 file, both concept-stage reviews, code facts, run state.
2. List every point of the approved concept: problem, measures, first slice, chosen rung, check metrics, side effects. Each must map to a US or R.
3. List every gate decision, owner answer and override. Each decision that changes behaviour must land in an R or AC (contract 13), not only in the decisions log.
4. Read the workflow `00-core.md`, `HANDOFFS.md`, `SHARED-RECORDS.md` and `10-Wiom-Systems-Thinking.md` when the slice crosses workflows or actors.
5. If the code facts lack a fact you need (today's behaviour, a caller, an old app version), run `read-code` for a new code facts version first.

Evidence: the files read and the concept-point list.

## 2. Stories and requirements (`stories-requirements`)

1. US rows: `| ID | As a | I want | So that |`, a named user (CSP, customer, a Wiom team).
2. R rows: `| ID | Requirement | User story |`. Each R: one meaning, testable, numbers and units, names its US. No vague word ("fast", "smooth", "etc.", "as needed", "soon") without a number.
3. Every US has an R. Every concept point maps to a US or R.

Evidence: US and R IDs.

## 3. Acceptance criteria (`acceptance-criteria`)

Draft them yourself from the code facts and the concept. `| ID | Requirement | Kind | Given | When | Then |`.
- Every R has at least one AC. Each AC: a starting state, one action, one observable result, with exact values, states, messages and times. One behaviour each.
- Each business rule: one `rule held` and one `rule broken`.
- Each limit: one `at limit` and one `past limit`.
- Each failure path: a `failure` AC. Each flow branch: a `branch` AC.
- No AC asks for behaviour no story or requirement states. None contradicts an R, a rule, a flow, a decision or the OS.

Where the code facts and the concept settle the behaviour, write it. Where it is a product choice (what the customer sees when it fails, which wins when two things happen at once, who may do it), propose a default with its options and add it to the owner questions. A default not yet confirmed is marked `[OIn]` (Kind `guess`, For `owner`).

Evidence: AC IDs, with the count per Kind.

## 4. Flows and states (`flows-states`)

1. Flows, Mermaid only: required when a flow has 3 or more steps, a branch, more than one actor or system, a status change, a timer or retry, or data moving between systems. FL rows `| ID | Flow | Actors | Trigger | End states |`, each with a ```mermaid block below the table.
2. Every step, actor, branch and number in a diagram matches the text. Every path, failures included, ends in a named end state. Show timeout, failure, duplicate, offline and partner-down paths where they can happen.
3. If no flow meets the trigger: `None needed: <reason>` and an empty FL table.
4. States: when any status changes, a Mermaid `stateDiagram-v2` and a transitions table; every change has a trigger; every timer has a start and an end. Otherwise `No status changes.`

Evidence: FL IDs and the state diagram.

## 5. Edge cases (`edge-cases`)

For each R, one row per case that can happen, `| Case | Requirement | What happens | AC |`: errors, retries and reruns after a partial failure (checked against code), timeouts, offline (fresh and with saved data), two actions at once, the same action twice, payment failure and refund, partner outage, a service or data source this depends on being down or slow, empty, first-time and at-limit states, one person holding two roles, who may not do it, old app versions (from code facts callers), what must never happen. Each row names an AC; add the AC if missing. A case that cannot happen gets a row saying why, with evidence.

Evidence: `## Edge cases and failure behaviour`.

## 6. Values and terms (`values-terms`)

One V table: every value, limit, status and term with unit and meaning. Each appears with the same value everywhere in the PRD. Exact terms from the two terminology files; define every code or short form.

Evidence: V IDs, and a pass over the PRD for mismatched values.

## 7. Surfaces, dependencies, data, rollout (`nonfunctional`)

1. `### Affected surfaces`: SF rows for every surface the change touches (backend, customer app, partner app, web, router firmware, CSP, data, billing, support), what changes, and the behaviour on old app and firmware versions still in use (from code facts).
2. `### Dependencies`: DP rows for every team, partner and outside service, each with an owner.
3. `## Data and reporting`: new or changed data, events and reports, and what happens to existing records, in product words. `None.` if none.
4. `## Rollout and non-functional needs`: who gets it first and how it widens; then one row each for scale, response time, security, personal data, audit, monitoring, feature flag, rollback, with a target or `does not apply: <reason>`.
5. `## Engineering questions`: EQ rows for how-to-build questions. `Decide before build` is `yes` or `no`; a `yes` names who decides and by when. Never put these to the owner. They never block.
6. `## Decisions log`: D rows for every decision: who, why, options rejected.

Evidence: SF, DP and EQ IDs.

## 8. Scope bound (`scope-bound`)

1. Copy `**First slice:**`, `**Out of scope:**`, `**Later:**` from the approved concept.
2. Check every US, R and AC against the first slice. **Nothing past the approved slice** (contract 9). If the owner asks for more, or the behaviour needs more, do not add it: tell the owner it goes back to Gate 1, write a new concept version holding the addition (`concept` skill), and end that run's run state `Next: review:concept`, with no PRD (contract 3).
3. Carry the options ladder, risk table, side effects, tradeoffs and check metrics (the guardrails) from the concept; update numbers only by re-running their queries.

Evidence: `every R within first slice` or the concept version written instead.

## 9. Owner questions (phase 1) and the PRD (phase 2)

Owner questions: plain words, one product choice each, with the options and what each means for them. No technical question. If the owner answers a question about the system, check it against the code facts; the code fact wins and you tell them so.

Phase 2: write the answers into R and AC, set their open items `confirmed` or `corrected`. Copy every run-state override into `### Overrides` and every open item that concerns the PRD into `### Open items`.

`**Status:**` is `Ready for gate 2` only when no open item of Kind `guess` or `question` is For `owner`; otherwise `Draft`.

## 10. Standard walk (`standard-walk`)

Before review, walk contract 13 item by item against the draft and fix each gap now. Write one line per item in the step evidence (`ok` or what you fixed). At least:
1. **Story promises kept:** each US's "so that" is fully delivered by its R rows; no R narrower or wider than its story.
2. **Must, never, only, always, at most:** every such statement anywhere in the PRD (rules, flows, notes, values) has its own AC.
3. **R vs AC scope:** each AC stays inside its R and contradicts no R, state table or decision; each AC is testable with exact values.
4. **Terms:** each V term is used in every AC with the meaning the V table gives, no wider.
5. **User actions:** every tap or action names what it opens or where it leads.
6. **Boundaries:** which window, day or record an item belongs to; what "current" and "previous" mean; what an empty or earlier window shows; whether a closed record can still change (matches the state table).
7. **Diagrams vs AC:** every branch and failure path in each diagram has an AC with the same outcome, including reruns after partial failure.
8. **Edge-case list** (step 5) complete, including dependency down or slow and one person in two roles.
9. **Decisions land in R or AC;** every concept point maps to a US or R.

Evidence: the walk lines.

## 11. Close (`check`)

1. Header (contract 6): `doc: prd`, `agent: guide 2.1`. Then `# PRD: <idea title>`, `**Status:**`, `**Approved concept:** concept-vN.md`, `**Side:**`, `**Risk:**`. Sections in format order. `## Review answers` header only in v1.
2. `## Steps run`, `## Files read`, last line `Next: none`.
3. Run `check_output.py prd prd-vN.md --agent guide` (add `--prev-review` above v1). Fix until exit 0.
4. Run `design-brief`. Then run state: Stage `prd-review`, `Latest:` PRD vN and design brief vN, `Waiting on: none — reviews running`, last line `Next: review:prd`.
