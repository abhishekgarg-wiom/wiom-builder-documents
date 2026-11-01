# JTBD_PROOF_<X>.md — output format

The file customer-jtbd-proof writes into the run directory, once per concept (`<X>` = `A` or `B`). Keep it under ~12 KB; long evidence goes to `STAGE0_EVIDENCE.md` as E-blocks, cited by E-ID. `proofcheck.py` parses the headings and tables below by their exact text, so keep them as written. The format is identical in the CSP builder; the worked examples below come from a CSP-side case and are illustrative only.

## Contents

1. Header
2. §0 Proof receipt
3. §1 The system today
4. §2 Systems paradigm
5. §3 Proof per JTBD
6. §4 The system with the concept
7. §5 Stress tests
8. §6 Verdict and carry-forward
9. Closed lists (evidence classes, results, verdicts)

---

## Header

```
# JTBD Proof — <problem-slug> · Concept <X> — <concept name as in its header>

Proves:     SOLUTION_CONCEPT_<X>.md · <the concept's Status value, exactly>
Built on:   DIAGNOSIS.md v<n>, CONFIRMED <YYYY-MM-DD>
Persona:    PERSONA_BRIEF.md <date -r PERSONA_BRIEF.md "+%F %H:%M">
Written:    <YYYY-MM-DD HH:MM>
proofcheck: PASS <YYYY-MM-DD HH:MM>     ← `pending` until proofcheck.py has passed
```

The `Proves:` value after `·` must equal the concept's `Status:` value (whitespace aside). A new concept revision makes the proof stale (`JP-STALE`).

## §0 Proof receipt

The audit view: a reader should know in ten seconds what is proven, on what, and where it is weakest. Everything here is derived from §2–§6; nothing new is said.

```
## §0 Proof receipt

| JTBD | Verdict | Conditions failing today | Links on assumption | Weakest link |
|---|---|---|---|---|
| J-F | PROVEN ON ASSUMPTIONS | 1 of 2 | 1 | MT-F.1 Response — ASSUMPTION |
| J-E | PROVEN | 1 of 2 | 0 | — |
| J-S | N/A — diagnosis: no social job (D5.3) | — | — | — |

- **Systems paradigm:** SP-4 Close the feedback loop — shown by D1.2, RC-A.3
- **Enters at:** #6 information flows (#8 balancing loops) · loop move: restores B1
- **Push or pull:** pull (S-4)
- **Manual effort:** removed (S-5)
- **Overall:** PROVEN ON ASSUMPTIONS
- **Weakest link:** MT-F.1 — "the CSP calls the customer the same day" rests on ASSUMPTION; validated by the pilot read (proof §6, carried into concept §9)
```

## §1 The system today

Only the parts the root-cause ladders touch. Cite every element.

```
## §1 The system today

### 1.1 System elements
| Element | Kind | What it is here | Rests on |
|---|---|---|---|
| Waiting bookings | stock | bookings accepted but not yet called | D1.1 · E-2 |
| "Booking is waiting" signal | information | reaches ops, never the CSP | RC-A.2 · E-4 |
```

*Kind* is one of: `actor` · `stock` · `flow` · `information` · `rule` · `goal` · `delay`.

**1.2 Causal-loop chart (as-is)** — a Mermaid `flowchart`, ~15 nodes at most:

```mermaid
flowchart LR
  W[Waiting bookings] -->|+| D[Customer doubt]
  D -->|+| C[Cancellations]
  C -->|−| W
  S[/CSP never told a booking waits — RC-A.2/] -.->|missing link| A[CSP calls customer]
  A -->|−| W
  B1((B1 · calls keep the queue short))
  classDef fail fill:#fde2e2,stroke:#c0392b;
  class S fail;
```

- An edge labelled `|+|` moves its target the same way; `|−|` the opposite way. Use the pipe form for edge labels; it renders everywhere.
- Name each loop in a circle node: `B1` (balancing) or `R1` (reinforcing), with what it does in four to six words.
- The broken or missing link is a failure node `[/ … /]` with its `RC-` ID, `class fail`.
- Nodes are things in the system — a stock, an actor's action, a signal, a rule — never a screen, component or string (concept-format §5).

**1.3 Manual-effort locator** — "the one that governs the rest" in `10-Wiom-Systems-Thinking.md`:

