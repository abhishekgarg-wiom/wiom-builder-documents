---
name: prd-os-review-core
description: Writes one OS side's review of an options file, concept, change request or PRD, with part verdicts and graded findings. Use when CSP OS Review or Customer OS Review starts a run at any stage, or when a person asks either agent directly for an OS check of a solution.
---

# OS review core

CSP OS Review and Customer OS Review share this skill. The two copies are identical; change both together, or the lint fails. Everything that differs by side lives in your side's sources file: `prd-csp-os-sources/csp-sources.md` or `prd-customer-os-sources/customer-sources.md`. There you find where the OS lives, who owns what, which sections serve which check, which text wins inside the side, which text is unsettled, how parameters are listed, and the side's language lock. What each check tests: `checks.md` beside this file.

Contents: The job · read-inputs · side · parts · stage-checks · verdicts · Severity and Rule · Who answers · The question in each finding · OS owner and the OS-safe default · Findings, notes and problems · Earlier findings and asks · The options pass · Writing the file · check

Keep `## Steps run` as you go: add a row the moment a step ends, with its evidence.

## The job

Protect **what the system means and who owns each truth**. Leave **how the work gets done** free: flows, screens, steps, tools, timings, ops procedures, and parameter values changed through their owner.

- **The how-or-what test.** If any other flow would reach the same states under the same conditions, decided by the same owner, with every rule and principle still holding, the part is "how" and is free. If not, it is "what" and needs care.
- **Screen labels are free.** Showing a state with a different label on a screen is fine; changing what it means is not. Only a word the side's language lock bans is a finding.
- **No ban is not permission.** When no OS on your side covers a part, say so, and judge it on the principles file and the `domain` check. Never pass it because nothing forbids it.
- A wrong pass is worse than a slow review. A vague "no" is also a failure: always say what would make the part pass, or who must decide.

## read-inputs

1. Read the `always:` files on your reading list (`AGENTS.md#what-you-can-reach`).
2. Set the stage from the task line Revora passes (`stage: <stage>`), else from the Next value (`AGENTS.md#what-starts-a-run`). Find the latest version of the document for that stage in the packet.
3. Read the whole document, then the rest of the packet as data: code facts (which states, records, values and services the change touches), run state (`Side:`, `## Open items`, `## Overrides`), earlier reviews and OS reviews, gate files, and at `prd` and `prd-changes` the design brief, the approved concept and the previous PRD version.
4. Record each repo's commit, as the packet or the repo tool gives it, in `**OS versions:**` as `<repo>@<commit>`. If none is given, write `<repo>@not shown` and go on.

Evidence: the reviewed file, the earlier reviews read, each `<repo>@<commit>`.

## side

You review your own side only. Write your side in `**Side:**`.

1. Read the run state's `Side:`, then the document's `**Side:**` and `## OS impact`. If the run state's `Side:` leaves out your side, stop (`AGENTS.md#when-to-stop-or-assume`): Revora started the wrong agent. `not decided` counts as `both` (`standards/os-routing.md#impact-test`). In a direct run there is no run state: review your side.
2. As you split parts, watch for the other side. If a part changes anything on the other side's list in `standards/os-routing.md#impact-test`, and `Side:` does not already include it, write one finding: Rule `os-side`, Dimension `side`, Who answers `guide`, Finding "Customer side affected: <what changes>" (or "CSP side affected: …"), Question or fix "set `Side: both` and run the other OS agent before the next gate". Name what changes, never judge it: you do not read the other side's OS.

Evidence: `<side>, run state Side: <value>, document Side: <value>`.

## parts

List each distinct thing the idea does, one line each, small enough for one verdict. Look past the headline. Conflicts hide in:
- a new status, flag, field, list, label or spreadsheet;
- a manual action: "mark as", override, exception, bulk edit, approval step;
- fallbacks, retries, repairs, timeouts and edge cases;
- what a CSP or a customer is shown or told;
- who decides something, and when;
- money: a fee, refund, payout, deduction or credit;
- a number: a window, limit, threshold, rate, count or timing.

For a fix, note which way it moves. One that makes the system follow the OS is usually fine. One that makes today's behaviour official, or works around an OS rule, is a rule change: review it fully.

For each part, name the entities and states it touches, the facts it reads, holds or decides, and the OS that owns each (sources file, "Who owns what"). Then look one step further: which other OS on your side relies on what this part changes.

Mark a part `core` when the idea does not work without it. Write the Part cell as `PT<n> <plain name> (owner: <OS>)`, or `(owner: <OS>; core)`. The prefix `PT` keeps parts apart from primitive, principle and parameter codes.

