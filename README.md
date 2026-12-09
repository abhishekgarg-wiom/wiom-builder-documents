# Wiom Builder Documents

The context, skills and agents a builder needs to take a Wiom problem from question to
measured result.

## Stage-wise Wiom V1 agents

Use [problem definition](wiom-v1/problem-definition/README.md) to investigate a concern and submit an evidence-backed brief for approval. Use [conceptual solution](wiom-v1/conceptual-solution/README.md) with the approved brief to design the mechanism before implementation. These entry points use [wiom-v1/AGENTS.md](wiom-v1/AGENTS.md) and the current [context index](context/context-index.md), including owning OS specs and workflow folders. Existing mission routes below remain available.

## Start a V1 mission

Open [START_HERE.html](START_HERE.html), describe the problem and copy the prepared message into your coding agent with this folder open. Or follow [START_HERE.md](START_HERE.md). No agent selection or PRD required.

V1 connects concept, detailed design, code and independent verification under one Mission Agent. Its [workflow](v1/WORKFLOW.md) supersedes the historical handoff procedure for V1 runs; original specialist assets remain available. [Source scope and unresolved decisions](v1/context/SOURCES.md) are explicit.

The sections below describe the pre-V1 library and may contain historical counts/status. For V1 delivery and validation use [maintenance](v1/MAINTENANCE.md) and [results](v1/evaluations/RESULTS.md).

## Introduction

Builder Mode rests on one observation: **skill is no longer the scarce thing.** An agent
holds more product, design, engineering and analytics skill than any one person. What is
scarce now is direction — pointing that skill at the problem worth solving, in the right
order, inside the boundaries we care about — and ownership, someone who cares whether it
worked and keeps going until the number moves.

So one person takes a problem end to end: find and frame it, write the charter, design the
solution, build it with agents, instrument it, ship behind a flag, measure, iterate or kill.
No handoff chain and no project manager.

That only works if the agents know what a builder knows. This repo is that knowledge, in
three parts:

- **Context** — what Wiom is, how the market works, the rules an answer must obey, and the
  vocabulary to use. Without it an agent reasons about a generic ISP and gets Wiom wrong.
- **Skills** — the craft. How to frame a problem, build an Android screen, design a service,
  read the design system, run a design pipeline.
- **Agents** — specialists that carry a single question and hand off when it stops being theirs.

Three roles run the model. The **builder** owns one problem at a time. The **reviewer** — a
senior expert per function — holds the bar and holds a veto, with a written reason and a
clock. The **enabler** keeps this ecosystem true. The reviewers seed it: every correction a
reviewer makes by hand should become context, a rule, a check or an agent. *If a reviewer
gives the same correction twice, the ecosystem failed — not the builder.*

## Who this is for

**Builders**, mainly — the named owner of a problem, using agents for the skills they do not
personally hold. Different problems need different builders: an *inventor* for 0→1 under
heavy fog, a *product builder* for 1→10 who lives on retention numbers, an *operator* for
10→100 who wins through coordination and funnel work. This is how problems are matched to
people; it is not a promotion ladder.

**Reviewers**, for the standard a charter or a change is held to, and as the place to put a
correction so it never has to be given twice.

**Enablers**, who keep the context true and the skills sharp as the rails get built.

Working knowledge of Claude Code is assumed. A builder does **not** need to be an engineer —
the point of the skills is that they carry the craft.

Note the boundary. A builder does not merge code, deploy to production, touch core systems
(billing, payments, KYC, network provisioning), widen scope without going back to review, or
carry the pager. Everything with irreversible production risk stays with the people who hold
that risk today.

## Current status

**Work in progress.** The first version will be wrong; it gets fixed in the open, against
live problems, rather than designed up front in a room.

What that means concretely:

| Area | State |
|---|---|
| Global context | Five documents current (Aug 2026). Three are stubs being rewritten — CSP model, customer model, how we build. |
| Product skills | **Empty.** `charter-creation` is archived pending a rewrite; `charter-from-data` is a SPEC only. |
| Android + Figma skills | In use. 33 skills, shipping via the plugin. |
| Backend skills | 30 skills, but they **ship nowhere** — manual copy only. |
| Design system | 17 skills, shipping via the plugin. |
| Design Builder V.0 | A versioned snapshot with its own 15 agents and a diagnose-first stage 0 ahead of the 9-stage pipeline. |
| Analytics | `/analytics:wiom-diagnose` ships as its own plugin. Needs two MCP servers connected per user. |
| Testing skills | Placeholder. Nothing in it yet. |
| Delivery practice | Not written. Ownership, review and the route to production are an acknowledged gap. |

