# Revora agents: Solution to Design workflow

Version 1.1 · 26 Nov 2026 · Owner: Ashish Agrawal · Status: DRAFT, walked by hand on one made-up case; not yet run in Revora.

Three Revora agents that run Solution to Design V1.0: from a PRD whose solution is decided to that solution built in the CSP or customer app, shown as a prototype of the APK's own screens, and handed to engineering. Built on the Product team's pattern (`skills/product/revora-agents/`, Dhruv Mathur) and his guide "Setting up agents in Revora" v0.3.

The design rules are not copied here. The agents read them from this repo at run time: the procedure, the lanes, the formats, the checks and the org context in `Solution to Design V1.0/`. This folder holds only what Revora loads (prompts and skills) and the shared rules that say how the three agents work together.

## The agents

| Agent | Talks to | Does | Why it is its own agent |
| --- | --- | --- | --- |
| **Design Guide** (`guide/`) | The builder; the PRD owner through `PRD-` questions | Intake, PRD trace, code truth, persona, solution workflow, the design lanes of both passes, copy, the gate turns, the notebook | The one voice; the design lanes build on one conversation |
| **Design Critic** (`critic/`) | No one | PRD and workflow critique, corner-case scan, values check, design QA, coverage | Needs a fresh view: the procedure's cold lanes |
| **App Builder** (`builder/`) | No one | Shipped-screen baseline, mock APK build, prototype from the APK, handoff page | Needs app-repo write access (one local branch) and an Android machine |

```mermaid
flowchart LR
  PRD([PRD, or Product's design brief]) --> G1[Guide: intake, trace]
  G1 --> C1[Critic: PRD critique] --> G2[Guide: code truth, persona]
  G2 --> B1[Builder: baseline, CSP] --> G3[Guide: workflow]
  G3 --> C2[Critic: workflow critique] --> G4[Guide: Gate W page]
  G4 --> W{{Gate W: builder}}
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
                           s2d-gate-intake, s2d-design-pass, s2d-copy, s2d-package
  critic/AGENTS.md
  critic/skills/           s2d-prd-critique, s2d-workflow-critique, s2d-corner-cases, s2d-values-check,
                           s2d-design-qa, s2d-coverage
  builder/AGENTS.md
  builder/skills/          s2d-baseline, s2d-build, s2d-prototype, s2d-handoff
  scripts/check_output.py  master format check; each skill carries a copy
  scripts/sync_copies.py   copies the check and the formats into every skill (--build), or verifies them
  scripts/test_check_output.py   20 tests on a synthetic run
```

## Setting it up in Revora

Project `wiom-main`. Agents and skills go in a folder named `solution-to-design` (not `design-skills`, which holds older, unrelated copies).

1. **Skills.** Upload each skill folder (`<agent>/skills/<skill>/`: `SKILL.md`, `check_output.py`, `formats/`) to Revora's Skills, folder `solution-to-design`. 19 skills.
2. **Prompts.** Paste each `AGENTS.md` into Revora Prompts: "Design Guide", "Design Critic", "App Builder".
3. **Agents**, in folder `solution-to-design`, each with its prompt and its own skills only. The Guide and the Critic are deep agents, as Dhruv's are. The Builder is a Claude Code agent, as the CSP app workflow's build steps are, so it runs on a Revora machine with JDK 21 and the Android SDK, with full builds allowed:

   | Agent | Repos | Tools | Memory |
   | --- | --- | --- | --- |
   | Design Guide | `wiom-tech/wiom-builder-documents`; `wiom-tech/wiom-csp-app-apr09`; `wiom-tech/customer-app-kotlin` | Linear; code search | shared notes |
   | Design Critic | `wiom-tech/wiom-builder-documents`; the two app repos (read) | none | none |
   | App Builder | `wiom-tech/wiom-builder-documents`; the two app repos | Linear (attach) | none; runs on a machine with JDK 21, the Android SDK and an emulator |

4. **Workflow** "Solution to Design": start → Design Guide → a step that reads the last `Next:` line → a router with one case per `Next:` value (contracts §3) → the agent or human-input step it names. The human-input steps `gate-w`, `gate-lock`, `gate-f`, `gate-e`, `parked` and `blocked` each name who must answer, and send the reply to the Design Guide as `guide:gate` (its gate-intake mode); `closed` ends. A safety cap on the router stops the run as `blocked` if it loops without reaching a person.
5. **Test before use.** Run the hand test and the machine test below.

## Keeping it current

- Change a rule: edit `shared/contracts.md` here; the agents read it from `main` at run time, so it takes effect when merged.
- Change a prompt or a skill: edit it here, merge, then paste or upload it again in Revora. The repo is the master; never edit in Revora only.
- Change the check or a format: edit the master in `scripts/` or `shared/formats/`, run `python3 scripts/sync_copies.py --build`, run the tests, then upload the changed skills.
- The design rules themselves (procedure, lanes, formats) change in `Solution to Design V1.0/` as before; the agents pick them up from `main`.

## Tested and untested

Tested here: one made-up case (the synthetic payout-delay PRD) walked by hand through every step and ten unhappy paths, acting only from these files, by an agent that had not written them (26 Nov 2026). It found 21 problems (6 that would stall a run); all are fixed in v1.1 and the fixes re-checked.

Tested elsewhere (the Product workflow, marked [tested] in Dhruv's guide): prompts in Prompts, skills with their format files and check script, shared rules and context read from the repo by exact path, `Next:` routing, one routing output per run, `Next: blocked: <reason>`, loops capped at 2, one agent keeps the running record, no `: ` in a skill description.

Not yet tested here:
- The whole workflow, end to end, on a real PRD.
- A Revora machine building the CSP mock APK and running an emulator for the captures. Another team's workflow compiles the CSP app on Revora machines (JDK 21, `$ANDROID_HOME`) but does not assemble an APK or run an emulator.
- File sizes in packets and Linear attachments (APK, capture zips, the branch bundle).
- Whether one Guide run can hold a whole pass; `s2d-design-pass` can end a run mid-pass and go on (`Next: guide:design`).
- Gate pages as Linear attachments instead of a hosted link.
