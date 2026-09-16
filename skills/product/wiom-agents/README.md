# Wiom problem-solving agents

Six skills that take a problem from symptom to specified solution: three working agents and three independent lint reviewers, one per stage.

Instruction version 2.0 · copied 16 September 2026.

## The chain

| Stage | Working agent | Reviewer (forks) | Artifacts |
|---|---|---|---|
| 1 | `wiom-rca` | `wiom-rca-lint` | `rca_report.md` · `rca_execution_record.md` · `rca_lint_report.md` |
| 2 | `wiom-objective` | `wiom-objective-lint` | `objective_brief.md` · `objective_execution_record.md` · `objective_lint_report.md` |
| 3 | `wiom-solution` | `wiom-solution-lint` | `solution_spec.md` · `solution_execution_record.md` · `solution_lint_report.md` |

Default sequence is intake → RCA → Objective → Solution, with the matching lint review before each human decision or downstream commitment. Work may iterate across stages. **Objective approval is a human step — no agent does it.**

## Layout

```
wiom-agents/
  reference/                 ← the methods; the only place to edit them
    agents.md                  shared contract, read by all six
    rca_agent_instructions.md
    rca_lint_agent_instructions.md
    objective_agent_instructions.md
    objective_lint_agent_instructions.md
    solution_agent_instructions.md
    solution_lint_agent_instructions.md
  wiom-rca/SKILL.md          ← thin loaders, relative paths into reference/
  wiom-rca-lint/SKILL.md
  …
```

Each `SKILL.md` is a loader: it reads `../reference/agents.md` in full, then its own instruction file. The methods are not duplicated into the skills, so `reference/` is the single place to change them.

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
