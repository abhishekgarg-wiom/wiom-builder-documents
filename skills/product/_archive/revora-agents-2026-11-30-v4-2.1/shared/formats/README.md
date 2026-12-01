# Formats

One file per document. `check_output.py <doc> <file>` reads the ```format block of the matching file. Contract section 16 defines the block: `headings:` (exact `##`/`###` headings in order), `tables:` (`<heading> => | col | col |`), `fields:` (bold label lines that must appear), `steps:` (step IDs that must appear in `## Steps run`, each with Done `yes` or `no: <reason>` and non-empty evidence).

Every document except `run-state` also ends with `## Steps run` and `## Files read` (contract section 6). The script adds them to every format, so they are not repeated below.

| Doc | File name | Written by | Read by |
| --- | --- | --- | --- |
| `code-facts` | `code-facts-vN.md` | Guide (read-code) | Reviewer, OS Review, engineering, coding agent |
| `concept` | `concept-vN.md` | Guide | Reviewer, OS Review, Gate 1 |
| `change-request` | `change-request-vN.md` | Guide | Reviewer, OS Review, code owner, coding agent |
| `prd` | `prd-vN.md` | Guide | Reviewer, OS Review, Gate 2, engineering, design |
| `design-brief` | `design-brief-vN.md` | Guide | Reviewer, Gate 2, design agent |
| `dimension` | `dim-<dimension>-<doc>-vN.md` | Reviewer sub-agent | Reviewer (merge), Guide |
| `review` | `review-<doc>-vN.md` | Reviewer | Guide, gates |
| `os-review` | `os-review-<doc>-vN.md` | OS Review | Guide, gates |
| `gate` | `gate-<gate>-N.md` | Guide (gate intake) | Guide, Reviewer |
| `run-state` | `run-state.md` | Guide | every agent |
| `context-files` | — | — | the check script (allowed reading per agent) |
