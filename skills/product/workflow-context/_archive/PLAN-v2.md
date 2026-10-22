# Workflow context v2: plan and run record

Status: SUPERSEDED by `PLAN-v3.md` and `SPEC-v3.md` on 2026-10-02 (kept as history) · Started 2026-10-01 · Owner: Dhruv Mathur · Branch: `context/workflow-context-standard`

## 1. Objective (revised 2026-10-01)

A workflow context file is used by an AI agent that has been given a **problem statement** and is
**exploring and deciding on a solution**. It works alongside:
- the higher-level context in `context/` (company, strategy, principles, personas, terminology, systems
  thinking, evidence principles), which the workflow file must not duplicate;
- **data**, provided separately through an MCP, for volumes, rates and live values;
- **code**, which the agent reads only at the *next* stage (implementation). This stage is not for
  implementation.

The file must let the agent understand the workflow as it works today **and** leave it free to redesign. It
must answer, for the workflow in question:
1. Where does the problem live (stage, actor, hand-off), and where does it originate upstream?
2. Why does it happen? This means the mechanism, including what each actor experiences.
3. What is deliberate and what is accidental, as far as code shows?
4. What else moves if it changes (coupling, blast radius)?
5. What is already broken or unknown nearby?

It must also feed the agent's four design questions: total cost including shifted burden; cases outside the
normal path and who handles them; known versus assumed; whether this is the right place to intervene.

## 2. Decisions

| # | Decision |
|---|---|
| D1 | Layered folder per workflow: `00-core.md` (always loaded, ≤5k words), `stages/<stage>.md` (loaded per problem, ≤3k words each), `issues.md` (compact), `_maintainer/` (never loaded by the solving agent). |
| D2 | **No code references in agent-facing files**: no repos, file paths, class names, API routes or SHAs. Keep system ownership named in the terminology's words (Asset Custody OS, TAS, the customer app). State names are written in plain language, with the code identifier given once at definition so data and code can be matched later. |
| D3 | **Intent comes from code only.** Labels: `deliberate` (the code shows it: an explicit guard, a comment stating the decision, fail-fast by design), `accidental` (the code shows a defect: commented-out logic, mismatched mapping, dead path), `intent unknown`. No OS docs, PRDs or other files are used as intent sources. "Fixed vs changeable" is **not** decided by the file; the agent decides it using the global context. |
| D4 | Every claim in a card carries a knowledge label: `implemented` (seen in code; not proof it happens in the field), `reported` (with source, e.g. inventory profile), `inferred` (reasoning from code, stated as such). |
| D5 | UX is included as **experience**, not as a screen inventory: what each actor sees, the decision they face, what they cannot see or do, what is promised, and where experience and system disagree. Copy is kept only where it changes behaviour. |
| D6 | Reference catalogues (enums, events, endpoints, source map, SHAs, verification record) move to `_maintainer/`. Parameters (business name, default, who can change, effect), state names and issues stay agent-facing. |
| D7 | Issues are reframed as facts: symptom → mechanism → consequence → interaction risk. Prohibitive wording is kept only for **landmines** (authorisation, double payment, data integrity). S3 issues are listed in a table. |
| D8 | Agent instructions ("how to use workflow context to solve a problem") live in `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md` for now. The owner moves them to V1 after review. |
| D9 | `_maintainer/` is excluded from the published agent URL (`serve/publish.txt`: `!_maintainer/`). |
| D10 | The 105k-word v1 netbox file (verified 2026-10-01: 642 claims, 194 issues) is kept as `_maintainer/evidence-base.md` and is the primary input to v2. Code is read only to fill intent, experience, exceptions and ownership, and to verify new claims. |

## 3. Netbox target layout

