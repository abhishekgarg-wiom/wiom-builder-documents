# Wiom Unified Design Builder (C+I) V2.0

**Status:** v2.0 DRAFT, awaiting Ashish Agrawal's lock · **Built:** 2026-10-15 · **To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and a problem statement.

**About "V2.0".** It is this folder's version: the two V1.0 builders plus the router. It is **not** the builders' own "V2 = Figma" (`90-later-versions/v2-figma/` in each builder), which stays parked. Inside each builder, V1 = visual designs, V2 = Figma, V3 = code, as before.

One folder for both design builders, with one agent in front of them that decides which builder a problem belongs to.

| Part | Folder | What it is |
|---|---|---|
| **Router Agent** (new) | `00-router/` | Asks first for the Problem Diagnosis file the product team already has, made with Dhruv's `wiom-problem-diagnosis` skill, and reviews it; when there is none, makes it by interview with the same skill. Then names the side (CSP and Technician, or Customer) from the diagnosis, has the owner confirm it, then starts the right builder. |
| **CSP builder** | `csp-design-builder/` | The CSP Design Builder V1.0 (C+I), which used to sit at this folder's top level. Moved one level down with its git history; this is its home. CSP app and Technician App. |
| **Customer builder** | `customer-design-builder/` | `Wiom Customer Design Builder V1.0 (C+I)` from Rukmum's repo, copied byte-identical — plus the 2026-10-26 two-concept change and the build and handoff stages (I11, I12), made here ahead of her repo (Known gaps). Customer app (chat thread, recharge, payments). |
| **Conceptual package** (generated) | `Conceptual Design Agent/` | The conceptual half on its own, for the people who work out concepts: the router plus each builder's shared layer and Conceptual Design Agent. It ends at a hand-over of the confirmed concept. |
| **Implementation package** (generated) | `Implementation Design Agent/` | The implementation half on its own, for the people who design: each builder's shared layer, Implementation Design Agent, later versions and records. It starts from a handed-over, confirmed concept. |

Each builder keeps its own two agents (Conceptual C0–C5, Implementation I0–I12), its own shared layer, rulebook, lanes and gates. Nothing inside them was changed when this folder was built; later changes are in each builder's own `CHANGELOG.md`. On 2026-10-26 both builders' Conceptual Design Agents began writing two concepts per run, each with a JTBD proof, proved leading metrics and a cold gap scan — one architecture on both sides.

**Sharing one half.** `Conceptual Design Agent/` and `Implementation Design Agent/` are the two halves, packaged so each can go to different people. Each covers CSP and customer, carries its own copy of the shared layer, and has its own `README.md` and `RUN_PROMPT.md`. Between them, the run directory is handed over at C5, and handed back if a design lane finds the concept wrong. They are generated: edit the builders, then run `python3 00-router/split-packages.py --build`. Without `--build`, the script checks that both packages still match their sources and that every path their agents cite resolves inside them.

## The flow

```mermaid
flowchart LR
  P([Owner brings a problem]) --> R0
  subgraph RA["00 · Router Agent"]
    R0[R0 Intake<br/>ask for the product team's<br/>diagnosis file first] --> R1[R1 Problem statement<br/>Dhruv's wiom-problem-diagnosis<br/>review the file, or interview<br/>→ Problem_Diagnosis.md]
    R1 --> R2[R2 Identify the side<br/>who suffers · whose step is broken<br/>+ routing-critic-agent]
    R2 --> GR{{Gate R<br/>owner confirms the side}}
  end
  GR -- CSP side --> CSP
  GR -- Customer side --> CUS
  GR -- two-sided --> CSP & CUS
  subgraph CSP["csp-design-builder"]
    CC[Conceptual Design Agent<br/>C0–C5 · Gates D, C] --> CI[Implementation Design Agent<br/>I0–I12 · Gates L, V<br/>then APK + handoff]
  end
  subgraph CUS["customer-design-builder"]
    UC[Conceptual Design Agent<br/>C0–C5 · Gates D, C] --> UI[Implementation Design Agent<br/>I0–I12 · Gates L, V<br/>then APK + handoff]
  end
  CSP -. "customer app named as target · D3.4" .-> R4[R4 Return to router]
  CUS -. "O-CSP-SURFACE · D3.4" .-> R4
  R4 --> GR
```

