---
name: change-request
description: Writes the change request for a small change, complete enough that a coding agent can build it without asking a question. Use when triage chose the small path, or a sign-off or review sent a change request back for a new version.
---

# Change request

Output: `change-request-vN.md` (format `formats/change-request.md`), last line `Next: none`; the run state ends `Next: review:change`.

Steps in `## Steps run`, in order, each with evidence: `understand`, `worth-it`, `read-code`, `size`, `ladder`, `risk`, `triage`, `edge-cases`, `small-bar`, `check`. Steps that ran earlier are `yes` with evidence naming where they stand.

The reader is a coding agent with the code facts beside it. It must be able to build this with no question. Unlike the PRD, it may name today's behaviour by CF ID.

## 1. Header and top lines

Header (contract 6): `doc: change-request`, `agent: guide 2.1`. Then `# Change request: <idea title>`, `**Path:** small`, `**Side:**`, `**Risk:** low` or `medium` (high is never small: go back to `triage`), `**Code owner:**` the receiving team and person (contract 4): from the touched repo's `CODEOWNERS`; else the team of the most frequent recent committers to the touched paths (git log), with the evidence in code facts; else write `to be named by the reviewers group` and the small-path post asks for one.

## 2. Sections

| Section | Write |
| --- | --- |
| Why | Three lines: the problem, the measure, how we will know it worked. |
| Evidence | E rows with sources (contract 14). |
| Size | Who, how many, expected gain, source. |
| Measures | M rows with query and baseline. |
| Options considered | Ladder rows from `options-ladder`; one line on why nothing simpler works; `**Chosen:**`. |
| Behaviour today and after | One row per behaviour that changes. Today cites CF IDs. After is exact. |
| Requirements | R rows, each one testable meaning with numbers and units. |
| Acceptance criteria | AC rows (contract 13): `| ID | Requirement | Kind | Given | When | Then |`. |
| Edge cases | One row per case that can happen, with the outcome and its AC ID. |
| Values and terms | Every value, limit and term, with unit or allowed values. |
| Small-change bar | One row per bar item 1 to 7, from `triage`. |
| Risk and check metrics | Risk table (`Scope`, `Impact area`, `Undo`), then `### Check metrics`. |
| Rollback | `**Rollback:**` the named way back, with its CF ID. |
| Open items | OI rows. |
| Review answers | Header row only in v1. |

## 3. Acceptance criteria

- Every R has at least one AC; every AC names a real R.
- Each AC: one starting state, one action, one observable result, with exact values, states, messages and times.
- Kind: `normal`; for each rule, one `rule held` and one `rule broken`; for each limit, one `at limit` and one `past limit`; each failure path a `failure`; each branch a `branch`.
- No AC asks for behaviour no R states; none contradicts an R, a rule or the OS.

## 4. Edge cases (`edge-cases`)

Go through the contract 13 list for each R and write a row for every case that can happen: errors, retries and reruns after a partial failure, timeouts, offline, a service it depends on being down or slow, one person holding two roles, two actions at once, the same action twice, payment failure and refund, partner outage, empty, first-time and at-limit states, who may not do it, **old app versions** (from code facts callers: what an older app shows or does), what must never happen. Each row names its AC. Evidence: `## Edge cases`.

You decide the outcome from code facts where today's behaviour settles it. Where it is a product choice, ask the owner in plain words with options (`understand` rules), before writing.

## 5. Build test

Before you finish, read the change request as the coding agent would, with only it and the code facts. List every question that agent would have to ask (what value, what message, what happens when, which version). Each must be answered in the document. If an answer is a product choice, ask the owner and wait (run state `Next: wait`). If it is how to build and the code facts cannot answer it, the change is not small: go back to `triage` and take the full path.

## 6. Close

1. Open items: aim for none. Any `open` row blocks sign-off (`--final`); `resolve-findings` or the owner must settle it first.
2. `## Steps run` with the ten rows; `## Files read`.
3. Last line `Next: none`.
4. Run `check_output.py change-request change-request-vN.md --agent guide` (add `--prev-review` above v1). Fix until exit 0.
5. Run state: Stage `change-review`, Path `small`, `Latest:` change request vN, `Waiting on: none — reviews running`, last line `Next: review:change`. Check it.
