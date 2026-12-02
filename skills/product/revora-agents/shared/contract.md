# Contract: PRD workflow

Version 3.4 · 2 Dec 2026 · Owner: workflow owner. This file holds only what agents, Revora and gates rely on to hand work to each other. Standards live in `shared/standards/`; each agent's own rules live in its `AGENTS.md` and skills. Where an agent or skill file differs from this file, this file wins.

Sections (cite by id): `#objective` · `#agents` · `#flow` · `#next-values` · `#loops-and-caps` · `#linear` · `#run-state` · `#every-output` · `#ids-and-open-items` · `#findings` · `#reading` · `#formats-and-check` · `#writing`

## Objective

A problem owner with a solution in mind, but no system knowledge, gets a sound idea built correctly. Weak ideas are caught before anyone spends effort on a spec.

The workflow has done its job when:
1. **PRD quality.** At Gate 2, two fresh PRD Validator runs each find zero Critical and zero High, and no OS review in scope has an open conflict. Cross-check in evals: engineering's own prompts on the same PRD.
2. **OS early.** No OS conflict is first seen after Gate 1.
3. **Small changes.** A small change reaches the coding agent by the small path and is built with no questions.
4. **Owner load.** At most 10 owner questions per idea and 5 a round, nearly all on the owner list. Which questions sit outside the 10 is set once in `standards/owner-decisions.md#asking`.
5. **Cost.** Gate 1 after at most 2 concept reviews; Gate 2 within 20 agent runs after Gate 1, not counting Gate 2 send-backs. An agent run is one agent started by Revora (each dimension sub-agent is part of its Concept Reviewer run). The loop caps below are backstops, not targets.

Measures 4 and 5 stop the workflow from passing measure 1 by piling on text and questions. When a rule gets in the way of these, say so in the output's open items rather than bend the rule.

## Agents

| Agent | Folder | Talks to a person | Linear | Writes |
| --- | --- | --- | --- | --- |
| Guide | `guide/` | Problem owner (Revora chat, then Linear) | write, only through `guide/skills/prd-post-to-linear` | code facts, options, concept, change request, PRD, design brief, gate file, run state |
| Concept Reviewer | `concept-reviewer/` | No | none | dimension files, concept review |
| PRD Validator | `prd-validator/` | No | none | validation |
| CSP OS Review | `csp-os-review/` | No | none | OS review (CSP side) |
| Customer OS Review | `customer-os-review/` | No | none | OS review (customer side) |

- Every reviewing agent runs in a fresh context with only its packet. A review run in a shared context is void.
- Agents share no folder. Each handoff passes files; Revora passes the files named in `#next-values`.
- Only the Guide has Linear instructions. No agent has instructions for any other workflow's tools (engineering's validator, git, branches). Engineering's own validation runs after handoff, outside this workflow.
- Repo Finder is a separate agent. The Guide reads its own copy of the four index files (in its `prd-read-code` skill folder); it does not call it.

## Flow

```mermaid
flowchart TD
  A[Owner idea in Revora chat] --> B[Guide: understand, read code, size, options ladder, risk, OS impact test]
  B --> OP[OS agents in scope: options pass]
  OP --> T{Guide: triage}
  T -->|small| C[Change request]
  T -->|full| D[Concept v1, core owner decisions asked once]
  C --> E[PRD Validator change mode + OS agents in scope]
  D --> F[Concept Reviewer + OS agents in scope]
  E --> G{Guide: blocking open and a fix loop left?}
  F --> G
  G -->|yes| H[Guide resolves findings, new version] --> E & F
  G -->|no, small| I[Linear: change request, code owner signs off] --> J[Coding agent]
  G -->|no, full| K[Linear: Gate 1 post]
  K -->|go| L[Guide: PRD v1 + design brief]
  K -->|rework, once| H
  K -->|stop| Z[Closed]
  L --> M[PRD Validator once + OS agents on changed parts]
  M --> N[Guide resolves findings, new version]
  N --> P[PRD Validator twice, fresh + OS agents on changed parts]
  P --> Q{Both runs zero Critical/High and no OS conflict, or 3 rounds done?}
  Q -->|no| N
  Q -->|yes| R[Linear: Gate 2 post] -->|approved| S[Engineering gets PRD + code facts; design gets PRD + design brief]
  R -->|changes asked| N
  I -->|changes asked| H
  I -->|switch to full| D
  I -->|stop| Z
```

