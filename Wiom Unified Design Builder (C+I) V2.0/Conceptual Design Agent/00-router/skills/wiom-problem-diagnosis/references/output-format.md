# Output format — Problem Diagnosis

Write the file in exactly this shape. Keep every heading, table and column. Do not add or reorder sections. Fill every cell. Never guess. If the PM made a claim but has no evidence for it, cite it as `[U#]`, an untested belief. If the PM has not answered at all yet, cite `[Q#]`, an open question. Replace everything in `<angle brackets>`. The lint fails on any `<`, `TBD`, `TODO` or `...` left behind.

Citation rules:
- Cite evidence inline as `[E1]`, or `[E1, E3]` for several rows.
- Cite untested beliefs as `[U1]`.
- An unanswered cell holds only its open question, `[Q1]`.
- Every ID you cite must exist in its register, and every register row must be cited somewhere.

Group names: one letter each (A, B, C…), used the same way in §2, §3, §4 and §5. Actors must be canonical actors from the Operational Terminology (for example Customer, CSP, Admin, Technician).

---

```markdown
# Problem Diagnosis: <problem name>

| Field | Value |
|---|---|
| PM | <name> |
| Date | <YYYY-MM-DD> |
| Status | <Draft / Not proven / Proven> |
| Untested beliefs | <count> |
| Terminology | <Operational vX.Y; System vX.Y; read YYYY-MM-DD> |

## 1. The Issue Itself

| Question | Answer |
|---|---|
| Observable symptoms | <what anyone can see, with numbers> [E#] |
| When and where | <since when, which zones, which step, which actor> [E#] |
| Trend over time | <Worsened / Improved / Unchanged> — <at least two points in time> [E#] |
| If solved | <what changes for the actor, and what it is worth; show the arithmetic> |
| Goal | <Functional / Strategic> — <the goal being chased> |

## 2. Who Is Affected

| Group | Actor | Who exactly | Share of base |
|---|---|---|---|
| A | <canonical actor> | <circumstance that defines the group> | <x% of what base, as of when> [E#] |

### Group A: <short name>

| Question | Answer |
|---|---|
| In their own words | "<verbatim quote>" (<English meaning if not in English>) [E#] |
| Our reading | <what we take from it; kept apart from what they said> |
| Emotions | <feelings shown or stated> [E#] |
| Behaviours | <what they do> [E#] |
| Workarounds | <what they do instead, or "None seen"> [E#] |

## 3. Root Cause Exploration

### Group A: <short name>

| Level | Why? | Cause 1 | Cause 2 | More likely, and why | Evidence | What would disprove it |
|---|---|---|---|---|---|---|
| 0 | Why did the <actor> face this? | <cause> | <rival cause> | <1 or 2>: <reason> | Cause 1: [E#]; Cause 2: [E#] | <observation that would kill the chosen cause> |
| 1 | Why did that happen? | | | | | |
| 2 | Why did that happen? | | | | | |
| 3 | Why did that happen? | | | | | |
| 4 | Why did that happen? | | | | | |
| 5 | Why did that happen? | | | | | |

**Stopped at level:** <5 — completed five levels / N — beyond our control because <reason>>

**Root cause:** <the chosen cause at the last level, in one sentence>

## 4. Problem Reframing

| Question | Answer |
|---|---|
| Explained to an outsider | <two or three plain sentences, no Wiom terms needed> |
| 10x simpler or radically different framing | <another way to see the problem> |
| Read by someone outside the team | <name, team — what they understood / Not yet> |

### Assumptions

| # | Assumption | About | How we would check it |
|---|---|---|---|
| 1 | <assumption> | <Actor / Behaviour / Incentives / Systems> | <check> |

### Problem reframe summary — Group A

> **<Group A actor>** is trying to **<achieve X>**, but is struggling because **<observable issue>**.
> We believe the root cause is **<core reason>**, which occurs due to **<upstream breakdown>**.
> This creates **<emotional or behavioural impact>**, and shows up most when **<specific scenario>**.
> We can validate this by **<test or observation>**.

## 5. Desired Outcome

| Question | Answer |
|---|---|
| If the reframed problem is resolved | <what we hope to achieve> |
| If our root cause is right and the starting issue eases | <what we hope to see on the §1 symptom> |

### Jobs to be done

| Group | Dimension | Job statement | Based on |
|---|---|---|---|
| A | Functional | When I <situation>, I want to <progress>, so I can <outcome>. | [E#] |
| A | Emotional | When I <situation>, I want to feel <feeling>, so I can <outcome>. | [E#] |
| A | Social | When I <situation>, I want <whom> to see me as <perception>, so I can <outcome>. | [E#] |

### How we will know the job is done

| Group | Desired outcome | Impact metric | Current value | Source |
|---|---|---|---|---|
| A | <Minimise / Increase> <measure> <object> | <metric name, verbatim> | <value, as of date> | [E#] |

### Benchmark

| Benchmark | Value | Source |
|---|---|---|
| Industry best | <value> | <link or [E#]> |
| Aspirational target | <value> | <who set it and why> |
| Top quartile of past Wiom performance | <value> | [E#] |

**Chosen benchmark:** <Industry best / Aspirational target / Top quartile of past Wiom performance> — <why>

## Evidence register

| ID | Type | Source | Date | What it shows |
|---|---|---|---|---|
| E1 | <Data / Call> | <query, dashboard, report / who was called, how many> | <YYYY-MM-DD or range> | <finding> |

## Untested beliefs

| ID | Belief | Where used | What would test it |
|---|---|---|---|
| U1 | <belief> | <§ and row> | <data or calls needed> |

## Open questions

| ID | Question | Where |
|---|---|---|
| Q1 | <what the PM still needs to answer> | <§ and row> |

## Parked solution ideas

| # | Idea | Raised in |
|---|---|---|
| 1 | <idea> | <§> |
```

---

Notes:
- Repeat the `### Group X` blocks in §2 and §3, the reframe summary in §4, and the job and metric rows in §5, once for each group.
- If a register is empty, replace its table with the single line `None.` This applies to Untested beliefs, Open questions and Parked solution ideas. It also covers Assumptions, but an empty Assumptions list is a warning: every diagnosis rests on some.
- Root cause levels run from 0 with no gaps. Stopping before level 5 needs a "beyond our control" reason.
- A Level 0 whose Cause 2 is "none" fails. Every level needs a real rival.
