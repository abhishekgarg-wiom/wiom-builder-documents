# Workflow terminology file: template

Each workflow folder has one terminology file, `context/04-workflow-context/<slug>/<SLUG>-TERMINOLOGY.md`, where
`<SLUG>` is the folder's slug in capitals (`netbox-recovery` → `NETBOX-RECOVERY-TERMINOLOGY.md`). It holds the
words only this workflow uses, so the core and the steps can use plain names and never repeat a definition.

**What goes in:** this workflow's rules, business branches, actions and records, each with a one-line meaning and
the code identifier behind it.

**What stays out:**
- Business and platform words. The Operational and System Terminology files define them; this file never
  redefines one. Link to them instead.
- The folder's own words (workflow step, design hazard, lever…). `WRITING-RULES.md` defines them.
- States. They keep their exact code values and live in `02-lifecycles.md`.
- Anything that needs more than one line. It belongs in the core or a step.

**Owner-ruled terms:** give each term the owner has ruled on for this workflow its row in §1–3, with "never for: …"
in the Meaning where it is easy to misuse (extra internet days, never for service-failure compensation). Check every
use before you reply.

The author writes it with the folder and keeps it in step: a word the folder uses that isn't in a global file
must be here. The solving agent reads it only when a word is unclear.

---

Copy from here.

```markdown
# <Workflow title>: terminology

Status: DRAFT · As of: YYYY-MM-DD · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|

## 4. Words that clash

A code word that means something else in this workflow, or two codes for one thing.

| Code word | What it means here | Write |
|---|---|---|

## 5. Proposed terms

Words that belong in a global terminology file, waiting for the owner. The author lists each in its reply too; the
orchestrator records it in the run's provenance.

| Term | Meaning | For which file | Status |
|---|---|---|---|
```

Rules:
- Plain names follow `WRITING-RULES.md`: short words, no abbreviations beyond its two kinds.
- One row per word. If two identifiers mean one thing, give both in one row.
- No repo, class, file or table names. Those belong to `_maintainer/sources.md`.
- Write "none" under a heading with no rows.
