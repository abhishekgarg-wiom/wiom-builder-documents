---
name: validation-review
description: Review a solution case with fresh eyes and recommend go, rework or stop, and confirm or reject a proposed small change. Use when the Reviewer is started with Next value reviewer:validation (step 2), with a solution case, run state and any earlier validation reviews in the packet.
---

# Validation review (step 2)

Contents: Input packet · Output · The four checks (Evidence, Measure, Strategy fit, Already exists) · Verdict · Small change · Next · Format check

Follow `AGENTS.md` for the run steps, levels, earlier reviews, who answers, loop caps and finish line. This file adds what is special to step 2.

## Input packet

| File | Required |
| --- | --- |
| `solution-case-vN.md` (latest) | yes |
| `run-state.md` | yes |
| `validation-review-vN.md` (earlier ones) | when they exist |
| `gate-1-decision-N.md` | when Gate 1 sent the case back for rework |

If a required file is missing, end with `Next: blocked: <reason>` as `AGENTS.md` section 5 says. The case's `## Review answers` table holds the Guide's answer to each earlier finding; read it when you check earlier reviews.

## Output

`validation-review-vN.md`, in the format `formats/validation-review.md`. Header `doc: validation-review`. Title line `# Validation review: <idea title>`. Above the first section, the fields `**Verdict:**` (`go`, `rework` or `stop`), `**Reason:**` and `**Blockers open:**` (the number of blocker rows with Status `open`). Then:

- `## Checks`: exactly four rows, `Evidence`, `Measure`, `Strategy fit`, `Already exists`, each with Result `pass`, `concern` or `fail` and the evidence.
- `## Findings`: one row per finding, this run's and carried ones, with Severity `blocker` or `suggestion`, the section of the case, evidence, fix, `Who answers` (`owner`, `engineering manager`, `OS owner` or `gate`), and Status `open`, `closed`, `disputed` or `overridden`. Open blockers for Gate 1 are the rows with `Who answers` `gate` or `engineering manager`.
- `## Small change call`: the field `**Small change:**` (`confirmed`, `rejected` or `not proposed`) and the reason against the six conditions.
- `## Smaller first version`: one, if you see it; otherwise `None seen.`

Use the headings, table columns and field labels in the format file exactly. Do not rewrite the case.

## The four checks

Run each as its own sub-agent, in parallel. Give each one only the files in its row, plus its instructions below. After its own pass, give it the open blockers from earlier validation reviews that came from the same check, and the matching `## Review answers` rows, so it can confirm or reject each fix.

| Check | Files the sub-agent gets |
| --- | --- |
| Evidence | solution case; `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; `context/00-global-context/00-Wiom-Company-Context.md`; Wiom Analytics MCP |
| Measure | solution case; `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; Wiom Analytics MCP |
| Strategy fit | solution case; `context/00-global-context/00-Wiom-Company-Context.md`; `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md` |
| Already exists | solution case; `context/00-global-context/Wiom-System-Terminology.md`; code repos; when needed `context/00-global-context/03-Wiom-Platform-Overview.md` |

A check's result is `fail` when it raises at least one blocker, `concern` when it raises only suggestions or could not check a point (`not checked: tool unavailable`), and `pass` when it raises nothing. Each result names what the check looked at.

### Evidence

Does the evidence show the problem is real, as big as the case says, and for the people the case names?

- Every evidence item (`E1`, `E2`, ...) carries one tag: `from data`, `from the owner, not checked`, or `not checked: tool unavailable`. A missing or other tag is a blocker.
- `from data`: the source must be named. Re-run the query through the Wiom Analytics MCP where the metric exists. If your number differs in a way that changes the argument, or the data does not say what the case claims, raise a blocker and show both numbers and your query.
- `from the owner, not checked` or `not checked: tool unavailable`: try to check it through the MCP. If the data confirms it, say so as a suggestion to re-tag it. If the data contradicts it, raise a blocker. If you cannot check it and the problem rests on it alone, raise a blocker that names what data would settle it.
- Test each claim against the evidence principles file: canonical or reported; does the denominator move too; mix before behaviour; silence as a reading or a broken pipe; a metric moved or the thing moved; read the metric's own description; a recharge gap is not churn; a pilot is evidence, not policy. Name the principle a finding rests on.
- Check that the evidence is about the problem, not about the solution. A case that argues for its solution with no evidence of the problem is a blocker.

