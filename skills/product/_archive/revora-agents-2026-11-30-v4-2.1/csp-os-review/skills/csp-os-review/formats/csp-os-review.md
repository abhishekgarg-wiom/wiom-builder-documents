# Format: CSP OS review

Written by CSP OS Review in `csp-os-review`. Saved as `prd-vN-csp-os-review.md`, where N is the version of the PRD it reviews. When run on its own on a document that is not a PRD, save it as `<solution-name>-csp-os-review.md`.

Write for a busy product or ops person: plain words, short sentences, no jargon, no emojis, following `writing-rules.md`. Keep the reasoning in each "Why" line plain. Put file paths, sections and quotes only in the "Sources" line, so the review reads cleanly and can still be checked.

This file has no contract header block and no `Next:` line. Revora routes on the PRD review, and the Guide reads this file for its verdicts.

## Layout

```markdown
# CSP OS review: <solution or idea title>

**PRD reviewed:** <prd-vN.md, or the document's name when run on its own>
**Verdict:** <overall verdict>
**Needs a person:** <yes or no> — <who, by role, and why>
**Reviewed on:** <YYYY-MM-DD>
**Sources used:** <file paths actually read>

## In short
<Three to five sentences: what the solution does, whether it holds to the OS, and the single most important thing to do next.>

## What to do next
1. <Concrete next step>
2. <...>

## Findings

### 1. <Part of the solution, in plain words> — <verdict>
**What it does:** <one or two sentences>
**Why:** <the reasoning in plain words: which principle, meaning, truth or domain is at stake and how>
**What would fix it:** <change to the solution, amendment, or question for a person>
**Confidence:** <high, medium or low>
**Sources:** <file path — section — "short quote">

### 2. ...

## What is fine
<Parts that pass and why, briefly, so the author knows what not to change.>

## Overrides respected
<Each override from the run state that this review did not raise again: OV ID and finding. "None" if none or no run state.>

## Problems found in the sources
<Unsettled or conflicting text the review ran into, and any file the review needed but was not allowed to open. "None" if none.>
```

## Rules

- One `### n.` finding per part of the solution, passing parts included only when a short note helps; otherwise list them under "What is fine".
- Verdict values are exactly `PASS`, `PASS WITH CONDITIONS`, `NEEDS AMENDMENT`, `CONFLICT` or `CANNOT DETERMINE`.
- The overall verdict is the most severe part verdict.
- Confidence values are exactly `high`, `medium` or `low`.
- Every finding that is not `PASS` has a "What would fix it" line that a person could act on.