The `80 per cent` claim — that agents cover 80% of the work and review covers the rest — is a
guess, and is being treated as one. Reviewers log every correction so it can be replaced with
a real number.

## Index

### `context/` — what an agent must know about Wiom

Five tiers, each with its own force (owner ruling, 2026-10-13; `context/context-index.md` is the
entry point for the tier rules, routing, load order and precedence):

| Tier | Binding |
|---|---|
| `00-global-context/`, `01-solution-context/` | Decisions and standards. Follow; challenge only on a strategic change. |
| `02-os-context/` | System governance rules (OS specifications) for CSPs and customers. Follow; challenge only if incoherent or in conflict with operational reality; changes need the owner's approval. |
| `03-interdependence-context/` | Work in progress. |
| `04-workflow-context/` | The major customer–CSP workflows as the code runs them. Open to change within the tiers above. |

Files in `02-` to `04-` were compiled by agents and may contain inaccuracies: flag any for review.

**`00-global-context/` — what Wiom is.**

| Document | Purpose |
|---|---|
| `00-Wiom-Company-Context` | What Wiom is and is not, its purpose, model truths, and the tests a recommendation must pass. |
| `01-Wiom-Market-Context` | How the market works and who is in it. |
| `02-Wiom-Strategic-Tradeoffs` | The choices already made, and what they cost. |
| `03-Wiom-Platform-Overview` | The lay of the land: the apps, who uses them, and what the platform is responsible for. |
| `Wiom-Operational-Terminology` | Canonical business and product vocabulary. Outranks everything else. |
| `Wiom-System-Terminology` | Canonical platform vocabulary. |

**`01-solution-context/` — how to decide what to build.**

| Document | Purpose |
|---|---|
| `10-Wiom-Systems-Thinking` | Where a problem lives and how much a proposed solution would change. Twelve places to intervene in a system. |
| `11-Wiom-Customer-OS-Principles-WIP` | The principles governing any change on the customer side. |
| `12-Wiom-CSP-OS-Principles-WIP` | The principles governing any change on the CSP side. |
| `13-CSP-Persona` | The two shapes of person inside the CSP app, and the order they ask questions in. |
| `14-Customer-Persona` | The two shapes of the customer buying decision, and the order they ask questions in. |
| `15-Wiom-Evidence-Principles-WIP` | How to read a number before reasoning from it. |

The solution-context files are working drafts. They carry guidance, not architecture: each
confines its binding rules to a single named section and says so in its preamble.

**`04-workflow-context/` — how one workflow runs in code today.** Load-on-demand; each file is
pinned, where recorded, to the commit SHAs it was read at.

| Document | Purpose |
|---|---|
| `netbox-recovery` | **DRAFT.** Netbox recovery (NBREC): triggers, the CSP pickup task, Netbox custody, CSP payout and CSP Security Deposit deduction, and the customer security deposit refund, plus the legacy pickup path. |
| `service-task-to-resolution` | **DRAFT; passed.** A customer's internet problem from intake to resolution, escalation, platform takeover, a Netbox swap. |
| `booking-fee-to-address` | **DRAFT; PASSED.** Booking fee paid, the install date, the address, to the connection request; the booking fee refund. |
| `address-to-install` | **DRAFT; PASSED.** The connection request to the install completing or failing. |
| `recharge-to-isp-renewal` | **DRAFT; PASSED.** The first plan, every customer recharge, and the CSP's ISP renewal. |

**`02-os-context/`** — the OS specifications: `01-csp-os/` (13 CSP OSs), `02-customer-os/` (8 customer OSs, all work in progress). Load the OS that owns the concept.

### `skills/` — the craft