### Measure

Can the success measure and the guardrail show, in the time window, whether the change worked?

- `M1` has all six parts: metric, definition, baseline, target, time window, data source. A missing part is a blocker.
- **Tracked?** Find the metric with `list_metrics` and `describe_metric`. If it does not exist, or its definition differs from the case's, raise a blocker, unless the case says how and when it will be tracked; then it is a suggestion. Where tracking needs engineering work, `Who answers` is `engineering manager`.
- **Baseline?** Re-run the baseline. If it differs in a way that changes the target, raise a blocker with both numbers and your query.
- **Guardrail?** `G1` is named, tracked, and is a number that could get worse because of this change. A missing or untracked guardrail is a blocker.
- **Can it move?** The change acts on what the metric counts. The volume in the time window is large enough to see the target change from the baseline. A metric the change cannot reach, or a target the volume cannot show, is a blocker.

### Strategy fit

Does the idea fit what Wiom is trying to do and the tradeoffs it has chosen?

- Read the company context and the strategic tradeoffs. Name each tradeoff the idea leans on or works against, and quote it.
- An idea that works against a stated tradeoff without saying why is a blocker. One that leans on a tradeoff but serves a goal the company does not name is a suggestion.
- Do not check the CSP OS or any OS principle. OS Review does that later.

### Already exists

Does something in the code already do this, or a large part of it? What in the code does the change touch?

- Search the code repos for the behaviour, the screens and the records the case names. Read the README of each repo you find. Use the exact terms from the system terminology file to search.
- Compare with the case's "what exists today" and "who it affects". Something that exists and the case does not mention is a blocker. A workflow or system the change touches and the case does not name is a blocker.
- For each place you cite, give the repo and file path. A document is a hint; confirm it in code.
- Return the workflows and systems the change touches, and whether it needs any new system or data. The small-change call uses this.

## Verdict

Recommend one verdict. People decide at Gate 1; you recommend.

- `go`: the problem is real, the measure works, it fits strategy, and it does not already exist. Any blockers left can be fixed without changing the idea.
- `rework`: the idea may be worth doing, but the case must change in substance: the evidence does not hold, the measure cannot work, it overlaps something that exists, or strategy fit is in doubt.
- `stop`: the evidence shows the problem is not real or not worth solving, it already exists, or it works against strategy in a way no rework fixes.

`**Reason:**` gives the reason in one or two sentences, pointing to findings by ID. A `rework` or `stop` verdict always has at least one blocker behind it.

## Small change

Read `Size:` in the solution case.

- Not `small`: write `**Small change:** not proposed`. If the case looks small to you, you may say so in a suggestion. Never confirm a size the Guide did not propose.
- `small`: write `confirmed` only if all six hold, and give the evidence for each (contracts section 7):
  1. it changes existing behaviour in one workflow and the systems that workflow already uses (already-exists check);
  2. it needs no new system or data (already-exists check);
  3. the measure is already tracked (measure check);
  4. strategy fit raises no concern (strategy-fit result is `pass`);
  5. the verdict is `go`;
  6. no blocker row is `open` or `disputed`.

  If any one fails, is in doubt, or rests on a point marked `not checked: tool unavailable`, write `rejected` and name the condition. A rejected small change goes to Gate 1.

## Next

Apply in this order and write one value:

1. `**Verdict:** stop` → `Next: gate-1`, whatever the blockers (contracts §12.8). Only people stop an idea.
2. `**Small change:** confirmed` → `Next: guide:specify`
3. At least one open blocker with `Who answers` `owner`, and `validation-loops` (from the run state) below 2 → `Next: guide:fix-case`
4. Otherwise → `Next: gate-1`

At the cap (`validation-loops 2/2`), change `Who answers` on each open `owner` blocker to `gate`.

The review's version is the solution case's version: `validation-review-vN` reviews `solution-case-vN`.

## Format check

```
python3 skills/validation-review/check_output.py validation-review validation-review-vN.md
```

Hand off only on exit 0.