## Next values

Every routing output ends with one line `Next: <value>`. Revora reads it and starts the next step. Only these values exist. "OS agents in scope" means CSP OS Review when the run state says `Side: csp`, Customer OS Review when `customer`, both when `both` or `not decided` (`standards/os-routing.md`). Revora passes the run letter (`run: a` or `run: b`) and the stage as the first line of the task it gives the agent.

| Next value | Written by | Revora starts | Files Revora passes |
| --- | --- | --- | --- |
| `guide:start` | Revora | Guide, with the owner's first chat message | the message |
| `review:options` | Guide | OS agents in scope, stage `options` | latest options file, code facts, run state |
| `review:change` | Guide | PRD Validator task `change` AND OS agents in scope, stage `change` | latest change request, code facts, run state, every validation and OS review of it since the latest gate file, latest options OS reviews |
| `review:concept` | Guide | Concept Reviewer AND OS agents in scope, stage `concept` | latest concept, code facts, run state, every concept review and OS review since the latest gate file, latest options OS reviews, every gate file |
| `review:prd` | Guide | PRD Validator task `prd`, one run, AND OS agents in scope, stage `prd` | latest PRD, latest design brief, approved concept, latest gate-1 file, code facts, run state, latest concept-stage OS reviews |
| `review:prd-final` | Guide | PRD Validator task `prd` as two separate fresh runs (`run: a` and `run: b`) AND OS agents in scope, stage `prd-changes`. If this PRD version already has an OS review for a side, Revora does not start that side's agent again | as `review:prd`, plus the previous PRD version if any, and every validation and OS review of every PRD version since the latest gate file |
| `guide:reviewed` | each reviewing agent, on its routing output | Hold it. When every output the triggering Next value expects exists for the same document and version: Guide with `guide:reviewed` | the reviewed document, every review, validation, dimension and OS review file of every version of it since the latest gate file, every gate file, code facts, run state; for a PRD also the latest design brief, the approved concept and the latest gate-1 file |
| `wait` | Guide | Nothing. On the owner's next chat message or the next comment on the run's Linear issue: Guide with `guide:input` | the message or comment, run state, the latest version of each document and of each review, every gate file, code facts |
| `guide:input` | Revora (after `wait`) | Guide, routed by the run state's Stage | the message or comment, and the files listed for `wait` |
| `guide:specify` | Guide (gate intake) | Guide with `guide:specify` | approved concept, its latest reviews, gate-1 file, code facts, run state |
| `guide:revise` | Guide (gate intake) | Guide with `guide:revise` | the document the gate sent back, every review, validation and OS review of it, every gate file, code facts, run state; for a PRD also the latest design brief and the approved concept |
| `guide:switch-full` | Guide | Guide with `guide:switch-full` | latest change request, its reviews, code facts, run state, gate file if any |
| `approved` | Guide (gate intake) | End the run. PRD + code facts to engineering; PRD + design brief to the design agent | PRD, design brief, code facts |
| `approved-small` | Guide (gate intake) | End the run. Change request + code facts to the coding agent | change request, code facts |
| `closed` | Guide | End the run as stopped | none |
| `none` | any agent | Nothing: this output does not route | none |
| `blocked: <reason>` | any agent | Pause and show the reason to a person on the Linear issue, or in chat if there is none. Resume at the same step when fixed. For `blocked: waiting on OS change`, a comment on the Linear issue saying the OS file has changed starts the Guide with `guide:input`, and gate intake checks the approval rule again | none |

Rules:
- One routing output per run. The Guide's is always `run-state.md`, written on every run. Every other Guide output ends `Next: none`. A reviewing agent's routing output is its review, validation or OS review file; dimension files end `Next: none`.
- A PRD Validator change verdict `full-path` is binding: the Guide writes `Next: guide:switch-full`. A verdict `simpler-option` goes to the owner as one question (keep the change, or take the simpler option).
- A concept-review verdict `stop` skips fix loops: the Guide tells the owner in chat, then posts the concept to Gate 1 with the stop recommendation and the owner's view.
- If the owner keeps a higher rung than a simpler option the Concept Reviewer found, the Guide records the owner's reason and the finding goes to Gate 1 (Who answers `gate`).
- If an agent cannot finish, it writes only its routing output in short form: the header, `## In short` with the reason, and `Next: blocked: <reason>`. It hands off nothing else. The check script accepts this short form. The Guide instead writes its full run state, unchanged except the `Next: blocked: <reason>` line.

