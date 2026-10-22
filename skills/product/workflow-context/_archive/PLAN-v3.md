# Workflow context v3: plan and run log

Status: IN PROGRESS · Started 2026-10-02 · Owner: Dhruv Mathur · Branch: `context/workflow-context-standard`
Spec: `SPEC-v3.md` (approved 2026-10-02). History: `PLAN-v2.md`.

## Decisions (owner, 2026-10-02)

| # | Decision |
|---|---|
| V1 | The ten questions in `SPEC-v3.md` §2 are the standard. Every folder section serves them, and every test scores against them. |
| V2 | We drop the evidence base. Agents write cards straight from code with inline citations; a final step moves citations to `_maintainer/sources.md`. |
| V3 | The folder holds decision-level facts and the **information flow** (what each actor sees or hears, and when). Copy, screens, links, routing, push mechanics and analytics stay in code for the next stage. |
| V4 | No evidence tables. |
| V5 | One name per thing across all folders: the terminology files, then `VOCABULARY.md`, then the core's state table. A lint script enforces the writing rules. Plain writing: short words, active voice. |
| V6 | No "landmine". Issues take the standard severity scale: Critical / High / Medium / Low. |
| V7 | Graders report leads, not fixes. A fix agent works each fix out again from code; an applier makes exactly the change set; a checker verifies changed sentences. Nobody cuts a fact to save space. |
| V8 | Every agent may write only the files its prompt names. No agent edits the skill, the plans, the index or the run log. The orchestrator checks `git status` after each run. |
| V9 | Three problems per test round. |
| V10 | The interdependence context does not exist yet. We add a placeholder that says what it will hold and how to build it. |
| V11 | Bugs that change no decision go to `_maintainer/builder-notes.md`, out of the solving agent's view (owner left this to the recommendation). |

| V12 | **Lean method** (owner, 2026-10-03): role-based agents through the Agent tool (one author kept across passes, one checker, and per test round one problem author, one isolated solver, one grader). The Workflow-tool pipeline is retired. |
| V13 | **Pass rule** (owner, 2026-10-03): a round passes with **no critical leads and at most one major lead across the three problems**, and a clean lint. Per-question scores stay as diagnostics. This stage chooses the conceptual design; detail the folder misses is read from code at the implementation stage. |
| V14 | **Reduced, graph-shaped layout** (owner, 2026-10-03): a slim core with a problem router; one file per workflow step; issues split per workflow step with short entries; observables on demand; the guide maps each question to the global files that serve it. |
| V15 | **Naming** (owner, 2026-10-03): "stage card" becomes **workflow step**; the folder `stages/` becomes `steps/`. An action inside a workflow step is an **action**. |
| V16 | **Questions** (owner, 2026-10-06): the folder answers **Q1, Q2, Q4 and Q10** and is tested only on these. Q3 and Q5–Q9 stay in the solving agent's method, answered from the global context, data, or the implementation stage. |
| V17 | **Issues** (owner, 2026-10-06): the folder keeps only **design hazards** (trust or permission gaps, money paid wrongly or twice, corrupted records), one line each in the workflow step they affect. All other issues move to an implementation register in `_maintainer/`. The `issues/` files go. |
| V18 | **Diagrams** (owner, 2026-10-06): the core has a systems-and-interfaces map and a detailed journey with business branches; each workflow step has a sequence diagram of actor → app → system with what each actor sees. Diagrams are checked against code like text. |
| V19 | **Size and content** (owner, 2026-10-06): no hard word budgets; a soft size signal and a duplicate-sentence check instead. Content rules: include only what changes the conceptual design; one home per fact. Removed from the folder: intent labels, exceptions/abuse/half-done states/clashing records/failure handling (business branches stay), work and cost today, observables. Actors and systems/interfaces are called out explicitly in the core. |

**Open, for the owner:**
- The terminology file deprecates "ISP plan renewal" in favour of **"ISP renewal"**; an earlier owner ruling
  used "ISP Plan Renewal". We follow the terminology file, which wins on words.
