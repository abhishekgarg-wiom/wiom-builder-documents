# DIAGNOSIS.md — output format

The file the diagnosis phase writes into the run directory. **Its shape follows the question bank**: one subsection per bank section in Stage DIAGNOSE, and one row per ACTIVE question. When someone adds, changes or retires a question in `question-bank.md`, this file changes shape with it — nothing here needs editing.

Write it **as the interview runs**, section by section, and show the owner each written section. They correct a written line, not a remembered one.

**Keep it lean.** `DIAGNOSIS.md` is what the decider confirms and what every design lane reads. Each answer is **at most three lines** in the owner's words. Research goes to `STAGE0_EVIDENCE.md` in the same directory, cited as `E-<n>`: ticket sorts, code checks, long quote lists, workflow extracts. A diagnosis that runs past ~20 KB is hiding its answers in its research.

## Contents

1. Header
2. §0 The request, as brought
3. §S Summary — the four blocks the decider confirms
4. §A Answers — one subsection per bank section
5. §U Unknowns register
6. §O Other problems found
7. §F Open flags
8. §P Pushback log
9. §Q Questions the bank should have asked
10. §G Gate log
11. Status and evidence vocabularies
12. STAGE0_EVIDENCE.md

---

## 1. Header

```
# Diagnosis — <problem-slug>

Status:        DRAFT v<n>  |  CONFIRMED v<n> by <decider name>, <YYYY-MM-DD HH:MM>
Question bank: v<bank version> (question-bank.md) — this run is held to this version · Source template: Wiom Problem Diagnosis Template (Final) v1606
Decider:       <name from D0.2 — the person who confirms the gates>   Interviewee: <name, if different>
Audience:      <Customer / CSP / Technician / several — from D2.1, canonical terms>
Conditions in force: <every Stage DIAGNOSE condition tag from the bank's conditions table (not the *(concept)* ones), each true / false / unknown, e.g. tickets=true · actor-choice=true · stuck=false · state-claim=true · visibility=false · multi-actor=true · irreversible=unknown>
Run directory: <absolute path>
Evidence read: <every file, dashboard, report or upstream artifact read, with its date — details in STAGE0_EVIDENCE.md>
```

Use exactly the condition tags the bank defines. Invented tags make N/A reasons untraceable.

## 2. §0 The request, as brought

The owner's first message, **verbatim**, including any proposed fix or explanation. List under **Requested solutions (hypotheses, not decisions)**:
- the owner's own fix;
- any fix recommended in evidence they supplied, such as a `solution_spec.md` recommendation, with its source.

Phase B must evaluate each one as a direction, on equal footing with the others. None of them is quoted back to the owner before Gate D.

## 3. §S Summary — the four blocks the decider confirms

Draft S1 after D4.3, S2 after D5, and S3 after D6 (it needs D6.5). All four are shown together in the Gate D turn (SKILL §4), where corrections are taken. The decider confirms these four blocks, not the whole file.

**S1 · Problem Reframe Summary** — in the template's structure, **all eight slots filled**: USER · achieve X · observable issue · core reason · upstream breakdown · emotional/behavioral impact · specific scenario · test or observation.

> **[USER]** is trying to **[achieve X]**, but is struggling because **[observable issue]**.
> We believe the root cause is **[this core reason]**, which occurs due to **[upstream breakdown]**.
> This creates **[emotional/behavioral impact]**, and shows up most when **[specific scenario]**.
> We can validate this by **[test or observation]**.

**S2 · Job-To-Be-Done**, one statement per job type. Emotional and social JTBD are marked *pending vetting by Divi's team*, as the template requires:

> **When I** [situation], **I want to** [desired action or outcome], **so I can** [benefit or goal].

| Type | JTBD statement | Vetting |
|---|---|---|
| Functional | … | — |
| Emotional | … | pending Divi's team |
| Social | … | pending Divi's team |

**S3 · Success**:
- the impact metric and its baseline (or UNKNOWN with a plan), and whether it is recorded today;
- the three benchmarks: industry best · aspirational target · top quartile of past Wiom performance;
- the benchmark chosen, and why;
- the guardrails (D6.5).

**S4 · How sure we are**:
- counts of answers by evidence class (SAW / DATA / REPORTED / BELIEF);
- the number of UNKNOWNs;
- the one assumption that would most change the solution if it turned out wrong.

## 4. §A Answers — one subsection per bank section

One `### <section id> · <section title>` per Stage DIAGNOSE section, in bank order, with **one row for every ACTIVE question in it**. That includes questions whose condition is false (they are N/A with the condition as the reason) and conditional questions not yet reached.

```
| ID | Question (short form) | Answer — the owner's words, ≤3 lines | Evidence | Status |
|---|---|---|---|---|
| D1.1 | Observable symptoms | "Drop-off at onboarding rose 15% → 35% since the 3 Sep release" (Mixpanel funnel, 1–21 Sep; E-2) | DATA | ANSWERED |
| D1.5 | Your verdict on the cases | N/A — tickets=false | — | N/A |
```

- **Answer** is the owner's words, at most three lines; anything longer goes to `STAGE0_EVIDENCE.md` by E-ID. Tighten them for length, never for meaning. Anything the operator inferred is tagged `[ASSUMPTION]`.
- **Pre-fills.** A pre-fill stays tagged `[PREFILL — <source>]` until the owner confirms it; then it becomes `[PREFILL — <source>; owner confirmed]`. For a MUST row, confirmation is individual (SKILL §5).
- **User quotes** stay in the user's own language, in quotation marks, marked first-hand or relayed. The owner's interpretation goes in a separate sentence (template §2 tip: what users say versus what you interpret).

**Two sections add a structured table** beside their ID rows. The ID rows stay, carrying status and a pointer to the table.

