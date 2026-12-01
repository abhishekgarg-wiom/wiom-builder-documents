# Format: run state

Written only by the Guide, on every run. Saved as `run-state.md`. Travels with every handoff. Has no header block, no Steps run and no Files read. It is the Guide's routing output: it ends with the run's `Next:` line. When the Guide blocks, it writes its full run state, unchanged except `Next: blocked: <reason>`; there is no short form for the run state (`contract#run-state`, `contract#next-values`).

```
# Run state: <idea title>
Stage: <chat | options-review | change-review | sign-off | concept-review | gate-1 | prd | prd-review | gate-2 | approved | closed>
Path: <small | full | not decided>
Side: <csp | customer | both | not decided>
Linear issue: <ID or "none">
Linear posts: <"<kind> <doc>-vN <YYYY-MM-DD>" per post, e.g. "gate-1 concept-v3 2026-11-28", or "none">
Latest: code facts vN · options vN · concept vN · change request vN · PRD vN · design brief vN   (none where it does not exist)
Waiting on: <owner | gate | none> - <what>
Owner questions asked: <number>
```

The script checks: Stage is one of the values above and fits the Next line (`review:options` needs `options-review`, `review:change` needs `change-review`, `review:concept` needs `concept-review`, `review:prd` and `review:prd-final` need `prd-review`); Latest names all six documents; `Next: wait` with `Waiting on: gate` needs Stage `gate-1`, `gate-2` or `sign-off`; Linear posts is `none` or entries `<kind> <doc>-vN <YYYY-MM-DD>` separated by `, `; Owner questions asked is a whole number. An owner question counts once, when it is first asked (`contract#objective`).

```format
headings:
- ## Open items
- ## Overrides
tables:
## Open items => | ID | Kind | Item | For | Status |
## Overrides => | ID | Finding | Overridden by | Reason | Date |
fields:
- Stage:
- Path:
- Side:
- Linear issue:
- Linear posts:
- Latest:
- Waiting on:
- Owner questions asked:
```
