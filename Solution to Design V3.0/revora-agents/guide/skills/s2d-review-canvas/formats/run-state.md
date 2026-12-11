# Format: run state

Written only by the Design Guide (contracts §4). Saved as `run-state.md` in the run folder. It travels with every handoff. The Critic and the Builder read it and route on its counters.

## Layout

```
# Run state: <slug>
Linear issue: <ID or "not set">
Builder: <name>
PRD owner: <name>
App: <csp | customer | csp + customer> · now: <csp | customer> · order: <csp, customer | customer, csp | n/a>
Owners <app>: <the app's design owners, comma-separated> · builder <is | is not> an owner
Pass: <front | F | E | handoff | done>
Stage: <procedure stage id: S0 … S4f, W, F1 … F10, L·F, F, E0 … E12, L·E, E, X1, done>
Base commit: <csp <sha> · customer <sha> | csp <sha> | customer <sha> | none>
Latest versions: trace <vN | none> · workflow <vN | vN.rK | none> · storyboard <vN | none> · specs <F vN | E vN | none> · APK <first 12 of SHA-256 | none> · prototype <file vN | none>
Counters: trace-loops N/2 · workflow-loops N/2 · hold-rounds N/2
Status: <active | parked | closed | accepted>

## Open items
| ID | Item | Raised by | For | Status |
```

Rules:
- Lines in exactly this order. `none` for a value that does not exist yet, never `—`.
- **One `Owners <app>:` line per app** the `App:` line names, in its order (`Owners csp:`, then `Owners customer:`). The names are that app's design owners from the procedure's `reference/sign-offs.md` §1 (customer: Rukmum Vatsalya, Abhishek Garg; CSP: Vikash Singh, Saad Beg, Saurav Keshari). Any one of them signs Review 1, both sign-offs and Review 3; Ashish Agrawal signs anything and is not listed. It mirrors the notebook's `LOCK AUTHORITY` line for that app. V2.0's single `Lock authority: CSP … · Customer …` line is gone.
- `Stage` uses the procedure's stage ids; a gate is its letter (`W` for Gate W·V, `F`, `E`) or `L·F`, `L·E`.
- A counter goes up by one each time its fix runs, and a fix runs only while the counter is below 2 (contracts §8).
- `Status: parked` after a person has not answered the same ask twice in a row; `Stage` then names the step that waits.
- Open item IDs: the flag ID from the notebook's ledger when there is one (`PRD-4`, `DD-2`), else `OI<n>`.

```format
headings:
- ## Open items
tables:
## Open items => | ID | Item | Raised by | For | Status |
fields:
- Linear issue:
- Builder:
- PRD owner:
- App:
- Owners
- Pass:
- Stage:
- Base commit:
- Latest versions:
- Counters:
- Status:
```
