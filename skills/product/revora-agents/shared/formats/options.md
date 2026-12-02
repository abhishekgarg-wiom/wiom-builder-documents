# Format: options

Written by the Guide before the owner picks a rung (`prd-options` skill). Saved as `options-vN.md`. Goes to the OS agents in scope with `review:options` for a quick pass, so options that break an OS rule are dropped before the owner sees them (`standards/smallest-change.md`, `standards/os-routing.md`). Product words only; code is cited by CF ID from the code facts.

First line after the header: `# Options: <idea title>`, then `**Side:** csp | customer | both`, from the OS impact table.

| Section | What goes in it |
| --- | --- |
| The ask | What the owner asked for, in their words, and the measure it should move (M1). Two to four lines. |
| OS impact | One row per side, `csp` and `customer`. In scope is `yes`, `no` or `unsure`; Code fact names the CF IDs that show it (`standards/os-routing.md#impact-test`). A side that is `yes` or `unsure` must be covered by `**Side:**` (`unsure` on either side means `both`). |
| Ladder | One row for each rung O0 to O3 (`standards/smallest-change.md#the-ladder`), the owner's own solution placed on one of them. A rung with no workable option says so and why. No chosen rung: the owner picks after the OS pass. |
| Open items | OI rows (`contract#ids-and-open-items`). |

```format
headings:
- ## The ask
- ## OS impact
- ## Ladder
- ## Open items
tables:
## OS impact => | Side | In scope | Code fact |
## Ladder => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
## Open items => | ID | Kind | Item | For | Status |
fields:
- **Side:**
steps:
- understand
- read-code
- ladder
- os-impact
- check
```
