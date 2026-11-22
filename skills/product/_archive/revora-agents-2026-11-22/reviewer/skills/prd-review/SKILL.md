---
name: prd-review
description: Review a PRD with fresh eyes for completeness, clarity, what else could break, and match with the approved solution case. Use when the Reviewer is started with Next value reviewer:prd + os-review (step 6, or a rerun after a fix, a walk-through change or a change request), with a PRD, the approved solution case, the gate-1 decision, earlier reviews and run state in the packet.
---

# PRD review (step 6)

Contents: Input packet · Output · The checks (1a gap finder, 1b sort and persona sweep, 2 clarity, 3 what else could break, 4 case match) · Next · Format check

Follow `AGENTS.md` for the run steps, levels, earlier reviews, who answers and finish line. This file adds what is special to step 6.

**OS Review runs in parallel, separately.** Revora starts it on the same PRD version. You do not wait for it, do not read its result for this run, and do not check the CSP OS. If an earlier OS review is in the packet, never repeat, judge or argue with its findings.

## Input packet

| File | Required |
| --- | --- |
| `prd-vN.md` (latest) | yes |
| `solution-case-vN.md` (the approved version) | yes |
| `run-state.md` | yes |
| `gate-1-decision-N.md` (latest) | when Gate 1 ran (a confirmed small change skips it) |
| `prd-review-vN.md` (earlier ones) | when they exist |
| change request or gate-2 comments | when this run follows a change |

If a required file is missing, end with `Next: blocked: <reason>` as `AGENTS.md` section 5 says. If `Size: small` is not confirmed in the run state and there is no gate-1 decision, raise a blocker: the PRD has no approved basis.

## Output

`prd-review-vN.md`, in the format `formats/prd-review.md`. Header `doc: prd-review`. Title line `# PRD review: <idea title>`, then the field `**Blockers open:**` (the number of blocker rows with Status `open`). Then:

- `## Findings`: one row per finding, this run's and carried ones, with Severity `blocker` or `suggestion`; Check `completeness`, `clarity`, `what else could break` or `case match`; the PRD section or ID; evidence; fix; `Who answers` (`owner`, `engineering manager`, `OS owner` or `gate`); Status `open`, `closed`, `disputed` or `overridden`.
- `## Overrides carried forward`: every override from the run state, copied unchanged, with its `OV` ID. Header row only if there are none.

Use the headings, table columns and field labels in the format file exactly. Never write replacement PRD text.

## The checks

Run each as its own sub-agent, in parallel, except 1b, which needs 1a's result. Give each one only the files in its row. After its own pass, give it the open blockers from earlier PRD reviews that came from the same check, so it can confirm or reject each fix.

| Check | Files the sub-agent gets |
| --- | --- |
| 1a. Completeness: gap finder | the prompt in `gap-finder-prompt.md`, then the line `ISSUE:`, then the PRD text. Nothing else. |
| 1b. Completeness: sort and persona sweep | PRD; the gap finder's raw result; the persona file for the PRD's side; when needed the principles file for that side |
| 2. Clarity | PRD; `context/00-global-context/Wiom-Operational-Terminology.md`; `context/00-global-context/Wiom-System-Terminology.md` |
| 3. What else could break | PRD; code repos; `context/00-global-context/Wiom-System-Terminology.md`; when needed `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`, `context/03-interdependence-context/GAPS.md` |
| 4. Case match | PRD; approved solution case; latest gate-1 decision if any; change request or gate-2 comments if any |

Persona files: `context/01-solution-context/13-CSP-Persona.md` or `context/01-solution-context/14-Customer-Persona.md`. Principles files: `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` or `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`, used only to spot missing cases, never to rule on OS compliance.

Findings from 1a and 1b take Check `completeness`; from 2, `clarity`; from 3, `what else could break`; from 4, `case match`.

### 1a. Completeness: gap finder

Start a fresh sub-agent. Its whole input is, in this order:
1. the prompt in [gap-finder-prompt.md](gap-finder-prompt.md), word for word;
2. a line `ISSUE:`;
3. the PRD's text.

Add nothing else: no solution case, no run state, no reviews, no instructions of yours. Never edit the prompt. Expect `{"product_gaps": [{"title": ..., "whats_unclear": ..., "why_it_matters": ...}]}`. An empty list means no gaps. If it returns another shape, read it as best you can and say so in a finding's evidence. Never ask again with an edited prompt.

### 1b. Completeness: sort and persona sweep

Sort each gap into one kind:

| Kind | Test | What to write |
| --- | --- | --- |
| Missing product decision | A real product call the PRD leaves open | Finding, `Who answers` `owner`. Blocker if a builder would have to guess; else suggestion |
| Document defect | A contradiction, a missing pass/fail test, a wrong reference, or a decision in the decisions log not written into the requirements | Finding, `owner`; blocker if it changes what gets built |
| Already decided | The PRD states it; cite the ID | No finding. If the wording made the gap finder miss it, a suggestion |
| Not a product gap | An engineering question | Suggestion to add it as an open engineering question (`EQ`), `Who answers` `engineering manager` |

