---
name: s2d-today
description: Finds what the app does today in the area the PRD touches, with file and line citations, and writes the persona brief from the canon, per app. Use when the PRD critique is done and the run is started with guide:today.
---

# Today in the app (S2 code truth, S3 persona)

Procedure: §7 "S2, S3", "The base commit"; §6 rows S2 and S3. Lanes, per app (paths relative to `<docs>/Solution to Design V2.0/`):

| | CSP app | Customer app |
| --- | --- | --- |
| Code truth (S2) | `<CSP>/00-shared/agents/code-truth-agent.md` | `<CUS>/00-shared/agents/customer-code-truth-agent.md` |
| Persona (S3) | `<CSP>/01-conceptual-design-agent/skills/persona-brief/SKILL.md` | `<CUS>/01-conceptual-design-agent/skills/customer-persona-brief/SKILL.md` |

You apply both lanes yourself (contracts RV-1), under the launch block of procedure §4, with the builder folder's alias table.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `source/`, `PRD_TRACE.md`, `PRD_CRITIQUE.md`.

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note. Log every finding **against the PRD** as a `PRD-` flag if the critic's note lists it and it is not yet in the ledger. Open trace findings left at the cap (`trace-loops` 2/2) become open items for Gate W·V.
2. **Code truth, per app.** Check out the app repo at the base commit from the run state, never a newer tip. Apply the code-truth lane on that app's app-facing trace rows: what the app shows and does today in that area, the entry points, the server states, each claim with `file:line`. Write `<app>/CODE_TRUTH_REPORT.md`. Other repos in the Boundary Map: read only, at a recorded commit (`REPO … (read only)`).
3. **Shipped screens, per app.** Each app also needs the shipped-screen baseline (`SHIPPED_BASELINE.md`, `baseline/`), with captures copied from the app's screenshot repo (procedure override 10); the App Builder writes it (contracts RV-2). Nothing is built. Write the screens and entry points the PRD touches, from your code truth, as `<app>/BASELINE_REQUEST.md`: the screen, the trace rows, the code files that render it, and the screenshot flows likely to show it (CSP `wiom-tech/csp-app-screenshots`, customer `wiom-tech/customer-app-screenshots`: folder names from `git ls-tree -d --name-only HEAD`).
4. **Persona, per app.** Apply that app's persona-brief from the canon for the PRD's actors, **without an interview**: every claim tagged `[SOURCE]` or `[ASSUMPTION]`. Write `<app>/PERSONA_BRIEF.md`.
5. **Flags.** A behaviour the PRD asks for that the code cannot honour as it stands is a `PRD-` question when only the PRD can settle it; otherwise a flag in the code-truth lane's own prefix. Ledger every flag.
6. **Notebook.** Log `LAUNCHED <lane> (S2|S3)` for each; mark S2 and S3 per app. **Run state:** `Stage: S3`.

## Output and Next

- `<app>/CODE_TRUTH_REPORT.md`, `<app>/PERSONA_BRIEF.md`, `<app>/BASELINE_REQUEST.md`; the notebook, the run state, a handoff note.
- `Next: builder:baseline`, for every run (both apps have a baseline).
- `Next: guide:workflow` only when the PRD touches no shipped screen at all (every screen new): log `SKIPPED S2 baseline — every screen is new` with the trace rows.

## Self-check

- [ ] Every code-truth claim has a `file:line` at the base commit; the commit is named in the report.
- [ ] No repo written to.
- [ ] Persona claims each tagged `[SOURCE]` or `[ASSUMPTION]`; no interview held.
- [ ] Each app: a baseline request lists every shipped screen the PRD touches, the files that render it and the screenshot flows to look in.
- [ ] Every flag in the ledger with an owner.