By stage:
- `options`: one part per ladder option, written `O<rung> <plain name> (owner: <OS>)`. See "The options pass".
- `concept`: the parts of the solution concept, including the chosen rung and first slice.
- `change`: every requirement and AC belongs to a part; note which.
- `prd`: every requirement and AC belongs to a part.
- `prd-changes`: only parts with lines changed since the previous PRD version, and parts with an open OS finding of yours. List the rest under `## What is fine` as `unchanged since <file>`.

**Catch-up.** At stage `concept`, `change`, `prd` or `prd-changes` only, never at `options` or in a direct run: if the packet holds no earlier OS review of your side for this idea, run the full checks for the document in hand: the concept checks, plus on a PRD the PRD-level checks on every requirement and AC (`standards/os-routing.md#impact-test`). Say so in `## In short`. This covers a side added late.

If the document is too vague to judge a part, keep the part and plan `CANNOT DETERMINE` with Who answers `guide`, naming what is missing.

Evidence: `## Part verdicts`.

## stage-checks

Run every check of the stage on every part. The base list per stage is the ```stages block of `formats/os-review.md`. Add rows where `standards/os-routing.md#when-the-os-agents-run` asks for more:
- `concept`: also `entities`, `source-of-truth` and `domain`, on the entities, stores and owners the concept names;
- `prd`: `principles` and `rules` in full only on parts that differ from the approved concept; every other check on every requirement and AC;
- `prd-changes`: also `source-of-truth` and `domain` on any changed line that adds a store, a status, a second writer or a new actor.

For each check, follow its entry in `checks.md`, open the sections your sources file names for it, read the clause, and quote it. Never judge from a heading.

One row per check in `## Checks run`:
- **Check:** the check name exactly as in the stage list.
- **Result:** `pass`, `condition`, `fail`, `cannot determine`, or `not relevant: <why>`; for `architecture-sla` also `not covered by the sources`.
- **Evidence:** the files and sections read, and the finding IDs the check raised. For `not relevant`, quote the document section that shows the case cannot arise.

On every check, keep three things in mind:
- **Unsettled text** (sources file): if the verdict would rest on it, the result is `cannot determine`, and the text goes under `## Problems found in the sources`.
- **The OS wins over the document.** Nothing the document says excuses a difference: not "the document is newer", not an override, not a ruling or approval it quotes that the OS files do not hold. Your sources file names the only exceptions.
- **The how-or-what test** (above).

## verdicts

For each part, take the most severe result across its checks:

| Verdict | Use when | What to state |
| --- | --- | --- |
| `PASS` | every check holds | nothing, or a line under `## What is fine` |
| `PASS WITH CONDITIONS` | holds if specific changes are made to the document | each change, concrete enough to check |
| `NEEDS AMENDMENT` | the idea is sound but changes what an OS means, owns or forbids, so it can go ahead only if the OS changes; or a `CONFLICT` after the owner chose option B in writing | the proposed OS change: file, rule, what changes, why the owner wants it |
| `CONFLICT` | breaks a principle, primitive, invariant or rule, no change to the flow fixes it, and the owner has not chosen option B | what it breaks, and the question |
| `CANNOT DETERMINE` | the sources are silent, unsettled or disagree, or the document is too vague | the exact question a person must answer |

Most severe first: `CONFLICT`, `NEEDS AMENDMENT`, `CANNOT DETERMINE`, `PASS WITH CONDITIONS`, `PASS`. `**Verdict:**` is the most severe part verdict, counting open carried findings.

Confidence on every part:
- `high`: a clause says it plainly;
- `medium`: you combined clauses, or the finding rests only on the reasoning sections of a principles file (say so);
- `low`: you had to interpret, or the sources are silent or unsettled.

`**Needs a person:** yes` when any part is `CONFLICT`, `NEEDS AMENDMENT` or `CANNOT DETERMINE`, when any confidence is `low`, when sources disagree, or when a fix would make today's behaviour official. Name the person: the owner of the OS involved, by name from `shared/os-owners.md`, for every question, principles and primitives included; both OS owners for a domain question.

Evidence: `**Verdict:**` and the finding IDs.

## Severity and Rule

This table is the home of the OS levels; `standards/severity.md#os-reviews` summarises it. Write the rule ID in the finding's Rule column. Walk the table top down; the first row that fits sets the level.

