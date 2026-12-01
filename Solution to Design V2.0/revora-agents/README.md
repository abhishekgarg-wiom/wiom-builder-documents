# Revora agents: Solution to Design workflow

Version 1.2 · 27 Nov 2026 (aligned with Solution to Design v1.4: the storyboard and Gate W·V) · Owner: Ashish Agrawal · Status: DRAFT, walked by hand on one made-up case (v1.1); not yet run in Revora.

Three Revora agents that run Solution to Design V2.0: from a PRD whose solution is decided to that solution built in the CSP or customer app, shown as a prototype of the APK's own screens, and handed to engineering. Built on the Product team's pattern (`skills/product/revora-agents/`, Dhruv Mathur) and his guide "Setting up agents in Revora" v0.3.

The design rules are not copied here. The agents read them from this repo at run time: the procedure, the lanes, the formats, the checks and the org context in `Solution to Design V2.0/`. This folder holds only what Revora loads (prompts and skills) and the shared rules that say how the three agents work together.

## The agents

| Agent | Talks to | Does | Why it is its own agent |
| --- | --- | --- | --- |
| **Design Guide** (`guide/`) | The builder; the PRD owner through `PRD-` questions | Intake, PRD trace, code truth, persona, solution workflow, the design lanes of both passes, copy, the gate turns, the notebook | The one voice; the design lanes build on one conversation |
| **Design Critic** (`critic/`) | No one | PRD and workflow critique, corner-case scan, values check, design QA, coverage | Needs a fresh view: the procedure's cold lanes |
| **App Builder** (`builder/`) | No one | Shipped-screen baseline (copied from the screenshot repos, no build), mock APK build, prototype from the APK, handoff page | Needs app-repo write access (one local branch), read access to the screenshot repos, and an Android machine for the builds |

```mermaid
flowchart LR
  PRD([PRD, or Product's design brief]) --> G1[Guide: intake, trace]
  G1 --> C1[Critic: PRD critique] --> G2[Guide: code truth, persona]
  G2 --> B1[Builder: baseline from screenshots] --> G3[Guide: workflow, storyboard]
  G3 --> C2[Critic: workflow critique] --> G4[Guide: Gate W·V pages]
  G4 --> W{{Gate W·V: builder reviews<br/>the storyboard and locks}}
  W -. "change notes: redraw<br/>the touched screens" .-> G4
  W --> G5[Guide: pass F design, copy] --> L1{{Spec lock}} --> B2[Builder: build, prototype]
  B2 --> C3[Critic: values] --> F{{Gate F: builder}}
  F --> C4[Critic: corner cases] --> G6[Guide: pass E design, copy] --> L2{{Spec lock}} --> B3[Builder: build, prototype]
  B3 --> C5[Critic: values, QA, coverage] --> E{{Gate E: builder}}
  E --> B4[Builder: handoff] --> G7[Guide: package]
```

Every step's exact `Next:` values, the run state, the handoff note, the gates and the loop caps are in `shared/contracts.md`.

## Folder map

```
revora-agents/
  README.md                this file
  shared/contracts.md      the shared rules (read from the repo at run time)
  shared/formats/          masters: handoff-note.md, run-state.md
  guide/AGENTS.md          paste into Revora Prompts
  guide/skills/            s2d-intake, s2d-prd-trace, s2d-today, s2d-solution-workflow, s2d-workflow-page,
                           s2d-storyboard, s2d-gate-intake, s2d-design-pass, s2d-copy, s2d-package
  critic/AGENTS.md
  critic/skills/           s2d-prd-critique, s2d-workflow-critique, s2d-corner-cases, s2d-values-check,
                           s2d-design-qa, s2d-coverage
  builder/AGENTS.md
  builder/skills/          s2d-baseline, s2d-build, s2d-prototype, s2d-handoff
  scripts/check_output.py  master format check; each skill carries a copy
  scripts/sync_copies.py   copies the check and the formats into every skill (--build), or verifies them
  scripts/test_check_output.py   21 tests on a synthetic run
```

## Setting it up in Revora

