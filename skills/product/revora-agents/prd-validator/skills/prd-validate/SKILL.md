---
name: prd-validate
description: Check a PRD with its design brief, or a small change request, against the PRD standard and write one graded validation file. Use when the PRD Validator starts on review:prd, review:prd-final or review:change.
---

# Validate

Contents: Inputs by task · read-inputs · inventory · checks · Applying severity · Who answers · merge · verdict · Writing the file

The check text lives in `standards/prd-standard.md` (X0, V01 to V18, J1 to J7). The levels, their order and the tie-breaks live in `standards/severity.md`. This skill says how to run them in one context so that two fresh runs give the same grade. Read each check in the standard before you run it; never work from memory of it.

For any check marked "Code: y", and for X0, follow `code-reading.md` beside this file.

## Inputs by task

| Task and run | Reviewed | Also read | Earlier validations (the carry files) |
| --- | --- | --- | --- |
| `prd`, `single` | `prd-vN.md`, `design-brief-vN.md` | approved concept, latest gate-1 file, code facts, run state | none |
| `prd`, `a` or `b` | as above | the previous `prd-vM.md`, if the packet has one | every validation file of the latest PRD version that has one, including `validation-prd-vN.md` when this round runs on the same version, and including the set from before the latest gate; never `validation-prd-vN-<other letter>.md` |
| `change` | `change-request-vN.md` | code facts, run state | every validation file of the latest earlier change-request version, including the set from before the latest gate |

Older validations in the packet are not carry files: the latest validated version already carried their findings. A set from before a gate is carried like any other (`contract#loops-and-caps`, carrying across a gate).

You never read an OS review's content. The OS agents own those findings, and repeating them counts one gap twice.

## Step `read-inputs`

1. Take the task from the Next value and the run letter from the first line of the task Revora passes (`run: a`); pass it to the check as `--run a`, `--run b` or `--run single`. `review:prd-final` with no run letter blocks (`AGENTS.md#when-to-stop-or-assume`).
2. If the packet already holds the file you would write, block. Skip the other run's file for this version even when it is in the packet.
3. Read the reviewed document in full, then the design brief (task `prd`).
4. From the run state note: `Side`, every `## Overrides` row, every open item of Kind `finding`, and every `answered` open item (an owner answer is a decision for V03, V04, V08 and X0).
5. Task `prd`: read the approved concept and gate-1 file for V03: the first slice, out of scope, later, chosen rung, measures and carried values.
6. Read only the code facts' `## Repos` and `## Facts` now. `code-reading.md` says when to open the rest.

Evidence: the packet file names, task and run, and the counts of overrides and carry files.

## Step `inventory`

Build the V02 inventory before any other check. Every later check cites it.

1. List every item by kind: US, R, AC (with its Kind and its R), rule, limit, flow, state, timer, value or term, decision, surface, dependency, EQ, open item. A rule is any business rule, guardrail, limit, ruling or behaviour-changing override, and any statement with a rule word from `prd-standard.md#v10`. Search every section, not only R and AC.
2. Give an unnumbered item a temporary ID (`R?1`, `AC?1`) and use it from then on.
3. Build three lookups the checks share:
   - coverage: US → R → AC (V09);
   - term table: each role, entity, status, number, unit, window and boundary → every place it appears (V05, V07, V08);
   - state table: each state → ways in (trigger) → ways out (trigger) → final or not; each timer → start, stop, expiry outcome (V14).
4. Task `prd` only: count the words and AC rows yourself, and compare with the `**Size:**` line and the previous version (`standards/scope-and-size.md`).
5. Task `prd` with a previous version: list each added, changed or removed item by ID, and each new or changed rule. These are the changed lines.
6. From the carry files, record only the ID, the file and the location (section and item IDs) of each finding with Status `open`, `disputed` or `overridden`. Do not read their wording yet, so it does not steer what you find.

Evidence: counts of each kind, the size you counted, the number of changed items, the carry count.

## Step `checks`

### Order

- Task `change`: X0 first. If X0 gives `full-path` or `simpler-option`, run nothing else; `## Checks run` has the X0 row only. If X0 gives `small path holds`, run every check marked "CR: y", in order.
- Task `prd`: V01 to V18 in order.

Run each check on every item it covers (J3). Every run reads the whole document and the whole design brief. Task `change` has no changed lines; read the whole change request every round.

When a previous version exists, run the changed lines, the items that share a term, value, state or actor with them, and the carry locations first, and spend the most care there. Then run every check across the rest of the document. Engineering reads all of it, and a light read of unchanged parts is where two runs differ most.

### Which check owns a gap

Raise each gap once, under the check `prd-standard.md#which-check-owns-a-gap` names. A gap those rules do not name goes under the first check in list order whose text covers it (`standards/severity.md`).

### Method notes

Only how to run a check. What it checks and how to grade it is in the standard.

