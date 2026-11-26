# Spec contract

The spec is the record of what CleverTap events a feature ships. Two ways it gets written:

- **Derived** (default): this agent writes it in derive mode from the ticket's PRD, comments,
  design and the branch diff. Every row has a `Source`.
- **PM-written**: the PM's skill (`wiom-clevertap-instrumentation`) writes it before build.
  `Source` is empty or `PM`; this agent then runs in spec mode.

## Where it lives

```
<app repo>/analytics/specs/<feature or ticket-id>/
  ct_spec.csv            the spec (PM writes; this skill adds Status + Evidence)
  ct_spec_lint.csv       the PM skill's lint report
  expected_stream.json   expected event sequences, for device verification
```

`<feature>` is short kebab-case, e.g. `restore-resolve`; derived specs use the ticket id, e.g. `grow-241`. The folder is committed with the
feature branch, so the spec is versioned with the code that implements it.

## Columns

All columns from the PM skill's instrument template (`#`, `Step`, `Moment`, `Question`,
`Decision`, `Event`, `Instruction`, `Properties`, `Must-haves`, `Fires When`,
`Do Not Fire When`, `Family`, `Priority`, `Replaces`, `Design Ref`, `Budget After`,
`Rules Checked`, `Notes`), plus five for implementation. The meaning of each instrument column (Decision values,
Properties notation such as `+new` / `+new value`, Must-haves, Fires When) is the PM skill's
`templates.md` § Instrument; the essentials are in `derive.md` §3.

| Column | Written by | Meaning |
|---|---|---|
| `Spec ID` | PM skill, or this skill in I1 if missing | Stable ID per row: `<FEATURE>-<#>`, e.g. `RESTORE-06`, `RESTORE-06a`. Never reused or renumbered once code cites it |
| `Source` | This skill (derive mode) | Where the row comes from: PRD rule / AC id, ticket comment answer, Figma frame, or `rulebook default`. Empty or `PM` on a PM-written spec |
| `Status` | This skill (the agent's classification) | `SKIP` · `ALREADY_DONE` · `IMPLEMENT` → `IMPLEMENTED` once the check passes · `CONFLICT: <why>` · `BLOCKED: <question>`. Partly blocked: `IMPLEMENT; BLOCKED(<key>[, <key>]): <question>`. Keys named in `BLOCKED(…)` aren't required at the callsite yet |
| `Check` | `ct_spec_check.js` | `PASS` · `PARTIAL` · `MISSING` · `NEEDS_PM` · `SKIP`. The check never overwrites the agent's `Status`, so re-runs are stable |
| `Evidence` | `ct_spec_check.js` | `file:line` of the callsite(s) for done rows; what's unmet or the reason for the others |

Code comments at new callsites cite the Spec ID (`// CT spec RESTORE-06`).

## Changing a spec during build (spec mode)

The spec stays the single source of truth.

1. A developer or this skill finds the spec can't be built as written (`CONFLICT`), or
   something is undecided (`BLOCKED`).
2. The PM updates the row with the PM skill (`instrument`), re-lints, and commits the updated
   spec to the feature branch. The Spec ID stays the same.
3. This skill re-runs I2–I5 for the changed rows only.

A developer never edits event names, properties or firing moments in the spec directly. They
raise it with the PM. `Status`, `Check` and `Evidence` (and a missing `Spec ID`) are the only
columns this skill writes.

In derive mode the agent re-derives on each run: a later PM answer in the ticket changes the
row's `Source` and decision on the next run. Spec IDs stay stable for rows that keep their
moment.