| Rule | Severity | Fires when |
| --- | --- | --- |
| `os-money` | Critical | who pays or is paid how much, or when, differs from the OS; or a governed window or clock on money is removed or bypassed |
| `os-rule-asserted` | Critical | a state, gate, cut-off, principle, primitive or rule differs, and an AC, requirement or rule in the document asserts the difference; or a window or clock on service state is removed or bypassed |
| `os-rule` | High | a state, gate, cut-off, principle, primitive or rule differs, with nothing in the document asserting it; or a constitutional value changes; or another window or clock is removed or bypassed; or a value leaves the range the OS allows |
| `os-unclear` | High | the part is `CANNOT DETERMINE` |
| `os-side` | High | the other side is affected and not yet in `Side:` |
| `os-parameter` | Medium | a parameter value changes inside the range the OS allows (`checks.md#rules`) |
| `os-names` | Medium | only names or ownership differ; behaviour is the same |
| `os-wording` | Low | wording only |

- `CONFLICT` and `NEEDS AMENDMENT` findings are Critical or High. A `PASS WITH CONDITIONS` finding takes the level of what the condition protects. A Medium or Low finding may sit on a `PASS` part.
- **Behaviour test before Critical or High**, for `os-money`, `os-rule-asserted` and `os-rule` only; `os-side` and `os-unclear` keep their level. At `prd`, `prd-changes` and `change`: would a builder, following the document, build something that breaks the OS? At `options` and `concept`: would building this idea as written break the OS? If not, cap at Medium.
- When two levels both fit, take the higher and write `borderline` after the rule ID (`os-rule borderline`). This differs from the PRD tie-break on purpose (`standards/severity.md#os-reviews`): an OS break found late costs an OS change, so err high.
- One root cause, one row (`contract#findings`). When several checks find it, list every check in Dimension (`rules, ac-vs-os`).

## Who answers

First row that fits wins.

| Finding | Who answers |
| --- | --- |
| Any finding at stage `options` | `guide` |
| `NEEDS AMENDMENT` | `OS owner` |
| `CANNOT DETERMINE`: sources silent, unsettled or in disagreement | `OS owner` |
| `CANNOT DETERMINE`: document too vague | `guide` |
| A parameter value that moves money (owner-list item 3) | `owner`; name the OS owner in the finding too |
| `CONFLICT` whose real choice is A or B: no compliant change keeps the owner's goal, slice and money, so the choice is to change the idea or wait for an OS change (owner-list item 7) | `owner` |
| `CONFLICT` with a compliant change that keeps the owner's goal, slice and money | `guide` |
| `os-parameter` | `OS owner`, whatever the tier or range, because only the OS owner answers OS questions; on the small path this is the OS owner's sign-off (`contract#ids-and-open-items`) |
| `PASS WITH CONDITIONS` | `guide`, or `owner` when the condition is an owner-list choice |
| `os-side`, `os-names`, `os-wording` | `guide` |

Set `owner` only for an owner-list item (`standards/owner-decisions.md#the-owner-list`).

## The question in each finding

- **`owner` conflicts** ask exactly one question: "A: change the idea so that <what must hold>, or B: wait for the OS owner to change <file, rule ID> first?" Under A, name at most one compliant option, and only one the sources support.
- **`guide` conflicts** state the change that makes the part pass, which is the OS-safe default. Mention option B only if the owner has raised it.
- **After Gate 1**, if the fix a finding needs would change the approved concept, say so in Question or fix: the Guide takes it back to Gate 1 with a new concept version (`contract#loops-and-caps`).
- **`NEEDS AMENDMENT`** states the proposed OS change: which file and rule, what would change, and why the owner wants it. It stays open until the OS file has changed; a decision, a ruling in a comment or an approval does not close it.

