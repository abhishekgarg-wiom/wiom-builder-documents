# Contract: PRD workflow v4

Version 2.1 · 28 Nov 2026 (fixes from evaluation round 1) · The one source of truth for every agent, skill, format and script in this workflow. Where an agent or skill file differs from this file, this file wins. There are no other rule layers.

Contents: 1 Objective · 2 Agents · 3 Flow · 4 Where people meet the agents · 5 Run state · 6 Every output · 7 IDs and open items · 8 Findings · 9 Smallest change first · 10 Size, risk and check metrics · 11 Small-change bar · 12 Strategy check · 13 PRD standard · 14 Evidence · 15 Context files · 16 Formats and the check script · 17 Writing

## 1. Objective

A problem owner with a solution in mind, but no system knowledge, gets a sound idea built correctly. Weak ideas are caught before anyone spends effort on a spec.

The workflow has done its job when:
1. A finished PRD passes engineering's validation first time, with zero Critical or High gaps.
2. OS conflicts on objectives, principles, primitives and rules are raised before Gate 1.
3. A small change reaches the coding agent as a change request it can build without asking a question.

Tracked once live, from Revora and Linear: time from idea to handoff, owner time spent, questions engineering asks after handoff, small changes reverted or moved to the full path. Each question engineering asks after handoff becomes a new seeded defect in the evaluation set.

Everything below serves these three. When a rule here gets in the way of them, say so in the output's open items rather than bend the rule.

## 2. Agents

| Agent | Talks to a person | Reads | Writes |
| --- | --- | --- | --- |
| PRD Guide | Problem owner (Revora chat, then Linear) | Code (via read-code sub-agents), data (Metabase, Wiom Analytics MCP), Repo Finder index, listed context files | code facts, concept, change request, PRD, design brief, gate file, run state; the only agent that writes to Linear |
| PRD Reviewer | No | Code, data, listed context files | One result file per dimension, merged into one review |
| OS Review | No | CSP OS files, customers-os `os-specs/`, the two OS principles files | OS review |

- Agents share no folder. Each handoff passes files. Revora passes the files named in section 3.
- Repo Finder stays a separate agent. The Guide reads its index files directly (section 15); it does not call it.
- Spec Writer is retired. Engineering builds from the PRD; design works from the design brief.
- The Guide resolves most review findings itself, from code facts, data and what the owner already said. It asks the owner only for product choices (section 8).

## 3. Flow

```mermaid
flowchart TD
  A[Owner idea in Revora chat] --> B[Guide: understand, read code, size, options ladder, risk, triage]
  B -->|small| C[Change request]
  B -->|full| D[Concept]
  C --> E[Reviewer change review + OS Review concept stage]
  D --> F[Reviewer concept review + OS Review concept stage]
  E --> G{Guide: open Critical or High it can fix, fewer than 2 fix loops?}
  F --> G
  G -->|yes| H[Guide resolves findings, new version] --> E & F
  G -->|no, small| I[Linear: change request + reviews, code owner signs off] --> J[Coding agent]
  G -->|no, full| K[Linear: Gate 1 post, reviewers group decides]
  K -->|go| L[Guide: PRD + design brief]
  K -->|rework, once| H
  K -->|stop| Z[Closed]
  L --> M[Reviewer PRD review + OS Review PRD stage]
  M --> N{Guide: open Critical or High it can fix, fewer than 2 fix loops?}
  N -->|yes| O[Guide resolves findings, questions to owner as Linear comments] --> M
  N -->|no| P[Linear: Gate 2 post] -->|approved| Q[Engineering gets PRD + code facts; design gets PRD + design brief]
  P -->|changes asked| O
  I -->|changes asked| H
  I -->|switch to full| D
  I -->|stop| Z
```

### Steps and Next values

Every output ends with one line `Next: <value>`. Revora reads it and starts the next step. Only the values below exist.