| Path | Count | Purpose |
|---|---|---|
| `code-generation/app-skills/` | 33 | Android build skills (architecture, screens, testing, offline sync) and the vendored Figma skills. Ships in the plugin. |
| `code-generation/Backend Skills/` | 30 | Service design, events, auth, database, deployment, PRD→YAML. **Ships nowhere yet.** |
| `product/` | 0 | Charter and product-craft skills. `_archive/` holds the retired `charter-creation` and the `charter-from-data` SPEC. |
| `testing/` | 0 | Placeholder. |

The **Wiom Design System** (17 skills) lives at `skills/code-generation/wiom-design-system/` and
ships in the plugin. About half of every component skill is Kotlin / Compose, so the full version
sits here with the engineering skills; the Design Builder folder carries only a generated,
code-free copy for the design lanes (`Wiom Design Builder V.0/skills/wiom-ds-design-lens/`). It
remains the Design System team's canon — see the ownership note in that folder before editing it.

Note `skills/analytics/` is empty and unrelated to the `analytics/` plugin below.

### `Wiom Design Builder V.0/` — the design lane

A versioned snapshot of the complete design system: 15 agents, 4 skill lanes plus the doctrine and build-side skills, a code-free
copy of the Wiom Design System, and the doctrines. It holds no development code. Its `design-run` pipeline is the entry point. Hand Claude `RUN_PROMPT.md`
with a problem statement.

Every run starts at **stage 0, diagnose first** (`skills/problem-diagnosis/`). Claude interviews the problem-owner from the
Wiom Problem Diagnosis question bank and pushes for real answers. It writes the solution in words and flowcharts, and
designs nothing until the owner has confirmed both the diagnosis and the concept. The questions live in one file,
`skills/problem-diagnosis/question-bank.md`. To add or change a question, edit that file and add a row to its `CHANGELOG.md`.

The runtime is separate from this document home — the pipeline executes from
`~/.claude/agents/` and `~/.claude/skills/`. Edit the runtime, mirror the change here, then PR.

### `Wiom Experiment Builder V.0/` — communication requests and experiments

Takes "someone wants to tell users something, or test something" to a spec engineering can build, for the CSP
partner app and the customer app. Two skills, no agents of its own:

- `comms-request-brief`: anyone in the org is interviewed and gets a Communication Request Brief (`.md` plus a shareable page).
- `comms-solution-design`: the Design team turns that brief into a Comms Solution Spec under the Unified Attention Framework,
  checked against what each app actually supports (`.md` plus a shareable page).

It reads the doctrines and `wiom-design-ux` in `Wiom Design Builder V.0/`, and hands bigger work to that folder's
attention and comms agents. Hand Claude `RUN_PROMPT.md`: prompt A for requesters, B for designers. Same runtime rule: edit
`~/.claude/skills/`, mirror here, then PR.

### `Solution to Design V1.0/` — from a PRD to the solution in the app

For when the product team shares a PRD with the solution already decided. No diagnosis and no conceptual
stage: the builder first confirms the **solution workflow** (Gate W), then the **happy flows** are designed,
built in the CSP or customer app as a mock APK and shown as an interactive prototype of the APK's own
screens until the builder is aligned (Gate F), and only then **every corner case**, the same way (Gate E),
before the engineering handoff made from that APK. It is self-contained: it carries copies of the
Implementation Design Agent's lanes for both apps (from `Wiom Unified Design Builder (C+I) V2.0/`) and of the
org context, adds four sub-agents of its own (PRD reader, solution workflow, corner-case scan, critic), and runs
with nothing else from the repo beside it. Hand Claude its `RUN_PROMPT.md` with the PRD. Refresh the copies with
its `01-solution-to-design-agent/checks/sync_lanes.py --build` after the lanes or `context/` change.

### `Conceptual Design V3.0/`: from a problem to one agreed concept, before Solution to Design

