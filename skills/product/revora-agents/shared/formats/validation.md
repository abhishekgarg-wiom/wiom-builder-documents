# Format: validation

Written by the PRD Validator, one file per run, in a fresh context. Saved as `validation-<doc>-vN.md` for a single run (`review:prd`, `review:change`), or `validation-<doc>-vN-a.md` and `validation-<doc>-vN-b.md` for the two runs of a final round (`review:prd-final`). `<doc>-vN` is the document checked. The Validator checks against `standards/prd-standard.md` and grades with `standards/severity.md`. It never rewrites the document. Ends `Next: guide:reviewed`.

First line after the header: `# Validation: <doc>-vN`, then:
- `**Task:** prd | change` (`prd` checks a PRD and its design brief; `change` checks a change request);
- `**Run:** single | a | b` (matches the file name);
- `**Reviewed:** <doc>-vN.md` (`prd-vN.md` for task `prd`, `change-request-vN.md` for task `change`);
- `**Verdict:**` (below);
- `**Blocking open:** <number of Critical or High rows with Status open or disputed>` (`contract#findings`);
- `**Size checked:** <words> words · <n> AC`, as counted by the Validator (task `change`: `not applicable`).

| Section | What goes in it |
| --- | --- |
| In short | Three to five sentences: can a builder build it without guessing, the biggest gap, the one thing to fix first. |
| Checks run | One row per check run, in order (lists below). Result is `pass`, `findings` (Findings names the F IDs) or `not applicable: <proof>` (J7 in `standards/prd-standard.md`). The X0 row's Result is `small path holds`, `full-path` or `simpler-option`. |
| Findings | The one findings table (`contract#findings`). Rule is the rule ID from `standards/severity.md` (`K1`-`K4`, `H1`-`H7`, `M`, `L`), optionally followed by ` borderline` (`H2 borderline`, TB4); its letter must match the Severity. Dimension is the check ID (`V08`). |
| Earlier findings | One row per finding of the earlier validations passed with `--prev` that was `open`, `disputed` or `overridden`: what it is now (`open`, `closed`, `disputed`, `overridden`) and the evidence. Header row only on the first run. |
| Overrides carried forward | Every override in the run state, unchanged. Header row only if none. |

Checks per task (the script checks the Checks run table against them). Task `prd` runs V01 to V18. Task `change` runs X0 first; when X0 is `small path holds` it then runs the checks marked "CR: y" in `standards/prd-standard.md`; when X0 is `full-path` or `simpler-option`, no other check is needed.

```checks
prd: V01, V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V13, V14, V15, V16, V17, V18
change: X0, V01, V05, V06, V08, V09, V10, V11, V12, V15, V16
```

Verdicts (`contract#findings`). Task `change`: `full-path` when X0 is `full-path` (binding); `simpler-option` when X0 is `simpler-option`; `rework` when blocking findings are open; else `small-ok`. Task `prd`: `rework` when blocking findings are open; else `ready`. `ready` and `small-ok` need `**Blocking open:** 0`.

```verdicts
prd: ready, rework
change: small-ok, full-path, simpler-option, rework
```

The header `version:` equals the N of `**Reviewed:**`.

```format
headings:
- ## In short
- ## Checks run
- ## Findings
- ## Earlier findings
- ## Overrides carried forward
tables:
## Checks run => | Check | Result | Findings |
## Findings => | ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
## Earlier findings => | Earlier ID | From | Status now | Evidence |
## Overrides carried forward => | ID | Finding | Overridden by | Reason | Date |
fields:
- **Task:**
- **Run:**
- **Reviewed:**
- **Verdict:**
- **Blocking open:**
- **Size checked:**
steps:
- read-inputs
- inventory
- checks
- merge
- verdict
- check
```
