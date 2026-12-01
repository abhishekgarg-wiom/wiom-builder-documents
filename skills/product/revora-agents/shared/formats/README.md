# Formats

One file per document. `check_output.py <doc> <file>` reads the ```format block of the matching file (`contract#formats-and-check`): `headings:` (exact `##`/`###` headings in order), `tables:` (`<heading> => | col | col |`), `fields:` (bold label lines that must appear), `steps:` (step IDs that must appear in `## Steps run`, each with Done `yes` or `no: <reason>` and non-empty evidence). Some formats add a named block (```stages, ```dimensions, ```verdicts, ```checks, ```strategy) that the script also reads.

An agent that cannot finish writes the blocked short form of its routing output: the header block, `## In short` with the reason, and `Next: blocked: <reason>` (`contract#next-values`); the script accepts it for every doc with a header. The run state has no short form: the Guide blocks with its full run state. Every document except `run-state` opens with the header block and ends with `## Steps run` and `## Files read` (`contract#every-output`). The script adds those two headings to every format, so they are not repeated below. `## Files read` is checked against the ```reading block in the writing agent's `AGENTS.md#what-you-can-reach` (`<agent>/AGENTS.md`): a path on an `always:` or `when:` line is allowed whatever the condition; a path on a `never:` line always fails.

Every findings table, in every document that has one, is the same (`contract#findings`):

`| ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |`

Rule is the severity rule that set the level (`standards/severity.md`). The PRD Validator writes the rule ID (`K1`-`K4`, `H1`-`H7`, `M`, `L`), which must agree with the Severity, optionally followed by ` borderline` (`H2 borderline`). Question or fix may carry ` · cheap fix`. The Concept Reviewer writes its concept rule code (`concept-H strategy`, `standards/severity.md#concept-stage`), which must also agree with the Severity. The OS agents write the level's short reason from the OS core skill, for example `os-money`.

| Doc | File name | Written by | Read by |
| --- | --- | --- | --- |
| `code-facts` | `code-facts-vN.md` | Guide | Concept Reviewer, PRD Validator, CSP OS Review, Customer OS Review, engineering, coding agent |
| `options` | `options-vN.md` | Guide | CSP OS Review, Customer OS Review (stage `options`), Guide |
| `concept` | `concept-vN.md` | Guide | Concept Reviewer, CSP OS Review, Customer OS Review, Gate 1 |
| `change-request` | `change-request-vN.md` | Guide | PRD Validator (task `change`), CSP OS Review, Customer OS Review, code owner, coding agent |
| `prd` | `prd-vN.md` | Guide | PRD Validator (task `prd`), CSP OS Review, Customer OS Review, Gate 2, engineering, design |
| `design-brief` | `design-brief-vN.md` | Guide | PRD Validator (V18), Gate 2, design agent |
| `gate` | `gate-<1\|2\|sign-off>-N.md` | Guide (gate intake) | Guide |
| `run-state` | `run-state.md` | Guide | every agent, Revora |
| `dimension` | `dim-<dimension>-concept-vN.md` | Concept Reviewer | Concept Reviewer (merge), Guide |
| `review` | `review-concept-vN.md` | Concept Reviewer | Guide, Gate 1 |
| `validation` | `validation-<doc>-vN.md`, or `validation-<doc>-vN-a.md` and `-b.md` in final rounds | PRD Validator | Guide, Gate 2 |
| `os-review` | `os-review-csp-<doc>-vN.md` | CSP OS Review | Guide, gates |
| `os-review` | `os-review-customer-<doc>-vN.md` | Customer OS Review | Guide, gates |