Project `wiom-main`. Set up on 26 Nov 2026; everything below exists in Revora as a draft until this folder is on `main`. **Revora still holds v1.1**: the v1.2 changes (the new `s2d-storyboard` skill, eleven changed `SKILL.md` files, every skill's `check_output.py` copy, and the Guide's and Builder's prompts) are in this folder only, until they are uploaded ("Keeping it current").

| What | Name in Revora | Notes |
| --- | --- | --- |
| Skill folder | `solution-to-design` | the 20 `s2d-*` skills, each with `check_output.py` and `formats/`; checked byte for byte against this folder after import |
| Prompts | `design-guide`, `design-critic`, `app-builder` | each `AGENTS.md`, verbatim |
| Agent folder | `solution-to-design` | |
| Design Guide | deep agent, Claude Opus 5.5 | its 10 skills (with v1.2's `s2d-storyboard`); repo `wiom-builder-documents` plus the CSP app (`master`) and the customer app (`main`); Linear (`linear-mcp`), code search, GitHub; no memory |
| Design Critic | deep agent, Claude Opus 5.5 | its 6 skills; the same repos, read only; no tools; no memory, so its checks stay cold |
| App Builder | Claude Code agent, Claude Opus 5.5 | its 4 skills; full builds allowed; runs on a Revora machine (JDK 21, Android SDK, and Chrome or Chromium for the storyboard's screens); repos given by the workflow step |
| Workflow | `Solution to Design` (draft) | below |

**The workflow.** start → Design Guide → `extract_next` (reads the last `Next:` line; stops the run as `blocked` after 14 agent steps in a row without a person) → `router_next` (one case per `Next:` value, contracts §3) → the Design Guide, the Design Critic, or the App Builder (behind a Loop guard: at most 12 Builder runs per run). Each gate (`gate-w`, `gate-lock`, `gate-f`, `gate-e`) goes through an `emit_artifact` step that puts the Design Guide's gate turn on the approval card, then a human-input step that names who answers. `parked` and `blocked` are human-input steps too. Every reply goes back to the Design Guide, which handles it in gate intake; `closed` ends with a short closing message. Revora's validator passes it with no errors or warnings.

**Before the first run:**
1. Merge this folder to `main`: the agents read `shared/contracts.md`, the procedure and the lanes from there.
2. Each person who starts a run connects their own GitHub in Revora (Settings → Your accounts → Your GitHub → Sign in with GitHub). Runs clone repositories as the person who starts them; without it every repo step fails ("could not read Username for github.com").
3. Run the machine test (`TEMP S2D machine test (delete me)`): one CSP mock build and an emulator boot on a Revora machine. If no emulator can run there, the App Builder stops with a blocked note at the first build, as RV-10 says.
4. Publish the workflow.

## Keeping it current

- Change a rule: edit `shared/contracts.md` here; the agents read it from `main` at run time, so it takes effect when merged.
- Change a prompt or a skill: edit it here, merge, then update it in Revora (a skill re-import with `on_conflict: replace` keeps the old version; a prompt edit makes a new prompt version). The repo is the master; never edit in Revora only.
- Change the check or a format: edit the master in `scripts/` or `shared/formats/`, run `python3 scripts/sync_copies.py --build`, run the tests, then upload the changed skills.
- The design rules themselves (procedure, lanes, formats) change in `Solution to Design V2.0/` as before; the agents pick them up from `main`.

## Tested and untested

Tested here: one made-up case (the synthetic payout-delay PRD) walked by hand through every step and ten unhappy paths, acting only from these files, by an agent that had not written them (26 Nov 2026). It found 21 problems (6 that would stall a run); all are fixed in v1.1 and the fixes re-checked.

Tested elsewhere (the Product workflow, marked [tested] in Dhruv's guide): prompts in Prompts, skills with their format files and check script, shared rules and context read from the repo by exact path, `Next:` routing, one routing output per run, `Next: blocked: <reason>`, loops capped at 2, one agent keeps the running record, no `: ` in a skill description.

Not yet tested here:
- The whole workflow, end to end, on a real PRD.
- A Revora machine building the CSP mock APK and running an emulator for the captures. Another team's workflow compiles the CSP app on Revora machines (JDK 21, `$ANDROID_HOME`) but does not assemble an APK or run an emulator.
- File sizes in packets and Linear attachments (APK, capture zips, the branch bundle).
- Whether one Guide run can hold a whole pass; `s2d-design-pass` can end a run mid-pass and go on (`Next: guide:design`).
- Gate pages as Linear attachments instead of a hosted link.
