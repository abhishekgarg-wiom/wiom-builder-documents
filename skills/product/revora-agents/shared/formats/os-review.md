# Format: OS review

Written by CSP OS Review or Customer OS Review, one file per side. Saved as `os-review-<side>-<doc>-vN.md` (`os-review-csp-concept-v2.md`), same `<doc>-vN` as the document reviewed. Ends `Next: guide:reviewed` (`Next: none` for a person-started review checked with `--direct`, which also allows any `**Reviewed:**` file); Revora holds it until every output the triggering Next value expects exists. Plain words for a busy product or ops person; file paths and quotes go only in the Evidence column.

First line after the header: `# OS review: <doc>-vN`, then:
- `**Stage:** options | concept | prd | prd-changes | change`;
- `**Side:** csp | customer` (one side: `csp` for CSP OS Review, `customer` for Customer OS Review);
- `**Reviewed:** <doc>-vN.md` (stage `options`: `options-vN.md`; `concept`: `concept-vN.md`; `prd` and `prd-changes`: `prd-vN.md`; `change`: `change-request-vN.md`);
- `**Verdict:** PASS | PASS WITH CONDITIONS | NEEDS AMENDMENT | CONFLICT | CANNOT DETERMINE` (the most severe part verdict; order, most severe first: `CONFLICT`, `NEEDS AMENDMENT`, `CANNOT DETERMINE`, `PASS WITH CONDITIONS`, `PASS`);
- `**Needs a person:** yes | no — <who and why>`;
- `**OS versions:** <repo@SHA for each repo read>`.

| Section | What goes in it |
| --- | --- |
| In short | Three to five sentences. |
| Checks run | One row per check for the stage (lists below). |
| Part verdicts | One row per part of the solution: verdict, confidence, finding IDs. At stage `options`, one row per ladder option, Part starting with its rung (`O2 home card`). |
| Findings | The one findings table (`contract#findings`). Severity from the OS core skill (`standards/severity.md#os-reviews`); Rule is the OS rule code from the OS core skill (`os-money`, `os-rule-asserted`, `os-parameter`, `os-side`; `standards/severity.md#os-reviews`); Dimension is the check name. |
| What is fine | Parts that pass, briefly. |
| Overrides respected | Overrides never apply to OS findings (`contract#ids-and-open-items`). List any override in the run state that names an OS finding and say it was not applied; `None` otherwise. |
| Problems found in the sources | Unsettled or conflicting OS text met, or `None`. |
| Notes for the OS owner | Live OS gaps met while reviewing that this idea neither touches nor widens. Not findings, and they never block. `None` if none. |

Checks per stage (the script checks the Checks run table against them; `standards/os-routing.md#when-the-os-agents-run`). `capability`: the idea does not rebuild something an OS already provides. `architecture-sla`: architecture limits and service levels an OS states; `not covered by the sources` is a valid result. `prd-changes` checks only the lines changed since the last OS review and the open OS findings. The `change` stage runs once on a small change request: concept and PRD checks together.

```stages
options: objectives, principles, primitives, rules
concept: objectives, principles, primitives, rules, capability, entities, source-of-truth, domain
prd: principles, rules, states, entities, source-of-truth, terms, ac-vs-os, domain, architecture-sla
prd-changes: rules, states, entities, terms, ac-vs-os
change: objectives, principles, primitives, rules, capability, states, entities, source-of-truth, terms, ac-vs-os, domain
```

The header `version:` equals the N of `**Reviewed:**`.

```format
headings:
- ## In short
- ## Checks run
- ## Part verdicts
- ## Findings
- ## What is fine
- ## Overrides respected
- ## Problems found in the sources
- ## Notes for the OS owner
tables:
## Checks run => | Check | Result | Evidence |
## Part verdicts => | Part | Verdict | Confidence | Findings |
## Findings => | ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
fields:
- **Stage:**
- **Side:**
- **Reviewed:**
- **Verdict:**
- **Needs a person:**
- **OS versions:**
steps:
- read-inputs
- side
- parts
- stage-checks
- verdicts
- check
```
