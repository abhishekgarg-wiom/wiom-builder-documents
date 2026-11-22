# Format: change request

Written by the Spec Writer when the PRD does not say what should happen. Saved as `change-request-N.md`. One file can hold several gaps and counts as one change request.

A change request names the gaps in the PRD and what the PRD must decide. It lists options for each gap without picking one: the owner decides, through the Guide.

## Layout

Header block from contracts section 4 (`doc: change-request`, `agent: spec-writer <version>`, `version: N` equal to the CR number). First line after it: `# Change request: <idea title>`. Then `**CR:**`, the number (`CR1` or `CR2`), matching the header version. Last line: `Next: guide:change`.

| Section | What goes in it |
| --- | --- |
| Gaps | One row per gap, `Gap 1`, `Gap 2` and on, in PRD order. Kind is one of: `missing edge or negative case`, `contradiction`, `untestable after scoring`, `unconfirmed guess or not asked`, optionally followed by a detail in brackets, such as `missing edge case (twice)`. Where in PRD cites the PRD IDs (R, US, D) and quotes the words that fall short. Why it blocks names the test case or brief row that cannot be written. |
| Options | Two or three rows per gap: the gap, the option in plain words, and what the user would meet, with one cost or risk (`cost not known` if none is visible). No recommendation, in order or wording. |
| What the PRD must say | For each gap, the kind of statement the PRD needs once the owner picks, without picking. |

Rules the check enforces:
- Every gap has at least two options, and every option names a gap in the Gaps table.
- With `--prd`: every PRD ID cited in a table exists in the PRD.
- Markers are not checked here.

```format
headings:
- ## Gaps
- ## Options
- ## What the PRD must say
tables:
## Gaps => | Gap | Kind | Where in PRD | Why it blocks |
## Options => | Gap | Option | What happens |
fields:
- **CR:**
```
