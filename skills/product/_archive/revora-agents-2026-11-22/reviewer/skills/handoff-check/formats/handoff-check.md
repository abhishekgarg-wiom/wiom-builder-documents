# Format: handoff check

Written by the Reviewer in `handoff-check`. Saved as `handoff-check-vN.md`, where N is the version of the coding spec it checks.

The handoff check confirms that every requirement reaches the specs, and that nothing in the specs or the plain summary goes beyond the PRD. It never rewrites the specs.

## Layout

Header block from contracts section 4 (`doc: handoff-check`, `agent: reviewer <version>`). First line after it: `# Handoff check: <idea title>`. Then:
- `**Result:**` is `pass` or `problems`.
- `**Handoff loops:**` is `N/2`: the number of earlier handoff checks in the packet, for the current PRD version only, that ended `Next: spec-writer`. A new PRD version starts the count at 0. The Guide copies it into the run state later.

 Last line: `Next: spec-writer` or `gate-2`.

| Section | What goes in it |
| --- | --- |
| Trace | One row per PRD requirement: R ID, the TC IDs that test it (or `none`), where the design brief covers it (or `not needed`), and Status `traced` or `not traced`. |
| Findings | F1 and on: anything new that has no PRD source, every mismatch, and anyone the summary or specs miss from the PRD's `## Who it affects`. A plain summary that does not match the PRD is also an open item for Gate 2. Severity `blocker` or `suggestion`. Document is `coding spec`, `design brief` or `plain summary`. Where points to the line. Status `open`, `closed`, `disputed` or `overridden`. |

Rules the check enforces:
- `**Result:** pass` needs every row `traced` and no open blocker. `Next: spec-writer` needs `problems` and handoff loops below `2/2`.
- With `--prd`: every R in the PRD has a Trace row.
- `inputs:` names `coding-spec-vN.md` with N equal to this file's version, and no newer coding spec.

A `regression` test case traces to the requirement it protects; it is not "tests something else".

```format
headings:
- ## Trace
- ## Findings
tables:
## Trace => | Requirement | Test cases | Design brief | Status |
## Findings => | ID | Severity | Document | Where | Problem | Fix | Status |
fields:
- **Result:**
- **Handoff loops:**
```
