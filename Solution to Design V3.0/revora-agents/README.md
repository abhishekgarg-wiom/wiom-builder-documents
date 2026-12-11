# Revora agents: Solution to Design workflow

Version 1.5 · 11 Dec 2026 (aligned with the 2026-12-10 V3.0 update: no build in pass F, Review 2 on the review canvas, the designer's brief, the five-part hand-over) · Owner: Ashish Agrawal · Status: DRAFT, walked by hand on one made-up case (v1.1); not yet run in Revora.

**What v1.5 changed** (contracts RV-25, from Abhishek Garg's PR #172, 11 Dec 2026):
1. **No build in pass F.** F8 is skipped; the run's one build is E8 (the happy flows and every corner case), captured once at E9 and checked "Built vs canvas". On the customer app the chat is not walked unless the run changes its UI.
2. **The review canvas.** The Guide draws every screen on the shipped app's look, what changed framed orange with a note under each screen: at Review 1 beside the working prototype, at Review 2 alone (new Guide skill `s2d-review-canvas`, new `Next:` value `guide:canvas`), and redrawn for the hand-over. In Revora it is a zip of its boards plus PNGs, attached to Linear.
3. **The designer's brief.** `brief.json` opens the Review 1 prototype and the canvas: the problem, objective, customer, three jobs, today's journey and where it breaks.
4. **Five-part hand-over.** The canvas is the fifth part; the everyone prototype links it; chat and WhatsApp buttons only on each event's last message.
5. **Values at Review 2** read the canvas renders; the corner-case scan reads the app at the base commit.
6. **Messaging.** The Guide posts only on Linear as before; anything for another team is drafted for the builder to send.

**What v1.4 changed** (contracts RV-23 and RV-24, from Abhishek Garg's PRs #169 and #170, 9 Dec 2026):
1. **The pasted reply.** Reviews 1, 2 and 3 ask the reviewer to paste what **Copy my reply** on the working prototype gives; the Guide reads it item by item (picks rule; "Something new" and notes on steps are change notes; "Not picked yet" stays open).
2. **Start from a concept.** A run may start from Conceptual Design V3's `CONCEPT.md`, read as the PRD: its problem owner is the PRD owner, its alignments are settled, its open items become `PRD-` questions.
3. **A problem with no decided solution** is not designed here: the Guide asks the starter to run Conceptual Design V3 first and parks.
4. **Feedback paths.** This workflow's feedback always goes to `Solution to Design V3.0/feedback/`; Conceptual Design V3 sends its own to `Conceptual Design V3.0/feedback/`.

**What v1.3 changed** (contracts RV-18 to RV-22, from Abhishek Garg's V3.0 alignment list of 8 Dec 2026):
1. **Who signs.** Any one design owner of the app signs Review 1, both sign-offs and Review 3 (customer: Rukmum Vatsalya or Abhishek Garg; CSP: Vikash Singh, Saad Beg or Saurav Keshari; iOS: Abhishek Garg or Ashish Agrawal). Ashish Agrawal signs anything, and his yes counts as org alignment. The builder still runs Review 1's rounds and holds Review 2.
2. **Owners line.** The run state writes one `Owners <app>:` line per app in place of `Lock authority: CSP … · Customer …`; the format check enforces it.
3. **Review 1 ticket.** The Guide drafts a plain Linear ticket for the design owner and creates it only after the builder says "create it"; an owner's comment there is their yes.
4. **One prototype format.** The working-prototype kit at every stage: Review 1 (`review1`), Review 2 and 3 (`review2`, `review3`, with each step's real capture), and the hand-over (`final`, with the flow chart and a QA test mode). (v1.5: Review 2 moved to the review canvas.)
5. **Clear questions.** Every message opens with the four-line status header; every A/B/C question compares the options on goal, customer effort, risk and team effort, with a suggestion and why (`s2dcheck.py asks`).
6. **Feedback loop.** `FEEDBACK.md` is updated after each sign-off and sent as one pull request per task to `Solution to Design V3.0/feedback/`, only on the builder's OK.

Revora still holds the V2.0 upload (below): these changes reach Revora only when this folder's prompts and skills are uploaded there.

Three Revora agents that run Solution to Design V3.0: from a PRD whose solution is decided to that solution built in the CSP or customer app, shown as a prototype of the APK's own screens, and handed to engineering. Built on the Product team's pattern (`skills/product/revora-agents/`, Dhruv Mathur) and his guide "Setting up agents in Revora" v0.3.

The design rules are not copied here. The agents read them from this repo at run time: the procedure, the lanes, the formats, the checks and the org context in `Solution to Design V3.0/`. This folder holds only what Revora loads (prompts and skills) and the shared rules that say how the three agents work together.

## The agents

| Agent | Talks to | Does | Why it is its own agent |
| --- | --- | --- | --- |
| **Design Guide** (`guide/`) | The builder; the PRD owner through `PRD-` questions; the app's design owners at Reviews 1 and 3 and the sign-offs | Intake, PRD trace, code truth, persona, solution workflow, the design lanes of both passes, copy, the gate turns, the notebook | The one voice; the design lanes build on one conversation |
| **Design Critic** (`critic/`) | No one | PRD and workflow critique, corner-case scan, values check, design QA, coverage | Needs a fresh view: the procedure's cold lanes |
| **App Builder** (`builder/`) | No one | Shipped-screen baseline (copied from the screenshot repos, no build), mock APK build, prototype from the APK, handoff page | Needs app-repo write access (one local branch), read access to the screenshot repos, and an Android machine for the builds |

```mermaid
flowchart LR
  PRD([PRD, Product's design brief, or CONCEPT.md]) --> G1[Guide: intake, trace]
  G1 --> C1[Critic: PRD critique] --> G2[Guide: code truth, persona]
  G2 --> B1[Builder: baseline from screenshots] --> G3[Guide: workflow, storyboard]
  G3 --> C2[Critic: workflow critique] --> G4[Guide: Review 1 prototype<br/>and canvas, ticket draft]
  G4 --> W{{Review 1: builder reviews the prototype,<br/>an app owner signs}}
  W -. "change notes: redraw<br/>the touched screens" .-> G4
  W --> G5[Guide: pass F design, copy] --> L1{{Sign-off: an owner}} --> G8[Guide: review canvas,<br/>no build]
  G8 --> C3[Critic: values] --> F{{Review 2: builder, on the canvas}}
  F --> C4[Critic: corner cases] --> G6[Guide: pass E design, copy] --> L2{{Sign-off: an owner}} --> B3[Builder: the one build, prototype]
  B3 --> C5[Critic: values, QA, coverage] --> E{{Review 3: an owner}}
  E --> G9[Guide: canvas for the hand-over] --> B4[Builder: handoff,<br/>prototype for everyone] --> G7[Guide: package,<br/>feedback PR]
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

Project `wiom-main`. Set up on 26 Nov 2026 from `Solution to Design V1.0/`. **Revora holds this folder (V2.0) since 1 Dec 2026**: the 20 skills (updated in place, same ids, version 3; `s2d-storyboard` version 2), the three prompts and the three agents' copied system prompts, each checked byte for byte against this folder after the upload. The V1.0 versions stay in Revora's version history. The agents read the procedure and the lanes from `Solution to Design V3.0/` on `main`.

| What | Name in Revora | Notes |
| --- | --- | --- |
| Skill folder | `solution-to-design` | the 21 `s2d-*` skills, each with `check_output.py` and `formats/`; checked byte for byte against this folder after import |
| Prompts | `design-guide`, `design-critic`, `app-builder` | each `AGENTS.md`, verbatim |
| Agent folder | `solution-to-design` | |
| Design Guide | deep agent, Claude Opus 5.5 | its 11 skills (with v1.2's `s2d-storyboard` and v1.5's `s2d-review-canvas`); Chrome or Chromium and Node for the prototype and canvas kits; repo `wiom-builder-documents` plus the CSP app (`master`) and the customer app (`main`); Linear (`linear-mcp`), code search, GitHub; no memory |
| Design Critic | deep agent, Claude Opus 5.5 | its 6 skills; the same repos, read only; no tools; no memory, so its checks stay cold |
| App Builder | Claude Code agent, Claude Opus 5.5 | its 4 skills; full builds allowed; runs on a Revora machine (JDK 21, Android SDK, and Chrome or Chromium for the working prototype's selftest; the S2 baseline needs none of these, since it copies screenshots); repos given by the workflow step: the docs repo, both app repos, and both screenshot repos (`csp-app-screenshots`, `customer-app-screenshots`, `main`), checked out with the person's own GitHub |
| Workflow | `Solution to Design` (draft) | below |

**The workflow** (simplified on 1 Dec 2026 to 10 steps): start → Design Guide → `next_step` (reads the last `Next:` line and picks the lane: guide, critic, builder, gate, wait or done; stops after 8 agent steps in a row without a person) → `route` → the Design Guide, the Design Critic, or the App Builder. A gate or a wait goes through `save_turn` (the gate turn on the card, `gate-turn.md`) and one human-input step, `your_turn`, whose question is the gate's own; every reply goes back to the Design Guide, which handles it in gate intake; `closing_message` ends the run. The builder step checks out the docs repo, both app repos and both screenshot repos.

**Before the first run:**
1. Merge this folder to `main`: the agents read `shared/contracts.md`, the procedure and the lanes from there.
2. Each person who starts a run connects their own GitHub in Revora (Settings → Your accounts → Your GitHub → Sign in with GitHub). Runs clone repositories as the person who starts them; without it every repo step fails ("could not read Username for github.com").
3. Run the machine test (`TEMP S2D machine test (delete me)`): one CSP mock build and an emulator boot on a Revora machine. If no emulator can run there, the App Builder stops with a blocked note at the first build, as RV-10 says.
4. Publish the workflow.

## Keeping it current

- Change a rule: edit `shared/contracts.md` here; the agents read it from `main` at run time, so it takes effect when merged.
- Change a prompt or a skill: edit it here, merge, then update it in Revora (a skill re-import with `on_conflict: replace` keeps the old version; a prompt edit makes a new prompt version). The repo is the master; never edit in Revora only.
- Change the check or a format: edit the master in `scripts/` or `shared/formats/`, run `python3 scripts/sync_copies.py --build`, run the tests, then upload the changed skills.
- The design rules themselves (procedure, lanes, formats) change in `Solution to Design V3.0/` as before; the agents pick them up from `main`.

## Tested and untested

Tested here: one made-up case (the synthetic payout-delay PRD) walked by hand through every step and ten unhappy paths, acting only from these files, by an agent that had not written them (26 Nov 2026). It found 21 problems (6 that would stall a run); all are fixed in v1.1 and the fixes re-checked.

Tested elsewhere (the Product workflow, marked [tested] in Dhruv's guide): prompts in Prompts, skills with their format files and check script, shared rules and context read from the repo by exact path, `Next:` routing, one routing output per run, `Next: blocked: <reason>`, loops capped at 2, one agent keeps the running record, no `: ` in a skill description.

Not yet tested here:
- The whole workflow, end to end, on a real PRD.
- A Revora machine building the CSP mock APK and running an emulator for the captures. Another team's workflow compiles the CSP app on Revora machines (JDK 21, `$ANDROID_HOME`) but does not assemble an APK or run an emulator.
- File sizes in packets and Linear attachments (APK, capture zips, the branch bundle).
- Whether one Guide run can hold a whole pass; `s2d-design-pass` can end a run mid-pass and go on (`Next: guide:design`).
- Gate pages as Linear attachments instead of a hosted link.