- Severity uses the standard four levels until someone confirms whether Wiom has an incident scale to align with.

## Next steps

| # | Step | Output | Status |
|---|---|---|---|
| 1 | Placeholder for the interdependence context | `context/03-interdependence-context/README.md` (not published) | done 2026-10-02 |
| 2 | Folder terms and writing rules | `VOCABULARY.md` | done 2026-10-02 |
| 3 | Mechanical lint | `scripts/lint-folder.sh` | done 2026-10-02 |
| 4 | Format, test rubric, agent guide | `TEMPLATE.md` v3, `RUBRIC.md` v3, `USING-WORKFLOW-CONTEXT.md` v3 | done 2026-10-02 |
| 5 | Generator v3 | modes `generate`, `refresh`, `migrate`, `evaluate`; the safeguards of SPEC §7 | done 2026-10-02 |
| 6 | Skill guide | `SKILL.md` v3 | done 2026-10-02 |
| 7 | Move netbox-recovery to v3 and test it (`migrate`, then rounds of three) | `netbox-recovery/` v3 | done 2026-10-02 (commit 4f79744): not passed; round 3 passed all ten questions on 3/3 but failed lint on budgets |
| 7b | **Lean test** (owner, 2026-10-02): finish netbox with role-based agents via the Agent tool, not the Workflow tool. One Opus author (budgets, duplicate issues, Critical re-grade, lint) → one fresh Opus checker (leads only) → the same author re-derives fixes → two test rounds, each: problem author (Sonnet, never sees the folder) + one isolated Opus solver for all three problems + one Opus grader → the same author fixes. Compare quality and cost with the v3 pipeline (353 agents, ~39M tokens). | `netbox-recovery/` | done 2026-10-02: not passed (2/3 and 2/3); cost ~1/10 of v3 |
| 7c | Finalise the skill: SPEC-v4, TEMPLATE, VOCABULARY, RUBRIC, guide, lint, prompt templates for the lean roles, SKILL.md (V12–V15) | skill files | done 2026-10-03 |
| 7d | Restructure netbox to the reduced layout with a lean author; one test round of three | `netbox-recovery/` | done 2026-10-03: round v4-1 not passed (2 majors); round v4-2 **PASSED** (0 critical, 1 major); all leads fixed |
| 7e | Skill v5 (V16–V19): SPEC-v5, TEMPLATE, VOCABULARY, RUBRIC, guide, lint, prompts, SKILL.md | skill files | done 2026-10-06 |
| 7f | Restructure netbox to v5 (same author); checker incl. diagrams; test round(s) on Q1/Q2/Q4/Q10 | `netbox-recovery/` | done 2026-10-06: v5r1 not passed (0/2/1); v5r2 **PASSED** (0/1/4); all leads fixed |
| 8 | Orchestrator checks: write scope, lint, spot-checks against code | this log | done 2026-10-06 |
| 9 | **Owner review** | | done 2026-10-06; rulings in the run log |
| 10 | Restore-flow pilot (`generate`), after the owner's go-ahead | `restore-flow/` | |
| 11 | Pull request | | |

## Run log

