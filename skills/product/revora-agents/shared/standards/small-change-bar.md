# Small-change bar

Version 1.2 · 2 Dec 2026 · Read by: Guide (`prd-concept`), PRD Validator (X0).

A change takes the small path only if all seven hold, each backed by searches in the code facts (queries run, every hit classified, other repos checked):
1. Changes behaviour inside one existing workflow, in services it already uses.
2. No new state, entity, data field, table, event, service, integration or screen flow.
3. No change to money, device custody, entitlement, legal meaning, or any OS-owned rule.
4. Every caller and consumer listed: config read by several services, events, analytics and metrics, old app versions.
5. Behaviour fits in acceptance criteria with no open question.
6. A named rollback (config flag, value revert, contained code path).
7. Worth doing: a three-line why, one line on simpler options, risk (`standards/smallest-change.md#risk`), and check metrics.

When unsure, take the full path. The PRD Validator re-derives each item from code itself (X0); it does not trust the Guide's lists. X0 also checks for a simpler option, since the Concept Reviewer does not run on the small path.

How X0 judges two items it cannot settle from code alone:
- **Item 3, OS-owned rule:** the Validator never reads OS files. It fails item 3 only for money, custody, entitlement or legal meaning it can see in code, or when the change request's `## OS impact` says a side is in scope and names an OS rule the change touches. The OS agents, running on the same `review:change`, own the OS verdict: an OS conflict reaches the Guide as their finding, and the Guide moves the change to the full path if it cannot be removed.
- **Item 7, worth doing:** check that the three-line why, the simpler-options line, the risk rating and the CM rows exist and agree with code. Re-rate risk from code yourself.

**OS parameter values (Dhruv, 30 Nov):** a small change may move an OS parameter value inside the range the OS allows, if the OS owner signs off. Item 3 then holds. Item 3 still fails when the parameter is constitutional, when the change removes or bypasses a window or clock, or when the value moves money (the money clause above), because those are rule changes, not tuning. The OS agent files it as `os-parameter`, Who answers `OS owner`, whatever the parameter's tier, because only the OS owner answers OS questions. The change stays small and waits only for the OS owner's sign-off at small-path sign-off (`contract#ids-and-open-items`, small-path sign-off rule). A `CONFLICT` or `NEEDS AMENDMENT` moves it to the full path.
