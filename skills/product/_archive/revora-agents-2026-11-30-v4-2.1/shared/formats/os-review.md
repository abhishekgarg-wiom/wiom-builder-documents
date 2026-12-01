# Format: OS review

Written by OS Review. Saved as `os-review-<doc>-vN.md`, same `<doc>-vN` as the document reviewed. Writes no `Next:` line. Plain words for a busy product or ops person; file paths and quotes go only in the Evidence column.

First line: `# OS review: <doc>-vN`, then `**Stage:** concept | prd | change`, `**Side:** csp | customer | both`, `**Reviewed:** <doc>-vN.md`, `**Verdict:** PASS | PASS WITH CONDITIONS | NEEDS AMENDMENT | CONFLICT | CANNOT DETERMINE` (the most severe part verdict), `**Needs a person:** yes | no — <who and why>`, `**OS versions:** <repo@SHA for each repo read>`.

| Section | What goes in it |
| --- | --- |
| In short | Three to five sentences. |
| Checks run | One row per check for the stage (lists below). |
| Part verdicts | One row per part of the solution: verdict, confidence, finding IDs. |
| Findings | The one findings table (contract 8). Severity from the mapping below. Dimension is the check name. |
| What is fine | Parts that pass, briefly. |
| Overrides respected | Overrides never apply to OS findings (contract 7). List any override in the run state that names an OS finding and say it was not applied; `None` otherwise. |
| Problems found in the sources | Unsettled or conflicting OS text met, or `None`. |

Checks per stage (the script checks the Checks run table against them). `capability`: the idea does not rebuild something an OS already provides. `architecture-sla`: architecture limits and service levels an OS states; `not covered by the sources` is a valid result. The `change` stage runs on a small change request: concept and PRD checks together.

```stages
concept: objectives, principles, primitives, rules, capability
prd: principles, rules, states, entities, source-of-truth, terms, ac-vs-os, domain, architecture-sla
change: objectives, principles, primitives, rules, capability, states, entities, source-of-truth, terms, ac-vs-os, domain
```

Severity mapping: money differs = Critical; a state, gate, cut-off, principle or rule differs = Critical if an AC or rule asserts it, else High; only names or ownership differ with the same behaviour = Medium. `CONFLICT` and `NEEDS AMENDMENT` findings are Critical or High; `PASS WITH CONDITIONS` is High until the document carries the conditions (Who answers `guide` or `owner`); `CANNOT DETERMINE` is High, Who answers `OS owner` when the OS text is unsettled or conflicting, `guide` when the document is too vague to judge. A Medium or Low finding may sit on a `PASS` part. The Part cell names the owning OS, e.g. `P1 refund timing (owner: CM OS)`. Each conflict asks one question: A, change the idea to match the OS, or B, the OS owner changes the OS first (an OS conflict the owner wants to keep becomes a proposed OS change for the OS owner, not a stop).

```format
headings:
- ## In short
- ## Checks run
- ## Part verdicts
- ## Findings
- ## What is fine
- ## Overrides respected
- ## Problems found in the sources
tables:
## Checks run => | Check | Result | Evidence |
## Part verdicts => | Part | Verdict | Confidence | Findings |
## Findings => | ID | Severity | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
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