**Start here when the solution is not decided yet.** It takes a problem (a Problem Diagnosis file, or a short interview to make one) to **one agreed solution concept**, and stops: two really different concepts, each proven against the problem (job, number that moves first, gaps, values, critic), on one white page for the problem owner, with today's real screens beside rough draft screens, flow charts, a click-through prototype of each concept's main flow, and alignment facts with owners. The problem owner picks; the agreed `CONCEPT.md` is Solution to Design V3.0's input. No implementation. It reuses the conceptual lanes of `Wiom Unified Design Builder (C+I) V2.0/Conceptual Design Agent` unchanged (copied in `lanes/`, refreshed with `01-concept-agent/checks/sync_lanes.py --build`), keeps a FEEDBACK.md per run with one pull request at the end, and runs with nothing else from the repo beside it. Hand Claude its `RUN_PROMPT.md` (or use its `guide/index.html`); new users read its `HOW_IT_WORKS.md` first.

### `Solution to Design V3.0/`: the current version, use this one by default

**Start here for any new PRD.** V3.0 is V2.0 after its first real task (PLA-284, the net-box return), in a folder of its own; V2.0 and V1.0 stay as they are for reference and for runs already in flight. What V3.0 adds, in plain words: a plain Review 1 brief and a Review 1 Linear ticket for the app's design owner; design owners per app (customer: Rukmum Vatsalya or Abhishek Garg; partner: Vikash Singh, Saad Beg or Saurav Keshari; iOS and others: Abhishek Garg or Ashish Agrawal; Ashish Agrawal can sign anything); one working-prototype format from first idea to hand-over, with a flow chart and a QA test mode; a status header and objective four-point reasons on every question; a hand-over prototype for everyone; linked-ticket alignment before hand-over; FEEDBACK.md with one pull request per task; and retesting only what changed. Every path inside V3.0 leads to V3.0's own files; details are in its `CHANGELOG.md`. Hand Claude its `RUN_PROMPT.md` with the PRD; new users read its `HOW_IT_WORKS.md` first.

### `Solution to Design V2.0/`: the previous version, kept as it is

Superseded by V3.0 for new work; kept unchanged for reference and for runs that started on it.

A copy of `Solution to Design V1.0/` (v1.5, made 2026-12-01) to develop the next version in, while V1.0
stays as it is. Every path inside V2.0 leads to V2.0's own files. What differs from V1.0 is in its `CHANGELOG.md`:
first, at S2 it takes what the app shows today from the screenshot repos (`wiom-tech/csp-app-screenshots`,
`wiom-tech/customer-app-screenshots`) instead of building the app. Hand Claude its `RUN_PROMPT.md` with the PRD.

### Everything else

| Path | Purpose |
|---|---|
| `builder-project-docs/` | The Builder Mode programme itself — the leadership session deck and the execution checklist. Start here for why any of this exists. |
| `analytics/` | The analytics plugin — `/analytics:wiom-diagnose`, a repeatable growth and ops diagnostic. Hand-maintained, not generated. |
| `runbooks/` | Local setup guides for specific services. |
| `plugin/` | **Generated.** A flat symlink tree of the 49 shipping skills. Never hand-edit; run `./scripts/build-plugin.sh`. |
| `CLAUDE.md` | How Claude should work in this repo — the build script, the symlink trick, and which skills ship where. |

## Install

The Android, Figma and design-system skills ship as a plugin:

```
/plugin marketplace add wiom-tech/wiom-builder-documents
/plugin install wiom-android@wiom
```

The analytics diagnostic is a second plugin:

```
/plugin install analytics@wiom
```

It reads live data, so each user needs the **Wiom Analytics MCP** and the **Metabase MCP**
(access to `database_id: 113`) connected in their own Claude Code — these are not bundled.
Without them the command runs the method but returns no numbers. See
[`analytics/README.md`](analytics/README.md).

For everything else, clone and point at what you need:

```bash
git clone https://github.com/wiom-tech/wiom-builder-documents.git ~/Claude/wiom-builder-documents
```

Re-run `./scripts/build-plugin.sh` after adding or removing a skill under
`skills/code-generation/app-skills/` or `skills/code-generation/wiom-design-system/`.
It validates as it builds and exits
non-zero on a broken skill. It does not build `analytics/` — that tree is hand-maintained —
but it does validate its manifests and command frontmatter.

## Contributing

`main` is protected. Branch, commit, open a PR:

```bash
git checkout -b your-change
git push -u origin your-change
gh pr create --base main
```

If you corrected an agent by hand, that correction belongs here — as context, a rule, a check
or a skill. That is how the ecosystem grows.

Internal use only.