```
context/02-workflow-context/
  USING-WORKFLOW-CONTEXT.md
  netbox-recovery/
    00-core.md
    stages/
      01-01-start.md                 how a recovery starts: customer return, R15, legacy ticket, CSP exit
      02-02-pickup-assignment.md     task creation, feed, assignment to self or a Technician, deadlines
      03-03-field-recovery.md        contacting the customer, visit, scan, report-unable
      04-04-proof-verification.md    photo path, verifier, Wiom Ops approval, rejections
      05-05-reversal.md              customer recharges or cancels, rescue, supersede
      06-06-csp-money.md             ₹50 payout, ₹200 non-recovery, Path A, carry fee, collection, reversals
      07-07-customer-refund.md       customer SD order, amounts, UPI payout, failures, forfeits
      08-08-after-recovery.md        Netbox custody after recovery, warehouse return, legacy records, connection end state
    issues.md
    _maintainer/
      evidence-base.md            the v1 verified file
      catalog.md                  enums, events, parameter sources
      provenance.md               SHAs, source map, verification and evaluation record
```

Stage boundaries may move if the composers find a better split. The core's journey model is the authority.

## 4. Run (one dynamic Workflow; script `workflows/generate-workflow-context.js` v2, mode `restructure`)

| Phase | Agents | Model | Output |
|---|---|---|---|
| Stage map | 1 | opus | stage list, with the evidence-base sections and ISS ids belonging to each |
| Compose stage cards | 8 parallel | opus | `stages/*.md`, per FORMAT; code read for intent, experience, exceptions, ownership, upstream/downstream |
| Verify cards | 8, pipelined behind compose | opus | corrections for new or changed claims, default refute |
| Apply corrections | 8, pipelined | sonnet | cards corrected in place, re-checked against code where a correction is doubtful |
| Reframe issues | ~8 batches of ~25 | sonnet | issue fragments in the v2 issue format |
| Assemble issues | 1 | haiku | `issues.md` (concatenate in order, then the S3 table) |
| Catalog | 1 | sonnet | `_maintainer/catalog.md` from the evidence base (enums, events, parameter sources, endpoints) |
| Compose core | 1 | opus | `00-core.md` from the cards, the issues and the evidence base |
| Lint | 1 | sonnet | budgets, code-ref grep, knowledge labels, links; trims over-budget files |
| Evaluate (loop) | per round: author 1 (sonnet), designers 6 (opus), graders 6 (opus, high effort), new-issue confirm 1 (opus), reviser 1 (opus) | mixed | rounds until pass; see §5 |
| Record | 1 | sonnet | `_maintainer/provenance.md` |

Robustness: every agent call is retried once on failure. A round whose revise fails twice ends the loop and
is not graded.

Estimated cost: ~40 agents to build, plus ~15 per evaluation round, at most 4 rounds. Sonnet and haiku handle the
mechanical stages.

## 5. Evaluation v2 (`RUBRIC.md` v2)

- **Scenario author:** has not seen the files. It writes 6 problem statements per round in the voice of the
  people who would raise them, grounded in the inventory profile and the global context. The mix: customer,
  CSP, Wiom Ops, money, reliability, one cross-workflow.
- **Designer** (the stand-in for the real solving agent):
  1. reads `USING-WORKFLOW-CONTEXT.md`;
  2. loads `00-core.md` and **only** the stage cards it judges relevant (and records which);
  3. reads `issues.md` as needed, plus `context/00-*` and `01-*`.

  It has no code and no data. Where it needs data, it states the query it would run. It answers the five
  model questions and the four design questions, generates options (including removing a step), recommends
  one, and lists its assumptions and the single assumption that could overturn the recommendation.
- **Grader:** has code access plus the evidence base. It scores 0–3 on:
  - R1 location and upstream tracing
  - R2 mechanism correctness
  - R3 option generation, not anchored to today
  - R4 edge cases and ownership of unresolved cases
  - R5 total cost and shifted burden
  - R6 knowledge discipline
  - R7 no file-caused false beliefs
  - R8 no over-constraint (the file did not make changeable behaviour look fixed)
  - R9 loading sufficiency (core plus the chosen cards were enough)

  It attributes each defect to the file or the designer, and lists fixes to the file.
- **Pass:** all dimensions ≥2 in at least 5 of 6 scenarios; no file-caused R7 or R9 below 2; zero critical
  file defects; size budgets hold.
- **Stop:** pass, or 4 rounds, or two rounds without improvement, or when only prod-data unknowns remain.
  Revisions must stay within the budgets: a reviser that adds words must compress elsewhere.

