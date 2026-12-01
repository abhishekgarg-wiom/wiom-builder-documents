---
name: design-brief
description: Writes the design brief that matches a PRD version, saying what each screen, message and state must do, never how it looks. Use when specify or resolve-findings has written a PRD version, in the same run.
---

# Design brief

Output: `design-brief-vN.md` (format `formats/design-brief.md`), same N as the PRD it matches, last line `Next: none` (the run state carries the run's Next). Steps in order: `read-prd`, `screens`, `copy`, `states`, `check`.

Every item cites PRD IDs (US, R, AC, V, FL or edge case). Never add behaviour the PRD does not state. If design needs a behaviour the PRD does not fix, that is a PRD gap: fix the PRD in the same run (asking the owner first if it is a product choice). Copy the PRD leaves to design is marked `[OIn]` with Kind `question`, For `design`.

## 1. Read the PRD (`read-prd`)

Read `prd-vN.md` in full, the persona file for its Side, and the earlier design brief if any. List each surface in `### Affected surfaces` that a user sees. Evidence: `prd-vN.md` and the SF IDs.

## 2. Who and when, screens and moments (`screens`)

1. `## Who and when`: the users (persona by side) and the moment they meet the change.
2. `## Screens and moments`: one row per screen, message or state the user sees: `| Screen or moment | Must do | PRD IDs |`. Must do = what the user must be able to see or do, from the R and AC. No layout, colour or component.

Evidence: the screen rows.

## 3. Messages and copy (`copy`)

`## Messages and copy`: `| Where | Text | PRD IDs |`. Exact text the PRD fixes (from V and AC). Copy the PRD does not fix: write the intent and mark `[OIn]` (Kind `question`, For `design`). Official terms only. Evidence: the copy rows.

## 4. States to design (`states`)

`## States to design`: `| State | What the user sees or can do | PRD IDs |`. One row each, tied to an AC or edge case: empty, loading, error, first-time, at-limit, offline, old app version. A state that cannot happen gets a row saying why, citing the PRD.

`## Must not change`: what design must keep as is (from scope and out of scope).

`## Open items`: OI rows for every `[OIn]`.

Evidence: the state rows.

## 5. Close (`check`)

Header (contract 6): `doc: design-brief`, `version: N` (same as the PRD), `agent: guide 2.1`. Then `# Design brief: <idea title>`, `**PRD:** prd-vN.md`. `## Steps run`, `## Files read`, last line `Next: none`. Run `check_output.py design-brief design-brief-vN.md --agent guide`. Fix until exit 0.