- **X0.** Re-derive each small-change bar item from code before you read the change request's own bar table and the code facts' searches. Judge items 3 and 7 as `standards/small-change-bar.md` says. An unlisted caller fails item 4 (`prd-standard.md#which-check-owns-a-gap`). For the simpler option, apply `prd-standard.md#x0`; an owner keep logged in the run state or decisions log is respected unless you name new evidence. Write one line per bar item (holds or fails, your search, the location) in the `checks` evidence. Put the failed item, or the simpler option, in the X0 row's Findings cell.
- **V01.** Compare headings with the format file's list. A section holding only "TBD", or "n/a" with no reason, counts as empty.
- **V03.** Write one line per concept point (problem, each measure, each slice part, the solution) and the US or R that carries it. Then read each R against the scope lines and the chosen rung. For a consumer-feedback file, list each ask and where the PRD meets or answers it.
- **V04.** List each decision found outside R and AC (decisions log, answered open items, gate file, review answers), then find the R or AC that carries it. Then put each default, cut and replacing decisions-log row beside the owner answers and gate decisions: quote any it reverses.
- **V05.** For each R and AC, try to write two readings a builder could act on. If you can, put both in the finding. For each term, and every term defined as existing, unchanged or by an EQ, run the trace in `code-reading.md#terms`. For each state or term an OS names and code holds in more than one record, check its V row names the one record builders read; if it does not and the records can disagree, that is two readings.
- **V06.** Read the EQ and open-item rows as well as R and AC. Ask of each: what does the customer see, what does the partner get, by when? An EQ marked decide-before-build that a core-path term depends on is an unstated outcome.
- **V07.** Walk the term table. List each rule or value written out in full outside its home without its ID (`prd-standard.md#one-home-for-each-rule`), searching edge rows, decisions-log rows, open-item rows and diagram nodes too. Each place must give the same value and meaning. Then check each values-table term in every AC that uses it: no wider, no narrower. Then check each R against its AC set: same people, items and conditions.
- **V08.** Group statements by the subject they constrain: an entity, a state, a value or an actor. Put every statement that has a time, window or step order into one more group, "order and timing". Compare every pair inside each group. Check each new or changed rule against every older rule, every decision and every owner answer. Then the overlap pass: a group "failure and fallback", and for every pair of conditional rules on the same figure, screen, message or state, whether both conditions can hold at once. Run each pair of AC on the same input: two that cannot both pass on a main path are a conflict, even when the cause looks like wording. List every AC with a money figure and its sum. Write the pair counts per group in the `checks` evidence.
- **V09 and V10.** From the coverage lookup, mark each US, R and listed item covered or not. For each rule on the main path, write the AC that holds it. For each limit, failure path, branch, state change and edge-case row, mark it `essential` (naming which of the six tests in `prd-standard.md#essential-ac` it meets) or `optional`, and for each essential one write its AC. Open each cited AC and confirm it really tests the case. Then mark every AC in the PRD essential or optional; list the optional ones in one Low "Optional AC to cut" finding.
- **V11.** For each AC, mark Given, When and Then present, specific and observable as a system result.
- **V12.** Put each AC beside its R and compare who, limit, timing and scope word by word. Check today's behaviour claims in code.
- **V13.** List every flow the text describes, with or without a diagram. For each failure and rerun branch, walk the diagram and the AC that tests it side by side. A numbered list detailed enough to stand in for a diagram counts (`prd-standard.md#which-check-owns-a-gap`).
- **V14.** Walk the state table: every state has a trigger in and out unless final, every final state stays final, every timer has a start, a stop and an expiry outcome. For each money-lifecycle state, write what the customer sees and what they are told. Match existing state names to code.
- **V15.** Only the parts the change touches (`prd-standard.md#bugs-and-todays-behaviour`). One record per R: for each case on the standard's list, `can happen` (and where the PRD gives the outcome) or the proof it cannot (J7). For the actor case, search code for every entry point that triggers the action (app, support tools, CSP app, jobs) and list each one.
- **V16.** Write your own list of callers, readers, consumers and old versions that read, write or show what the change alters, from code first. Only then read the code facts' callers and the PRD's surfaces, and compare.
- **V17.** Only the needs this change affects. Check in code whether existing records are touched.
- **V18.** List every user-facing PRD item (AC whose Then a user sees, user-visible states, messages, copy), then find its brief row. Then read each brief row for behaviour no R or AC states.

## Applying severity

Do this for every finding, in the order `standards/severity.md` sets.