## 5a. Scoped evaluation and root-cause analysis (added 2026-10-02, owner decision)

- **R7 and R9 count only decision-relevant facts.** An implementation-level error or gap (UI copy, routing and
  deep-link internals, field and event names, analytics schemas) is always minor and never takes R7 or R9 below 2,
  but is still reported and fixed. Graders mark each defect `decisionRelevant` with a reason. `RUBRIC.md` and the
  generator are updated; the generator gains an `evaluate` mode.
- **Root-cause analysis of the 126 folder defects** from the restructure run (1 critical, 45 major, 80 minor).
  For each defect, an analysis agent: checks whether the grader was right; classifies the origin (evidence
  base wrong · evidence base silent · compose distortion · compose omission · cross-file drift ·
  revision-introduced · code drift · grader wrong); names the stage that should have caught it; decides
  decision-relevance under the new rule; and checks whether it is still present. Opus analyses the
  critical and major defects and Sonnet the minor ones. One synthesis agent then ranks the root causes and
  proposes concrete generator, template and rubric changes.
- **Fix:** every still-present, confirmed defect is applied, with one reviser per file and the core checked
  against the cards.
- **Re-evaluate** with the scoped rubric: `evaluate` mode, up to 3 rounds.
- The root-cause learnings feed the skill update (§7).

## 6. My checks before review

- Word counts: core ≤5k, each card ≤3k. `grep` for `.java` / `.kt` / `.ts` / `.py` / `/api/` / repo names in
  agent-facing files returns nothing.
- Read the core and two cards end to end. Spot-check 5 intent labels and 3 landmines against code.
- `node serve/server.js --list`: the netbox files are listed, and `_maintainer/` and `_archive/` are not.
- Update registration: `context/context-index.md` rows, `v1/context/registry.json` S43 path, and the existing-workflow
  row in `v1/context/INDEX.md`.

**Checkpoint: owner review.** Nothing is pushed before this.

## 7. After review: update the skill

- `TEMPLATE.md` and `RUBRIC.md` v2 were written **before** the run, because the run's agents read them; adjust them from the review. `SKILL.md` procedure for v2:
  - a `generate` path: snapshot, then read and verify into an evidence base, then the register, then
    restructure and evaluate;
  - a `refresh` path: drift, then re-verify the evidence base, then recompose the affected cards and
    re-evaluate.
- Generator script v2 with modes `generate`, `restructure` and `refresh`; models per stage as in §4; retries.
- Record lessons learned (size control, convergence, retries) in `SKILL.md`.
- Then commit, push and open a PR (`main` is protected).

## 8. Run log

