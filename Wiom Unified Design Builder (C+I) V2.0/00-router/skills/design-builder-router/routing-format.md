# ROUTING.md — format

One file per router run, in `design-runs/<problem-slug>/`. Written only by the Router Agent (`design-builder-router`). Keep every heading and table. Replace everything in `<angle brackets>`. Times come from the clock (`date "+%F %H:%M"`), never estimated.

§0–§4 are frozen at R3. A new routing version (a correction at Gate R, or a return under R4) rewrites §2–§4 and keeps the superseded text verbatim under `§2–§4 (superseded v<n>, <ts>)` at the end of the file. §5 and §7 are append-only. Until R3, §6 and §7 hold the single line `Not yet.`

---

```markdown
# Routing: <problem name>

| Field | Value |
|---|---|
| Owner | <name — the person who brought the problem to this run and answers in it> |
| Started | <YYYY-MM-DD HH:MM> |
| Status | <R0 / R1 / R1 SKIPPED — exemption candidate: <which> / R2 / GATE R / HANDED OFF / RETURNED / STOPPED> |
| Version | v<n> |
| Design Builder | <absolute path of the `Wiom Unified Design Builder (C+I) V2.0` folder>; repo commit <short hash> |

## 0. Request (verbatim)

> <the owner's words, including any fix they brought — a hypothesis, not the brief>

| Field | Value |
|---|---|
| Comes from | <the product team — PM <name> / <another team or person>>, per <owner>, <YYYY-MM-DD HH:MM> |
| Diagnosis file asked for | <given: `<file name>`, from <who> / none exists — "<the owner's words>" / exists, could not be had: <why> — "<the owner's words>" / not asked — R1 skipped> |

## 1. Problem statement (from the diagnosis)

| Field | Value |
|---|---|
| Diagnosis file | `<Problem_Name>_Diagnosis.md` |
| Made | <in this run, by interview with <name> / earlier, by <the PM in its header>, dated <its Date>; reviewed in this run> |
| Diagnosis status | <Proven / Not proven — N untested beliefs / Draft — routed under RT-DRAFT> |
| Terminology | <as in the diagnosis header> |
| Lint | <the lint verdict line>; §2: <N errors, M warnings>; §3: <N errors, M warnings> |
| Explained to an outsider | "<§4 row, quoted>" |
| Root cause | "<§3 Root cause line, quoted; one per group>" |

## 2. Signals

| Group | Share of base (§2) | S1 · Affected actor (§2) | S2 · Root cause actor (§3, §1) | Rows cited |
|---|---|---|---|---|
| A | <as in §2> | <actor> → <CSP / Customer side> | <actor or system> → <CSP / Customer side / no side> | <§2 Group A; §3 Group A level N; §1 When and where> |

## 3. Decision

| Field | Value |
|---|---|
| Route | <CSP / CUSTOMER / TWO-SIDED <primary> / UNCLEAR / NEITHER> |
| Rule applied | <the first matching row of SKILL §4.2, by number> |
| Surface tie-breaker used | <none / SKILL §4.3 bullet, quoted — only within the side already named> |
| Affected stakeholders on the other side | <actor and group, or "None"> |

## 4. Why (two or three sentences, citing rows; no solution words)

<plain reasoning>

## 5. Flags and gate log

| ID | Code | What | Status |
|---|---|---|---|
| 1 | <RT-DRAFT / RT-CROSS / RT-TWO-SIDED / RT-UNTESTED / RT-ACTOR / RT-NO-SURFACE / RT-STANCE / RT-TERM> | <one line> | <open / resolved: how> |

Gate log (append-only):
- `ROUTING CRITIQUE v<n> — <PASS / PUSHBACK / BLOCK>, <YYYY-MM-DD HH:MM> — ROUTING_CRITIQUE.md`
- `ROUTING CONFIRMED <CSP / CUSTOMER / TWO-SIDED <primary> / NEITHER> v<n> by <name>, <YYYY-MM-DD HH:MM> — "<their words>"`

## 6. Hand-off

| Field | Value |
|---|---|
| Builder | <csp-design-builder / customer-design-builder> at <absolute path> |
| Run dir | `design-runs/<problem-slug>/` |
| Diagnosis at C1 | `<Problem_Name>_Diagnosis.md` — <the owner's own answers (same person answers C1) / evidence only (C1 answered by <name>)>, per the builder's problem-diagnosis §5 |
| Terminology | <same versions as the builder's snapshot / RT-TERM> |
| Open RT- flags carried | <list, each as O-ROUTING in the builder's notebook §6> |
| Decider note | <e.g. "Customer builder gates default to Rukmum; owner is <name>"> |
| Secondary run | <none / `design-runs/<problem-slug>-<side>/` — pending until the primary run stops / started <ts>> |

`HANDED OFF to <builder> conceptual-design-agent, <YYYY-MM-DD HH:MM>`

## 7. Returns (append-only)

- `RETURNED to router, <YYYY-MM-DD HH:MM> — <trigger (a)–(d)>; <flag ID> — <reason>` → <new version v<n>, outcome>
```

---

## Flag codes

| Code | Raised when |
|---|---|
| `RT-DRAFT` | Routed on a Draft diagnosis, with the owner's acceptance (SKILL R1, "Enough to route"). |
| `RT-CROSS` | The affected actor (S1) is on one side and the root cause actor (S2) on the other (SKILL §4.2 row 4). |
| `RT-TWO-SIDED` | Fixing the root cause needs action on both sides. |
| `RT-UNTESTED` | A signal that decides the side rests on an untested belief `[U#]`; names the belief. |
| `RT-ACTOR` | A §2 actor is not a canonical Customer, CSP, Admin or Technician. |
| `RT-NO-SURFACE` | The root cause sits in no app; neither builder may be the right tool. |
| `RT-STANCE` | The owner holds a position against a critic PUSHBACK item; their reason is recorded. |
| `RT-TERM` | Raised at R3 step 1: the live terminology the diagnosis used differs in version from the repo's `context/` terminology at the commit this run reads. The builder reads the repo's files at that commit; the difference is noted, never resolved here. |
