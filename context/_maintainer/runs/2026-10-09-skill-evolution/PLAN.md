# Plan: diagnose the three-workflow run, evolve the skill, rerun booking and recharge once

## Context

The 2026-10-08 run built three workflow context folders. `service-task-to-resolution` passed. `booking-to-install`
(4 rounds) and `recharge-to-isp-renewal` (3 rounds, stop rule) did not pass: every round found new things an app
shows, offers or promises, or a seam with another workflow. The fixes were patches ("app-promise sweeps") and the
skill changes (S1–S11) were written from the orchestrator's view, not from what the agents actually did.

The owner wants:
1. the agents' sessions examined to find what goes wrong in exploration, understanding and authoring;
2. the skill evolved on that evidence. That can mean revising assumptions, making the skill clearer, removing
   instructions, adding instructions or changing agent types and roles;
3. one rerun of booking and recharge, then a review of how the round went.

Terminology questions are recorded for a later review. Scope questions were settled before this run (below).

**Evidence available:** 140 subagent transcripts with role metadata in
`~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/subagents/`
(`agent-<id>.jsonl` plus `.meta.json`, which holds the description, model and depth). They include:
- the three authors, which are resumed across 5–7 passes (6.1MB, 6.4MB and 4.8MB transcripts);
- about 40 depth-2 helpers the authors and graders spawned (research, "sweep app promises", "verify P1 claims");
- the scouts, checkers, problem authors, solvers and graders;
- the older netbox-recovery agents, kept as a contrast.

The run folder `context/_maintainer/runs/2026-10-08-three-workflows/` has every prompt, leads file, round file and
the ledger. The orchestrator's own transcript is `65116cbb-….jsonl` (17.8MB).

## Owner rulings, 2026-10-09

| Topic | Ruling |
|---|---|
| Rerun shape | Under the updated skill, a fresh author revises each existing folder, a checker checks it, then **one** test round. Stop after the grade and review the result together. |
| Checkpoint | Show the diagnosis and proposed skill changes **before** editing the skill. |
| Install payout | Booking ends when the install completes and the payout is triggered. Verification and release belong to earnings, which has no folder. Recharge owns only the ISP renewal proof review. |
| After install | Split by subject. Internet problems go to service. Plan and recharge questions go to recharge. Booking ends at install complete and names both hand-offs. |
| Refunds | Each folder owns the refunds of its own money. Booking owns the booking fee refund after a cancellation and the customer security deposit refund when an install fails. Recharge owns plan refunds and refund disputes. Each folder describes Wiom Hub's Refund Requests queue for its own refunds. |
| Wiom Hub teams | The Wiom Ops team reviews ISP renewal proofs. The Wiom CX team handles refunds. |
| Zero-deposit split | For zero-deposit groups other than J2, the whole booking payment is the booking fee. The first plan is separate. |

These answer owner questions Q9 (the ownership part only; the term stays open), Q13 and Q19.

## Run home (survives interruptions)

- **Branch:** `context/skill-evolution`.
  - If PR #68 has merged, branch from `main`.
  - Otherwise, branch from `context/three-workflows` and open a draft PR stacked on #68.
- **Commits:** commit after every step and push after every phase.
- **Run folder:** `context/_maintainer/runs/2026-10-09-skill-evolution/`. It is not published. It holds:
  - `RUN.md`: the ledger, with a resume protocol at the top, the rulings above, paths, a state table (one row per phase and per folder), a dated event log and a **Next action** line updated after every event.
  - `tools/digest.py`, `diagnosis/` (digests, lead table, analyst reports, `DIAGNOSIS.md`, `PROPOSAL.md`), `prompts/`, `leads/` and `rounds/<slug>/`.
- **Resume protocol:**
  1. Read `RUN.md`, `git log` and `git status`.
  2. Check that the snapshot prints `files=N` for every repo; if not, rebuild it from the 2026-10-08 `repos.txt`.
  3. Relaunch any step that has no output file, as a fresh agent from its saved prompt.
  4. Continue from **Next action**.
  - Every step can safely be run again: digests are regenerated, and reports are overwritten only by their own step.
- **Code snapshot:** reuse `~/Claude/.workflow-context-runs/2026-10-08/src/`, pinned by the same shas. That way the rerun's results compare with earlier rounds without code drift mixed in.

## Phase 0. Set up and record (orchestrator)