## Loops and caps

Counted from the files in the packet, never from a counter. All counts restart after the latest gate file.
- **Concept:** at most 1 fix loop, so Gate 1 comes after at most 2 concept reviews (measure 5). **Change request:** at most 2 fix loops. Count = reviews of that kind after the latest gate file, minus 1. At the cap: a concept goes to Gate 1 with open blocking findings as open items; a change request moves to the full path (`guide:switch-full`).
- **Counting from files.** Every gate file states `**Decided on:** <doc>-vN.md`. "After the latest gate file" means reviews of versions above the one it decided on; for a document of another kind (a PRD after Gate 1), every review of it counts.
- **Carrying across a gate.** Packets that say "since the latest gate file" also hold the last review, validation and OS review set from before that gate, so reviewers can carry disputed, overridden and OS-owner findings forward, each traced to its earlier ID.
- **PRD:** one `review:prd` on v1, then at most 3 `review:prd-final` rounds. Count = PRD validation pairs (`run: a` and `run: b`) after the latest gate file. A clean v1 still needs one `review:prd-final` round; it may run on v1 itself. The PRD passes when both runs of the latest round have zero Critical and zero High with Status `open` or `disputed`, and no OS review in scope has an open Critical or High whose Who answers is not `OS owner`. OS-owner findings go to Gate 2 as open items and block only approval. A disputed finding still counts, because engineering does not read our disputes; it goes to Gate 2 with the reason. After round 3 the PRD goes to Gate 2 with the open findings listed.
- **Stop rule:** if Critical plus High do not fall between two rounds, the Guide stops adding text and cuts or defaults (`standards/scope-and-size.md`). Count the validation findings (open and disputed, run `a` plus run `b`, one root cause once) and the OS findings whose Who answers is `guide`. OS-owner findings do not count, because no PRD text can close them.
- **Gate 2 send-back:** after `changes asked`, at most one `review:prd-final` round, then back to Gate 2. Send-backs are human decisions and are not capped, but are left out of measure 5.
- **Last cheap fixes, no extra run:** in the same run that writes the Gate 2 post (a round passed, or round 3 is done) or the small-path post (`small-ok`), the Guide may write one more version holding only `cheap fix` items, the Status line and `## Carry into solutioning`, with a design brief of the same N changed only where a cheap fix touched it. After a passed round or `small-ok`, only cheap fixes that change no behaviour. After round 3, any open `cheap fix` finding, blocking ones too. No review runs on this version: the post names the last validated version and lists each fix as `applied, not reviewed`, so the gate and engineering can check it.
- **An OS finding that changes the approved concept** (for example after a side is added at PRD stage) is handled like scope added after Gate 1: a new concept version, `review:concept`, and re-submission to Gate 1.
- **Gate 1 rework:** at most once. A second rework request is recorded as `unclear` and the gate is asked to choose go or stop.
- **Scope added after Gate 1:** the Guide writes a new concept version holding the addition, runs `review:concept`, and re-submits to Gate 1 as a Linear comment. This does not use up the rework.
- **Path switch:** the Guide, the PRD Validator (verdict `full-path`), the code owner or the fix-loop cap can move a small change to the full path; never the other way after Gate 1. A switch carries the code facts and everything the owner said. When unsure, take the full path.
- No timers and no parking: a run waits as long as people take.

## Linear

Only the Guide writes to Linear, only through `guide/skills/prd-post-to-linear`, and only these posts. It records each post in the run state's `Linear posts` line.

