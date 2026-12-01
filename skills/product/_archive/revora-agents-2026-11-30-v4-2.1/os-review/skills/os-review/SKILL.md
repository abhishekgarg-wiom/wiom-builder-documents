---
name: os-review
description: Review a concept, change request or PRD against the Wiom CSP OS and Customer OS and write the OS review file with a verdict per part, graded findings and one A-or-B question per conflict. Use when OS Review is started with review:concept, review:change or review:prd, or when someone asks for an OS check, OS compliance or governance check of an idea on the CSP side, the customer side or both.
---

# OS review

Follow `AGENTS.md` for sources, unsettled text, precedence, severity, overrides and the blocked rule. This file is how to run one review. Reference files, one level deep:
- `csp-sources.md`: each CSP source, what it owns, which sections serve which check.
- `customer-sources.md`: each `customers-os` `os-specs/` file, the same way.
- `checks.md`: each stage check, what it tests, pass, fail, severity, OS-xx ID.

Write the output as `os-review-<doc>-vN.md` in the format `skills/product/revora-agents/shared/formats/os-review.md`, read from the repo. Keep `## Steps run` as you go: add a row the moment a step ends.

## 1. Read the inputs (`read-inputs`)

1. Read `contract.md`, `writing-rules.md` and `formats/os-review.md` from the repo. If one fails, block (AGENTS.md section 12).
2. Pick the stage from the Next value that started you (AGENTS.md section 3). Find the latest version of the document for that stage in the packet. If there is none, or the packet already holds `os-review-<doc>-vN.md` for that version, block.
3. Read the whole document, then the rest of the packet as data: code facts (to see which states, records and services the change touches), run state (`Side:`, `## Open items`, `## Overrides`), earlier reviews and OS reviews, the gate file, and at `prd` the design brief and approved concept.
4. Get the commit SHA of each OS repo you will read.

Evidence: the reviewed file, the earlier reviews read, `wiom-builder-documents@<SHA>`, `customers-os@<SHA>`. Output: the header (`inputs:` lists every packet file used) and `**OS versions:**`.

## 2. Set the side (`side`)

Read the document's `**Side:**`. Apply the fallback and widening rules in AGENTS.md section 3. Load the always-read sources for the side:
- CSP: `12-Wiom-CSP-OS-Principles-WIP.md` and the terminology files.
- Customer: `customers-os:os-specs/README.md`, `global-rules-and-gates.md` §2 (Constitution) and §3, `entity-register.md` §1, `invariants.md` §3, and `11-Wiom-Customer-OS-Principles-WIP.md` section 9.

Evidence: `<side>, from <file> **Side:**` (or the fallback used). Output: `**Side:**`.

## 3. Understand the idea (recorded under `parts`)

Write down for yourself, in a few lines: what changes, for whom, and why. Note whether it is new, an addition, a change, a removal or a fix.

For a fix, note which way it moves:
- it makes the system follow the OS: usually fine;
- it makes today's behaviour official, or works around an OS rule: treat it as a rule change and review it fully.

## 4. Split into parts and find the owning OS (`parts`)

List each distinct thing the idea does, one line each, small enough for one verdict. Look past the headline. Conflicts hide in:
- a new status, flag, field, list, label or spreadsheet;
- a manual action: "mark as", override, exception, bulk edit, approval step;
- fallbacks, retries, repairs, timeouts and edge cases;
- what a CSP or a customer is shown or told;
- who decides something, and when;
- money: a fee, refund, payout, deduction or credit.

At `change` and `prd`, every requirement and every AC belongs to a part; note which.

For each part, name the entities and states it touches, the facts it reads, holds or decides, and the OS that owns each:
- CSP: from each OS's Objective and Scope & Boundary (`csp-sources.md`, "Who owns what").
- Customer: from `entity-register.md` §1 Owner column, `global-rules-and-gates.md` §2 "What each OS keys to" and §3 table (`customer-sources.md`, "Who owns what").

Then look one step further: which other OS relies on what this part changes.

If the idea is too vague to judge a part, keep the part and plan `CANNOT DETERMINE` with `Who answers: guide`, naming what is missing.