## The build: one APK from the app's repo, then the handoff made from it

Every run that reaches the decider's visual sign-off (Gate V) ends the same way on both sides. This is in each builder's Implementation Design Agent procedure ("I11 / I12"); the table is the short form.

| Side | I11 builds from | Branch | Build | I12 lane |
|---|---|---|---|---|
| CSP | `https://github.com/wiom-tech/wiom-csp-app-apr09` | `master` (the default; never `main`) | mock flavour, `./gradlew assembleMockDebug` | `apk-handoff` |
| Customer | `https://github.com/wiom-tech/customer-app-kotlin` | `main` | `qaDebug`, `./gradlew assembleQaDebug -PwiomEnvGate=false` | `customer-apk-handoff` |

- **I11** works in a standalone clone: cloned fresh for the run, or fetched first, with the build branch cut from the tip of the branch above. `BUILD_REPORT.md` opens with the repo, the base branch and the commit. It never pushes to the app repo's shared branches or opens a PR there unless the owner asks.
- **I12** captures that APK on a read-only emulator and reads its facts from a decompile. It writes two things for review, both from the same inputs: the **handoff page** (`handoff/handoff.html`, published as an Artifact) and the **review file** (`handoff/handoff.md`, the page's content as Markdown). A screen the capture cannot reach is listed as blocked, never drawn.
- **The handoff page opens with an interactive prototype.** It is a phone frame showing the APK's own screens, exactly as captured, with a tap target wherever the capture run tapped the APK, so a reviewer taps through the flow the way the app works. The build checks it: every captured screen must be in the prototype, and the parity report gives its tap targets and the screens they reach.
- **No Android build environment, or no access to the app repo:** the run records `PAUSED AT I11` and says what is missing. It never skips to a page drawn from the specs.
- A CSP-side design whose screens live in the Technician App has no build source named yet: the operator asks the owner for the repo and branch.

## Wiom's code repos: read only, for the whole run

Every run reads Wiom's code to see what the system does today. The router may bring a code fact to the diagnosis as evidence; after Gate R, the builder's code-truth lane reads the repos for every stage that asks it. Each builder's Boundary Map lists them (CSP §2e, Customer §2f). Added 2026-11-19, requested by Ashish Agrawal.

| Repo | What it is | A run reads it for | I11 builds from it |
|---|---|---|---|
| `wiom-tech/customer-app-kotlin` | Customer app | What the customer sees today: screens, states, copy, navigation | Customer side, `main` |
| `wiom-tech/wiom-csp-app-apr09` | CSP app | What the CSP sees today: screens, states, copy, navigation | CSP side, `master` |
| `wiom-tech/Technician-App` | Technician app | The field side: installation, service, visits | No |
| `wiom-tech/customer-java` | Customer backend | States, rules, errors, timings, and the data the app gets | No |
| `wiom-tech/booking-service-java` | Booking backend | The same, for bookings | No |
| `wiom-tech/user-registry-java` | User registry backend | The same, for accounts and login | No |
| `wiom-tech/csp-os-yaml` | CSP OS configuration | The CSP-side flow and the rules it is configured with | No |
| `wiom-tech/message-orchestrator-service` | Chat-message service | Which chat and notification messages are sent, what triggers each one, and their exact text | No |

- **Read only.** A run reads each repo from a clone fetched at its start, never from a working tree with local changes, and records the commit it read. Every finding that cites code names its repo, file and commit. It never commits, pushes or opens a pull request in any of them. The one change it makes is I11's build branch in the app's own repo, never pushed.
- **Changes elsewhere are flags.** A change the design needs in another repo (a backend rule, a booking or registry state, a CSP OS value, a chat message) is raised as a flag naming the repo. It is never made, and never faked in the UI.
- **Code is not the why.** It shows what the system does, not why people struggle with it. It can back or disprove a belief, but never replaces evidence from users or the product team.
- **A repo the machine cannot read** is named, never guessed at; the run carries on with the rest.

## How the side is decided

The router reads two signals per group from the diagnosis, each with the row it came from:

| Signal | From the diagnosis | Side |
|---|---|---|
| S1 · who suffers | §2 Actor | Customer → **Customer side**; CSP, Admin, Technician → **CSP side** |
| S2 · whose step, decision, knowledge or system is broken | §3 Root cause (and §1 "When and where") | same mapping; a Wiom team or backend with no app step → **no side** |

Both on one side → that side. The sufferer on one side but the broken step on the other → **the broken step's side**, with the sufferer recorded as a stakeholder the concept must serve (`RT-CROSS`). Broken steps on both sides → **two-sided**: the side the owner ranks first runs first, the other follows in its own run dir. A missing answer → the router asks the owner one question; it never picks. No app at all → neither builder, unless the owner says an app change is part of the answer. The full rules, in order, are `00-router/skills/design-builder-router/SKILL.md` §4.

The side is never chosen from a proposed fix. "Add a reminder in the customer app" is a parked idea in the diagnosis, not a routing reason. An independent `routing-critic-agent` checks this before Gate R.

## How Dhruv's diagnosis meets the builders' own diagnosis

Both builders start with their own diagnosis interview (C1, `problem-diagnosis` and its question bank), which ends at Gate D. Dhruv's diagnosis follows the same organisation template, so its §1–§5 line up with the bank's D1–D5 **in part**. The builders' own rules (problem-diagnosis §5) already say how to use it:

- **Same person answers C1** (the usual case): the diagnosis is their own filled-in template, so it holds **their answers**. The builder maps them to bank IDs, shows them, and asks only for corrections, gaps and push-backs.
- **Someone else answers C1:** it is **evidence**. Facts are pre-filled and confirmed one by one; judgments are asked fresh.

Either way, the bank still asks what the diagnosis has no answer for: D0 (who decides), D6 (scope and guardrails), and a few D-questions such as **D3.4 "Whose behaviour has to change"**, which is the routing question asked again. If its answer contradicts Gate R, the run comes back to the router. Parked solution ideas wait until after Gate D, as the builders require. Gate D stays the builder's.

## Folder map

```
README.md · RUN_PROMPT.md · MANIFEST.md · CHANGELOG.md
00-router/
  skills/design-builder-router/   SKILL.md (the Router Agent) · routing-format.md (ROUTING.md format)
  skills/wiom-problem-diagnosis/  Dhruv's skill, vendored byte-identical (SKILL.md · references/ · scripts/lint_diagnosis.py)
  agents/routing-critic-agent.md  independent check of the side, before Gate R
  sync-builders.sh                verify (default) or --sync the two copied parts against their sources
  split-packages.py               verify (default) or --build the two packages from the builders
  packages/                       each package's own README.md and RUN_PROMPT.md (the script copies them in)
csp-design-builder/        the CSP builder (its home; moved here with history, contents unchanged)
customer-design-builder/   = Wiom Customer Design Builder V1.0 (C+I), copy of Rukmum's repo + the 2026-10-26 two-concept change
Conceptual Design Agent/       generated: 00-router + each builder's 00-shared and 01-conceptual-design-agent
Implementation Design Agent/   generated: each builder's 00-shared, 02-implementation-design-agent, 90 and 99
```

## A run's files

All in the working repo, never in this folder.

```
design-runs/<problem-slug>/
  ROUTING.md                    router (R0–R4)
  ROUTING_CRITIQUE.md           routing-critic-agent
  <Problem_Name>_Diagnosis.md   wiom-problem-diagnosis (R1)
  MISSION_NOTEBOOK.md, DIAGNOSIS.md, SOLUTION_CONCEPT.md, CONCEPT_BOARD.html, … visuals/   the chosen builder
design-runs/<problem-slug>-<csp|customer>/    only for the second side of a two-sided problem
```

## Decisions awaiting your ruling

Each is reversible. None is locked until you say so.

1. ~~Copies, or one home?~~ **Ruled 2026-10-15: one home.** This folder replaced the old top-level contents of `Wiom Design Builder V1.0 (C+I)/` (its name until the V2.0 rename). The CSP builder moved into `csp-design-builder/` as a pure rename, so its git history follows it. The Customer builder stays owned by Rukmum's repo and is copied in; `00-router/sync-builders.sh` checks the copy and re-syncs it, and Dhruv's skill the same way. Still open: whether the Customer builder should also make this folder its home.
2. **The router is a skill, not a subagent.** It interviews the owner and holds a gate, which a subagent cannot do; this is the builders' own rule (*procedure = skill*). Its check, `routing-critic-agent`, is a subagent (*verification = independent agent*).
3. **The side follows the broken step, not the sufferer.** When they differ, the side whose step is broken builds, and the sufferer is a stakeholder the concept must serve.
4. **Two-sided problems run in sequence**: the side the owner ranks first runs to the end (Gate V, a HOLD or a pause), then the other starts, each in its own builder with its own gates. The alternative is to run both in parallel from Gate R.
5. **Dhruv's diagnosis feeds C1; it does not replace it.** The builders' Gate D and question bank are unchanged, and the diagnosis enters through their own §5 rule (the owner's answers, or evidence). The alternative, letting a Proven diagnosis pass Gate D, needs a change to both builders' rules (problem-diagnosis R1–R11) and is theirs to make.
6. **Gate R belongs to the owner**: the person who brought the problem to the run and answers in it. Until 2026-11-13 this read "the PM in the diagnosis header"; the two are the same person unless the file was brought from the product team (decision 9). On the Customer side the builder's own gates still default to Rukmum.
7. **Routing flags travel as `O-ROUTING`** in the builder's notebook, because a new `RT-` prefix in the builders' registry needs a lock.
8. **A few router duties outlive the hand-off** (`SKILL.md` §3.1): the four return triggers, reading the customer lanes' "hand off to the CSP builder" as the router's R4, and starting the second side of a two-sided run.
9. **The product team's diagnosis file comes first** (2026-11-13, requested by Ashish Agrawal). R0 asks whether the problem comes from the product team and whether a Problem Diagnosis made with Dhruv's skill already exists, and waits for that file before any interview. With the file, R1 reviews it. Without one, R1 makes it by interview with the owner. Nothing conceptual starts before the file exists and the side is confirmed. **Still yours to rule:** when the file's PM is not the person running the session, Gate R is asked of the person running it, and the builder's C1 reads the file as evidence, not as that person's answers. The alternative is to hold Gate R for the PM.

## Known gaps, declared rather than hidden

- **The customer copy is ahead of its source.** By Ashish Agrawal's ruling (2026-10-26), the customer builder's two-concept change landed here first; the identical change is open in `rukmumvatsalya/wiom-customer-design-builder` as [PR #1](https://github.com/rukmumvatsalya/wiom-customer-design-builder/pull/1). Since 2026-11-13 the copy also carries the customer build and handoff stages (I11, I12), open there as [PR #2](https://github.com/rukmumvatsalya/wiom-customer-design-builder/pull/2), which is stacked on PR #1. `00-router/sync-builders.sh` therefore reports `DRIFT customer-design-builder` until both PRs merge; do not run `--sync` against `origin/main` before then (`MANIFEST.md`, "Recorded exceptions").

- **Two terminology sources.** Dhruv's skill fetches the live terminology from the context server each run; the CSP builder reads the repo's `context/` at the commit the run records (`../context/` beside this folder; ruled 2026-10-21). The Customer builder still carries its own `org-context` copy (Rukmum's repo). A version difference is flagged `RT-TERM`, never resolved by the router.
- **Two diagnosis formats in one run dir.** `<Problem_Name>_Diagnosis.md` (Dhruv's format) and the builder's `DIAGNOSIS.md` (the bank's format) both exist. The builder's file is the one its gates confirm; Dhruv's stays as the router's evidence.
- **The CSP builder has no named flag for a customer-app surface** (the Customer builder has `O-CSP-SURFACE`), and on its own it would carry on under `O-NO-COPY-LANE`. The router's carry-over trigger (c) catches it at C0 step 4 or concept §12; a matching flag inside the CSP builder is a proposal for its maintainer.
- **Some customer lane files still say to hand a CSP surface to "V.0"** lanes. Inside the folder that means the router's R4 (`SKILL.md` §3.1 item 2); the files themselves are unchanged.
- **Not installed.** As with both builders, this folder is not installed into `~/.claude`; the router's runtime-isolation rule applies.
- **Not yet run end to end.** The router has been checked for structure and its paths resolve; it has not yet driven a live problem through either builder.
