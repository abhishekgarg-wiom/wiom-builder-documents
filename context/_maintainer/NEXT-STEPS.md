# Context: next steps

Status: DRAFT for the owner · Written 2026-10-06 · Not published (`_maintainer/` is excluded in `serve/publish.txt`)

What a solving agent still needs beyond what exists today, and how we recommend building each piece. It replaces
the forward steps of the archived workflow-context plan.

**Contents:** [Where we are](#where-we-are) · [The list](#the-list) · [Recommended order](#recommended-order) ·
[1. Close out netbox-recovery](#1-close-out-netbox-recovery) · [2. The solving agent](#2-the-solving-agent) ·
[3. Restore-flow pilot](#3-restore-flow-pilot) · [4. More workflow folders](#4-more-workflow-folders) ·
[5. Interdependence context](#5-interdependence-context) · [6. Data context](#6-data-context) ·
[7. Production settings](#7-production-settings) · [8. Hand-off to implementation](#8-hand-off-to-implementation) ·
[9. Keeping folders fresh](#9-keeping-folders-fresh) · [10. Terminology upkeep](#10-terminology-upkeep) ·
[Decisions for the owner](#decisions-for-the-owner)

## Where we are

| Layer | State |
|---|---|
| `00-global-context/`, `01-solution-context/` | Built. Company, tradeoffs, terminology, principles, personas, evidence rules. |
| `02-workflow-context/` | One folder: `netbox-recovery/` (DRAFT; passed its test 2026-10-06). The `workflow-context` skill builds more in the same format. |
| `03-interdependence-context/` | Placeholder only. |
| Data | A data connector exists (the `wiom-analytics` semantic layer, and Metabase), but nothing tells an agent which metrics answer which workflow question. |
| The solving agent | Not defined. The `wiom-agents` chain (`wiom-rca` → `wiom-objective` → `wiom-solution`) exists, but none of its instructions load workflow context. |
| Implementation stage | The platform map (`wiom-platform-map`) and the code. Each folder's issues register and sources map are written for it but not yet wired in. |

## The list

| # | Item | Why the solving agent needs it | Size | Depends on |
|---|---|---|---|---|
| 1 | Close out netbox-recovery | It is the reference folder; it needs sign-off and a merge | Small | Owner review |
| 2 | The solving agent | Nothing yet uses the context in a fixed, tested way | Medium | 1 |
| 3 | Restore-flow pilot | Proves the skill on a second workflow | Medium (about 4–6M tokens) | 1 |
| 4 | More workflow folders | Most problems touch workflows with no folder | Large (per folder as in 3) | 3 |
| 5 | Interdependence context | Q4 ("what else moves") stops at the folder's edge today | Medium | 3 or more folders that touch each other |
| 6 | Data context | The agent writes data queries blind; Q6 and Q9 need real measures | Medium per workflow | 1 |
| 7 | Production settings | Most amounts and timers read "code default; prod UNKNOWN" | Small to medium | Access to production configuration |
| 8 | Hand-off to implementation | The next stage needs the design plus the defects and code map | Small | 2 |
| 9 | Keeping folders fresh | Folders go stale as code ships | Small | 1 |
| 10 | Terminology upkeep | Folders raise terms only the owner can rule on | Ongoing | — |

## Recommended order

1 → 2 → 3, with 6 and 7 for netbox-recovery alongside 3. Then 4 in clusters, 5 once a cluster exists, and 8, 9
and 10 as each becomes needed.

**Why:** the solving agent (2) is what all of this is for. Building it next, against the one finished folder, tells
us whether the format works end to end before we spend on more folders. Data context (6) and production settings
(7) close most of netbox-recovery's unknowns cheaply, and they show the pattern for every later folder.

## 1. Close out netbox-recovery

**What:** owner sign-off, then merge.

**How:**
1. The owner answers the open terminology questions (see 10).
2. Leave the folder `DRAFT`, or mark it reviewed. The owner planned to move it to `v1/` after review: decide
   whether `v1/` takes a copy or a pointer, so there are never two copies to keep in step.
3. Merge PR #63 (opened 2026-10-06 from `context/workflow-context-standard`). Merging redeploys `serve/`, which
   publishes the folder (without `_maintainer/`).

**Open items (logged 2026-10-08):**

| Item | Why it matters | Who settles it |
|---|---|---|
| **ISS-NBREC-259:** is the legacy task service (task.i2e1.in) still live, and does it treat a Wiom Hub "Pickup Tickets" photo approval as a recovery? | If yes, a photo approval could close the legacy pickup record as picked, which releases the customer security deposit refund and removes and archives the customer account, with no Netbox confirmed back. The issue becomes Critical. | Engineering, from production logs or the legacy service's code (not in the snapshot) |
| **ISS-NBREC-254 and 257** need production data: how often the pickup task's CSP differs from the recorded holder, and whether a second booking reuses a customer account | Both are Critical; their reach decides how urgent a fix is | Data team |
| Production values for the settings the folder marks "code default; prod UNKNOWN", including whether the loss timer runs (the grader found its scheduler off in production config) | Many amounts and timers, and whether the ₹200 timed loss ever fires | See 7 |

## 2. The solving agent

**What:** a defined agent that takes a problem statement, loads the right context, and returns a conceptual design
in a fixed shape.

**Status (2026-10-08):** specified, not built: `skills/product/wiom-agents/SOLVER-AGENT-SPEC.md`. Writing the spec
turned up a second existing consumer, the Design Builder's stage 0 (`problem-diagnosis`, Phase B writes
`SOLUTION_CONCEPT.md`). The spec now recommends a standalone agent built from the tested solver, with the guide as a
shared loading contract that stage 0 and this chain can adopt later. That supersedes the recommendation below; the
packaging decision is open (spec §10).

**Recommendation: extend the existing `wiom-agents` chain instead of building a new agent.** The chain already
has the method (root cause, objective, solution) and its own lint reviewers. What it lacks is a rule for loading
workflow context. The four folder questions map onto it cleanly:

| Chain stage | Questions it answers | Context it loads |
|---|---|---|
| `wiom-rca` | Q1 where it lives, Q2 why it happens, Q9 known and assumed | Folder core, router, 2–3 steps; data |
| `wiom-objective` | Q3 what can change, Q6 how we'd know | Global context; data |
| `wiom-solution` | Q4 what else moves, Q5 what's broken nearby, Q7 cost, Q8 outside the normal case, Q10 right place to intervene | Folder steps, design hazards, interfaces; interdependence context when built |

**How:**
1. Add a "Workflow context" section to `skills/product/wiom-agents/reference/agents.md`:
   - the load path from `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`;
   - cite file and section for every fact about current behaviour;
   - never rely on, extend or expose a design hazard;
   - never read `_maintainer/` or code at this stage;
   - write `UNKNOWN` rather than guess.
   One home: the chain reads the guide; it doesn't copy it.
2. Add one line to each of the three working agents' instruction files naming which questions it answers from the
   folder.
3. Add a check to each lint reviewer: every fact about current behaviour cites the folder, and no design leans on
   a design hazard.
4. **Fetch context from the published address**, as `wiom-prd-gen` already does for terminology, so every user gets
   the same version. Use the local repo only when working on the context itself.
5. **Test it with the harness we already have.** Run the chain on the 29 netbox problems used in testing
   (session scratch; copy them into `skills/product/workflow-context/` as a regression set first). Grade with the
   existing grader for Q1, Q2, Q4 and Q10, and add a second rubric for Q3 and Q5–Q9, scored against the global
   context.

**Alternative:** a single `wiom-workflow-solver` agent with the solver prompt we tested (`prompts/solver.md`). It's
faster to stand up, but it duplicates the chain's method and its reviewers.

**Decisions:** extend the chain or build a separate agent; published address or local files.

## 3. Restore-flow pilot

**What:** the second folder, built with the `workflow-context` skill in generate mode.

**How:** follow `skills/product/workflow-context/SKILL.md` from step 1. The inventory profile lists the seed repos
(TAS restore module, Support Resolution OS, CSP gateway, notification service, the CSP and Technician apps, the
customer app's complaint and chat, booking service, the call service, router outage detection, tickets, Wiom Hub).
Expect about 10 agent launches and 4–6M tokens. Fix in the skill anything the pilot shows is wrong; that is the
point of a pilot.

## 4. More workflow folders

**What:** folders for the workflows problems actually touch. The inventory lists 65.

**Recommendation: build in clusters, not one by one.** A cluster is a few workflows that hand cases to each other,
so the interdependence context (5) has real pairs to join. Netbox-recovery's hand-offs table (core §8) points to the first
cluster:

| Cluster | Workflows | Why |
|---|---|---|
| Netbox | `netbox-swap`, `device-loss-liability`, `netbox-warehouse-return` | Share the custody record and the loss money with netbox-recovery |
| Exit | `csp-exit-journey`, `platform-initiated-exit`, `exit-settlement` | Start pickups, hand Netboxes back, settle the Security Deposit |
| Customer plan | `renewal-recharge-habit`, `install-security-fee-payment`, `customer-acquisition-booking` | Start and call off pickups; own the customer security deposit |

Rank further clusters by problem volume (ask the data team, or count support tickets by workflow) and by how many
existing folders they touch.

**How:** one author per folder, as in 3. Reuse one snapshot per cluster, and one checker for the cluster when the
folders share systems.

## 5. Interdependence context

**What:** how workflows connect: shared records, hand-offs, and where a change in one moves another.

**How** (refines `context/03-interdependence-context/README.md`):
1. **Wait for a cluster:** at least three folders that touch each other.
2. **Join the hand-offs tables mechanically.** Every folder's core §8 has the same columns, so a script can
   match one folder's `out` rows to another's `in` rows and group `shared` rows by record. Unmatched rows are
   gaps: a hand-off one side records and the other doesn't.
3. **Check each joined edge against code**, with the same safeguards: leads not fixes, and the author re-derives.
4. **Write one file per shared record and one per hand-off,** plus an index and a diagram of the cluster.
5. **Test** with problems that cross workflows, scored on Q4.

**Recommendation:** add a `join` mode to the `workflow-context` skill rather than a new skill. It reuses the
snapshots, the safeguards, the writing rules and the test harness.

**Decisions:** owner; whether it stays a fourth tier; when to start (after which cluster).

## 6. Data context

**What:** for each workflow, the measures that exist and what they can answer, so the solving agent's data
questions (Q6 how we'd know it worked, Q9 what we're assuming) point at real metrics.

**Recommendation:** one file per workflow in a new tier (`context/04-data-context/<slug>.md`), kept out of the
workflow folder so the folder stays design-only. Each row: the question → the metric or model → its grain and
time window → what it can't tell you. A last section lists the questions no metric answers yet.

**How:**
1. Seed it from the observables moved to `netbox-recovery/_maintainer/builder-notes.md`.
2. Find the matching metrics with the `wiom-analytics` connector (`list_metrics`, then `describe_metric`) and the dbt
   models (`dbt-transformations/models/`).
3. Check each metric's definition against its model, and run one validated query per metric to prove it returns
   data.
4. Point the guide's Q6 and Q9 rows at the file.

## 7. Production settings

**What:** the production values of the settings the folders mark "code default; prod UNKNOWN": amounts, timers,
schedulers, switches. Many of netbox-recovery's unknowns are only this.

**How:** read the System Parameter Registry's production values and the deployed configuration for each setting a
folder's levers tables name. Record them in one dated file per workflow next to the data context, not in the
folder, because they change without a code release. Refresh it with the data context.

**Decision:** who can grant read access to production settings.

## 8. Hand-off to implementation

**What:** what the implementation stage receives from a conceptual design.

**How:**
1. Fix the shape of the solution agent's output: affected steps, systems and records; levers changed; design
   hazards avoided; assumptions and the data checks that settle them.
2. Give the implementation agent each folder's `_maintainer/issues-register.md` and `_maintainer/sources.md`.
   Those are written for it but aren't published.
3. Point it at `wiom-platform-map` (`AGENTS.md`) to find the code.

**Decision:** publish `_maintainer/` to a separate, implementation-only endpoint, or read it from the repo.

## 9. Keeping folders fresh

**What:** know when code has moved under a folder, and refresh only then.

**How:** a gate like the platform map's `check-drift.sh`.
1. Compare each repo's remote head with the refs in the folder's `provenance.md`.
2. If any moved, list the changed files.
3. Refresh (the skill's refresh mode) only when a changed file appears in `sources.md`.

The gate costs seconds; a refresh costs one author pass, one checker and one test round.

## 10. Terminology upkeep

**What:** terms folders need that only the owner can rule on.

**Owner rulings of 2026-10-06 waiting to go into the global files.** The workflow-context skill already applies
them (`WRITING-RULES.md`, and the proposed terms in `netbox-recovery/NETBOX-RECOVERY-TERMINOLOGY.md`):

| Update | File | Ruling |
|---|---|---|
| Add **Outstanding Netbox Count**: the number of Netboxes outstanding with a CSP (six custody states). Netbox Risk Exposure keeps its meaning, the rupee value. | `Wiom-Operational-Terminology.md` | Ruled |
| Add **UPI ID** as a canonical term, like NAS ID: the customer's Unified Payments Interface address | `Wiom-Operational-Terminology.md` | Ruled |
| Name the masked-calling system **IVR**, never expanded (today "IVR service") | `Wiom-System-Terminology.md` | Ruled |
| Settle **CAEO** as **Customer Access Entitlement OS**, closing its open expansion | `Wiom-System-Terminology.md` | Ruled |
| Add entries for the **bridge service** (customer side to CSP platform) and the **CSP notification service** (CSP pushes from domain events) | `Wiom-System-Terminology.md` | Entries agreed; names to confirm |
| Add entries for the **slot service** (the partner-slot repo; holds the older pickup photo rows Wiom Hub's "Pickup Tickets" approves) and the **legacy task service** (task.i2e1.in; receives those verdicts) | `Wiom-System-Terminology.md` | Proposed 2026-10-07; names to confirm |
| **CSP exit stage names:** folders use the Exit OS code's names for stages 4–6 (execution, offboarding, exit complete) for now | `Wiom-System-Terminology.md` | Accepted for now; canonical names still needed |

Also settled, no global change needed: the warehouse return type "RA" is written "third party"; the code's
"customer return" recovery method is written "self-drop".

**How:** each folder lists proposed terms in its terminology file and its provenance. Review them with the owner
once per folder, then add the ruled ones to the global file. Folders never add to the global files themselves.

## Decisions for the owner

**Next step (2026-10-08):** the owner chose the solving agent first; its spec is written
(`skills/product/wiom-agents/SOLVER-AGENT-SPEC.md`) and waits on the packaging decision in its §10. The restore-flow
pilot (3) follows.


| # | Decision | Our recommendation |
|---|---|---|
| 1 | `v1/`: copy or pointer for reviewed folders | Pointer, so there is one copy |
| 2 | Solving agent: extend the `wiom-agents` chain, or a separate agent | Extend the chain |
| 3 | The agent reads context from the published address or local files | Published address |
| 4 | First cluster after restore-flow | The Netbox cluster |
| 5 | Interdependence context: owner, tier, and when | Start after the first cluster; a `join` mode in the skill |
| 6 | Data context and production settings: a new tier `04-data-context/` | Yes, one file per workflow |
| 7 | Who grants read access to production settings | — |
| 8 | Publish `_maintainer/` to an implementation-only endpoint | Yes, once the hand-off shape is fixed |