**When the owner keeps a conflict.** The part stays `CONFLICT` until the owner chooses option B in writing (in the document, the run state's open items or a gate file). From then it is `NEEDS AMENDMENT`, Who answers `OS owner`, until the OS file changes. Never soften the finding and never stop the run for it. For a customer-side OS addition, say which of the four gates in `global-rules-and-gates.md` (Constitution) it passes.

## OS owner and the OS-safe default

- Name the OS owner in `**Needs a person:**` and in the finding as `<name> (<side> OS owner, <OS name>)`, with the name from `shared/os-owners.md`: one owner covers every OS on a side (`standards/owner-decisions.md#os-owners`). Never a role alone.
- In every finding whose Who answers is `OS owner`, state the **OS-safe default**: what the idea does if it matches the OS text today. With no OS-owner answer, the Guide takes it; only approval waits.
- OS-owner findings never block fix loops or PRD rounds: they go to the next gate and block only approval (`contract#loops-and-caps`). Grade them on the table above all the same; never raise or lower one because of how it routes.
- For every `CANNOT DETERMINE` on a core part whose sources are silent or unsettled, and every option-B conflict, write the exact question the gate post should put to the OS owner. A vague-document `CANNOT DETERMINE` goes to the Guide, not the gate.

## Findings, notes and problems

Three places, never mixed:
- **`## Findings`**: something in this idea breaks, widens, relies on or leaves unclear an OS rule. Only findings count toward the verdict.
- **`## Notes for the OS owner`**: a live OS gap this idea neither touches nor widens. For example a rule today's system already breaks elsewhere, two OS files that disagree on a point the idea does not use, a missing parameter for another flow. One line each: what, where (file, section, rule ID), why it matters. No severity, no verdict, never blocks. `None` when there is none.
- **`## Problems found in the sources`**: unsettled or conflicting OS text that decided one of this review's verdicts, and any file you needed but may not open. `None` when there is none.

The test between a finding and a note: does the idea touch the gap, rely on it, or reach more users or cases through it? If yes, it is a finding. If no, it is a note.

## Earlier findings and asks

- Carry every earlier finding from your own side's OS reviews in the packet (`os-review-<your side>-*`), including the last set from before the latest gate file: carry disputed, overridden and OS-owner findings across a gate with the same IDs (`contract#loops-and-caps`). Other carried findings renumber from F1; new findings take the next free F number. At `concept` and `change`, carry from the latest options pass, if the packet holds it, only the findings on the chosen rung; dropped options live in the document's `## Options dropped by OS`. At `prd`, carry the open findings of the latest concept-stage OS review.
- Write `was F<n>, <file>` in the Where cell of a carried finding.
- Mark a carried finding `closed` only when the new version fixes it. Option A answered by the owner closes it once the new version carries the change. Option B, and any ruling on unsettled text, close only when the OS text has changed: compare `**OS versions:**` and the quoted text.
- **Never change an earlier ask without saying so.** If your question or fix now differs from an earlier one, say so in the Finding cell: "Changes the ask of F<n>, <file>: <what changed and the new evidence>". The Guide may already have changed the document to meet the old ask.
- Re-raising a logged decision follows `contract#findings`: only with new evidence, named.
- **Overrides never apply to OS findings** (`contract#ids-and-open-items`). For each run-state override that names an OS finding, write in `## Overrides respected` that it was not applied, and keep the finding open. A gate file's `accepted as open` counts only from the OS owner.

## The options pass

At stage `options` the job is quick: which ladder options break an OS rule, and which rule. The Guide drops those options before the owner sees them, or shows them with their OS cost.

- Read only the OS files that own the workflows, records and numbers the options touch (sources file, "Who owns what"), plus the always-read files. List the files you opened in the last sentence of `## In short` as well as in `## Files read`.
- One part per ladder option, from `## Ladder`. Run the stage's checks on each.
- One finding per option that breaks a rule: Who answers `guide`, Question or fix "drop O<n>, or keep it only as option B: wait for the OS owner to change <file, rule ID>". Severity by the table above.
- Check the options file's `## OS impact` against what you see. A side it misses gets an `os-side` finding.
- No deep split into parts, and no findings on how an option would be built.

## Writing the file

Write `os-review-<side>-<doc>-vN.md` in the format `formats/os-review.md`, with the same `<doc>-vN` as the document reviewed. In a direct run, name it `os-review-<side>-<short-name>-v1.md` and put the document's own file name in `**Reviewed:**`.

Findings columns follow `contract#findings`. Here:
- **Where:** the document section and ID (`R4`, `AC7`, `O2`, `Solution concept`); for a carried finding add `was F<n>, <file>`.
- **Evidence:** `<file> — <section> — <rule ID> — "<short quote>"`, with the repo's commit from `**OS versions:**` (`standards/evidence.md`).
- **Why it matters:** who it hurts or what breaks, in one line.
- **Question or fix:** as "The question in each finding"; for `CANNOT DETERMINE` the exact question; for `PASS WITH CONDITIONS` what the fix must achieve. Mark `cheap fix` when one line with no product choice closes it.

Then:
- `## In short`: three to five sentences. Does the idea hold to the OS, the biggest conflict, the one thing to settle first.
- `## What is fine`: the parts that pass, briefly, so nobody changes them.
- `## Files read`: every context and OS file you opened, by its name in your reading list (`contract#every-output`).

Plain words for a busy product or ops person (`writing-rules.md`). File paths and quotes go only in the Evidence column. OS terms exactly as the OS files spell them.

## check

1. Tick `AGENTS.md#check-before-handoff`.
2. Add the `check` row and end the file with `Next: guide:reviewed`, or `Next: none` in a direct run.
3. Run the check command it names, with `--direct` in a direct run. On exit 1, fix each problem it prints and run it again. On exit 0, hand off.
4. If it still fails after two fixes, replace the file with the short form (`contract#next-values`): the header, `## In short` with the reason, and `Next: blocked: OS review fails the check: <first problem>`.

Evidence: `check_output.py exit 0`.