```
### 1.3 Manual-effort locator
- Who absorbs the difference by hand today: <actor> — <what they keep doing> (<D-IDs / E-IDs>)
```
or `- none found — <what was checked>`.

## §2 Systems paradigm

```
## §2 Systems paradigm

| Failure signature (10-Wiom-Systems-Thinking §2 row) | Code | Shown by | Mechanism it explains |
|---|---|---|---|
| "Someone acts against their own interest, or nobody reacts to something plainly visible in the data" | SP-4 | D1.2, D2.3, RC-A.3 | the CSP cannot see the queue they are paid to clear |

- **Concept enters at:** "#6 information flows (#8)" — SOLUTION_CONCEPT_<X>.md §L, leverage-point cell, quoted
- **Loop move:** restores B1
- **Match:** MATCH
  (or: MISMATCH — <why the concept still reaches the cause, with E-IDs>)

| Point | Its "Fails when" (10-Wiom-Systems-Thinking §4) | Holds here? | Evidence |
|---|---|---|---|
| #6 information flows | §4 Information flows, "Fails when" | no — the signal does not reach the CSP today | E-4 (code-truth) |
| #8 balancing loops | §4 Balancing loops, "Fails when" | no — the loop is missing a signal, not removed | E-4 |
```

- One row in the first table, or two when both fit (§2 of the file: "say which mechanism each one explains"). Codes: customer-jtbd-proof §3.
- **Loop move** is one of: `adds` · `restores` · `strengthens` · `speeds` · `slows` · `re-aims` · `none — direct fix`, followed by the loop name from §1.2 (`restores B1`).
- At most three points named across §2 (`10-Wiom-Systems-Thinking.md` §7 rule 2), written `#<n> <name>` as its §4 names them.
- Every named point gets a "Fails when" row. **Holds here? = yes** means that point's "Fails when" condition is true here, so the lever would not work as named: Match must then be MISMATCH, with the E-IDs that show why the concept still reaches the cause — or the JTBDs that rest on it are NOT PROVEN.

## §3 Proof per JTBD

One subsection per row of DIAGNOSIS §S2, in its order: `### J-F · Functional`, `### J-E · Emotional`, `### J-S · Social`. A type the diagnosis marks as not applying gets its heading and one line: `N/A — <the diagnosis's reason, with its ID>`.

```
### J-F · Functional

> "<the JTBD statement, verbatim from DIAGNOSIS §S2>"

**Done when:** <what the user would notice once the job is done — from "so I can" and the §S3 metric; no feature>

| MT | Must be true | Today | Change | Response | Outcome | Falsifier | Sensor |
|---|---|---|---|---|---|---|---|
| MT-F.1 | situation: the CSP knows a booking is waiting before the customer chases | fails — RC-A.2 (D3.2 · DATA) | CE-1 · restores B1 at #6 · EXISTS E-4 | CSP calls the customer the same day · ASSUMPTION | action | waiting time unchanged for told CSPs | share of bookings called within 2 h · daily · ops dashboard |
| MT-F.2 | benefit: … | holds — D1.4 (SAW) | — | — | benefit | — | — |

**Verdict:** PROVEN ON ASSUMPTIONS — MT-F.1 Response rests on ASSUMPTION (§6, carried into concept §9)
```

- **MT IDs** are `MT-<F|E|S>.<n>`, numbered in the order written.
- **Must be true** starts with the JTBD part it serves — `situation:`, `action:` or `benefit:` — then the condition, with no concept element, channel or surface in it (JP3).
- **Today** starts with `holds` or `fails`, then the diagnosis ID that shows it and its evidence class.
- **Change** = `<CE-n> · <loop move> at <#point> · <class> <ref>`. Class: `EXISTS` (E-ID or workflow-inventory slug) · `NEW` (to be built; cite its concept §K K4 row) · `ASSUMPTION`.
- **Response** = `<who does what differently> · <class> <ref>`. Class: `SAW` · `DATA` · `REPORTED` · `PERSONA` (a brief line tagged [SOURCE], cited `§6.1`) · `BELIEF` · `ASSUMPTION`.
- **Outcome** = the JTBD part made true: `situation` · `action` · `benefit`.
- **Falsifier** — what we would see if this link is wrong. **Sensor** — the leading signal, how often it can be read, and who reads it.
- A row that **holds today** may write `—` in Change, Response, Falsifier and Sensor. A row that **fails today** fills every cell. Its Sensor may read `none — JP-NO-SENSOR-<MT>` when no signal can be read today; that caps the verdict at PROVEN ON ASSUMPTIONS (customer-jtbd-proof §5) and the flag goes in §6's table.
- **Verdict** line: `PROVEN` · `PROVEN ON ASSUMPTIONS` · `NOT PROVEN`, then the reason in one line (customer-jtbd-proof §5).

