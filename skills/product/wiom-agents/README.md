# Wiom product agents

Ten skills for Wiom product work: a six-skill chain that takes a problem from symptom to specified solution, plus four standalone packaged skills for problem diagnosis, PRD generation, CleverTap event instrumentation, and the CleverTap implementor agent developers run before UAT.

## The chain

Instruction version 2.0 · copied 16 September 2026.

Three working agents and three independent lint reviewers, one per stage.

| Stage | Working agent | Reviewer (forks) | Artifacts |
|---|---|---|---|
| 1 | `wiom-rca` | `wiom-rca-lint` | `rca_report.md` · `rca_execution_record.md` · `rca_lint_report.md` |
| 2 | `wiom-objective` | `wiom-objective-lint` | `objective_brief.md` · `objective_execution_record.md` · `objective_lint_report.md` |
| 3 | `wiom-solution` | `wiom-solution-lint` | `solution_spec.md` · `solution_execution_record.md` · `solution_lint_report.md` |

Default sequence is intake → RCA → Objective → Solution, with the matching lint review before each human decision or downstream commitment. Work may iterate across stages. **Objective approval is a human step — no agent does it.**

## Layout

```
wiom-agents/
  reference/                 ← the chain's methods; the only place to edit them
    agents.md                  shared contract, read by all six chain skills
    rca_agent_instructions.md
    rca_lint_agent_instructions.md
    objective_agent_instructions.md
    objective_lint_agent_instructions.md
    solution_agent_instructions.md
    solution_lint_agent_instructions.md
  wiom-rca/SKILL.md          ← thin loaders, relative paths into reference/
  wiom-rca-lint/SKILL.md
  …
  wiom-problem-diagnosis/wiom-problem-diagnosis.skill  ← standalone, self-contained
  wiom-prd-gen/wiom-prd-gen.skill                       ← standalone, self-contained
  wiom-clevertap-instrumentation/wiom-clevertap-instrumentation.skill  ← standalone, self-contained
  wiom-clevertap-implement/wiom-clevertap-implement.skill              ← standalone, self-contained
```

Each chain `SKILL.md` is a loader: it reads `../reference/agents.md` in full, then its own instruction file. The methods are not duplicated into the chain skills, so `reference/` is the single place to change them. The four standalone `.skill` archives carry their own `SKILL.md` and `references/` inside the zip and do not use this `reference/` folder.

## Installing

Claude Code auto-discovers skills from `~/.claude/skills/` and from a project's `.claude/skills/`. Symlink or copy the six skill directories to one of those, keeping them **siblings of a `reference/` directory** — the relative paths `../reference/…` must still resolve.

```
ln -s <this>/wiom-agents/reference  ~/.claude/skills/reference
ln -s <this>/wiom-agents/wiom-rca   ~/.claude/skills/wiom-rca
# …and the other five
```

All six carry `disable-model-invocation: true`, so a stage starts only when invoked by name (`/wiom-rca`). This is deliberate: the failure this structure prevents is a session summarising an agent instead of running it.

The three lint skills use `context: fork` so a reviewer cannot inherit the working agent's reasoning. Their reports are written to the stage folder — read them from disk rather than the transcript.

## Output

Each skill writes into the calling project's stage folder (`<project>/rca/`, `<project>/objective/`, `<project>/solution/`). Where the calling project defines its own output convention, that wins. Superseded versions move to `_archive/`; never leave one at the canonical path.

Both a report **and** an execution record are required from every working agent, including on a blocked or early-ended run — a missing record is a blocking traceability defect the lint agent must fail.

## Standalone skills

Three further skills live in this folder but are **not part of the chain above** — each is a self-contained packaged skill (`<name>/<name>.skill`, a zip bundling its own `SKILL.md` and `references/`), not a thin loader into `reference/`. None reads `reference/agents.md` and none depends on the RCA/Objective/Solution agents.

| Skill | Does | Output |
|---|---|---|
| `wiom-problem-diagnosis` | Interviews a PM adversarially to prove a problem before anyone writes a PRD — issue, who's affected, root cause chain, reframe, desired outcome, JTBD — then checks it for quality, logic, and format | `<Problem_Name>_Diagnosis.md` |
| `wiom-prd-gen` | Interviews a PM adversarially, generates a Wiom-format PRD (Template v6), and lints the result with a judgement checklist plus a mechanical check script (`scripts/check_prd.py`); can also update, shorten or split a PRD into build phases, hunt for open product gaps, evaluate ACs, re-lint and finalise | `<Feature>_PRD.md` (+ phase PRDs, engineering note, change log, tradeoffs register) |
| `wiom-clevertap-instrumentation` | CleverTap events for the CSP, Technician and Customer apps. **Audit:** inventory a version's events and user properties, diff against the previous release, reconcile with a CleverTap schema export, attribute every event to its sender, and grade triggered events Red / Yellow / Green against a numbered rulebook. **Instrument:** turn Figma / PRD / plain-English requirements into a requirements CSV for engineering, with a checker that grades each new definition; a quick check for single events. **Verify:** code check, unit tests, Maestro on an emulator, live data. Existing events are accepted as they are; the rules govern new definitions | Requirements CSV · master catalog · grade report |
| `wiom-clevertap-implement` | CleverTap implementor agent for **developers**. Run on a feature branch just before UAT: finds the ticket from the branch name (Linear or GitHub), reads the latest PRD and the PM's answers in the thread, the Figma designs and the branch diff; decides the events by the same rulebook (the PRD's analytics clauses bind; reuse first); adds the code and unit tests on the same branch; checks nothing outside the spec changed; writes the PR's CleverTap section with the UAT checks. Implements a PM-written spec instead when one exists. Never merges, never pushes without being asked | Derived `ct_spec.csv` · code + tests commit · PR section |

`wiom-prd-gen` can take a `wiom-problem-diagnosis` output as input, but does not require one. `wiom-problem-diagnosis` and `wiom-prd-gen` fetch Wiom's global terminology fresh from the published context server on every use rather than relying on a local copy — see each skill's own `SKILL.md` (inside its `.skill` archive) for the exact URLs and step order.

### Installing a standalone skill

These ship as `.skill` zip archives, not directories of loose files. Unpack in place before symlinking, or install via whatever mechanism Claude Code uses for packaged skills in this environment:

```
cd wiom-prd-gen && unzip wiom-prd-gen.skill
ln -s <this>/wiom-agents/wiom-prd-gen/wiom-prd-gen  ~/.claude/skills/wiom-prd-gen
# …and likewise for wiom-problem-diagnosis, wiom-clevertap-instrumentation and wiom-clevertap-implement
```

## Planned: the solver agent

`SOLVER-AGENT-SPEC.md` specifies an agent that takes a problem statement about a Wiom workflow and returns the
conceptual design of a solution, using the workflow context folders (`context/04-workflow-context/`). **Not built
yet.** The spec covers its method, output, guardrails, testing, and an open decision on how it relates to this chain
and to the Design Builder's stage 0.