| Where | When | What is posted | Who acts |
| --- | --- | --- | --- |
| Revora chat | From the first message until the Gate 1 post (full path) or the sign-off post (small path) | Guide questions, default lists and drafts | Problem owner |
| Linear post 1, full path | Gate 1 | Creates the issue. Concept + concept review + OS reviews | Reviewers group: go / rework once / stop. Product leader breaks ties |
| Linear comments | Between Gate 1 and Gate 2, and after the small-path post | Owner-list questions; default lists; re-submissions; asking a gate for a missing answer; a short reply to the owner | Problem owner, gate, code owner |
| Linear post 2, full path | Gate 2 | PRD + design brief + code facts + validation rounds + OS reviews + open findings + carry-into-solutioning items + scope cuts | Problem owner approves (the only Gate 2 approver); then handed to engineering and design |
| Linear post, small path | When the change request passes | Creates the issue. Change request + code facts + validation + OS reviews | Code owner: signs off / changes asked / switch to full / stop; then the coding agent |

- No issue before the first Linear post. No other Linear posts, no file attachments outside these posts.
- **OS owner at Gate 1:** when an OS review holds a `CANNOT DETERMINE` on a core part, or a conflict the owner chose to keep (option B), the Gate 1 post names the OS owner by name from `shared/os-owners.md` and asks the question (`standards/owner-decisions.md#os-owners`). A part with no OS-owner answer at Gate 1 leaves the first slice; a part the OS owner agreed to amend (B) stays, goes to Gate 2 with the amendment as a blocking dependency, and the run is approved only once it is merged (`standards/prd-standard.md#pending-os-changes`).
- **Code owner on the small path:** from the repo's `CODEOWNERS`; else the team of the most frequent recent committers to the touched paths; else the post asks the reviewers group to name one.
- **Team:** the Guide asks the owner in chat which Linear team to post in, before the first Linear post. The answer is an `answered` open item; it does not count toward the owner question cap.
- **Status:** `PRD` from issue creation and through every review and gate; `Todo` when Gate 2 is `approved` or the small path is `signed off`. No other status changes (`guide/skills/prd-post-to-linear#status`).
- Engineering first sees the PRD at Gate 2 handoff.

## Run state

`run-state.md` travels with every handoff. Only the Guide writes it. It holds only what cannot be worked out from the files:

```
# Run state: <idea title>
Stage: <chat | options-review | change-review | sign-off | concept-review | gate-1 | prd | prd-review | gate-2 | approved | closed>
Path: <small | full | not decided>
Side: <csp | customer | both | not decided>
Linear issue: <ID or "none">
Linear posts: <"<kind> <doc>-vN <YYYY-MM-DD>" per post, e.g. "gate-1 concept-v3 2026-11-28", or "none">
Latest: code facts vN · options vN · concept vN · change request vN · PRD vN · design brief vN   (none where it does not exist)
Waiting on: <owner | gate | none> - <what>
Owner questions asked: <number>
```

Then `## Open items` and `## Overrides` tables (`#ids-and-open-items`), then the run's `Next:` line. Owner answers, in chat or Linear, are kept as `answered` open items whose Item quotes the chosen option word for word ("All (a)" is expanded to each option's text), because a later version is checked against those words.

## Every output

Every output except `run-state.md` has this header:
```
---
doc: <code-facts | options | concept | change-request | prd | design-brief | dimension | review | validation | os-review | gate>
idea: <idea title>
version: <N>
agent: <agent-id> <AGENTS.md version>
date: <YYYY-MM-DD>
inputs: <file names used>
---
```

Then the body in its format, then two sections every output has, then the `Next:` line:
- `## Steps run`: `| Step | Done | Evidence |`, one row per required step (listed in the format file). Done is `yes` or `no: <reason>`. Evidence names the file, section, query or `repo@SHA:path:line` the step produced. A step with no evidence counts as not run.
- `## Files read`: every context, OS and index file read, by its name in the agent's reading list (`shared/standards/severity.md`, `Wiom-System-Terminology.md`), not the full repo path. Every name must be on that list (`#reading`).

## IDs and open items

| ID | Meaning | Lives in |
| --- | --- | --- |
| CF1 | Code fact | Code facts |
| E1 | Evidence item | Concept, change request |
| M1 | Success measure | Concept, change request, PRD |
| CM1 | Check metric | Concept, change request, PRD |
| O0-O3 | Option on the ladder (rung number) | Options, concept, change request |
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
| F1 | Finding | Dimension, review, validation, OS review |
| OV1 | Override | Run state, PRD |