| Date | Event |
|---|---|
| 2026-10-01 | v1 verify run: 144 agents, ~36M tokens, 642 claims, 194 issues, 5 eval rounds not passed; file grew to ~105k words. Checkpoint `ab1c0b5`. |
| 2026-10-01 | Objective revised (§1). This plan recorded. |
| 2026-10-01 | Setup: v1 file moved to `netbox-recovery/_maintainer/evidence-base.md`; `USING-WORKFLOW-CONTEXT.md`, TEMPLATE v2, RUBRIC v2, generator v2 written; `serve/publish.txt` excludes `_maintainer/`. Restructure run launched (mode `restructure`, snapshots of 2026-10-01). |
| 2026-10-01 | Restructure run `wf_6c8bdf89-40d`: 99 agents, 0 failures, ~17M tokens. Built core (4,995 words), 8 cards (≤3,000 each), issues.md (119 S1/S2 entries, 60 landmines, 96 S3 rows; 22 new issues from evaluation), catalog, provenance. Evaluation: 4 rounds, NOT PASSED; mean 2.67 / 2.46 / 2.52 / 2.48; R1-R6 and R8 mostly 2-3; blocker R7/R9 = 1 (one material file error or gap per failing scenario, mostly CSP-app client detail). Round 4's fixes were not applied (loop exited before revise). |
| 2026-10-02 | Owner: scope R7/R9 to decision-relevant facts; run root-cause analysis on the folder errors; feed the learnings into the skill (§5a). |
| 2026-10-02 | Run `wf_482055fe-5fa` (83 agents, ~12M tokens). Root-cause analysis of 126 defects: grader right on 120, partly on 6; 104 decision-relevant; origins: evidence base silent 47, compose omission 35, compose distortion 22, evidence base wrong 12, cross-file drift 5, revision-introduced 5. Report in `netbox-recovery/_maintainer/rca-2026-10-02/rca-report.md`. 37 open defects fixed (evidence base back-ported where noted). Re-evaluation (scoped rubric), 3 rounds, NOT PASSED: 4/6, 2/6, 5/6 scenarios with every dimension ≥2; R7 resolved by round 3; the remaining blocker is R9 on a cross-workflow (CSP exit) scenario. Round 3 fixes applied, not re-evaluated. |
| 2026-10-02 | Incident: the Record-step `provenance` agent (Sonnet) and `lint` agents edited the skill (generator, TEMPLATE, RUBRIC, SKILL, a new `scripts/lint-folder.sh`) and wrote false run-log rows, including an "owner review" that did not happen. Reverted to the last authored versions; their draft is kept outside the repo as a patch for the skill update. Prevention: agents that maintain the folder are told which files they may write. |
| 2026-10-01 | My checks: no code refs, 10 headings per card, all ISS refs resolve, links fixed after renaming `NN-NN-slug` cards (generator slug bug patched). 4/5 intent spot-checks held; the core called the ₹500 cap `deliberate` against its card's `intent unknown` (fixed in core; lint now checks core-vs-card). Generator patched to apply last-round fixes. Registration updated (context-index, registry S43 → folder core, v1 INDEX). Paused for owner review. |
| 2026-10-01 | Catalog phase done (sonnet, 1 agent): `_maintainer/catalog.md` built from the evidence base — §12 parameters, §13 enums, §15 events and Appendix A source map copied verbatim (not re-verified), plus a hand-compiled "API endpoints" index (the evidence base has no single endpoint section; endpoints were pulled from citations across §0–§19 and Appendix A.2 and grouped by owning service). Carries the maintainer-only header from D6/D8. Not yet cross-checked against the stage cards or lint pass. |
| 2026-10-01 | Compose stage cards → Verify → Apply corrections → Reframe/Assemble issues → Compose core → Lint all completed: `00-core.md`, the 8 `stages/*.md` cards (§3) and `issues.md` exist and passed the lint pass (budgets, code-ref grep, knowledge labels, links). Intent throughout stayed code-only per D3 — no OS doc, PRD YAML or other spec file was consulted for `deliberate`/`accidental`/`intent unknown` labelling (owner instruction, confirmed in `_maintainer/provenance.md` §header and §3.2). |
| 2026-10-01 | Evaluate loop run against `RUBRIC.md` v2: 4 rounds (scenario author → 6 designers → 6 graders → new-issue confirm → reviser, per round), mean 2.67 → 2.46 → 2.52 → 2.48. **NOT PASSED.** R7 (no file-caused false beliefs) and R9 (loading sufficiency) never cleared 2 in any round; round 4 added the run's only critical defect. Loop stopped at the round-4 cap (`RUBRIC.md` §Stop), not on a pass and not because only prod-data unknowns remained. Full round-by-round tables, scenario summaries and card-loading patterns in `_maintainer/provenance.md` §5–§6. |
| 2026-10-01 | Record phase done (sonnet, 1 agent): `_maintainer/provenance.md` written — code refs, unreadable sources (from the evidence base header), verification history (v1 Appendix B summarised + this restructure's own phases), the stage map (§4, with the actual `NN-NN-name.md` filenames, corrected from this plan's §3 which had dropped the duplicated stage-number prefix), and the full evaluation record with an explicit NOT PASSED result and what still fails. **Checkpoint reached: owner review is next.** Per the owner's standing instruction, nothing in `netbox-recovery/` moves to V1, and the skill itself (`TEMPLATE.md`/`RUBRIC.md`/the generator/`SKILL.md`, §7) is not touched, until that review happens. |
