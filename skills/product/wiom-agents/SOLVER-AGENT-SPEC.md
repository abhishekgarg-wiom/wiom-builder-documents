# Solver agent: specification

Status: **DRAFT spec, not built** · Written 2026-10-08 · Owner: Dhruv Mathur · To execute later

The solver agent takes a problem statement about a Wiom workflow and returns the **conceptual design** of a
solution: where the problem lives, why it happens, the options, a recommendation, and what the implementation stage
must check. It reads Wiom's context files and, when allowed, data. It does not read code; the implementation stage
does.

This file says what to build, how it should behave, how to test it, and the decisions still open. It builds on a
tested prototype: the solver role in the `workflow-context` skill, which answered 12 test problems against the
netbox-recovery folder (four rounds, 2026-10-06 to 07).

**Contents:** [1. Purpose](#1-purpose) · [2. Where it sits](#2-where-it-sits) · [3. Inputs](#3-inputs) ·
[4. Tools and permissions](#4-tools-and-permissions) · [5. Method](#5-method) · [6. Output](#6-output) ·
[7. Guardrails](#7-guardrails) · [8. Interactive and unattended modes](#8-interactive-and-unattended-modes) ·
[9. How to test it](#9-how-to-test-it) · [10. Packaging: the open decision](#10-packaging-the-open-decision) ·
[11. Build plan](#11-build-plan) · [12. Open questions](#12-open-questions) ·
[Appendix A. What the prototype taught us](#appendix-a-what-the-prototype-taught-us) ·
[Appendix B. Regression problems](#appendix-b-regression-problems)

---

## 1. Purpose

Someone at Wiom (a product manager, Wiom Ops, the owner) has a problem: "CSPs say the pickup vanished", "refunds
are stuck", "Finance can't reconcile recovered Netboxes with refunds paid". The solver agent turns that into a
design decision they can act on.

**It must:**
- find where the problem lives: the workflow, the workflow step, the actor, the action and the record (Q1);
- explain why it happens: the rules, timers, incentives, state conditions and information flow behind it (Q2);
- say what else moves if the design changes it: other records, systems, workflows and money (Q4);
- judge whether this is the right place to intervene, including removing a step instead of improving it (Q10);
- answer the other six questions from their sources (Q3, Q5–Q9);
- offer real options, recommend one, and say what could overturn it;
- hand the implementation stage a precise package: what changes, where, and what to check in code.

**It must not:**
- design screens, copy or components (the Design Builder's later stages do that);
- read code, or claim behaviour the context doesn't support;
- commit Wiom to anything: it proposes, people decide.

The ten questions are worded in one place, `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. This spec
doesn't repeat them.

## 2. Where it sits

```mermaid
flowchart LR
  P[Problem statement] --> S[Solver agent<br/>conceptual design]
  G[Global and solution context<br/>00, 01] --> S
  W[Workflow folders<br/>02] --> S
  I[Interdependence context<br/>03, not built] -.-> S
  D[(Data<br/>semantic layer, Metabase)] -.-> S
  S --> C[solution_concept.md<br/>+ execution record]
  C --> R{Person decides}
  R --> M[Implementation stage<br/>reads code, issues register, sources]
  R --> X[Design stages<br/>journey, screens, copy]
```

Two existing agents already do part of this job, and neither reads the workflow folders yet:
- **Design Builder stage 0** (`Wiom Design Builder V.0/skills/problem-diagnosis/`, owner Ashish Agrawal): interviews
  the problem owner, writes `DIAGNOSIS.md` and `SOLUTION_CONCEPT.md`, with two human gates and a critic agent. Its
  Phase B ("directions, recommendation, concept") is the same step as this agent.
- **The `wiom-agents` chain** (this folder): root cause analysis → objective → solution, each with a lint reviewer.
  Its solution stage goes further, to specification and validation design, and reads code itself.

Section 10 sets out how the solver agent relates to them. That is the main decision still open.

## 3. Inputs

| Input | Required | Notes |
|---|---|---|
| Problem statement | Yes | In the requester's words. Keep the original text; claims inside it are the reporter's belief, not facts. |
| Requester and decider | Preferred | Who raised it, who decides. Unknown is allowed; say so. |
| Workflow slug | No | The agent finds it from the context index if not given. |
| Constraints the requester states | No | Recorded as stated; checked against the global context's hard limits. |
| Answers to the agent's questions | Interactive mode only | See section 8. |

**Context it reads**, in this order, and only what the routing points to:

| Source | What it gives | How to reach it |
|---|---|---|
| `context/context-index.md` | Which files answer which kind of question; which workflow folder applies | Always first |
| `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` | The load path, the ten questions and where each is answered, what labels mean | Always, before any workflow folder |
| The workflow folder: `00-core.md`, then the router's actor section in `01-actions.md`, lifecycle in `02-lifecycles.md`, and 2–3 `steps/` | How the workflow works today: actors, interfaces, states, transitions, rules, money, design hazards, unknowns | As the guide directs; never `_maintainer/` |
| The folder's `<SLUG>-TERMINOLOGY.md` | This workflow's own words | Only when a word is unclear |
| `context/00-global-context/`, `context/01-solution-context/` | Company context, strategic tradeoffs, terminology, principles, personas, systems thinking, evidence rules | Only the files the guide's question table names |
| `context/03-interdependence-context/` | How workflows connect | Only once built; until then say cross-workflow effects are unchecked |
| Data | Volumes, rates, times, live settings | Section 4 |

**Where the context comes from.** Two options (open question 2):
- the **published context server** (`serve/`; the address and its access token are in `serve/README.md` and the
  `wiom-prd-gen` skill). Its `llms.txt` lists every published file. Every user gets the same version, and it works
  outside this repo. It only has what is merged to `main`.
- the **local repo**, for people working on the context itself or on unmerged folders.

**When no workflow folder exists** for the problem's workflow, the agent says so at the top of its output, reads the
inventory profile (`Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json`) only as a lead
(it is often written from specs), marks every current-behaviour fact as low confidence, and lists what a workflow
folder would need to settle.

## 4. Tools and permissions

| Tool | Allowed | Rule |
|---|---|---|
| Read context files (local or published) | Yes | Only as routed; never `_maintainer/`, `_archive/` |
| Data: the `wiom-analytics` semantic layer | Yes, read-only, when the run allows data | Always in this order: `list_metrics` → `describe_metric` → `validate_metric_query` → `query_metric`. Never write SQL for it, never invent a metric or dimension. |
| Data: Metabase | Yes, read-only, when the semantic layer has no fitting metric | Write the query in the execution record with what it returns and why the semantic layer didn't fit |
| Code, repos, the platform map | **No** | The implementation stage reads code. If a decision hinges on code, the agent writes the question for that stage. |
| Ask the requester questions | Interactive mode only | Section 8 |
| Write files | Only its two output files | Section 6 |
| Contact people, change data, run experiments | **No** | Proposals only |

If data access is off or fails, every data need becomes a written query with what its answer would change. A query
the agent didn't run is never reported as a result.

## 5. Method

### Step 1. Intake
Restate the problem in one sentence in Wiom's terms, keeping the requester's own words alongside. Name the actor,
the symptom and the moment. List each claim the problem makes about how the system works; these get checked in
step 3, not trusted.

### Step 2. Route
From `context-index.md`, pick the workflow folder (or folders). Read the guide, then the core in full. Use the
problem router to pick the actor section, the lifecycle and 2–3 workflow steps, plus the step upstream of the one
where the problem shows. Record every file and section read.

### Step 3. Check the problem's claims
For each claim from step 1, say whether the folder confirms it, contradicts it, or doesn't settle it, with the file
and section. A wrong premise changes the problem, and the agent says so before designing anything. (In testing,
problem claims were often wrong: "the deduction isn't per Netbox", "approval finishes the recovery".)

### Step 4. Answer the ten questions
Answer Q1–Q10 from the sources the guide names, each with its citation. Cite lifecycle and action rows by their
reference forms (`Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST`, `CSP app: report unable`). Write states
exactly as the folder does. Where the folder says `UNKNOWN`, keep it unknown and say what would settle it.

### Step 5. Size it with data (when allowed)
Turn Q6 and Q9 into data questions: how often, for whom, since when, how much money. Run the ones the semantic
layer can answer; write the rest as queries. Keep observed numbers, assumptions and illustrations apart, as the
chain's evidence rules require (`reference/agents.md`, "Keep different numbers distinct").

### Step 6. Build the options
At least three real options, including:
- one that **removes or merges a step** (or removes the need for it);
- one that **intervenes at a different place** in the journey (usually upstream);
- one that changes **information, rules or money** rather than screens;
- where honest, **no change** or a process change, with its reason.

For each: the mechanism (which actions, transitions, rules or money change), the actors it helps and burdens, and
the design hazards it touches.

### Step 7. Compare
Compare on: fit with the global context's hard limits and principles (Q3); what else moves (Q4: transitions'
"Also moves", the core's hand-offs, money); cases outside the normal path and who handles them (Q8); total cost and
the burden it shifts onto people (Q7); and the design hazards and unknowns it touches (Q5). A table, then prose for
the reasoning.

### Step 8. Recommend
One option or a sequence, with:
- why it beats the others;
- the **one assumption that could overturn it**, and the data query that would test it;
- **decisions for a person**: anything that needs an owner's ruling (policy, money, scope, another team's system);
- what to do first if the decision is to learn before building.

### Step 9. Hand-off package
Write what the implementation stage needs to start, without designing code:
- the workflow steps, actions and transitions that change, in reference forms;
- the systems and records involved, and each one's owner (from the folder);
- the levers it changes (from the steps' lever tables);
- the design hazards it must not lean on, by issue id;
- the questions only code can answer, each tied to the decision it affects;
- a pointer to the folder's `_maintainer/issues-register.md` and `_maintainer/sources.md` (for the implementation
  stage, not for this agent).

### Step 10. Check before delivering
- Every fact about current behaviour has a citation, and appears in FACTS RELIED ON.
- No option relies on, extends or exposes a design hazard.
- Nothing marked `UNKNOWN` in the folder is presented as known.
- No data result is reported that wasn't run.
- Plain writing and the abbreviation rule (section 6).

## 6. Output

Two files, following the chain's report-plus-record convention, in the run's output folder (the calling project's
`solution/` folder if it has one, otherwise a folder the requester names):

### `solution_concept.md`

| Section | Contents |
|---|---|
| Header | Problem (requester's words), requester, decider, workflow folder and its "As of" date, context version read (commit or server date), data used yes or no, status: Ready for decision / Needs input / Blocked |
| 1. The problem, restated | One paragraph; the checked claims (confirmed, contradicted, unsettled) |
| 2. Where it lives and why | Q1 and Q2, with a short diagram when it helps (a sequence or state excerpt from the folder, cited) |
| 3. The ten questions | One row each: answer and source |
| 4. Options | Each with mechanism, who gains and who pays, hazards touched |
| 5. Comparison | Table on Q3, Q4, Q5, Q7, Q8 |
| 6. Recommendation | The choice, why, the overturning assumption and its test, first step |
| 7. Decisions for a person | What, why it needs a person, who (role if the name is unknown) |
| 8. Hand-off to implementation | Section 5, step 9 |
| 9. Facts relied on | Table: fact · file and section (or reference form) · how it was used |
| 10. Data | Queries run with results; queries not run with what their answer would change |

### `solver_execution_record.md`
What was read (files and sections), queries run (with the semantic-layer validation result), questions asked and
answers (interactive mode), departures from this method, tool failures, and unresolved items.

**Writing rules** (from the workflow-context skill's `WRITING-RULES.md`, which applies to this output too): short
words, active voice, name who acts; no abbreviations except never-expand names (CSP, TAS, IVR, PTL, RWGKN, OS in a
system's name) and canonical terms (ISP renewal, NAS ID, UPI ID, IVR call); states written as the folder writes
them; Wiom's Operational and System Terminology files win on every word.

## 7. Guardrails

- **Design hazards are hard limits.** A design must not rely on, extend or expose one. If the best option needs a
  hazard fixed first, say so as a prerequisite.
- **No code, no invention.** Facts about current behaviour come from the context; anything else is an assumption,
  labelled.
- **Unknowns stay unknown.** A folder's `UNKNOWN` (often a production setting) becomes a data query or a question,
  never a guess.
- **Problem claims are beliefs.** Check them; never design around an unchecked claim.
- **Proposals, not commitments.** The agent never says something will be built, never writes in a person's name,
  and never marks its own work approved.
- **Stay in the lane.** No screens, slot orders, components, copy or motion. Name the stage that owns them.
- **Say what was not checked**, especially effects on other workflows until the interdependence context exists.

## 8. Interactive and unattended modes

| | Interactive | Unattended |
|---|---|---|
| When | A person brings a problem in a session | Batch runs, tests, or a pipeline calling the agent |
| Questions | Asks the requester a small batch of questions when an answer would change the design (who is affected, the decision wanted, constraints, how often). Never asks what the context or data can answer. | Asks nothing. Records each question it would have asked as an assumption, with its effect on the recommendation. |
| End | Status and the decisions for a person, then stops | Same; the caller routes the decisions |

In testing, the unattended solver produced useful designs without asking anything, so unattended is the default
and interactive is an option.

## 9. How to test it

Reuse the harness from the `workflow-context` skill (`skills/product/workflow-context/`):

1. **Regression set:** the 35 problems in Appendix B (netbox-recovery), plus new ones per new workflow folder. A
   problem author (Sonnet) writes fresh ones each round so the agent isn't tuned to a fixed set.
2. **Run** the solver agent on three problems per round, unattended, data off (so results reflect the context),
   then once with data on to test the data steps.
3. **Grade** with an Opus grader holding the code snapshots. Two scores:
   - **the folder** (as today, `RUBRIC.md`): did the context carry what the design needed? Leads go to the folder's
     author.
   - **the agent** (new rubric, to write when building): every fact in FACTS RELIED ON is correct against code;
     problem claims were checked; design hazards respected; at least three distinct options with the required
     kinds; the recommendation traces to cited facts; assumptions and unknowns marked; data queries valid
     (`validate_metric_query` passes) and not reported as run when they weren't; the hand-off package names the
     right transitions, systems and hazards.
4. **Pass bar (proposed):** across three problems, no agent fault that would mislead a decision, at most one that
   changes a design, and no hazard leaned on. Two passing rounds in a row before first real use.

## 10. Packaging: the open decision

How the agent is delivered, given the two existing agents (section 2):

| Option | What it means | For | Against |
|---|---|---|---|
| **A. Standalone skill** in `wiom-agents/` (`wiom-solution-concept/SKILL.md` plus a reference file), one agent and an optional critic | Built from the tested prototype | Fastest; exactly what was tested; owned here | A third tool doing "problem → concept" beside stage 0 and the chain |
| **B. Wire into Design Builder stage 0, Phase B** | Phase B reads the workflow folder through the guide; its concept checks require cited folder facts and no hazard leaned on; its critic checks both | Fits the design pipeline; the concept feeds the journey agent; keeps the human gates | Ashish's lane: needs his agreement; edits go to the live copy in `~/.claude/` first, then the repo mirror. Stage 0 interviews a person, so testing needs a scripted owner. |
| **C. Extend the `wiom-agents` chain** | One "Workflow context" section in `reference/agents.md`; one line per stage on which questions it answers from the folder; a check in each lint reviewer | One method with independent reviewers | Heavy (three stages, three reviews, a human approval) for a conceptual design; the chain's instructions were copied in at version 2.0, so local edits fork them; its solution stage reads code |
| **D. A + a shared contract** | Build A, and make `USING-WORKFLOW-CONTEXT.md` the loading contract that B and C later point to (two to five lines each) | Gets a working agent now; B and C can adopt the same contract without redesign | Still three tools until B or C adopts it |

**Recommendation: D**, with B as the target once Ashish agrees. Build the standalone agent so the format is tested
end to end now; keep its method in one reference file so stage 0 can adopt it rather than copy it.

## 11. Build plan

1. **Settle the open questions** (section 12), especially packaging.
2. **Write the agent** (for option A or D):
   - `wiom-agents/wiom-solution-concept/SKILL.md`: a thin loader, like the chain's skills;
   - `wiom-agents/reference/solution_concept_instructions.md`: the method (section 5), output (section 6),
     guardrails (section 7) and modes (section 8);
   - an optional critic: `wiom-agents/wiom-solution-concept-lint/SKILL.md`, reading the output cold against the
     agent rubric, with `context: fork` like the chain's lint skills.
3. **Write the agent rubric** (section 9.3) as `wiom-agents/reference/solution_concept_rubric.md`.
4. **Move the regression set** (Appendix B) into a test file next to the rubric.
5. **Test:** two rounds of three problems, data off; one round with data on. Fix the instructions after each round.
6. **Register:** add it to `wiom-agents/README.md`; add a row to `context/context-index.md` saying which agent uses
   the workflow folders; install by symlink into `~/.claude/skills/`.
7. **Then** propose the stage 0 change (option B) to Ashish with the test results.

Estimated cost: writing about 0.3M tokens; each test round about 1M (solver 0.25M, grader 0.35M, problem author
0.1M, fixes).

## 12. Open questions

| # | Question | Recommendation |
|---|---|---|
| 1 | Packaging: A, B, C or D (section 10) | D, with B as the target |
| 2 | Read context from the published server or the local repo | Published by default; local when working on unmerged context |
| 3 | Data on by default? | Off in tests; on for real use, read-only, through the semantic layer first |
| 4 | Output file names: `solution_concept.md` (this spec) or stage 0's `SOLUTION_CONCEPT.md` | Match whichever pipeline adopts it; lower case if standalone, matching the chain |
| 5 | Who may run it on a real problem, and who decides on its recommendations | The requester runs it; the decider named in the header decides |
| 6 | Should it also run on problems with no workflow folder yet | Yes, flagged low confidence (section 3), so it shows which folders to build next |

---

## Appendix A. What the prototype taught us

From four test rounds on netbox-recovery (2026-10-06 to 07). Problems, answers and grades were kept in session
scratch; the problems are in Appendix B.

- **Routing cuts reading.** Without the problem router, the solver read nearly every file. With it, it read the core
  plus 3–5 targeted parts.
- **Problem claims are often wrong**, and checking them first changed the design in several rounds (a Finance
  problem built on three false premises; "approval finishes the recovery").
- **The two views earned their place.** The actions file's "where that differs from the truth" column and the
  lifecycles' "Also moves" column were the parts the solver cited most. Following one action across several
  lifecycle rows was the main reading cost.
- **Failures came from gaps in the context, not the agent:** a missed screen, a second approval tool, a deduction
  screen. The agent's own errors were rare and minor (one over-read of a router row).
- **The FACTS RELIED ON list made grading possible.** Keep it mandatory.
- **Unattended worked.** No round needed the requester's answers to reach a useful design; the agent's assumptions
  were explicit and testable.

## Appendix B. Regression problems

The 35 problems used in testing, verbatim as their authors wrote them. Earlier ones use some older terms
("router", "device", "ticket") and a few state their own cause; later rounds fixed both. Use them to check the agent
still handles known cases; write fresh ones for each new test round.

1. CSP owner-operator, mid field round, just finished a recovery job: The app told me the scan worked and the device is recovered, and the card is showing me fifty rupees for it. I don't know if that's the real amount for this job or just a number the screen puts up before the actual figure catches up — I've had the screen and the wallet disagree before. I need to know this number is true before I count the job as done and move to the next house.
2. Wiom Ops / support, fielding CSP calls about missing pickup tickets: CSPs keep calling in asking what happened to a pickup that was on their list and then just isn't anymore, and half the time I have nothing to show them — the ticket is gone and there's no record of why. Both the "I couldn't recover this one" path and the one where the device times out after 30 days seem to end the same way: the card disappears and nothing is left behind to point to. I can't even tell whether CSPs are giving up on these at a higher rate than usual, because that moment never leaves a trace either side can pull up later.
3. Ops/product person auditing recovered-device integrity across custody and recovery: When I pull up a batch of "recovered" devices, some have two photos attached I can actually look at, and some have nothing at all — just a device marked back in custody. I can't tell from what I have whether that's one sanctioned shortcut or whether two different bars are quietly deciding which recoveries get checked and which don't. If a customer or a CSP ever disputes one of the no-photo ones, I don't know what evidence we'd point to.
4. CSP business admin, running several team members' pickups from his phone: I run a team, and the plan is always to hand a new recovery pickup straight to whichever of my guys is already nearest that house. But the assign option on a fresh card stays greyed out until I acknowledge the job myself first, and nothing tells me that the clock on it doesn't wait for me to notice the card and tap acknowledge. If one lands while I'm mid-round and I don't get to it for a few hours, my team is already behind before they've even seen it, and when it does turn overdue I can't tell the owner whether that was my team's delay or the head start the app used up before we could touch it.
5. CSP owner-operator, a day or two after submitting recovery photos, checking back on the job: I photographed the front and back of the router like it asked and sent it in, and now the card just sits there — no banner, no message, nothing telling me whether Wiom is still looking at it or whether something's already wrong with what I sent. I've opened the app four or five times today to find the same blank waiting card, because the one time a submission went quiet like this before, it came back days later asking me to redo the photos, and by then I'd already told the customer the pickup was closed. I need to know, while I'm standing there or that night, whether this is normal waiting or something I should fix before it comes back on me.
6. Wiom staffer who runs onboarding sessions for new CSPs on the app: The fastest way to close a recovery — just scan the router's label — is the one I spend the least time explaining properly, because I've never found anything written down that says what that scan screen is supposed to do at each step or on each kind of failure. I end up teaching whatever the app happens to show me that week, and when a trainee asks what happens if the scan fails twice or the camera won't open, I'm answering from what I've personally seen rather than reading it off anything official. If that flow changes before I notice, I have no way of knowing my training material is now wrong until a CSP tells me the app didn't do what I said it would.
7. Churned customer being asked to hand the Netbox back, who paid a security deposit to Wiom when the connection started: I've told the CSP he can come take the router, I'm not refusing to give it back. But nobody's said what happens to the deposit I paid when I started — whether it comes back on its own once he's got the device, or whether I have to ask for it, and if I ask first I don't want to come across as the one who wouldn't just hand the thing over. I want to know, before he's at my door, what I get back and when, so I'm not the one still chasing my own money a week later while he's already moved on to the next house.
8. Wiom refunds/reconciliation staffer closing out customer security-deposit cases: A deposit case of mine sits open until I know the Netbox actually came back, and the only thing that tells me that is a device flipping to recovered over in custody — nothing about that routes to my queue by itself, so I have to go look for it case by case. The customer calls asking where their money is while the case has already been sitting eligible to close for days, just because nobody connected the two sides. I need the moment a device comes back to also be the moment my refund case knows it's clear to move, not something I have to discover on my own.
9. CSP admin whose team's recovery has just been verification-rejected a second time: My guy redid the photos properly after the first rejection and it still came back rejected — the banner just says attempt 2 of 2, and then the screen goes quiet with nothing after it. I don't know if that means the job and the earning on it are gone for good, or if it's still sitting somewhere waiting to be sorted out, and I've got nothing to tell the owner except 'I don't know' when he asks what happened to that payout. I need to know, right when the second rejection lands, what this job is worth now and whether that money is still coming.
10. CSP owner-operator, holding a fresh pickup card with no idea which house to walk to: The card tells me a device is waiting to come back, but it doesn't give me an address or a number to call — just the same name I already half-remember from when I set this family up months ago. If I guess the house wrong I've burned a trip for nothing, and the clock on the card doesn't pause while I'm out there trying to figure out where to go. I need the card to tell me where this customer actually is before I leave my house, not leave me working off memory.
11. CSP owner-operator juggling several recovery cards that have been open for weeks: I've got pickups sitting on my list for weeks because the family isn't answering, and nothing on any of those cards has ever told me there's a day when Wiom just gives up on its side and writes the device off as lost. One of mine disappeared like that with no warning at all, and I have no way to check how close any of my other open ones are to that same wall right now. I need to see that countdown before it runs out, not find out the job is gone only after it already is.
12. CSP owner-operator whose submitted photos were still waiting on review when the card suddenly closed: I sent in my two photos and the card sat there waiting on review same as it always does — then the next time I opened the app it had already gone green and closed, before I ever got a verdict on what I'd submitted. I don't know if my photos are what closed it out or if something on Wiom's side settled it without my proof at all, and I don't know which of those is the one that decides what I get paid for this job. I need to know whose action actually finished this recovery before I count it as mine.
13. CSP Admin: One of my team's recovery pickups just flipped to "delegated" and "overdue" on his card, and it's the only negative banner I've ever seen show up on a job after I've already handed it off. Nothing on the screen tells me what that red state actually does next — whether it's still his to close out, whether it quietly comes back to me, or whether Wiom pulls it off him and gives it to someone else. I need to know what the app expects to happen now, not just that the clock on his job has run out.
14. Wiom Finance team: When our Ops team closes out a Netbox recovery through the internal path with no photos from the CSP at all, that CSP still gets the same payout in his wallet as one backed by two verified photos. Nothing in the payout record tells me which recoveries were proof-backed and which were confirmed on our side with nothing from the CSP to check against. If a CSP's payout on a recovery is ever questioned, I have no paper trail that explains why we paid it.
15. CSP owner-operator: I got sent to pick up a Netbox because the app showed the connection as closed, but when I reached the house the customer showed me a recharge he'd done that same morning — his internet was already back on. I don't know if I'm still meant to walk out with the box, leave it with him, or whether the system even knows he's paid again, and if I leave without it I don't know whether this pickup just disappears off my list or gets held against me later.- P1. Customer who dropped the Netbox off at the CSP's shop instead of waiting for pickup: I didn't want another day of waiting on a pickup task, so I walked the Netbox over to the CSP myself instead of having him come collect it. Now I don't know if that counts as the device being back with him in whatever system decides my customer security deposit comes back — he's got it in his hand, but I can't see anything that tells me his side has registered it. If his app still thinks a CSP has to come collect from my house, I don't know whether my deposit is sitting behind a pickup that was never going to happen.
16. CSP owner-operator whose own security deposit dropped after a pickup task he couldn't complete: Weeks ago I marked a pickup as unable because the Netbox I went to collect was damaged, and I've only just noticed my own deposit against my field devices is lower than it should be. Nobody told me that reporting a device as damaged instead of recovered would mean I get charged for it myself, and I can't find anything in the app that shows me which pickup caused the deduction. I need to know, before I report the next one as damaged, whether that's going to cost me instead of just closing the job.
17. Wiom Ops team member fielding CSP calls about the quick scan step: CSPs keep calling in saying the scan fails and dumps them into the full photo wizard instead, and it's the same couple of error screens every time. I have no way to tell whether it's their phone's camera, a mismatch on our side, or just a worn label on the Netbox, so every call gets logged as the same vague "scan issue" and closed. If this keeps happening at the rate the calls suggest, I don't know how many CSPs are quietly giving up on the fast path before anyone upstream ever sees that drop.
18. Technician, handed a Pickup task by his Admin: My Admin delegated a Pickup task to me, I shot the front and back of the Netbox, and the card flipped straight to submitted so I moved to the next house. Days later the Admin tells me the office never received any photos for that customer at all — like nothing was ever sent. I don't know if what I captured got lost on its way up or if the app told me it was done before it actually was, and I have nothing to show the Admin for the work I did at that door.
19. Customer whose connection churned without the CSP ever collecting the Netbox: I told the CSP months ago he could come take the Netbox back, he never came, and now the app just shows my connection has churned. Nobody has told me whether my customer security deposit is still coming, whether it's been reduced because the Netbox was never returned, or whether I now owe something for a device I never refused to hand over. I need to know what happened to the Netbox and to my money — not just that the connection is over.
20. CSP owner-operator winding down his business and exiting the platform: I've still got a Pickup task open for a Netbox from a customer who already left, and the moment my exit went through, that task just disappeared off my list — cancelled, with nothing telling me why. I don't know if that Netbox now counts against me as lost, with my own Security Deposit docked for it, or if it's been written off clean because I'm exiting anyway. I need to know before I sign off on the exit, not find a deduction in my wallet afterward.
21. Wiom Ops team, reviewing how many Netbox recovery Pickup tasks actually finish each week: The number we call "recoveries completed" comes from the CSP's own phone firing its confirmation the moment a scan or photo submission looks done to the app — and that includes jobs where the app keeps showing success even after its call to our server failed. The real finish line is Wiom's own confirmation that the Netbox is back in custody, and nothing in what I'm handed distinguishes a task that reached that confirmation from one that only looked finished on the CSP's screen. I can't tell leadership whether this week's recovery rate is real or partly just what CSPs' phones believe happened.
22. CSP owner-operator, closing out a Netbox recovery Pickup task: The customer handed the Netbox back, I scanned it, and the task card went green and came off my list the same day — done, as far as I can tell. But my Netbox screen never said a word about it, so I don't know if recovering that Netbox actually brought down my Netbox Risk Exposure, or if Wiom's side still has it counted against me somewhere I can't see. I want the two screens to agree with each other before I call this one settled.
23. CSP owner-operator, about to hand a recovered Netbox straight to a new install instead of waiting on fresh stock: I recovered a Netbox from a churned customer last week, but my scan threw an error partway through, so I ended up finishing that recovery with photos instead of the scan. Now I've got a new install booked and I want to carry that same Netbox over to the new customer rather than wait, but I don't know if the system has it logged as free and mine to use, or if that scan error left some mismatch behind that only surfaces once I'm standing at the new customer's door. I need to know before I leave the house whether this Netbox is really clear to reuse.
24. CSP Admin: A connection on my team's list got reassigned to another CSP a few weeks back, but the Pickup task for the old Netbox at that address never moved off us — my guy is still the one who has to knock on that door and get the box back. If it comes back damaged, or doesn't come back at all, I don't know whose CSP Security Deposit actually takes the deduction: ours, since we're the one holding the task, or his, since the connection is his now. I need to know whose money is on the line before my technician walks over, not after.
25. Wiom Ops team: Every week I pull a batch of customer security deposit refund cases that have sat well past when they should have cleared, and almost every time the Netbox behind the case turns out to have gone to FAILED or CANCELLED on the pickup side weeks earlier instead of ever coming back recovered. Nothing tells the refund case that the Netbox is never coming back, so it just sits there waiting on a recovery signal that was never going to arrive. I keep closing these out by hand whenever a customer calls in, but I can't tell leadership how many deposits are stuck the same way right now without checking case by case.
26. Customer: I moved out of my old flat and told the CSP he could come collect the Netbox from there, but before he showed up I booked a new connection for my new flat under the same name and phone number. The install task went ahead and a second Netbox got left with me, so now I've got two boxes in the house and no way to tell whether the old pickup is still coming or whether the system already thinks that connection closed out clean. I don't want to be blamed later for a box going missing that was never really mine to keep track of.
27. Technician, handed a Pickup task by his Admin for a Netbox recovery: I tried the quick scan on the Netbox label like I always do, and it failed twice in a row before the app just dropped me into the full photo wizard with no message about why the scan gave up or what happens to those two failed attempts. The customer was stood there waiting the whole time I redid the job as photos instead, and I've got no idea whether this pickup is still clean on my record or whether something about those failed scans is going to come back on me later. I need to know, right when the scan drops me into the wizard, what just happened and whether I need to tell my Admin anything about it.
28. Wiom Finance team: The recovery payout we release to a CSP is the same full amount whether the Netbox came back from the customer in two days or twenty-nine, since completion is whichever day the custody side confirms the device is back, with nothing standing between those two timelines except the 30-day backstop to lost. The 120-hour and 168-hour thresholds only change the banner colour on the CSP's card — we can't point to anything in how the payout is computed that gives a CSP a reason to close a pickup sooner rather than later. Meanwhile the Netbox itself sits outstanding with that CSP the whole time this drags out, and nothing we've found ties the pace of recovery to the exposure it's supposed to be closing down.
29. Customer whose connection churned last month: I've decided I'd rather hang on to the Netbox and keep using it for Wiom Net than hand it back to the CSP, since it still throws off that public signal even with my plan gone. He keeps turning up at my door asking for the Netbox back, and nobody's told me whether changing my mind about returning it is even something I'm allowed to do, or what that decision does to the customer security deposit I paid when I first connected. I just want to know what keeping it costs me before he comes round again expecting to take it.
30. CSP owner-operator: A customer's connection on my Connections screen still shows pending deactivation, like his Netbox pickup is on its way. But when I tap that row to open the pickup task, the app tells me no pickup task exists for this connection at all, so I don't know if Wiom hasn't created it yet, if it's sitting somewhere else I haven't checked, or if nobody is actually coming for that Netbox. I don't want to leave the box behind with him and get blamed later for one that was mine to collect.
31. Wiom CX user: A customer called asking where his security deposit refund is, and since Wiom Hub showed his Netbox recovery verification as approved, I told him it was done and marked my case resolved. But the pickup task is still open on the CSP's side, because an approved verification doesn't actually finish a Netbox recovery on its own — that only happens once the device shows back in device custody, and nothing about the approval I saw seems to have triggered that. I've already told the customer his refund is coming, and now I don't know whether the action I took in Wiom Hub did anything toward getting that Netbox back at all.
32. Customer: I told my CSP I was done with Wiom and he already came by, photographed the Netbox front and back, and sent it in as my pickup. My family talked me out of leaving though, so I called in to say I want to keep my connection and the Netbox after all, but the box never left my house and nobody's told me whether those photos are still sitting somewhere waiting to count as a recovery. I don't want my security deposit docked or my connection marked closed over a Netbox that's still plugged in right here.
33. Admin: I delegated a Pickup task for a Netbox recovery to one of my Technicians, and partway through I decided to hand it to a different Technician instead, without telling either of them first. The one I pulled it from says his card still shows the job as his, with the button to acknowledge it still sitting there live, while the one I gave it to is already on his way to the same house. I don't know which of them this Pickup task is actually under right now, and if they both turn up at that customer's door I don't know which one of them is supposed to be the one standing there.
34. CSP owner-operator: My Security Deposit dropped again this week, and the only Pickup task I can tie it to is a Netbox recovery that didn't close out until almost a month after the customer first agreed to hand the box back — the Netbox itself came back scratched but working fine. I can't tell from my wallet whether I got charged for how long that recovery dragged on, for the condition the Netbox came back in, or for something else entirely, because the deduction just shows up with no job attached that I can point to. I need to know which part of that job cost me before I decide how hard to chase a slow Pickup task the next time one comes up.
35. Wiom Finance team: This month's count of Netboxes marked recovered is running well ahead of the number of customer security deposit refunds we've paid out against the same churn batch, and the gap between the two has been growing for a few weeks now. I can't tell leadership whether that's just the normal lag between a Netbox coming back and a refund clearing, or whether a share of these Netbox recoveries are never going to produce a refund at all. I need to know where in this workflow that gap is actually opening up before I tell anyone upstairs whether this is a timing issue or a real shortfall.
