# Evidence

Version 1.0 · 30 Nov 2026 · Read by: every agent.

- **Code:** `repo@SHA:path:line` for every claim, pointing at code that runs (not an API description, comment, README or spec). Read both sides of a flow (customer and CSP, caller and called). Never a claim from memory or a document alone. A document claim not checked in code is tagged `from a document, not confirmed in code`.
- **Data:** the Metabase question ID, or the SQL or analytics metric call, the filters, the table grain (one row per what; a status-history table needs a current-row filter), and the run date. Data older than 30 days is tagged `stale` (Medium). The Concept Reviewer writes its own query from the metric's definition, without copying the Guide's SQL, and compares; a result off by more than 10%, or a query that does not run, is High.
- **Owner:** `owner, <date>: "<their words>"`, tagged `not checked` unless code or data backs it.
- **OS text:** the file path and the exact words, with `repo@SHA` for the OS repo.
- **Tool down:** `not checked: <tool> unavailable`. Never fill the gap with a guess passed as fact. If the Concept Reviewer cannot re-run any number because the data tools are down, it ends `Next: blocked: data tools unavailable`.