**User impact, per segment** (the template asks for it for every sub-segment). Segments carry letters:

```
| Seg | Segment | Rank | Share / size | In their words (quote · first-hand/relayed) | Emotions | Behaviours | Workarounds | Evidence |
| A | CSP owners, < 40 active customers | 1 | … |
```

**Root cause, per segment**: the why-ladder, two competing causes at every level (template §3 tip 1). Each level's more-likely cause gets an ID, `RC-<segment>.<level>`. The concept's root-cause table must account for each ladder's **final** RC-ID. Lower levels may be cited, but they need not be. A lower-ranked segment's one-line cause gets `RC-<segment>`.

```
#### Segment A: <name>
| ID | Level | Why? | Cause 1 | Cause 2 | More likely + why | Evidence for each | What would disprove it |
|---|---|---|---|---|---|---|---|
| RC-A.1 | 1 | Why did the user face the problem? | … | … | … | … | (required at the final level; optional above) |
Stopped at level <n> because: <beyond our control — say what, and whose> | <evidence runs out — PAUSED, with a §U entry and the test that would continue it>
```

Segments ranked 3 or lower get a single line: `RC-C · Segment C: likely cause — <one line> · evidence class`.

## 5. §U Unknowns register

Every UNKNOWN or WAIVED answer, every ladder paused because the evidence ran out, and every `[ASSUMPTION]` the Summary depends on:

```
| ID | What we don't know | What we'll assume meanwhile | How to find out (source / lane / person) | By when | Could it flip the solution? (Y/N + why) |
```

## 6. §O Other problems found

Problems the interview surfaced that are not the one being diagnosed. Examples: a second user group, a different failure, or a backend fault that belongs to another owner. For each, give one line, its owner if known, and `DX-SPLIT`. Each is a candidate for its own diagnosis. None of them is solved here.

## 7. §F Open flags

Flags raised by this lane carry the prefix `DX-`. The design-run ledger copies all of them, with their state.

| Flag | Meaning |
|---|---|
| `DX-WAIVED-<id>` | The owner declined a SHOULD question even as an unknown. The concept carries it as a risk at the top |
| `DX-STANCE-<id>` | The owner held a position after the challenge limit, or declined a critic PUSHBACK, or declined a SHOULD concept-check decision. It is recorded verbatim in §P |
| `DX-SEGMENT` | More than one audience or segment, and the primary one is still contested |
| `DX-EVIDENCE-<id>` | A number or claim has no traceable source |
| `DX-NOT-DESIGN` | The diagnosis points to a cause outside design's reach (process, backend, policy, pricing). It routes to its owner; the concept may still address the design-side share |
| `DX-SPLIT` | A separate problem found and parked in §O |
| `DX-DOCTRINE` | An answer or a direction conflicts with a LOCKED doctrine. Recorded for the lock authority, never resolved here |
| `DX-BANK-GAP` | The operator hit something the bank does not ask. It is logged in §Q |

## 8. §P Pushback log

One line per challenge: `ID · what was missing · what the operator asked · the owner's reply or stance`. Keep it short. It records the reasoning, not a transcript.

## 9. §Q Questions the bank should have asked

Questions the operator needed but the bank did not hold. **They are proposals for the bank owner, never questions invented mid-run as MUST.** The bank owner promotes them by editing `question-bank.md`.

## 10. §G Gate log

Timestamps carry the time, so that stage-1 work can be shown to come after the confirmation.

```
| When (YYYY-MM-DD HH:MM) | Event | Version | By |
| 2026-09-24 14:10 | critic run — DIAGNOSIS mode — PUSHBACK (3) | v1 | diagnosis-critic-agent |
| 2026-09-24 14:32 | DIAGNOSIS CONFIRMED | v2 | <decider>, in their words: "<quote>" |
```

## 11. Vocabularies

**Status** — one per ACTIVE Stage DIAGNOSE question:

| Status | Allowed for | Meaning |
|---|---|---|
| ANSWERED | any | The owner answered in their own words, or confirmed a pre-fill (individually, for MUST) |
| UNKNOWN | SHOULD, CAN | The owner was asked and did not know. It carries all four parts: current belief `[ASSUMPTION]` · how to find out · by when · could it flip the solution. Listed in §U |
| SKIPPED | CAN only | The owner chose not to answer |
| N/A | conditional questions only | Its *Ask when* condition is recorded **false** under *Conditions in force*; the Answer cell names the condition. **An `always` question is never N/A** |
| WAIVED | SHOULD only | The owner declined even the UNKNOWN form. Raises `DX-WAIVED-<id>` |
| OPEN | any | Not yet asked. Allowed only while status is DRAFT. No row may be OPEN at Gate D, except a question the bank marks *(at the gate)* until the gate turn asks it |

**A MUST question can only end ANSWERED, or N/A if it is conditional.** If it can be neither, the diagnosis cannot pass, and the run ends with a **DIAGNOSIS INCOMPLETE** note (SKILL §6).

**Evidence class** — one per answer:

| Class | Meaning |
|---|---|
| SAW | The owner or their team observed it directly — say how many instances |
| DATA | A number with its source, population and window |
| REPORTED | Someone told them (a CSP, a ticket, a call) — say who and how many |
| BELIEF | It seems obvious, or it is an inference. Allowed, but labelled as belief. A root cause resting on BELIEF alone is a hypothesis, and S1's "validate by" names its test |

## 12. STAGE0_EVIDENCE.md

Optional. Free-form, one numbered block per piece of research:

```
## E-<n> · <title> · <date> · <source path or lane>
```

Each block holds what was read or run, what it showed, and which bank IDs it bears on. The critic and the design lanes read it when a diagnosis row cites it. The owner is never asked to confirm it: they confirm the rows that cite it.