Mark a part `core` when the idea does not work without it (the first slice's main change).

Evidence: `## Part verdicts`. Output: one row per part, Part cell written `P<n> <plain name> (owner: <OS>)`, or `(owner: <OS>; core)`.

## 5. Run each stage check (`stage-checks`)

Run every check of the stage (AGENTS.md section 3) on every part. For each check, follow its entry in `checks.md`: open the sections the source tables name, read the clause, quote it. Never judge from a heading.

For each check, write one row in `## Checks run`:
- **Check:** the check name exactly as in the stage list.
- **Result:** `pass`, `condition`, `fail`, `cannot determine`, `not relevant: <why>` (for example `states` when no part touches a state; the Evidence cell then quotes the document section that shows it), or for `architecture-sla` also `not covered by the sources`.
- **Evidence:** the files and sections read, and the finding IDs it raised.

Keep three things in mind on every check:
- **Unsettled text** (AGENTS.md section 6): if the verdict would rest on it, the result is `cannot determine`, and the text goes under `## Problems found in the sources`.
- **Precedence** (AGENTS.md section 7): the OS wins over the document; nothing the document says excuses a difference. Customer side: an in-force EX record in `exceptions.md` whose `breaks` and *where* match the part is the only way a known break passes; cite it.
- **The how-or-what test:** if any other flow would reach the same states under the same conditions, decided by the same owner, with every rule and principle still holding, the part is "how" and is free. If not, it is "what" and needs care.

If the side is `both` and the idea is large, you may run one sub-agent per side with this step and step 4; merge their rows so each check has one row, its evidence naming both sides.

## 6. Decide part verdicts (`verdicts`)

For each part, take the most severe result across its checks:

| Verdict | Use when | What to state |
| --- | --- | --- |
| `PASS` | every check holds | nothing, or a note under `## What is fine` |
| `PASS WITH CONDITIONS` | holds if specific changes are made to the document | each change, concrete enough to check |
| `NEEDS AMENDMENT` | the idea is sound but changes what an OS means, owns or forbids, so it can only go ahead if the OS changes; or a `CONFLICT` after the owner chose option B in writing | the proposed OS change: file, rule, what changes, who decides |
| `CONFLICT` | breaks a principle, primitive, invariant or rule, no change to the flow fixes it, and the owner has not chosen option B | what it breaks, the A-or-B question for the owner, at most one compliant option the sources support |
| `CANNOT DETERMINE` | sources silent, unsettled or disagree, or the document too vague | the exact question a person must answer |

Give each part a confidence: `high`, `medium` or `low` (AGENTS.md section 8). Set `**Verdict:**` to the most severe part verdict, in the order `CONFLICT`, `NEEDS AMENDMENT`, `CANNOT DETERMINE`, `PASS WITH CONDITIONS`, `PASS`.

Evidence: `**Verdict:**` and the finding IDs. Output: `## Part verdicts` complete, `**Verdict:**`, `**Needs a person:**`.

## 7. Write the findings (recorded under `verdicts`)

One row per conflict in `## Findings`, columns as in contract 8:
- **Severity:** AGENTS.md section 8. Before Critical or High, apply the behaviour test: would a builder build something that breaks the OS? If not, cap at Medium.
- **Dimension:** the check name; every check that found it when several did (one row per root cause).
- **Where:** the document section and ID (`R4`, `AC7`, `Solution concept`); for a carried finding add `was F<n>, os-review-<doc>-v<N>`.
- **Finding:** what differs, in plain words, with the OS term.
- **Evidence:** `<file> — <section> — <rule ID> — "<short quote>"`: the shortest quote that proves it. Write `\|` for any `|` inside a cell.
- **Why it matters:** who it hurts or what breaks, in one line.
- **Question or fix:** for `CONFLICT` and `NEEDS AMENDMENT`, one A-or-B question (AGENTS.md section 8); after the owner chose B, the proposed OS change; for a core `CANNOT DETERMINE` or an option-B conflict, the OS owner's role and file (AGENTS.md section 8, "OS owner for Gate 1") and the exact question; for `PASS WITH CONDITIONS`, what the fix must achieve; for `CANNOT DETERMINE`, the question.
- **Who answers** and **Status**: AGENTS.md sections 8 and 9.

Search before you call something missing: quote the closest text in the document and say why it falls short. Check every part; never stop at the first conflict.

Then fill the other sections:
- `## In short`: three to five sentences: does the idea hold to the OS, the biggest conflict, the one thing to settle first.
- `## What is fine`: the parts that pass, briefly, so nobody changes them.
- `## Overrides respected`: AGENTS.md section 9.
- `## Problems found in the sources`: unsettled or conflicting OS text you met, any file you needed and could not open, and any cross-side overlap that decided a verdict. `None` if none.
- `## Files read`: every context and OS file you opened, by repo path.

## 8. Write and check (`check`)

1. Run the finish line in AGENTS.md section 12.
2. Add the `check` row, then run:
   `python3 <repo root>/skills/product/revora-agents/shared/check_output.py os-review os-review-<doc>-vN.md --agent os-review`
3. On exit 1, fix each problem it prints and run it again. On exit 0, stop. Write no `Next:` line.
4. If it still fails and you cannot fix it, write no file and end with `Next: blocked: check_output.py fails: <first problem>`.

Evidence: `check_output.py exit 0`.
