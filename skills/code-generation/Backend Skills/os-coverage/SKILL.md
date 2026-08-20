---
name: os-coverage
description: >
  Given any OS specification and any set of test files, extract every invariant,
  decompose it into testable claims, score existing coverage, and output a
  comprehensive gap report listing every missing test with a precise description
  of what it must assert.
---

# OS Coverage Skill

**You provide:**
1. An OS specification document.
2. Test files or a test directory to validate against.

**You get:**
A complete gap report — every invariant scored, every missing or weak test
described precisely, suggested test skeletons for each gap.

---

## Step 1 — Extract Every Invariant

Read the entire OS document. Collect every statement that defines a rule the
system must always satisfy. Do not limit to one section — invariants appear
throughout:

- Tables with an ID column and a description column
- Numbered or bulleted rule lists
- Constraint sentences introduced by a heading
- Inline sentences containing: *must*, *must not*, *never*, *always*,
  *only when*, *only if*, *cannot*, *shall*, *required*

For each invariant record:

```
id          — the label as written in the document; if none exists,
              generate one sequentially: RULE-001, RULE-002, …
name        — short name from the document or inferred in 3–5 words
description — verbatim text from the document, unchanged
section     — the heading it appears under
```

---

## Step 2 — Decompose Into Testable Claims

Split each invariant description into the smallest units that can each be
independently verified by a single test assertion.

A new claim is needed wherever the description contains:

| Trigger phrase | What it requires |
|---|---|
| *must* / *must not* | One positive case + one negative case |
| *never* / *always* | A boundary test at the extreme |
| *only when* / *only if* | A test for each allowed condition + each blocked condition |
| *cannot be changed* / *immutable* | A test that an attempted mutation is rejected |
| *atomic* / *in one transaction* | A test that partial failure leaves no residual state |
| *exactly N* / *precisely* / a numeric limit | A boundary value test |
| *independent* / *per-<entity>* | A test showing two entities do not interfere |
| *sum of* / *total equals* | An arithmetic correctness test |
| *reconstructible* / *auditable* | A derivation test using only the stated fields |
| A named state or status value | A test for entry into and exit from that state |
| *emit* / *publish* (or any output side-effect) | A test that the output occurs + a test that it does not occur when the condition is not met |

Assign each claim an ID by appending a lowercase letter to the invariant ID:
`RULE-001a`, `RULE-001b`, etc.

Write each claim as one precise sentence that could be read directly to a
developer as an instruction: "assert that …", "verify that …", "confirm that …".

---

## Step 3 — Locate Existing Tests

For each invariant, search all provided test files using two passes:

**Labeled match** — the invariant ID appears as a literal string anywhere in
the file (test name, comment, annotation value). Record file path and method
name.

**Semantic match** — the test does not mention the ID but its assertions
logically exercise a claim. Identify these by looking for:
- Identifiers that appear in the claim (field names, state names, method names)
- Assertion patterns that match the claim's condition
- Test method names that describe the same scenario

For every match, extract the exact assertion lines (`assert…`, `verify…`,
`expect…`, or equivalent in the language).

---

## Step 4 — Score Every Claim

Score each claim individually using this rubric:

| Score | Label | Meaning |
|---|---|---|
| 0 | MISSING | No test exercises this claim at all |
| 1 | SHALLOW | A test exists but its assertions are surface-only — presence checks, not-null, not-empty — without verifying the actual rule |
| 2 | PARTIAL | The happy path is covered but at least one required case is absent: negative case, boundary value, failure path, or secondary condition |
| 3 | FULL | Every condition stated in the claim is covered — happy path and all required negative/boundary cases |

Roll up to invariant level:

| Invariant status | Condition |
|---|---|
| FULL | Every claim scores 3 |
| PARTIAL | Every claim scores ≥ 1 and at least one scores < 3 |
| SHALLOW | Every claim scores ≥ 1 and at least one scores exactly 1 |
| MISSING | At least one claim scores 0 |

