---
name: prd-specify
description: Writes the PRD and its matching design brief from the approved concept. Use when started with guide specify after Gate 1 said go, when the owner answers the questions prd-specify asked, or when prd-resolve-findings needs a new PRD and design brief version.
---

# Specify: PRD and design brief

Outputs: `prd-vN.md` (format `formats/prd.md`) and `design-brief-vN.md` (format `formats/design-brief.md`, same N), each ending `Next: none`. The run state ends `Next: review:prd` for v1; later versions go through `prd-resolve-findings`.

Steps. PRD: `read-inputs`, `stories-requirements`, `acceptance-criteria`, `flows-states`, `edge-cases`, `values-terms`, `existing-records`, `nonfunctional`, `scope-bound`, `standard-walk`, `size-line`, `check` (order as in `formats/prd.md`). Brief: `read-prd`, `screens`, `copy`, `states`, `check`.

The PRD is written to `standards/prd-standard.md`, the same standard the PRD Validator checks. Read it before drafting. The PRD says why and what, never how to build: no repo paths, field names or endpoints, and no CF IDs except in the `## Review answers` Evidence column. Code facts travel beside it.

**Two phases.** Phase 1 drafts everything and lists the owner-list choices still open. If there are any, ask them (`## Owner questions (phase 1)`) and end `Next: wait`. Phase 2, on the reply, writes the PRD. With none, run both in one run.

## Read inputs (`read-inputs`)

