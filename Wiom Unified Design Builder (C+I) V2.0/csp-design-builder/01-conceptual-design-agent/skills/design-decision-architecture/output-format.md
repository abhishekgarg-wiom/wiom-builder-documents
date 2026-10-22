# Output format — Document 2 and the run files

## Contents

1. Document 2: structure and section rules
2. The worked example
3. The run folder
4. RUN_LOG.md format

---

## 1. Document 2 — structure

Title: **Wiom Experience Design — Document 2: Design Decision Architecture**. Byline: as-of date · owner.

Keep the architecture to about 3–4 pages and the worked example concise. In each section, open with its point, then the table that carries it, then at most two short paragraphs. Sentences stay under 25 words. Use plain words, specifics over adjectives, and cite rule IDs (SH-, CSP-, CX-, CSPB-, CXB-) inline.

| # | Section | Comes from | Must contain |
|---|---|---|---|
| 0 | Status and how to read this | S1–S4 | Owner, decider, due date, inputs with row counts, the Settled / Derived / Open legend |
| 1 | The decision chain | A1 | A diagram: objective → constitutional truths → OS obligations → person and situation → design decision, with the owner of each layer. Show the feedback path "upstream gap → OS owner, never covered in the UI" |
| 2 | Rule hierarchy | A2 | The class table (class, what it is, who can change it, where it sits). A table of sheet tabs with counts, layer split, overlaps and status mix |
| 3 | Governing principles | A3 | One table: ID, principle, scope, source and status, rules that follow (IDs), builder rows linked (count) |
| 4 | Prioritisation basis | A4 | The four tests with their evidence sources; the three routes; any scale, or OPEN |
| 5 | Experience expectations | A5 | Expectations by audience (Understand / Decide / Accomplish / Verify / When it goes wrong), with rule IDs in the cells; the status of the customer app's purpose |
| 6 | Trade-off principles | A6 | The precedence list. A conflicts table: conflict, rules on each side, resolution or OPEN, decision owner |
| 7 | Measurement and benchmarks | A7 | The chain from expectation to benchmark; success evidence kept separate from diagnostic signals |
| 8 | Accountability | A8 | A decision-rights table (decision × design / journey owner / OS owner / founder); journey owners |
| 9 | Worked example | W1–W8 | §2 below |
| 10 | Open items and work plan | C1–C2 | The Open register; the dated plan; the stop condition |

**Labels:** **Settled**, **Derived** or **Open**, in bold, at the start of the claim or in a table column. A Settled claim carries a citation: file and section, or sheet and row ID.

**What never appears:**
- An invented number, benchmark, threshold or policy
- An owner the user did not name
- A screen design before its reasoning
- Any content from the 14 Oct seed that the owner has not confirmed

## 2. The worked example

Title it with the journey: `Worked example: <start> to <end>`. Use one numbered part per brief item:

1. **Purpose:** the outcome owed, its link to the objective, principles cited.
2. **Customer context:** the claims, each tagged `[EVIDENCE: …]` or `[ASSUMPTION]`.
3. **Governing obligations:** a table of obligation, source, status, and interpretation (resolved, or OPEN with its owner).
4. **Expected experience:** understand / decide / accomplish / verify, plus at least two failure paths.
5. **Current barriers and priorities:** a table of barrier, evidence, frequency, severity, recoverability, rights, route. Then the barrier chosen first, and why.
6. **One real trade-off:** options, considerations, decision, principle and precedence level, placement (core / exception / upstream).
7. **Measurement and ownership:** success measure, guardrails, method, baseline (value, date, denominator; or OPEN), benchmark basis, owner of the decision and of the result.
8. **Item 8:** its content, or OPEN with Satyam.

## 3. The run folder

Default location: `<folder of Document 1>/doc2-run-<YYYY-MM-DD>/`, confirmed at S2.

| File | Written by | Purpose |
|---|---|---|
| `RUN_LOG.md` | skill | The ledger of questions and answers: every bank ID, its status, the answer, who answered, and the date |
| `sheets/*.csv` | skill | The sheet exports read on this run, so evidence can be reproduced |
| `EVIDENCE_<topic>.md` | agent, EVIDENCE mode | Proposals, rule mappings and conflicts, each with a citation |
| `DOC2_CRITIQUE.md` | agent, CRITIC mode | PASS / PUSHBACK / BLOCK per gate, with follow-up questions |
| `DOCUMENT_2.md` | skill | A markdown copy of the final document, for the Solution agent and the repo |

The shared Claude Doc, if S6 chose one, is the working copy. `DOCUMENT_2.md` is exported from it at Gate F.

## 4. RUN_LOG.md format

```
# Document 2 run — <YYYY-MM-DD> — owner <name> — decider <name>

| ID | Status | Answer (short) | Source / who | Date |
|---|---|---|---|---|
| S1 | ANSWERED | Owner Ashish; decider Satyam | Ashish, chat | 2026-10-15 |
| A3 | PROPOSED | P1–P8 from seed | skeleton 14 Oct | 2026-10-15 |

## Gates
| Gate | Critic verdict | Confirmed by | Date |
|---|---|---|---|

## Stances
<Each PUSHBACK item the owner chose to keep, with their reason, verbatim.>
```