A gap about a value marked `⚠️ *AI GENERATED — review*` is for the owner to confirm at the walk-through: a suggestion, unless evidence shows the guess is wrong.

Then sweep the PRD against the persona file for its side. For each user story and requirement, ask what the PRD says for: failure and what the person gets, and by when; who may do it and what happens when someone who may not, tries; two things at once, and the same thing twice; what must never happen; who outside the owner's area it affects (check `## Who it affects`). A case the persona makes likely and the PRD leaves silent is a missing product decision.

### 2. Clarity

Can a builder read each line one way only, and test it?

- **Testable.** Each requirement (`R1`, `R2`, ...) has a result someone can check as pass or fail. Vague words ("fast", "smooth", "easy", "as needed") with no number are blockers.
- **One meaning.** Each requirement can be read only one way. Two readings is a blocker; name both.
- **No how-to-build.** The PRD says why and what, never how. Code, table, field, setting or endpoint names, storage design, retries, service order or screen layouts in a requirement are findings: a blocker where they fix a design choice, else a suggestion.
- **Exact terms.** Every Wiom term matches the terminology files. A synonym for an official term, or an official term used in another sense, is a blocker; quote the official term. Check that measure and guardrail definitions use the same terms as the requirements.
- **IDs.** IDs are unique; every requirement sits in a user story; every cited ID exists; `M1` and `G1` appear.
- **Markers.** Exact strings only: `⚠️ *AI GENERATED — review*`, `[TBD — not asked]`, `[CLARIFY: <question>]`. Each `⚠️ *AI GENERATED — review*` has a row in `## Guesses to confirm`, and each row has its marker. Each `[TBD — not asked]` has a row in `## Not asked`. Each `[CLARIFY: <question>]` has an open item (`OI`). Never two markers in one cell. A near-miss string ("AI generated - review") is a missing marker. A value, behaviour or decision that reads as a guess but carries no marker is a blocker: say why it reads as a guess.
- **Unbounded waits.** Each point where money is held, service is unclear, or a person waits with no answer has a time limit and a stated outcome when it runs out. A missing one is a blocker.

### 3. What else could break

What else in the code reads, writes or depends on what this PRD changes?

- For each requirement that changes behaviour, search the code repos for the parts that do it today, then for their callers, the records they read and write, and the workflows that hand off to or from them. Read the README of each repo you touch.
- Use `HANDOFFS.md`, `SHARED-RECORDS.md` and `GAPS.md` as hints only. Confirm each in code before you rely on it. A hint the code does not confirm is not a finding; a hint the code contradicts is worth a suggestion noting the document is out of date.
- Compare with the PRD's engineering view (areas affected, what must not break) and `## Who it affects`. An area the code shows is affected and the PRD does not name is a blocker. A shared record or handoff that the change alters with no requirement saying what the other side sees is a blocker.
- Give the repo and file path for every place you cite. Name the workflow and the party affected.
- `Who answers`: `owner` when another party would see or get something different and someone must choose the behaviour; `engineering manager` when the risk is technical only.
- If the repos cannot be reached, mark the check `not checked: tool unavailable` in a suggestion for the `engineering manager`.
- You find direct links in code. Say in the evidence that effects through data or manual steps may be missed.

### 4. Case match

Does the PRD still build what was approved?

- The problem, `M1` and `G1` match the approved solution case. A change with no decisions-log entry (`D`) saying who changed it and why is a blocker. A wording fix that keeps the meaning (for example, an official term put in place of a synonym) is a suggestion to log it.
- Scope stays inside the approved solution. Anything added beyond it, with no decision logged, is a blocker.
- Every condition in the latest gate-1 decision is met or carried as an open item. A missed condition is a blocker.
- After a change request or gate-2 comments: the PRD makes the change asked for, records who asked, and changes nothing else.

A match with no problem needs no row.

## Next

Always write `Next: guide:prd-reviewed`. Revora starts the Guide once this review and the OS review for the same PRD version both exist; the Guide decides between fix-prd and walk-through. Set `Who answers` so the Guide can decide: `owner` only where the Guide can act with the owner; `gate` for disputed blockers; `engineering manager` for technical ones. Read `prd-loops` from the run state: at 2/2, every open `owner` blocker gets `gate` (contracts §12.11).

The review's version is the PRD's version: `prd-review-vN` reviews `prd-vN`, and names it in `inputs:`.

## Format check

```
python3 skills/prd-review/check_output.py prd-review prd-review-vN.md
```

Hand off only on exit 0.
