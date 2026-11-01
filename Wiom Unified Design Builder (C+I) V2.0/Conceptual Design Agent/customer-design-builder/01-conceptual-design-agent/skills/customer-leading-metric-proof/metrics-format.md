# LEADING_METRICS_<X>.md — output format

The file customer-leading-metric-proof writes into the run directory, once per concept (`<X>` = `A` or `B`). Keep it under ~8 KB. `metriccheck.py` parses the headings, field names and tables below by their exact text, so keep them as written. The format is identical in the CSP builder; the examples come from a CSP-side case and are illustrative only. On customer runs, expect `Source: not instrumented` and a milestone-spine lagging metric (First Recharge or recharge continuity), never booking or installation.

## Contents

1. Header
2. §0 Receipt
3. §1 The lagging metric
4. §2 Candidates considered
5. §3 Leading metrics
6. §4 Stress tests
7. §5 Hand-off
8. Closed lists

---

## Header

```
# Leading Metrics — <problem-slug> · Concept <X> — <concept name as in its header>

For:         SOLUTION_CONCEPT_<X>.md · <the concept's Status value, exactly>
Proof:       JTBD_PROOF_<X>.md · <the proof's Proves value after "·", exactly>
Written:     <YYYY-MM-DD HH:MM>
metriccheck: PASS <YYYY-MM-DD HH:MM>     ← `pending` until metriccheck.py has passed
```

## §0 Receipt

```
## §0 Receipt

| LM | Metric | Role | Reads | Direction | Baseline | Verdict | First read |
|---|---|---|---|---|---|---|---|
| LM-1 | Share of new bookings called within 2 h | primary | MT-F.1 | ↑ | 31% (E-6) | EXPECTED TO MOVE | day 7 |
| LM-2 | Chase calls per 100 bookings | secondary | MT-E.1 | ↓ | UNKNOWN | EXPECTED TO MOVE | day 14 |

- **Lagging metric:** `booking_to_install_7d` — share of bookings installed within 7 days (DIAGNOSIS §S3)
- **Concept's leading-metric verdict:** EXPECTED TO MOVE
```

The concept's verdict is the primary metric's verdict.

## §1 The lagging metric

Quoted from DIAGNOSIS §S3 — never renamed.

```
## §1 The lagging metric

- **Identifier:** `booking_to_install_7d`
- **Baseline:** 58% (E-2, Aug 2026, all new bookings) · **Benchmark chosen:** top quartile of past Wiom, 71% (D5.6) · **Target:** 70%
- **Guardrails (D6.5):** cancellations within 24 h must not rise
```

The identifier in backticks must appear in `DIAGNOSIS.md`.

## §2 Candidates considered

```
## §2 Candidates considered

| Candidate | From | Kept? | Why |
|---|---|---|---|
| Share called within 2 h | proof MT-F.1 Sensor | kept — LM-1 | on the J-F chain; user-side behaviour |
| Chase calls per 100 bookings | proof MT-E.1 Sensor | kept — LM-2 | on the J-E chain |
| Reminder pushes sent | D1.2 | dropped | M-1: counts what Wiom did |
```

## §3 Leading metrics

One subsection per kept metric, `### LM-<n> · <name>`, each with a definition table and a movement table, then its verdict.

```
### LM-1 · Share of new bookings called within 2 h

| Field | Value |
|---|---|
| Role | primary |
| Reads | MT-F.1 (J-F) |
| Numerator | new bookings whose CSP placed a call to the customer within 2 h of acceptance |
| Denominator | new bookings accepted in the window |
| Cohort | pilot CSPs (K7); holdout = the rest |
| Window | rolling 7 days |
| Unit | % |
| Good direction | ↑ |
| Source | not instrumented (workflow-inventory: call events not logged) |
| Baseline | 31% · E-6 (ops call log sample, 120 bookings, Aug 2026) |
| Expected change | ↑ direction only |
| First read | day 7 after launch, then weekly |
| Attribution | pilot vs holdout (K7); confounders: festival weeks, a CSP-mix shift (E3) |
| Counter-metric | cancellations within 24 h (D6.5 guardrail) |
| Falsifier | by day 21, pilot not above holdout → MT-F.1 Response is wrong |
| Lagging check | LM-1 up but booking_to_install_7d flat by day 45 → the call does not lead to an install visit (MT-F.2) |

| Link | Claim | Cites | Evidence |
|---|---|---|---|
| Change | the CSP sees each waiting booking | CE-1 · MT-F.1 | EXISTS E-4 |
| Response | the CSP calls the same day | MT-F.1 | ASSUMPTION |
| Metric | a same-day call is counted in the numerator | LM-1 definition | BY-CONSTRUCTION |
| Lag | a call within 2 h is needed for a visit inside 7 days | J-F · MT-F.2 | DATA E-7 |

**Verdict:** EXPECTED TO MOVE — the Response link rests on ASSUMPTION (pilot read, §5)
```

- **Role**: `primary` (exactly one, reading a J-F link) or `secondary` (at most two).
- **Reads**: the `MT-` ID(s) this metric reads, and the JTBD.
- **Good direction**: `↑` or `↓`. **Expected change** starts with the same arrow, then `direction only`, or a size **with** its reference (an E-ID or the D5.5 benchmark).
- **Source**: `canonical <identifier>` · `reported <identifier>` · `not instrumented (<why>)`.
- **Baseline**: `<value> · <E-ID or source> (<cohort, window>)`, or `UNKNOWN — <how to get it> · by <date>`.
- The movement table has exactly four rows — Change, Response, Metric, Lag — each with an evidence class from the closed lists.
- **Verdict** line: `WILL MOVE` · `EXPECTED TO MOVE` · `CANNOT SHOW`, then the reason in one line.

## §4 Stress tests

```
## §4 Stress tests

| LM | M-1 | M-2 | M-3 | M-4 | M-5 | M-6 | M-7 | M-8 |
|---|---|---|---|---|---|---|---|---|
| LM-1 | PASS | PASS | ANSWERED — cohort fixed to pilot CSPs | PASS | ANSWERED — counter-metric | PASS | ANSWERED — Lag row, E-7 | N/A — no comprehension claim |
```

One row per kept metric. Each cell starts with `PASS` · `ANSWERED` · `FAIL` · `N/A`; ANSWERED and N/A give their reason.

## §5 Hand-off

```
## §5 Hand-off

- **To concept §8 (leading signal):** LM-1, first read day 7, counter-metric cancellations within 24 h
- **To concept §12 (customer-measurement-agent):** LM-1 not instrumented — needs the call placed after acceptance
- **Assumptions to carry into concept §9:** LM-1 Response — validated by the day-21 pilot read

| Flag | Summary | Owner | State |
|---|---|---|---|
| LM-UNINSTRUMENTED-1 | call events not logged | customer-measurement-agent | OPEN |
```

## Closed lists

| List | Values |
|---|---|
| Role | primary · secondary |
| Good direction | ↑ · ↓ |
| Source | canonical · reported · not instrumented |
| Change evidence | EXISTS · NEW · ASSUMPTION |
| Response evidence | SAW · DATA · REPORTED · PERSONA · BELIEF · ASSUMPTION |
| Metric and Lag evidence | DATA · ANALOGUE · BY-CONSTRUCTION · REPORTED · ASSUMPTION |
| Stress-test results | PASS · ANSWERED · FAIL · N/A |
| Verdicts | WILL MOVE · EXPECTED TO MOVE · CANNOT SHOW |