| Next value | Written by | Revora starts | Files Revora passes |
| --- | --- | --- | --- |
| `guide:start` | Revora | — (the first run: PRD Guide with the owner's first chat message) | the message |
| `review:change` | Guide | PRD Reviewer mode `change-review` AND OS Review stage `change` (concept and PRD checks), at the same time | latest change request, code facts, run state, earlier change reviews and OS reviews |
| `review:concept` | Guide | PRD Reviewer mode `concept-review` AND OS Review stage `concept`, at the same time | latest concept, code facts, run state, earlier concept reviews and OS reviews, latest gate-1 file if any |
| `review:prd` | Guide | PRD Reviewer mode `prd-review` AND OS Review stage `prd`, at the same time | latest PRD, latest design brief, approved concept, latest gate-1 file, code facts, run state, earlier PRD reviews and OS reviews |
| `guide:reviewed` | Reviewer (review file) | Hold it. When the OS review for the same document and version also exists: PRD Guide with `guide:reviewed` | the reviewed document, both reviews and every dimension file, code facts, run state |
| `wait` | Guide | Nothing. On the next message from the owner in chat, or the next comment on the run's Linear issue: PRD Guide with `guide:input` (the Guide's AGENTS.md routes it by the run state's Stage) | the message or comment, run state, the latest version of each document, the latest Reviewer review, OS review and dimension files, code facts |
| `guide:specify` | Guide (gate intake) | PRD Guide with `guide:specify` | approved concept, both latest concept-stage reviews, gate-1 file, code facts, run state |
| `guide:revise` | Guide (gate intake) | PRD Guide with `guide:revise` (Gate 1 rework, Gate 2 changes asked, sign-off changes asked) | the document the gate sent back, its latest reviews, the gate file, code facts, run state |
| `guide:switch-full` | Guide or gate intake | PRD Guide with `guide:switch-full`: writes a concept from the change request, code facts and owner answers | latest change request, its reviews, code facts, run state, gate file if any |
| `approved` | Guide (gate intake) | End the run. PRD + code facts to engineering; PRD + design brief to the design agent | PRD, design brief, code facts |
| `approved-small` | Guide (gate intake) | End the run. Change request + code facts to the coding agent | change request, code facts |
| `closed` | Guide | End the run as stopped | — |
| `none` | any agent | Nothing: this output does not route (another output of the same run does) | — |
| `blocked: <reason>` | any agent, including OS Review (its only allowed Next line) | Pause and show the reason to a person on the Linear issue, or in chat if there is none. Resume at the same step when fixed | — |

The first run starts with `guide:start` and the owner's first message.

Rules:
- OS Review writes no `Next:` line, except `Next: blocked: <reason>` when it cannot finish. The Reviewer's review ends `Next: guide:reviewed`; Revora holds it until the matching OS review exists.
- The Reviewer's change-review verdict `switch-to-full` is binding: the Guide writes `Next: guide:switch-full`.
- A concept-review verdict `stop` skips fix loops: the Guide posts the concept to Gate 1 with the stop recommendation and the owner's view, so people decide early. It tells the owner in chat first, in plain words.
- If the owner keeps a higher rung than a simpler option the Reviewer found, the Guide records the owner's reason and the finding goes to Gate 1 (Who answers `gate`). No further fix loop on it.
- One routing output per run. For the Guide it is always `run-state.md`, which it writes on every run and which ends with the `Next:` line, even when the run wrote no other document (a chat question, a post). Every other Guide output ends `Next: none`. For the Reviewer it is the review file (dimension files end `Next: none`).
- If an agent cannot finish (missing input, a check it cannot pass, a file it cannot read), it hands off nothing and ends with `Next: blocked: <reason>`.

### Loops and caps

Counted from the files in the packet, never from a counter.
- **Fix loops:** at most 2 per document kind (change request, concept, PRD), counted since the latest gate file. Count = Reviewer reviews of that kind dated after the latest gate file, minus 1. At 2: concept and PRD go to their gate with open Critical or High findings as open items (section 7); a change request moves to the full path (`guide:switch-full`).
- **Gate 1 rework:** at most once. Count = gate-1 files with outcome `rework`. A second rework request is recorded as `unclear` and the gate is asked to choose go or stop.
- **Owner questions inside a fix loop:** only blocking findings with Who answers `owner` go to the owner, all in one message. Medium and Low owner findings wait and go to the owner with the next gate post, as open items.
- **Scope added after Gate 1:** the Guide writes a new concept version holding the addition, runs `review:concept`, and re-submits to Gate 1 as a Linear comment. This does not use up the rework.
- No timers and no parking: a run waits as long as people take. Linear shows waiting issues.

### Path switch

The Guide, the Reviewer (verdict `switch-to-full`), the code owner (sign-off outcome `switch to full`) or the fix-loop cap can move a small change to the full path; never the other way after Gate 1. A switch carries the code facts and everything the owner said. When unsure, take the full path.

## 4. Where people meet the agents

| Where | When | What is posted | Who acts |
| --- | --- | --- | --- |
| Revora chat | From the first message until the Gate 1 post (full path) or the sign-off post (small path), review loops included | Guide questions and drafts | Problem owner |
| Linear post 1, full path | Gate 1 | Creates the issue. Concept + Reviewer review + OS review | Reviewers group: go / rework once / stop. Product leader breaks ties |
| Linear comments | Between Gate 1 and Gate 2, and after the small-path post | Guide questions to the owner, product choices only; a Gate 1 re-submission (rework, added scope, or a concept after a switch to full on an existing issue); a Gate 2 re-submission after changes asked; a revised change request after changes asked; asking a gate for a missing answer; a short reply to the owner (an answer, or the gate outcome in plain words) | Problem owner, gate, code owner |
| Linear post 2, full path | Gate 2 | Final PRD + design brief + code facts + engineering questions | Problem owner approves; then engineering and design |
| Linear post, small path | When the change request is ready | Creates the issue. Change request + code facts + reviews | Receiving team's code owner: signs off / changes asked / switch to full / stop; then the coding agent |

Rules:
- Only the Guide's `post-to-linear` skill writes to Linear. It refuses any post not in this table and records each post in the run state's `Linear posts` line.
- The Guide creates the Linear issue at the first Linear post. No issue before that. No other Linear posts, no file attachments outside these posts.
- **OS owner at Gate 1.** When an OS review holds a `CANNOT DETERMINE` on a core part of the idea, or a conflict the owner chose to keep (option B), the Gate 1 post names the OS owner (by role from the OS file, or ask the reviewers group to name one) and asks the question. Gate intake records the OS owner's answer. Gate 1 can say go with the item open (For `OS owner`); the PRD is written while it waits, and only approval waits on it (section 7).
- **Code owner on the small path:** from the repo's `CODEOWNERS`; else the team of the most frequent recent committers to the touched paths; else the post asks the reviewers group to name one.
- Engineering does not join Gate 1. Engineering first sees the PRD at Gate 2 handoff.
- No gate timers. Wait times are watched in Linear.

## 5. Run state

`run-state.md` travels with every handoff. Only the Guide writes it. It holds only what cannot be worked out from the files:

```
# Run state: <idea title>
Stage: <chat | change-review | sign-off | concept-review | gate-1 | prd | prd-review | gate-2 | approved | closed>
Path: <small | full | not decided>
Side: <csp | customer | both | not decided>
Linear issue: <ID or "none">
Linear posts: <list of posts made, e.g. "gate-1 2026-11-28" or "none">
Latest: code facts vN · concept vN · change request vN · PRD vN · design brief vN   (none where it does not exist)
Waiting on: <owner | gate | none> — <what>
```

Then `## Open items` and `## Overrides` tables (section 7), then the run's `Next:` line. Owner answers given in chat are kept as `answered` open items, so the next run has them.

## 6. Every output

Every output except `run-state.md` (section 5) has this header:
```
---
doc: <code-facts | concept | change-request | prd | design-brief | dimension | review | os-review | gate>
idea: <idea title>
version: <N>
agent: <guide | reviewer | os-review> <instructions version>
date: <YYYY-MM-DD>
inputs: <file names used>
---
```

Then the body in its format (section 16), then two sections every output has, then the `Next:` line:

- `## Steps run`: one row per required step for that document (the list is in its format file): `| Step | Done | Evidence |`. Done is `yes` or `no: <reason>`. Evidence names the file, section, query or `repo@SHA:path:line` the step produced. A step with no evidence counts as not run.
- `## Files read`: every context file, OS file and index file read, by repo path. Code and data go in evidence, not here. Every path must be on that agent's list (section 15).

The check script fails the output if a required step is missing, `no` without a reason, or has empty evidence, or if a file read is not on the list.

## 7. IDs and open items

| ID | Meaning | Lives in |
| --- | --- | --- |
| CF1 | Code fact | Code facts |
| E1 | Evidence item | Concept, change request |
| M1 | Success measure | Concept, change request, PRD |
| CM1 | Check metric | Concept, change request, PRD |
| O0–O3 | Option on the ladder (rung number) | Concept, change request |
| US1 | User story | PRD |
| R1 | Requirement | PRD, change request |
| AC1 | Acceptance criterion | PRD, change request |
| SF1 | Affected surface | PRD |
| DP1 | Dependency | PRD |
| FL1 | Flow | PRD |
| V1 | Value, unit or term | PRD |
| D1 | Decision | PRD |
| EQ1 | Engineering question | PRD |
| OI1 | Open item | Any Guide document, run state |
| F1 | Finding | Dimension files, reviews, OS reviews |
| OV1 | Override | Run state, PRD |

**One way to track anything unsettled.** Put `[OIn]` right after the text it concerns, and give it one row in `## Open items`:

`| ID | Kind | Item | For | Status |`
- Kind: `guess` (the Guide supplied it; nobody confirmed it), `question` (needs an answer), `finding` (a review finding carried to a gate).
- For: `owner`, `gate-1`, `gate-2`, `code owner`, `engineering`, `OS owner`, `design`.
- Status: `open`, `confirmed`, `corrected`, `answered`, `accepted as open` (a gate accepted it as open, in writing).

Rules:
- OI IDs are one sequence per run, owned by the run state: a new OI takes the next number after the highest in the run state and every document. The same ID means the same item everywhere.
- Every `[OIn]` in the text has a row; every `open` row's ID appears in the text or is Kind `finding`.
- An empty table is the header row only.
- **Gate 1 post rule:** no `open` row with Kind `guess` and For `owner` on a core product choice (who gets what, what the user sees, money, limits). The Guide asks the owner in chat before posting.
- **Gate 2 entry rule:** no `open` row with Kind `guess` or `question` and For `owner`. Engineering questions live as EQ rows and never block.
- **Approval rule:** the run reaches `approved` or `approved-small` only if every open Critical or High finding (Kind `finding`) has a written `accepted as open` in the gate file from the person its For names. An OS finding needs the OS owner's answer: option A (the idea changed) closes it; option B stays open until the OS file has changed, and the Guide writes `Next: blocked: waiting on OS change: <finding>`. The problem owner can accept product findings, never OS or engineering-safety findings.
- **Overrides:** a gate can override a finding only in writing, with a reason. `| ID | Finding | Overridden by | Reason | Date |`. The Finding column names the finding, e.g. `F3, review-concept-v2`. No agent raises an overridden finding again, in any wording. **Overrides never apply to OS findings**: nothing but an OS change or a changed idea clears them.

## 8. Findings

Every dimension file, review and OS review uses one findings table:

`| ID | Severity | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |`

- **Severity** is engineering's scale: `Critical` (a builder would build the wrong thing on a core path, or a required part is missing), `High` (a builder would have to guess about behaviour, or the idea breaks a strategic tradeoff or an OS rule), `Medium` (missing detail that does not change behaviour on a core path), `Low` (wording, labels). A core path touches money, service state, the CSP, a device, or what the customer sees.
- **Behaviour test** before Critical or High: would a builder guess, or build the wrong thing? If not, cap at Medium.
- **Search before "missing":** quote the closest text and say why it falls short.
- **Check everything:** review every item; do not stop at the first gap.
- **Not applicable needs evidence:** a check marked not applicable says why the case cannot happen, with evidence from code or the document.
- **Merge:** one row per root cause, listing every dimension that found it; Evidence keeps the shortest quote that proves it. Critical only when a builder would build the wrong thing on a core path; otherwise High at most.
- **Pipes in cells:** write `\|` for a literal `|` inside a table cell.
- **Question or fix:** one decision question, as "A or B?" where possible, or what a fix must achieve. A reviewer never rewrites the document.
- **Who answers:** `guide` (answerable from code facts, data or what the owner already said), `owner` (a product choice), `engineering` (how to build), `OS owner`, `gate`.
- **Status:** `open`, `closed` (the next review confirms the fix), `disputed` (the owner disagrees; carried to the gate with the reason), `overridden`.
- **Blocking** = Severity Critical or High and Status `open`. Only blocking findings start a fix loop.
- **OS verdicts when the owner keeps a conflict:** `CONFLICT` until the owner chooses option B; then `NEEDS AMENDMENT`, Who answers `OS owner`, until the OS file changes.
- **Review verdicts.** Concept review: `stop` when the evidence shows the problem is not real or too small to matter, a strategy `breaks` sits at the core of the idea so no change keeps it, or something that exists already solves the whole problem; `rework` when any blocking finding is open; else `go`. Change review: `switch-to-full` when any small-change bar item fails or any risk area is high; `rework` when blocking findings are open; else `small-ok`. PRD review: `rework` when blocking findings are open; else `ready`. Gate 1 humans decide; the verdict is a recommendation.
- **Engineering questions never block.** A finding whose answer is how to build becomes an EQ row in the PRD, not a blocking finding. A finding that leaves an outcome unstated stays a product finding, even if engineering would implement it.

How the Guide handles findings (`resolve-findings`): any option it offers the owner must meet every condition in the latest OS review; answer every `guide` finding itself, with evidence; turn `engineering` findings into EQ rows; ask the owner only `owner` findings, grouped into one message per wake; carry `OS owner` and `gate` findings, and anything disputed, to the next gate as open items. Every blocking finding of the last review gets a row in the next version's `## Review answers`.

## 9. Smallest change first

The overarching rule: **make the minimal change that drives the most impact first, before making a solution larger in scope.**

The Guide places options on a ladder, cheapest first:

| Rung | Option |
| --- | --- |
| O0 | Fix a bug that may be causing the problem. Found from code reading and data (error rates, funnel drops, failed jobs). |
| O1 | Use what already exists: a config value, copy, an existing feature, or an ops change. |
| O2 | A small change inside one existing workflow. |
| O3 | A larger solution. |

- The owner's own solution is placed on the ladder as one of the options.
- Each rung gets one row: `| Rung | Option | Expected effect on M1 | Risk | Why or why not |`. A rung with no workable option says so and why ("searched: …, found none").
- The concept chooses the **lowest rung likely to move the measure most**. Choosing a higher rung needs a reason with evidence for why each lower rung will not work.
- **Scope bound.** The concept names the first slice (the smallest thing that moves the measure), `Out of scope`, and `Later` (parked ideas). The PRD cannot add scope past the approved slice; a needed addition goes back to Gate 1 as a re-submission (section 3).

## 10. Size, risk and check metrics

**Size** (in the concept and change request):
- How many users or CSPs are affected, the expected gain on M1, and the source of each number: a query (Metabase question ID or the SQL/metric call, and run date) or `owner: <what they said>, not checked`.
- Weak or unsourced sizing is a Medium finding, not a stop.

**Risk** (never "effort"): `low`, `medium` or `high`, rated from code facts on three things, each with a reason:
- **Scope:** services, screens, states and data touched.
- **Impact area:** money, device custody, entitlement, legal meaning, how many users reached.
- **Undo:** a config flag, a value revert, a contained code path, or hard to undo.
Overall risk is the highest of the three.

**Check metrics** (CM rows, under `### Check metrics`): what could get worse because of this change, each with a query and a current baseline: `| ID | Metric | Why it could move | Query | Baseline | Alarm level |`. In the PRD these are the guardrails.

**Side effects and tradeoffs:** who or what else is affected (from the callers in code facts), and what we give up.

## 11. Small-change bar

All must hold, each backed by searches in the code facts (queries run, every hit classified, other repos checked):
1. Changes behaviour inside one existing workflow, in services it already uses.
2. No new state, entity, data field, table, event, service, integration or screen flow.
3. No change to money, device custody, entitlement, legal meaning, or any OS-owned rule.
4. Every caller and consumer listed: config read by several services, events, analytics and metrics, old app versions.
5. Behaviour fits in acceptance criteria with no open question.
6. A named rollback (config flag, value revert, contained code path).
7. Worth doing: a three-line why, one line on simpler options, risk, and check metrics.

When unsure, take the full path. The Reviewer's `small-change-bar` dimension re-derives callers itself; it does not trust the Guide's list.

## 12. Strategy check

The Reviewer's `strategy` dimension reads its fixed files (section 15) and writes one row for each item in the ```strategy block of `formats/dimension.md`: every `##` section of `02-Wiom-Strategic-Tradeoffs.md`, every bold model truth in section 4 of `00-Wiom-Company-Context.md`, and the purpose and direction (section 2) and how-to-decide rules (section 5) of that file. When those files change, update the block in the same change.

`| Item | Holds / breaks / not relevant | Quote | Reason |` (Quote is file — section — words)

- Every row must be present; a missing row fails the check.
- A `breaks` row is a High finding. It clears only by changing the idea, or by the owner calling it a deliberate strategy change, which goes to the product leader at Gate 1 (Who answers `gate`). Rework alone cannot clear it.
- These files are settled decisions (context tier rule): agents follow them and do not argue with them.

## 13. PRD standard

The PRD says why and what, never how to build. It cites no code; code facts travel beside it.

**Sections, in order:** Problem and why now; Who it affects and size; Goals, measures and guardrails; Options considered; Scope, out of scope and later; Risk, check metrics, side effects and tradeoffs; User stories; Requirements; Acceptance criteria; Flows; States and lifecycle; Edge cases and failure behaviour; Values, units and terms; Affected surfaces and dependencies; Data and reporting; Rollout and non-functional needs; Decisions log; Engineering questions; Open items and overrides; Review answers.

**Decisions land in requirements.** Every decision from a gate, the owner or the decisions log that changes behaviour sits in an R or AC, not only in the log or a comment. Every point of the approved concept maps to a US or R.

**Requirements:** each one meaning, testable, with numbers and units, naming the user story it serves. Together they keep every promise their user stories make (a story that promises "matches the wallet" needs requirements that make it match). Every statement anywhere in the PRD with must, never, only, always or at most has its own AC. Every user action names what it opens or where it leads. Every boundary is defined (which window, day or record an item belongs to; what "previous" or "current" means). No vague words ("fast", "smooth", "etc.", "as needed", "soon") without a number.

**Acceptance criteria** (`| ID | Requirement | Kind | Given | When | Then |`; Kind is `normal`, `rule held`, `rule broken`, `at limit`, `past limit`, `failure` or `branch`):
- Every requirement has at least one AC. Every user story has a requirement.
- Each AC: a starting state, one action, one observable result, with exact values, states, messages and times. One behaviour each.
- Each business rule has one AC where it holds and one where it is broken.
- Each limit has an AC at the limit and one just past it.
- Each failure path and each flow branch has an AC.
- No AC asks for behaviour no story or requirement states. No AC contradicts a requirement, a rule, a flow, a decision or the OS.

**Flows** (Mermaid only): required when a flow has 3 or more steps, a branch, more than one actor or system, a status change, a timer or retry, or data moving between systems. Every step, actor, branch and number in the diagram matches the text. Every path, failures included, ends in a named end state. Timeout, failure, duplicate, offline and partner-down paths are shown where they can happen.

**States** (Mermaid state diagram) when any status changes: every change has a trigger; every timer has a start and an end.

**Edge cases:** for each requirement, state the outcome of each case that can happen: errors, retries and reruns after a partial failure, timeouts, offline (fresh and with saved data), two actions at once, the same action twice, payment failure and refund, partner outage, a service or data source this depends on being down or slow, empty, first-time and at-limit states, one person holding two roles, who may not do it, old app versions, what must never happen.

**Values, units and terms:** one table, every value, limit, status and term with its unit and meaning. Each appears with the same value everywhere in the PRD. Exact terms from the terminology files; every code or short form defined.

**Affected surfaces and dependencies:** every surface the change touches (backend, customer app, partner app, web, router firmware, CSP, data, billing, support), what changes, and the behaviour on old app and firmware versions still in use. Every team, partner and outside service needed, with an owner.

**Engineering questions** carry `Decide before build: yes | no`; a `yes` row names who decides and by when.

**Rollout and non-functional needs:** who gets it first and how it widens; scale, response time, security, personal data, audit, monitoring, feature flag and rollback, each with a target or "does not apply: <reason>".

**Before review:** the Guide's `specify` skill walks this section item by item against the draft PRD and fixes what it can before ending `review:prd`. It records the walk as the `standard-walk` step.

**Design brief:** written alongside the PRD. Each item cites R, US or AC IDs. It says what each screen or message must do, not how it looks.

## 14. Evidence

- **Code:** `repo@SHA:path:line` for every claim, pointing at code that runs (not an API description, comment, README or spec). Read both sides of a flow (customer and CSP, caller and called). Never a claim from memory or a document alone. A document that says something the code was not checked for is tagged `from a document, not confirmed in code`.
- **Data:** the Metabase question ID, or the SQL or analytics metric call, the filters, the table grain (one row per what; a status-history table needs a current-row filter), and the run date. Data older than 30 days is tagged `stale` (a Medium finding). The Reviewer's `evidence-measure-size` dimension writes its own query from the metric's definition, without copying the Guide's SQL, and compares; a result off by more than 10% or a query that does not run is a High finding.
- **Owner:** `owner, <date>: "<their words>"`, tagged `not checked` unless code or data backs it.
- **Tool down:** `not checked: <tool> unavailable`. Never fill the gap with a guess passed as fact. If the Reviewer cannot re-run any number because the data tools are down, it ends `Next: blocked: data tools unavailable` rather than pass unchecked numbers.

## 15. Context files: read only these

Paths are in `wiom-tech/wiom-builder-documents` unless named otherwise. **Read only the files listed for you. Never list, search or open any other file in that repo**, even if a listed file links to it. The one exception: list `context/04-workflow-context/` to pick a workflow folder (a listing is not recorded in `## Files read`), then read only that folder's `00-core.md`. If no folder fits, read none and say so. If a listed file does not exist, stop with `Next: blocked: listed file missing: <path>`; never guess a replacement.

| Who | Files |
| --- | --- |
| Every agent | `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`, `skills/product/revora-agents/shared/formats/<its formats>`, `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md` |
| Guide, always | `context/00-global-context/00-Wiom-Company-Context.md`, `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md`, `context/00-global-context/03-Wiom-Platform-Overview.md`, `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`, `skills/product/revora-agents/repo-finder/skills/find-repos/repo-index.md`, `.../word-index.md`, `.../flows.md`, `.../gaps.md` |
| Guide, when needed | `context/01-solution-context/10-Wiom-Systems-Thinking.md` (crosses workflows or actors), `context/01-solution-context/13-CSP-Persona.md` or `14-Customer-Persona.md` (by side), `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`, `context/04-workflow-context/<workflow>/00-core.md` |
| Reviewer: `strategy` | `context/00-global-context/00-Wiom-Company-Context.md`, `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md`, `context/01-solution-context/10-Wiom-Systems-Thinking.md`, persona file by side; `context/00-global-context/01-Wiom-Market-Context.md` only when the idea is about positioning |
| Reviewer: `evidence-measure-size` | `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` |
| Reviewer: other dimensions | Code in the repos named in the code facts (plus any it finds itself), `context/04-workflow-context/<workflow>/00-core.md`, `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md` |
| OS Review | `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`, `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`, the 13 CSP OS files in `context/02-os-context/01-csp-os/`, and in repo `wiom-tech/customers-os` only `os-specs/*.md`. **Never** anything under `context/02-os-context/02-customer-os/` |

The machine-readable copy of this table is `formats/context-files.md`; the check script reads it, per agent and, for Reviewer dimension files, per dimension. `## Files read` is self-reported: the script catches a listed file that is not allowed, not a file read and left off the list. The evaluation's step grader checks the run traces for that.

**Tools:** Guide and Reviewer: read access to code repos, Metabase and the Wiom Analytics MCP. Guide: Linear (create issue, post, comment, read comments), only through `post-to-linear` for writes, in the Linear team named in the agent's Revora setup. OS Review: the two repos above, read only.

## 16. Formats and the check script

- One format file per document in `shared/formats/<doc>.md`: a human description and a ```format block (`headings:`, `tables:`, `fields:`, `steps:`). More blocks: ```dimensions and ```verdicts in `review.md` (dimension list and allowed verdicts per review mode), ```stages in `os-review.md` (the checks per OS stage), ```strategy and ```dimension-tables in `dimension.md` (strategy items; extra tables each dimension must have), and ```context in `context-files.md` (allowed reading).
- One check script, `shared/check_output.py`, read from the repo: `python3 <repo>/skills/product/revora-agents/shared/check_output.py <doc> <file> [--agent <agent>] [--final] [--prev-review <file>]`. It checks the header, headings, tables, fields, `## Steps run` against the format's `steps:`, `## Files read` against `context-files.md`, IDs and `[OIn]` rows, computed fields (blocking count, verdicts that need zero blocking findings, most severe OS verdict, high risk never small), `## Review answers` against the previous review's blocking findings (`--prev-review`), and the `Next:` line. Exit 0 pass, 1 fail, 2 usage. Python 3 standard library only.
- Every agent runs it on every output and hands off only on exit 0. It records the run as the last row of `## Steps run` (`check | yes | check_output.py exit 0`).
- The script checks shape, not judgement. Judgement is checked by the Reviewer, OS Review and the evaluation graders.

## 17. Writing

- Everything a person reads follows `shared/writing-rules.md`: short familiar words, active voice, no jargon.
- Exact terms from the two terminology files, and OS terms in OS findings. Never a synonym for an official term.
- Mermaid only for diagrams.
- Questions to the owner are in plain words, one product choice each, with the options and what each means for them. Never ask the owner a technical question.