## §4 The system with the concept

```
## §4 The system with the concept
```

The §1.2 chart again, with the concept in place: the failure node replaced by the link the concept supplies, labelled with its `CE-` ID and `class fix` (concept-format §5's `classDef fix`). Same nodes otherwise, so a reader can see exactly what changed.

## §5 Stress tests

```
## §5 Stress tests

| Test | Question | Result | Detail |
|---|---|---|---|
| S-1 Persona moment | Read every Response from inside PERSONA_BRIEF §2: does any need what §4 or §7 rule out? | PASS | MT-F.1 needs one call; §7.2 allows it |
| S-2 Nobody acts · offline · a step fails | Does the loop still close when the actor does nothing, is offline, or a step fails (concept §4)? | ANSWERED | CE-3 re-routes after 2 h (concept §4, Wiom ops) |
| S-3 JTBD conflict | Does a link serving one JTBD break another? | PASS | — |
| S-4 Push or pull | Would this be needed if the product were right? Does it generate signal or suppress it? If it stopped tomorrow, would behaviour change? (10-Wiom-Systems-Thinking §6) | PASS | pull: the signal is part of the booking, not a campaign |
| S-5 Effort moved or removed | After the concept, who absorbs §1.3's effort? | PASS | removed: ops no longer call CSPs |
| S-6 Objective guard | Does the outcome claimed here match concept §L's objective cell — no local gain against the governing objective? | PASS | §L A: objective serves |
| S-7 Delay | From the concept acting to the user seeing the result: shorter than the moment (PERSONA_BRIEF §2)? | PASS | same day vs a 2-day wait |
```

Every row S-1 to S-7, in order. **Result**: `PASS` · `ANSWERED` (it breaks a link, and the concept answers it — cite where) · `FAIL` (open: the JTBDs whose links it breaks are NOT PROVEN, and a `JP-` flag is raised) · `N/A — <reason>`. **S-4 and S-5 are advisory** (customer-jtbd-proof §3): a FAIL there writes its flag — `JP-PUSH` or `JP-EFFORT-MOVED` — in the Detail cell and in §6, and decides no verdict.

## §6 Verdict and carry-forward

```
## §6 Verdict and carry-forward

| JTBD | Verdict | Reason |
|---|---|---|
| J-F | PROVEN ON ASSUMPTIONS | MT-F.1 Response on ASSUMPTION |

**Overall:** PROVEN ON ASSUMPTIONS

- **Assumptions to carry into concept §9:** MT-F.1 Response — <validation route>
- **Sensors to carry into concept §8 / §12:** MT-F.1 — share called within 2 h → customer-measurement-agent
- **proofcheck warnings:** <copied from the last run, or "none">

| Flag | Summary | Owner | State |
|---|---|---|---|
```

The operator, not this lane, writes the carried assumptions and sensors into the concept, word for word, as a **record-only revision** (`two-concepts.md` §3): the proof stays current and is not re-run for it.

## Closed lists

| List | Values |
|---|---|
| System element kinds | actor · stock · flow · information · rule · goal · delay |
| Paradigm codes | SP-0 … SP-7 (customer-jtbd-proof §3) |
| Loop moves | adds · restores · strengthens · speeds · slows · re-aims · none — direct fix |
| Today | holds · fails |
| Change evidence | EXISTS · NEW · ASSUMPTION |
| Response evidence | SAW · DATA · REPORTED · PERSONA · BELIEF · ASSUMPTION |
| Outcome | situation · action · benefit |
| Stress-test results | PASS · ANSWERED · FAIL · N/A |
| Verdicts | PROVEN · PROVEN ON ASSUMPTIONS · NOT PROVEN (· N/A for a job the diagnosis excludes) |