1. Create the branch, the run folder and `RUN.md`. Check the snapshot.
2. **Terminology review list:** create `context/_maintainer/TERMINOLOGY-REVIEW.md`. Each row gives:
   - the question;
   - where it came from;
   - the folder's current wording;
   - the file the ruling should land in (Operational or System Terminology, or a folder's `<SLUG>-TERMINOLOGY.md`);
   - its status.

   It covers Q5, Q6, Q8, Q9 (the term), Q10–Q12 and Q14–Q18, G1–G8, and the 2026-10-08 rulings not yet in the
   global files (ISP renewal payout, extra internet days, Handshake). NEXT-STEPS §10 points to this list.
3. Record the scope rulings:
   - in the old run's `owner-questions.md` (answers for Q9, Q13 and Q19);
   - in `RUN.md`;
   - in NEXT-STEPS. Q7, which record service is live, stays a production check.
4. Commit and push; open the draft PR.

## Phase 1. Diagnose (evidence first, then analysts, then synthesis)

**1a. Digest the transcripts (orchestrator, script, no agents).** `tools/digest.py` reads every subagent
`.jsonl`/`.meta.json` from this session that belongs to the 2026-10-08 run. The netbox-era agents are kept apart, as a contrast.
- It writes `diagnosis/agents.tsv`, one row per agent: role, folder, model, depth, parent, token use, tool-call counts by type, files opened, helper agents spawned and compaction events.
- It also writes `diagnosis/digests/<id>.md` for each agent: a short chronological log of the prompt, each tool call (path or pattern), every helper spawn with its prompt and reply, every file write, and the final reply.
- Digests turn 6MB transcripts into something an analyst can read. The raw `.jsonl` stays available for spot checks.

**1b. Lead table (orchestrator).** `diagnosis/leads.tsv` lists every critical and major lead for all three folders. Service is included as the passing contrast. Sources:
- the checker reports;
- every round's grade;
- the cross-folder check.

Each row gives the lead id, folder, source, severity, a one-line claim, the files and screens involved, and the fix pass that addressed it. That is about 50 leads.

**1c. Four analysts in parallel** (Opus, `general-purpose`, read-only apart from their report file).

One analyst per folder (booking, recharge and service) traces each lead back to its origin, using the digests and checking the code where needed. Each lead gets one root-cause tag:

| Tag | Meaning |
|---|---|
| E, exploration | The author and its helpers never opened the code that holds the fact (screen, label file, handler, Wiom Hub page, remote config). |
| R, relay | A helper read it, but the author's summary dropped or distorted it, or the author wrote from the summary without opening the code. |
| U, understanding | The author read it and drew the wrong conclusion. |
| A, authoring | The author knew the fact but left it out (inclusion test, one home, word pressure), or put it where the router doesn't send a solver. |
| F, fix pass | A fix pass introduced the problem, or patched it in one place and left it standing elsewhere. |
| S, seam or scope | The fact belongs to another folder, or the scope was unclear. |
| T, test calibration | The lead is detail below design level, the grader was wrong, the problem stated its own cause, or the solver couldn't read the folder that answers it. |

Each folder analyst also reports on the process:
- what the scout reported, and what proved wrong;
- how the author split its work, how many helpers it ran and whether it ignored rules (S6);
- signs that context saturation in resumed authors degraded later passes;
- what the checker read and what it didn't;
- whether the fix prompts sent the right leads.

The fourth analyst covers the **test harness** across all folders, with netbox-recovery's rounds as a contrast:
- whether problem authors aimed at app-detail or seam problems;
- whether graders' severities follow `RUBRIC.md` consistently;
- whether each grader's code reading would find new detail indefinitely, which would make the test non-converging by design;
- whether solvers followed the router, and what they read.

Reports go to `diagnosis/<slug>.md` and `diagnosis/harness.md`, written as the analysts go.

**Hypotheses to confirm or reject** (the analysts are told these are hypotheses, not findings):
- H1. App surfaces are under-explored because one author has too wide a scope. A mechanical inventory of surfaces (screens, label files, Wiom Hub routes, dialogs) before authoring would close this.
- H2. Facts get lost through helpers. Authors ran many helpers despite the rule, and wrote facts from summaries.
- H3. Resumed authors degrade as their context grows. A fresh author per pass, working from the files, may do better.
- H4. The test can't converge. Each new problem sends the grader to new app detail, so "major" may be too strict for app detail that doesn't change the design choice.
- H5. Problems cross seams, and the solver may read only one folder.
- H6. Checkers check the server deeply but only sample the apps.
- H7. Explore scouts read excerpts, and that produced wrong facts.

**1d. Synthesis (orchestrator).** `diagnosis/DIAGNOSIS.md` gives:
- root-cause counts per folder and per source (checker or round);
- the top failure mechanisms, each with transcript evidence (agent id, digest line);
- what the passing service folder did differently.

`diagnosis/PROPOSAL.md` evaluates each mechanism on every axis the owner named:
- revise an assumption;
- clarify;
- remove an instruction;
- add an instruction;
- change agent types, models or roles (for example a separate surface-inventory role, or Sonnet or Explore for mechanical sweeps);
- change the test harness or rubric.

It picks one option per mechanism, with its evidence, expected effect, cost, and the skill files it touches. It also
lists the instructions to delete because the evidence shows they don't help.

**1e. Challenge (one fresh Opus agent).** It reads `DIAGNOSIS.md`, `PROPOSAL.md` and the analyst reports, and argues
for options the proposal rejected or missed. Its points go into `PROPOSAL.md` as a short "challenged" section.

## Phase 2. Owner checkpoint

Present the diagnosis and the proposal (key findings, the changes, the instructions to remove, the cost of the
rerun). **Stop until the owner approves or edits.** Next action: "awaiting owner on PROPOSAL.md".

## Phase 3. Evolve the skill (orchestrator)

1. Apply the approved changes to `skills/product/workflow-context/`: `SKILL.md`, `TEMPLATE.md`, `WRITING-RULES.md`, `RUBRIC.md`, `prompts/*.md` and the scripts. Add a "revise" mode if the proposal calls for one: a fresh author takes an existing folder through the new exploration steps.
2. Apply the rulings that change content. The install verification and release move from recharge's scope to an earnings hand-off. The refund ownership, the Wiom Hub teams and the zero-deposit split go into the author prompts as rulings.
3. Check the changes:
   - the lint still reports 0 on all four folders;
   - any new script is dry-run on one folder;
   - one fresh agent reads the skill files for contradictions and stale instructions.
4. Log every change in `skill-improvements.md` (S12 onward) with its diagnosis reference. Commit.

## Phase 4. Rerun booking and recharge, once (in parallel, pipelined per folder)

Per folder, with saved prompts and a commit after each step:
1. **Revise:** a fresh Opus author follows the updated skill on the existing folder, including any new exploration role the proposal adds, and applies the scope rulings.
2. **Check:** one fresh checker, then one fix pass by the same author.
3. **One test round:**
   - a problem author writes new problems, with `prior-problems-<slug>.txt` carried over so none repeats;
   - a solver answers them;
   - a grader scores them.

   All three use the updated prompts.
4. **Stop after the grade.** No fix pass until the review.

The orchestrator's checks after every agent are as in `SKILL.md`: a scope check against a baseline, lint 0, and
spot-checks against code. Any failing lead the orchestrator confirms in code is recorded.

## Phase 5. Review how the round went

- Tag each new critical and major lead with the phase 1 root causes. Then compare with the earlier rounds: did the mechanisms the changes targeted disappear?
- Update each folder's `provenance.md` with the revise pass, the checker, the round, the leads and the tokens.
- Update `RUN.md`, NEXT-STEPS and the PR description. Commit and push.
- Report to the owner:
  - pass or fail per folder;
  - the lead counts against the earlier rounds;
  - which skill changes worked and which didn't;
  - the cost;
  - the decision on fixing this round's leads, plus any further skill changes.

## Cost (estimate)

| Phase | Tokens |
|---|---|
| Phase 1: digest script, 4 analysts, 1 challenger | about 3–5M |
| Phase 3: skill review agent | about 0.3M |
| Phase 4: revise, check, fix and one round, per folder | about 4–6M each |
| **Total** | **about 12–17M** |

## Critical files

- **Evidence:** `~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/subagents/`, and `context/_maintainer/runs/2026-10-08-three-workflows/` (prompts, leads, rounds, `RUN.md`, `fill_prompt.py`, which can be reused).
- **Skill:** `skills/product/workflow-context/` (`SKILL.md`, `TEMPLATE.md`, `WRITING-RULES.md`, `RUBRIC.md`, `prompts/`, `scripts/lint-folder.sh`, `scripts/snapshot.sh`).
- **Folders:** `context/02-workflow-context/booking-to-install/` and `recharge-to-isp-renewal/`. Service and netbox are read only, as contrast.
- **Records:** `context/_maintainer/NEXT-STEPS.md` and the new `context/_maintainer/TERMINOLOGY-REVIEW.md`.

## Verification

- **Digests:** every agent from the run appears in `agents.tsv`. Spot-check two digests against their raw `.jsonl`.
- **Lead tags:** every lead in `leads.tsv` has a root-cause tag and evidence. The orchestrator re-checks three tags against the transcripts.
- **Skill:** the lint reports 0 on all four folders after the skill changes, and the consistency review finds no contradictions.
- **Rerun:** scope checks are clean, the lint reports 0 after each author pass, and the round is graded against the updated `RUBRIC.md`. The comparison table is in the report.
- **Publishing:** `node serve/server.js --list` still excludes `_maintainer/` and run folders; `./scripts/build-plugin.sh` reports 0 broken.
