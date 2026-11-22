---
name: handoff-check
description: Trace the coding spec, design brief and plain summary against the final PRD, both ways, and report what is missing, added or changed. Use when the Reviewer is started with Next value reviewer:handoff (step 10), with the PRD, plain summary, coding spec, design brief, run state and earlier handoff checks in the packet.
---

# Handoff check (step 10)

Follow `AGENTS.md` for the run steps, levels, earlier reviews and finish line. This file adds what is special to step 10.

The PRD is the only source. You do not judge whether the PRD is right; the PRD review did that. You judge whether the specs and the plain summary say exactly what the PRD says: nothing missing, nothing added, nothing changed.

## Input packet

| File | Required |
| --- | --- |
| `prd-vN.md` (final, Status `Ready for gate`) | yes |
| `plain-summary-vN.md` | yes |
| `coding-spec-vN.md` | yes |
| `design-brief-vN.md` | yes |
| `run-state.md` | yes |
| `handoff-check-vN.md` (earlier ones) | when they exist |

If a required file is missing, end with `Next: blocked: <reason>` as `AGENTS.md` section 5 says. The plain summary may carry an older version number than the PRD; that alone is not a problem. If the specs name a PRD version other than the one in the packet, raise a blocker.

No context files are needed. Do not load code or data: a trace question is answered from the documents alone.

## Output

`handoff-check-vN.md`, in the format `formats/handoff-check.md`, where N is the version of the coding spec you check (contracts §12.4); name `coding-spec-vN.md` in `inputs:`. Header `doc: handoff-check`. Title line `# Handoff check: <idea title>`, then the fields `**Result:**` (`pass` or `problems`) and `**Handoff loops:**` (`N/2`, see Next). Then:

- `## Trace`: one row per PRD requirement (`R1`, `R2`, ...): the requirement, the TC IDs that test it (or `none`), where the design brief covers it (or `not needed`), and Status `traced` or `not traced`.
- `## Findings`: one row per problem, this run's and carried ones: anything with no PRD source and every mismatch. Severity `blocker` or `suggestion`; Document `coding spec`, `design brief` or `plain summary`; Where (the TC, row or line); Problem; Fix (naming who fixes it); Status `open`, `closed`, `disputed` or `overridden`.

`**Result:** pass` needs every Trace row `traced` and no open blocker. Use the headings, table columns and field labels in the format file exactly. Never rewrite a spec.

## The checks

Run each as its own sub-agent, in parallel. Each gets the PRD and one other file.

| Check | Files the sub-agent gets |
| --- | --- |
| 1. Coding spec trace | PRD; coding spec |
| 2. Design brief trace | PRD; design brief |
| 3. Plain summary match | PRD; plain summary |

After its own pass, give each sub-agent the open blockers from its own document in the latest earlier handoff check, so it can confirm or reject each fix. Test case IDs may be renumbered between spec versions; match by content.

### 1. Coding spec trace

**PRD to spec.** Every requirement has at least one test case that tests it; write its TC IDs in the requirement's Trace row. Every stated rule with a limit has its edge cases (at the limit, one past it, empty, twice) as test cases. A requirement with no test case is a `not traced` row and a blocker, unless the PRD holds it as an allowed `[CLARIFY]` with an open item or an engineering question: then write that `OI<n>` or `EQ<n>` in the Trace row; it counts as traced and is no blocker. A limit with no edge cases is a blocker.

**Spec to PRD.** Every test case's `PRD IDs` cell names R or US IDs that exist. Its given, when and then follow from what the PRD says. An expected result the PRD does not state is new behaviour: a blocker, because it should have been a change request, never a guess. A test case that cites an ID but tests something else is a blocker. A `regression` case (Case `regression`, "must not break" in its text) traces to the requirement it protects: it is not "tests something else" (contracts §12.10). Every TC must appear in the spec's Coverage. Each of these is a Findings row with Where set to the TC ID.

**Copied parts.** The affected areas, what must not break, and the engineering questions (`EQ`) match the PRD in meaning. A difference is a blocker. OI IDs in the spec need not exist in the PRD.

### 2. Design brief trace

**PRD to brief.** Every requirement that changes what a person sees or does on a screen or in a flow appears in a brief row citing its R or US ID; write where in the requirement's Trace row, or `not needed` when the requirement changes no screen or flow. The brief's metrics match `M1` and `G1`. Its out-of-scope list matches the PRD's. A missing one is a blocker.

**Brief to PRD.** Every screen or flow row cites an R or US ID that exists and says only what that requirement says. A rule, state, message or flow the PRD does not hold is new: a blocker, with Where set to the row. Open questions for design must not answer a product question the PRD leaves open; if they do, raise a blocker.

### 3. Plain summary match

- It opens with "For the gate: decisions and who else this affects". That section lists every decision in the PRD's decisions log that reaches beyond the owner's area, and every party in the PRD's `## Who it affects`, and names no party the PRD does not.
- What changes for whom, the measure, what is in and out, and the open items all match the PRD. Any statement the PRD does not support is a blocker. A missing open item is a blocker.
- It carries no requirement IDs and no technical detail. A breach is a suggestion.

Each problem is a Findings row with Document `plain summary` and Where set to the line.

## Who fixes what

- Coding spec and design brief problems go to the Spec Writer.
- Plain summary problems belong to the Guide. They are open items for Gate 2 (contracts section 6): write the Fix as "Gate 2 decides; the Guide fixes it in the next change round if asked". They never start a loop to the Spec Writer.
- If a problem shows the PRD itself is unclear or silent, say so in the Fix: the Spec Writer must raise a change request, not guess.

## Next

**Count handoff loops yourself.** Do not read them from the run state; the Guide is skipped in handoff loops, so its counter lags. N is the number of earlier handoff checks in the packet, for the same PRD version, whose last line is `Next: spec-writer`. A new PRD version (after a change) starts the count at 0. Write `**Handoff loops:** N/2`.

Apply in this order and write one value:

1. At least one open blocker with Document `coding spec` or `design brief`, and N below 2 → `Next: spec-writer`
2. Otherwise → `Next: gate-2`

`Next: spec-writer` needs `**Result:** problems`. At the cap, open blockers go to Gate 2 as they stand.

## Format check

```
python3 skills/handoff-check/check_output.py handoff-check handoff-check-vN.md --prd prd-vN.md
```

Hand off only on exit 0.