1. The approved concept, the gate-1 file, the concept-stage reviews and OS reviews, code facts, run state.
2. List every point of the approved concept (problem, measures, first slice, chosen rung, check metrics, side effects); each must map to a US or R.
3. List every gate decision, owner answer, default and override. Each that changes behaviour lands in an R or AC, not only in the decisions log (V04).
4. Read the workflow `00-core.md`, `HANDOFFS.md`, `SHARED-RECORDS.md` and `10-Wiom-Systems-Thinking.md` when the slice crosses workflows or actors.
5. If code facts lack a fact you need (today's behaviour, a caller, an old app version, existing records), run `prd-read-code` for a new version first.

Evidence: files read and the concept-point list.

## Stories and requirements (`stories-requirements`)

US rows with a named user; R rows each with one testable meaning, numbers and units, naming its US (V05, V09). Each rule is written in full once, in its R row; each value once, in the V table, and used elsewhere as `24 hours (V3)` (`standards/prd-standard.md#one-home-for-each-rule`).

For each code facts `## Suspected bugs` row of Kind `on the change's path`, one line in the R it affects: kept as today or fixed, and why. Fix it only if the change breaks without the fix. Anything the change does not touch keeps today's behaviour and is not written into the PRD (`#bugs-and-todays-behaviour`).

**Concept-stage findings still open, Medium and Low included.** For each, ask whether the PRD standard would rate the gap High once the PRD exists: a term, boundary or record on a main path left undefined (V05), or a case that can happen on a core path with no outcome (V15). If so, close it in v1 with a rule or a stated default (Kind `default`), choosing today's behaviour or the OS-safe option first, and check the code behind it (`prd-resolve-findings#verify-before-you-fix`). If not, carry it to `## Carry into solutioning`. Why: in the re-test, specify carried such Mediums, the Validator rated the same gaps High, and the defaults made under pressure caused 4 of the 8 blockers on v1.

## Acceptance criteria (`acceptance-criteria`)

Draft from code facts and the concept, to V09 to V12, writing essential AC only (`standards/prd-standard.md#essential-ac`): every R has AC; each rule on the main path has `rule held`; add `rule broken`, `at limit`, `past limit`, `failure` or `branch` only where that AC passes one of the six essential tests. Cut the rest. One AC may test a rule across a small table of inputs. Each AC names the rule it tests. Where it is a product choice off the owner list, write a default (Kind `default`), not a question. Evidence: AC IDs with the count per Kind, and the optional AC you did not write, in one line.

## Flows and states (`flows-states`)

Mermaid flows where V13 needs one, each path ending in a named end state, failure paths shown. States: `stateDiagram-v2` and a transitions table when any status changes (V14). Evidence: FL IDs and the state diagram.

## Edge cases (`edge-cases`)

The V15 list for each R on the parts the change touches, decided from code; a case that cannot happen gets a row with proof from code (a CF ID, never a guess: in the re-test a "cannot happen" pickup row was wrong). Each row names its AC if that AC is essential, else `none: optional`. The row is the home of that case's outcome; where a rule or value decides it, cite the R or V ID instead of restating it. Evidence: `## Edge cases and failure behaviour`.

## Existing records on day one (`existing-records`)

Why: in round 2 one PRD left the records that already existed on launch day undefined, and engineering raised it as High.

1. From code facts (run `prd-read-code` if missing): which records exist today in each state the change touches, and how many (a query with run date).
2. `## Existing records on day one`: for each kind, what happens to it at launch: keeps today's behaviour, moves to the new rule, or is changed once, with when and what the customer or CSP sees.
3. Money on existing records was asked at concept v1 (`core-decisions`); carry that answer. If it was not asked, ask now; it is never a default.

Evidence: the section and its query.

## Values, surfaces and the rest (`values-terms`, `nonfunctional`)

1. `values-terms`: one V table; each value the same everywhere (V07). Exact terms from the terminology files. For each state or term that an OS names one way and code holds in more than one record, the V row names the one record builders read to decide it, from code facts, and what each other record means for it (`standards/prd-standard.md#one-home-for-each-rule`).
2. `nonfunctional`: affected surfaces that read or show what changes, with one line per old-version group that does (V16), dependencies with owners, data and reporting, rollout and non-functional needs (V17), engineering questions (`Decide before build` yes or no; never to the owner), decisions log.
3. `## Carry into solutioning`: header only in v1; `prd-resolve-findings` fills it.

## Scope bound and size (`scope-bound`, `size-line`)

1. Copy `**First slice:**`, `**Out of scope:**`, `**Later:**` from the approved concept. Every US, R and AC sits inside the first slice. If the owner or the behaviour needs more, write no PRD: write a new concept version (`prd-concept` skill, `## Scope added after Gate 1`).
2. Carry the options, risk table, side effects, tradeoffs and check metrics from the concept unchanged; update a number only by re-running its query (V03).
3. Before adding a rule, ask whether cutting the part or keeping today's behaviour would serve the slice (`standards/scope-and-size.md`). Log each cut in the decisions log.
4. `size-line`: `**Size:** <words> words · <n> AC`. No growth reason is needed.

## Owner questions (phase 1)

Only owner-list items not settled at concept v1 or Gate 1, within the budget in `standards/owner-decisions.md#asking` (read `Owner questions asked:` first). One message, plain words, options and what each means; money items start `money:`. Show every new default from this draft in the same comment, listed as `standards/owner-decisions.md#defaults` says. Specify runs after Gate 1, so this is a Linear comment through `prd-post-to-linear` (`owner-questions`). Add each question to `Owner questions asked:`. Set Stage `prd`, `Waiting on: owner - prd-specify: <OI IDs>`, `Next: wait`. With no questions but new defaults, post the default list alone and go on to phase 2 in the same run; the owner changes a default by reply, at any time before Gate 2.

Phase 2: write the answers into R and AC; set their open items `answered`. Unanswered: flagged default, except money and rung. Copy run-state overrides to `### Overrides` and the open items that concern the PRD to `### Open items`.

## Standard walk (`standard-walk`)

Before handing off, walk `standards/prd-standard.md` V01 to V18 against the draft as if you were the Validator, and fix each gap now. Most of engineering's round 2 Highs were one-line gaps a walk would have caught. Write one line per check in the step evidence: `V08 ok`, or what you fixed.

Then six checks the Validator often misses:
1. **Recompute every worked number.** Every amount, count, date and window in an example, AC or table: redo the sum. In round 2 a wrong worked figure in an AC stayed open across three versions.
2. **Every stuck state has an exit.** Any state a record can wait in (pending, on hold, waiting for a partner) names what moves it on and what happens if that never comes.
3. **A silent change to a figure users already see.** If any figure, count or label users see today changes meaning, period or source, the PRD says so and states what they see.
4. **A known code path that skips an "always" step.** For each step the PRD says always happens, check code facts for a path that skips it today (a retry job, an admin tool, an old app). Name it and state the outcome.
5. **One home for each rule.** For each R and V row, search the PRD (edge rows, decisions-log rows and open-item rows included), its diagrams and the brief for its words and numbers. Any place that rewords it instead of citing its ID: replace the wording with the ID.
6. **Essential AC only.** Run each AC through the six tests in `standards/prd-standard.md#essential-ac`. Cut any that pass none.

The walk is a self-check, not a review: it never replaces the Validator's fresh run.

## Design brief (`read-prd`, `screens`, `copy`, `states`)

Same N as the PRD; `**PRD:** prd-vN.md`. It says what each screen, message and state must do, never how it looks (V18).
1. `read-prd`: the PRD in full, the persona file for its Side, the earlier brief if any.
2. `screens`: `## Who and when`; `## Screens and moments`, one row per screen, message or state a user sees, citing PRD IDs.
3. `copy`: `## Messages and copy`, exact text the PRD fixes, word for word. Copy the PRD leaves open: the intent, `[OIn]` Kind `question`, For `design`.
4. `states`: `## States to design` (empty, loading, error, first-time, at-limit, offline, old app version, each tied to an AC or edge case, or why it cannot happen); `## Must not change`; `## Open items`.

Never add behaviour the PRD lacks. If design needs one, fix the PRD in the same run.

## Close (`check`)

1. PRD header per `contract#every-output`: `doc: prd`, `agent: guide <version from the AGENTS.md header>`; `**Status:**`, `**Approved concept:**`, `**Side:**`, `**Risk:**`, `**Size:**`. Brief: `doc: design-brief`.
2. `## Steps run`, `## Files read`, last line `Next: none` on each.
3. `**Status:**` is `Ready for gate 2` on every version that meets the Gate 2 entry rule (`contract#ids-and-open-items`), else `Draft`, so whichever version Gate 2 gets already passes `--final`.
4. Run `check_output.py prd prd-vN.md --agent guide` and `check_output.py design-brief design-brief-vN.md --agent guide`. Above v1, add one `--prev <file>` for each validation and OS review of the previous PRD version, on the PRD only; never `--prev` on the brief. Fix until exit 0, at most two fixes (`contract#formats-and-check`).
5. Run state (v1): Stage `prd-review`, `Latest:` PRD vN and design brief vN, `Waiting on: none - validation running`, last line `Next: review:prd`.
