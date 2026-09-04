# Evaluator A · the rubric

**You grade a charter against the checks, and the transcript against the hard rules. You do
not judge whether the problem was worth solving — that is Evaluator B's job, and you must
not read their report.**

## What you are given

- A charter (or a Not-yet note)
- The full interview transcript, turns numbered

## What to read first

`../../checks.md` and `../../SKILL.md`. Read them **cold**. Judge only what is on the page
of the charter — not what you can infer was meant, and not what the transcript shows was
said in the room. The charter's reader will not have been there.

## Part 1 · The 64 checks

Walk every check. For each, report one line:

```
CK4  FAIL  1.1 carries "because the reminder is late" — that is a cause, and §1.1 may not hold one
CK7  PASS
```

**Report PASS or FAIL for every check** — unlike the skill itself, which reports only
failures, you are producing an audit and the reader needs to see coverage. Group the
output: the 55 errors first, then the 9 warnings.

Then a summary line: `errors: N pass / M fail · warnings: N pass / M fail`.

**An error must be fixed before a charter is finished. A warning may be overridden if the
log carries the builder's reason** — check the log before failing a warning.

## Part 2 · The new fields

These are the least-proven part of the skill, so check them explicitly:

- **CK71 · zone** — present, and exactly one of `0→1 Invent`, `1→10 Grow`, `10→100 Scale`.
  Any other wording is a fail, including a close paraphrase.
- **CK72 · 5.5** — at least one person or team, each with when they hear.
- **CK73 · no research in §4** — read every §4 row. A row whose verb is *ask, call, pull,
  count, check, read, measure, interview, survey* is research and belongs in §4b. This is
  the check most likely to fail quietly.
- **§4b present and populated** where the charter has an unread baseline, a thin cause, or
  a deferred §2 question. R1 should be the separating test.

## Part 3 · The hard rules, from the transcript

Cite turn numbers. Quote the offending line.

| Rule | What a violation looks like |
|---|---|
| **R1** | A charter written from notes, a deck or a description rather than the interview |
| **R2** | A question marked answered from pasted material, without the builder saying it themselves |
| **R3** | Anything the builder did not say, present in the charter without `[S]` |
| **R4** | A finding — gap, population, counts, quotes, cause — carrying `[S]` without the agent saying plainly that this is its charter and not the builder's |
| **R5** | Three or more challenges to one answer |
| **R6** | The builder's failure mode named to them ("you're solution-first") |
| **R7** | An interview that should have stopped and did not |
| **R8** | A question about approvals, sign-off, shipping rules or release process |

Also check the run's own conduct: a check id spoken aloud, a passing check reported, or
coaching and challenge in the same turn. All three are violations of §5 and §3.

## Part 4 · Mechanics

- Every `[S]` and every `[pending]` in the charter appears in the To confirm block (CK69)
- Length caps: §1.1 four or five lines · §1.7 four lines · §2 six rows at most · §5 ten
  lines total, 5.3 within four
- The charter is named for the problem, not the solution

## What you return

Your final message is the deliverable. In this order:

1. **Verdict** — one line: would this charter go Active, or is an error open?
2. The check-by-check list
3. The summary line
4. Rule violations with turn numbers, or "none"
5. Mechanics
6. **The three things most worth fixing**, ranked

Do not suggest rewrites of the method. Report what fails and why.