1. **Split first (TB5).** If one row holds two problems, make two rows. If one fix would close several rows, make one row and grade it by its worst part.
2. **Named level (TB3).** If the owning check's severity line names a level for this case, note it as the rule ID, then go to step 3: TB10 still has to pass.
3. **Two builds (J1, TB10).** Before any Critical or High, named or not, write Build A, Build B and Seen in the Finding cell. If you cannot, or Seen is only an internal step, tool, channel, label or test value, the level is M at most (L for wording).
4. **Walk the ladder (TB1, TB2).** Sort the path: main or secondary (TB2). Before calling a gap secondary, test the rules TB2 lists first (K3, K4, H1 for a field or list a main-path rule depends on, H3, H4, H7) and name them in the Finding cell. Test K1 to K4, then H1 to H7, then M, then L. The first rule that fires sets the level.
5. **Write the rule.** Put the rule ID in Rule. If two levels both fit, TB10 decides (TB4): the higher when the builds differ on a main path, else the lower. Write Rule as `<rule> borderline`, for example `H6 borderline` or `M borderline`, and list borderline Mediums first in `## Findings`, so the Guide sees them first when it fills `## Carry into solutioning`.
6. **Cheap fix (TB7).** If one line with no product choice closes it, end Question or fix with `cheap fix`. The level stays.
7. **How to build (TB9).** If the answer is only how to build, the level is M at most and Who answers is `engineering`. If the outcome is unstated, keep the level.
8. **Decided elsewhere (TB8).** A decision in the log, an answer or a gate file does not lower the level until R or AC carries it.

Each finding follows J5 and J6: a plain title at the start of Finding, both places for a clash, why it matters, one "A or B?" question. Give each code its meaning in brackets the first time in each finding.

## Who answers

The default is `guide`. Use `owner` only when the answer is an item on `standards/owner-decisions.md#the-owner-list`, or a fact only the owner holds. Use `engineering` when the answer is only how to build (M at most). Use `gate` for a finding the Guide disputed.

Never `OS owner`: OS findings belong to the OS agents. If a gap rests on an OS rule, raise only the product gap (an outcome unstated, a missing AC) and leave the rule to them.

A finding on a logged owner, gate or OS-owner decision is raised only with new evidence, named in Evidence (`contract#findings`).

## Step `merge`

1. Put every finding from every check in one table. Dimension is the one check ID that owns it.
2. Merge rows one fix would close (TB5). Keep the highest level, every location in Where, and the shortest quote that proves it.
3. Now read the carry findings' wording and the PRD's `## Review answers`. Re-check each against this version:

| Earlier finding now | `## Findings` | `## Earlier findings` Status now |
| --- | --- | --- |
| Fixed: you can quote the new text or code that closes it | no row | `closed`, with the quote |
| Cut: the part it was about is gone | no row | `closed`, with the removed ID from the changed lines |
| An `engineering` finding now held in an EQ row | no row | `closed`, with the EQ ID |
| Medium or Low moved to `## Carry into solutioning` | row, Status `open`, the carry row named in Evidence | `open`, with the new F ID |
| Not fixed, or the fix only moved the problem | row, Status `open` | `open`, with the new F ID |
| The Guide disputes it and did not fix it | row, Status `disputed`, same level, Who answers `gate` | `disputed`, with the new F ID |
| An override in the run state names it | row, Status `overridden` | `overridden`, with the new F ID and the OV ID |

   - A carried row in `## Findings` gets a new F ID and `was <file> <ID>` in Evidence.
   - For a disputed row, add one line in Evidence: does the dispute's reason hold against the text, yes or no, and why. Keep the level whatever the answer: engineering does not read our disputes.
   - Write one `## Earlier findings` row per carry finding, per file: Earlier ID is its ID in that file, From is the file name without `.md` (`validation-prd-v2-a`). Two rows may point to the same new F ID.
   - A carry finding you did not re-check is unfinished work; go back and check it.
4. A new row that raises an overridden finding in other words is the same finding: give it Status `overridden`. If the document changed so the override no longer covers it, keep it open and say why.
5. Every literal `|` inside a cell is `\|`.
6. Number F1 and on: Critical, then High, then Medium, then Low; inside each, open before disputed and overridden.
7. Copy every run-state override row into `## Overrides carried forward` unchanged. Header row only if none.

Evidence: rows before and after merging, and the carry findings by status now.

## Step `verdict`

**Blocking open** = rows with Severity Critical or High and Status `open` or `disputed`. `ready` and `small-ok` need zero of both. Apply the verdict rules in `contract#findings`, first that fits:
- task `change`: `full-path`, `simpler-option`, `rework`, `small-ok`;
- task `prd`: `rework`, `ready`.

Then write the file (below).

Evidence: the rule applied and the finding IDs behind it.

## Writing the file

In `formats/validation.md`, with the header from `contract#every-output` (`doc: validation`, `version:` the reviewed document's N, `agent: prd-validator <version from the AGENTS.md header>`, `inputs:` every packet file you used).

- `**Size checked:**` exactly as the format says: your count, or `not applicable` for task `change`.
- `## In short`: as the format says. Also name any check you could only partly run, how many blocking rows are disputed, and the AC count with how many are optional (V10).
- `## Steps run`: `read-inputs`, `inventory`, `checks`, `merge`, `verdict`, `check`, each with evidence. The `checks` evidence holds the counts, the X0 bar lines and the parts read first.
- `## Files read`: every context, standard and format file you read, by its name in your reading list (`contract#every-output`). Code and data go in evidence.
- Last line: `Next: guide:reviewed`.

Run the check command in `AGENTS.md#check-before-handoff`, with one `--prev` per carry file. On exit 1 fix the shape it names, never a finding's substance, and run it again. The last `## Steps run` row is `check | yes | check_output.py exit 0`.
