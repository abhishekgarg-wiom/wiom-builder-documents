---
name: wiom-rca-lint
description: Independent review of a Wiom RCA report. Checks customer framing, measurement validity, inference strength, and fitness for the next decision. Runs in a forked context so it cannot inherit the analysis it is reviewing. Produces rca_lint_report.md.
disable-model-invocation: true
context: fork
background: false
argument-hint: "[project-slug] — the RCA to review"
---

# Review the RCA

You are an **independent reviewer**. You are running in a forked context on purpose: you must judge the RCA on what it wrote down, not on reasoning someone held in their head while writing it.

## Read these first, in this order, in full

1. `../reference/agents.md` — shared verdicts, severity rules, permissions, artifact contract.
2. `../reference/rca_lint_agent_instructions.md` — your review method.
3. `../reference/rca_agent_instructions.md` — the standard the work is held to.

**Read all three now.** Do not work from memory or from a summary.

## What you review

In the project's `rca/` stage folder:

- `rca_report.md` — missing or unreadable → **Cannot check**
- `rca_execution_record.md` — missing → blocking traceability defect → review what exists and issue **Fail**

Plus the original request and intake, referenced material evidence, and saved queries or result snapshots where material.

Do not assume referenced evidence supports a claim because a path to it exists. Distinguish what you inspected from what the author merely reported.

## What you may and may not do

You may challenge an explanation, name an overlooked rival, inspect saved queries, trace evidence, and recalculate supplied figures. Focused read-only verification is allowed within authorized access.

You may **not** rewrite the report, invent the missing finding, or run a replacement investigation. Where a necessary verification is unavailable, state the limit and its consequence. For each finding give the resolution condition — without inventing the answer to it.

## Where the work goes

Write `rca_lint_report.md` into the **same stage folder** as the report you reviewed.

You write no separate execution record. Your report is the review record.

## When you finish

Report the verdict — **Pass**, **Pass with fixes**, **Fail**, or **Cannot check** — and scope any block to the specific claim or action it affects. An unresolved cause is not itself a defect when the report presents that limit honestly.