**One way to track anything unsettled.** Put `[OIn]` right after the text it concerns, and give it one row in `## Open items`: `| ID | Kind | Item | For | Status |`
- Kind: `guess` (the Guide supplied it; nobody confirmed it), `default` (a Guide default under `standards/owner-decisions.md`), `question` (needs an answer), `finding` (a review finding carried to a gate).
- For: `owner`, `gate-1`, `gate-2`, `code owner`, `engineering`, `OS owner`, `design`.
- Status: `open`, `confirmed`, `corrected`, `answered`, `accepted as open`.
- **Marking owner-list questions:** an open item that asks about money (owner list 3) or the rung (owner list 2) starts its Item with `money:` or `rung:`.
- **Defaults:** stay `open` until the owner changes one (`corrected`) or a gate approves the document (`confirmed`). Open defaults never block a gate post; the post lists them.

Rules:
- OI IDs are one sequence per run, owned by the run state. The same ID means the same item everywhere.
- Every `[OIn]` in the text has a row; every `open` row's ID appears in the text or is Kind `finding`.
- **Gate 1 post rule:** no `open` row with Kind `guess` and For `owner` on an owner-list item.
- **Gate 2 entry rule:** no `open` row with Kind `guess` or `question` and For `owner`, except rows whose Item starts `money:` or `rung:`, which go to Gate 2 as lines that need a yes. Defaults and engineering questions never block.
- **Approval rule:** the run reaches `approved` or `approved-small` only if every open Critical or High finding has a written `accepted as open` in the gate file from the person its For names. An OS finding needs the OS owner's answer: option A (the idea changed) closes it; option B stays open until the OS file has changed, and the Guide writes `Next: blocked: waiting on OS change: <finding>`. The problem owner can accept product findings, never OS findings. Only the OS owner answers an OS finding; anyone else's answer is recorded and the finding stays open.
- **Small-path sign-off rule:** the change request passes `--final` with no `open` row except Kind `default`, and Kind `finding` For `OS owner` on an `os-parameter` finding, whose Item starts `os-parameter:`. An `os-parameter` finding (a governed number changed inside its allowed range) keeps the change on the small path; the run reaches `approved-small` only once the OS owner's written sign-off is in the gate file. An OS part verdict `CONFLICT` or `NEEDS AMENDMENT`, or any other OS finding whose Who answers is `OS owner`, moves the change to the full path (`guide:switch-full`), because an open OS question means the change is not small. This rule's home is here; `standards/small-change-bar.md` and the OS sources files point to it.
- **Overrides:** a gate can override a finding only in writing, with a reason: `| ID | Finding | Overridden by | Reason | Date |`. A reviewer still lists an overridden finding with Status `overridden`; it does not block. Overrides never apply to OS findings.

## Findings

Every dimension file, review, validation and OS review uses one findings table:

`| ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |`

- **Severity** and **Rule**: the level and the rule that set it, from `standards/severity.md`. Blocking = Critical or High with Status `open`; in a validation also `disputed` (see Verdicts).
- **Dimension**: the check or dimension that found it (for the Validator, one check ID, for example `V08`; an OS review may list several checks).
- **Search before "missing":** quote the closest text and say why it falls short.
- **One root cause, one row.** Evidence keeps the shortest quote that proves it.
- **Pipes in cells:** write `\|` for a literal `|` inside a table cell.
- **Question or fix:** one decision question, as "A or B?" where possible, or what a fix must achieve. A reviewer never rewrites the document. Mark `cheap fix` when one line with no product choice closes it.
- **Who answers:** `guide`, `owner` (owner-list items only), `engineering` (how to build), `OS owner`, `gate`.
- **Status:** `open`, `closed` (the next review confirms the fix), `disputed` (carried to the gate with the reason), `overridden`.
- **Re-raising:** a finding on a logged owner, gate or OS-owner decision is raised only with new evidence, named in the finding.
- **Engineering questions never block.** A finding whose answer is only how to build becomes an EQ row in the PRD.