---

## Step 5 — Detect Anomalies

Check for these conditions before generating gap tests. Each is a blocker —
report it and stop rather than generating new tests on top of a broken foundation.

| Code | Condition |
|---|---|
| `PHANTOM_TEST` | A test is labeled with this invariant ID but its assertions do not exercise any of the extracted claims |
| `SHALLOW_LABELED` | A labeled test exists but every assertion is a presence or non-null check — no rule is actually verified |
| `MISSING_NEGATIVE` | The invariant contains *must not*, *never*, or *blocked* and zero negative test cases exist |
| `ATOMICITY_UNTESTED` | The invariant states atomicity or transactionality and no failure path or rollback scenario is tested |
| `WRONG_INVARIANT` | The test is labeled with this invariant ID but clearly tests a different rule |
| `STALE_TEST` | The test was written against an earlier version of the rule and no longer matches the current description |

---

## Step 6 — Produce the Gap Report

```
═══════════════════════════════════════════════════════════════
OS COVERAGE GAP REPORT
Service : <service-name>
OS Doc  : <filename>
Date    : <date>
═══════════════════════════════════════════════════════════════

SUMMARY
  Total invariants : NN
  FULL             : NN  (NN%)
  PARTIAL          : NN  (NN%)
  SHALLOW          : NN  (NN%)
  MISSING          : NN  (NN%)

───────────────────────────────────────────────────────────────
ANOMALIES  (resolve before writing any new tests)
───────────────────────────────────────────────────────────────
  [<id>]  <ANOMALY_CODE> — <what is wrong>

───────────────────────────────────────────────────────────────
GAPS  (MISSING + SHALLOW + PARTIAL)
───────────────────────────────────────────────────────────────

[<id>] <Name>  [STATUS]
  Section : <section heading>
  OS says : "<verbatim description>"

  Claims:
    <id>a  [N/3]  <claim text>
           → Test  : <method> in <file>         (if one was found)
           → Gap   : <one sentence: exactly what assertion is absent>

    <id>b  [0/3]  <claim text>
           → No test found
           → Needed: <one sentence: what the test must assert>

  Suggested test:
    <test method skeleton — name starts with invariant ID,
     comments show arrange / act / assert,
     assertions are derived directly from the OS claims above>

───────────────────────────────────────────────────────────────
FULL COVERAGE  (reference)
───────────────────────────────────────────────────────────────
  [<id>] <Name>
    Covered by: <method> in <file>
```

---

## Scoring Quick Reference

Use this to resolve ambiguous scores:

| Claim pattern | Score 1 (Shallow) | Score 2 (Partial) | Score 3 (Full) |
|---|---|---|---|
| Value must equal X | value is not null | value equals X on happy path | + value does not equal X when input is wrong |
| Value must never go below a limit | value is positive | value equals limit at boundary | + value floors at limit when input exceeds it |
| Operation must be atomic | happy path both sides succeed | + failure injected but rollback not verified | + verified that failure on step 2 leaves step 1 undone |
| Action allowed only in state S | allowed state proceeds | + one blocked state is rejected | + every stated blocked state individually rejected |
| Output must be produced on condition C | output producer is called | + output payload fields are not null | + output is NOT produced when C is not met |
| Field must be immutable after event E | field exists | + field value is correct after E | + attempted mutation after E is rejected |
| Total must equal sum of parts | total is not null | + total matches one part | + total matches sum of all parts across multiple items |
| Two entities must be independent | two entities created | + both have separate records | + values from entity A are absent from entity B's record |

---

## What This Skill Does Not Do

- Write final production-ready test code — use the `testing` skill for that.
- Verify that tests compile or pass — that is a CI responsibility.
- Evaluate test isolation, mock correctness, or performance.
- Judge whether the OS spec itself is correct or complete.
- Invent invariants — it works only from what the document states.
