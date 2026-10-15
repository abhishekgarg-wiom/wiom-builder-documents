## Lint Report: `netbox-recovery` workflow context folder

**Scope:** agent-facing files only — `00-core.md`, `stages/*.md` (8 cards), `issues.md` — checked against `skills/product/workflow-context/TEMPLATE.md`.

### Checks run and results

| Check | Before | After |
|---|---|---|
| `00-core.md` word count (≤5,000) | 4,995 | 4,995 — pass |
| Each stage card word count (≤3,000) | 2,981–2,997 across all 8 cards | unchanged — pass |
| Code references (`\.java\|\.kt\|\.py\|\.tsx?\|\.ya?ml\|/api/\|src/main\|<repo names>\|[0-9a-f]{9}`, case-insensitive, both strict and broad sweeps) | 0 hits | 0 hits |
| Ten required card headings, in order, per stage | 8/8 cards have all 10 headings in order | unchanged |
| ISS ids mentioned in core/stages exist in `issues.md` | 215 referenced, 215 defined, 0 orphaned | unchanged |
| Every stage card linked from `00-core.md` | 8/8 linked | unchanged |
| Forbidden labels "fixed" / "required" (whole-word, case-insensitive) | 1 raw hit: "a **fixed** 'CSP acknowledge' trigger" in `stages/02-02-pickup-assignment.md:54` | reviewed — not a violation |

### Violations found and fixed
**None.** Every check above was already passing. No edits were made to any file.

### The one flagged item, and why it's not a violation
The sole hit for "fixed" is in `stages/02-02-pickup-assignment.md` line 54: *"Stored only as an attention-log row (time, reason, a fixed 'CSP acknowledge' trigger)…"*. Here "fixed" is used as a plain-English adjective meaning "constant/hardcoded" (describing a data value), not a design verdict ("this is fixed" / "this is required") that the checklist's rule 4 ("nothing is labelled 'fixed' or 'required'") is guarding against — that rule targets the intent/status labels, not ordinary prose. Left unchanged.

### Anything I could not fix
Nothing — no violations were found against the specific checks requested (word budgets, code-reference leakage, heading completeness, ISS-id integrity, core→card linkage, forbidden status labels), so there was nothing to fix in place.

**Note on scope:** per the computed task, I checked exactly the items listed (word counts, code-ref grep, headings, ISS ids, links, "fixed"/"required"). I did not check other TEMPLATE.md checklist items outside that list (e.g. `_maintainer/provenance.md` SHA/evaluation record, `serve/publish.txt` exclusion, knowledge-label correctness, vocabulary-ruling compliance for CSP/TAS/SPR/recharge/OS terms) — those weren't in the requested shell-check set, and `_maintainer/` is explicitly out of scope as non-agent-facing.

**Files inspected:**
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/00-core.md`
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/01-01-start.md` through `08-08-after-recovery.md`
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/issues.md`
- Checklist source: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md`