**How the Guide handles findings.** Every blocking `guide` finding is fixed in the next version; a Medium or Low `guide` finding is fixed only when it is a `cheap fix` that changes no behaviour, else carried, because each behaviour change can create new gaps (C2). No fix, default or cut may reverse an owner answer (`standards/owner-decisions.md#no-reversal`). Once a PRD round passes (`#loops-and-caps`), the Guide runs no further round for Medium or Low findings: it fixes only `cheap fix` items that change no behaviour, moves the rest to `## Carry into solutioning`, and posts Gate 2, because each extra round costs steps and fixes can create new gaps. `engineering` findings become EQ rows. `owner` findings are asked under `standards/owner-decisions.md`. `OS owner` and `gate` findings, and anything disputed, go to the next gate as open items. **A fix with a money effect** the owner has not decided: the Guide writes a default and an open item whose Item starts `money:`; it goes to Gate 2 as a line that needs a yes, and the round goes on without waiting. Medium and Low findings not fixed go to `## Carry into solutioning`. Every blocking finding of the last round gets its own row in the next version's `## Review answers`: one finding ID per row, even when runs `a` and `b` found one root cause. Its Status is one of `fixed`, `cut` (the part was removed), `default` (an open item of Kind `default`), `asked` (an owner question is open), `disputed` (with the reason), `owner kept` (the owner chose to keep it; the decision is logged) or `carried` (to the next gate as an open item).

**Verdicts.**
- Concept review: `stop` when the evidence shows the problem is not real or too small, a strategy `breaks` sits at the core of the idea, or something that exists already solves the whole problem; `rework` when any blocking finding is open; else `go`. A recommendation; Gate 1 decides.
- Validation, task `change`: `full-path` when X0 fails; `simpler-option` when X0 finds one; `rework` when blocking findings are open; else `small-ok`.
- Validation, task `prd`: `rework` when blocking findings are open; else `ready`.
- In a validation, `**Blocking open:**` counts Critical and High rows with Status `open` or `disputed`, because engineering does not read our disputes.
- OS review: the most severe part verdict, in this order from most severe: `CONFLICT`, `NEEDS AMENDMENT`, `CANNOT DETERMINE`, `PASS WITH CONDITIONS`, `PASS`.

## Reading

Each agent reads only the files in the ```reading block of its `AGENTS.md#what-you-can-reach`, from repo `wiom-builder-documents` on branch `main`, at the full paths in the table above that block. Never list, search or open any other file in that repo, even if a listed file links to it, and never an `_archive/` copy. One exception: list the folder names in `context/04-workflow-context/` to pick a workflow folder, then read only that folder's `00-core.md`. If a listed file does not exist, stop with `Next: blocked: listed file missing: <path>`; never guess a replacement. Every agent's list includes: this contract, `shared/writing-rules.md`, the standards it is named as a reader of, its formats, and the two terminology files.

## Formats and check

- One format file per document in `shared/formats/<doc>.md`: a description and a ```format block (`headings:`, `tables:`, `fields:`, `steps:`).
- One check script, `shared/check_output.py`: `python3 shared/check_output.py <doc> <file> [--agent <agent-id>] [--run a|b|single] [--final] [--direct] [--prev <file>]...`. It checks shape, not judgement. Exit 0 pass, 1 fail, 2 usage.
- `--run` is for a validation: the run letter from the task's first line (`single` when it names none). The check fails if `**Run:**` or the file name says another run.
- `--prev` takes an earlier review, validation or OS review of the previous version (never the previous document itself), once per file. On a revised Guide document it checks `## Review answers`; on a validation it checks `## Earlier findings`. Never on `design-brief`.
- `--direct` is for an OS review a person asked for outside a run: it allows `Next: none` and any `**Reviewed:**` file.
- Every agent runs it on every output and hands off only on exit 0. It records the run as the last row of `## Steps run` (`check | yes | check_output.py exit 0`).
- **Retries:** if the check still fails after two fixes, write `Next: blocked: check failed: <file>`. This cap is the same for every agent.
- `scripts/check_agents.py` (in the repo beside `shared/`) lints the agent files against `shared/AGENTS-TEMPLATE.md`, checks that deliberate copies stay identical (the two OS reviewers' `prd-os-review-core`, their `AGENTS.md` with side words set aside, and the five path paragraphs), and runs in CI on every pull request that touches the agents.

## Writing

- Everything a person reads follows `shared/writing-rules.md`: short familiar words, active voice, no jargon.
- Exact terms from the two terminology files, and OS terms in OS findings.
- Mermaid only for diagrams.
- Questions to the owner: plain words, one product choice each, with the options and what each means for them. Never a technical question.