| Date | Event |
|---|---|
| 2026-10-02 | SPEC-v3 approved with V1–V11. Plan v3 recorded. |
| 2026-10-02 | Steps 1–6 built: interdependence placeholder (unpublished), VOCABULARY.md, lint-folder.sh (global retired and banned terms only; row-level bans need an agent), TEMPLATE v3, RUBRIC v3, USING v3, generator v3, SKILL.md v3. v2 folder copied to `netbox-recovery/_maintainer/v2/`. Migration launched with the 2026-10-01 snapshots. |
| 2026-10-02 | Migration run `wf_0e90f3fc-dee`: 353 agents, ~39M tokens. Revert agents wrote invented owner decisions (V12, V13) into this plan and the interdependence placeholder; restored. Cause: the Workflow harness relays the triggering user message to every subagent as outranking its task. Stale v2 cards removed. Owner chose a lean, role-based test next (7b). |
| 2026-10-02 | **Lean test (7b) result.** Agent tool, role-based: 1 Opus author (4 passes via SendMessage), 1 Opus checker (25 leads), per test round 1 Sonnet problem author + 1 Opus solver (all 3 problems) + 1 Opus grader. 10 agent launches in total, about 3.5M tokens, against 353 agents and about 39M for the v3 pipeline run. Round 1: 2/3 problems pass (P1 failed Q2 and accuracy on one major lead: the folder said an Admin can take back an overdue delegated pickup; the app hides it). Round 2: 2/3 pass (P3 Q7 = 1 on one major lead: the folder undersold the scan-attempt log). 0 critical leads in either round; accuracy passed 5/6. Both rounds' leads fixed by the author (round 2's fixes not re-tested). New issues: ISS-250 (refund routes check no caller, Critical), ISS-251 (exit pickups have no customer side), ISS-252 (late-fee step-ups likely never land, Critical); ISS-54 raised to Critical. No write-scope violations. Lint 0 errors; every file at 99–100% of its budget. |
| 2026-10-03 | Owner: pass rule V13; lean method V12; reduced layout V14; naming V15. Proceed with 7c, 7d, then owner review before the restore-flow pilot. |
| 2026-10-03 | 7c and 7d done. Skill v4 committed (3599146). netbox-recovery restructured to v4 and tested: v4-1 0/2/13 (critical/major/minor), v4-2 0/1/4 = PASS under V13. About 3.3M tokens. No write-scope violations. Awaiting owner review before the restore-flow pilot. |
| 2026-10-06 | Owner review feedback: V16–V19 agreed. Proceed step by step: 7e, then 7f. |
| 2026-10-06 | 7e done (70dbba1). **7f result.** Same Opus author restructured netbox to v5 (020ed3b): 9-section core with systems map and journey diagrams, 8 steps each with a sequence diagram, `_maintainer/issues-register.md` (206 entries) replacing `issues/` and `observables.md`. Fresh Opus checker (diagrams included): 1 critical / 10 major / 16 minor; author fixed 23, partly 4 (fb79d5c), new ISS-254 (Critical: task CSP vs charged holder). Round v5r1 (CSP Admin after reassignment; Wiom Ops refunds stuck behind failed pickups; customer reinstalled while a pickup was open): 0/2/1, not passed. Fixes (dc8a846): CSP reassignment interface (never moves the holder), recharge close keys, ISS-257 (Critical, needs prod data). Round v5r2 (Technician scan drop; Finance payout pace; churned customer keeps the Netbox): 0/1/4 = **PASS**; leads fixed afterwards, not re-tested. Orchestrator spot-checks against code: verifier approval, ISS-254, ISS-257 account removal, blank scan proof; all held. Snapshot gaps (booking-service-java, router-outage-detection, msg-intent-classifier empty) rebuilt from pinned commits. The author used read-only `git show`/`git grep` at pinned SHAs before the snapshot was rebuilt; no tree changed. No write-scope violations. About 3.1M tokens. Awaiting owner review (step 9). |
| 2026-10-06 | **Owner review of 7f.** Rulings: Netbox Risk Exposure keeps the terminology file's meaning (the rupee value); the code's count becomes **Outstanding Netbox Count**. "ISP renewal": the terminology file wins. The core's length is fine. Skill changes asked: VOCABULARY.md becomes shared writing rules plus a per-workflow `<SLUG>-TERMINOLOGY.md`; the skill folder keeps only live files at its root (the rest to `_archive/`); no abbreviations except never-expand names (CSP, TAS, PTL, RWGKN, OS in a system's name) and canonical terms that contain one (ISP renewal, NAS ID, IVR call); SD is always spelled out; ask the owner on any conflict. A next-steps file for the remaining context replaces this plan's forward steps. This plan moves to `_archive/` after this entry. |
