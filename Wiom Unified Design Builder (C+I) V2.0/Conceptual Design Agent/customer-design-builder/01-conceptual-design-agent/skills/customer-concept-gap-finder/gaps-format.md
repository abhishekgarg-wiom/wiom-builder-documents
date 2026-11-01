# CONCEPT_GAPS_<X>.md — output format

The file customer-concept-gap-finder writes into the run directory, once per concept (`<X>` = `A` or `B`). Keep it under ~10 KB. `gapcheck.py` parses the headings and tables below by their exact text, so keep them as written. The format is identical in the CSP builder; the worked examples below come from a CSP-side case and are illustrative only.

## Contents

1. Header
2. §0 Highlights
3. §1 Coverage map
4. §2 Gaps
5. §3 Classes checked
6. §4 History
7. Closed lists

---

## Header

```
# Concept Gaps — <problem-slug> · Concept <X> — <concept name as in its header>

Scans:      SOLUTION_CONCEPT_<X>.md · <the concept's Status value, exactly>
Proof:      JTBD_PROOF_<X>.md · <the proof's Proves value after "·", exactly>
Scanned:    <YYYY-MM-DD HH:MM> · independent subagent
gapcheck:   PASS <YYYY-MM-DD HH:MM>     ← `pending` until gapcheck.py has passed
```

`Scanned:` ends with `independent subagent` or `IN-SESSION — not independent` (customer-concept-gap-finder §1). Both stamps must equal the current concept Status; a newer concept or proof makes the report stale (`CG-STALE`).

## §0 Highlights

What the decider sees first, on the board and in the Gate C turn. Plain words; one line per gap; open CRITICAL and MAJOR only.

```
## §0 Highlights

**Verdict:** NEEDS DECISIONS — 0 CRITICAL · 2 MAJOR · 1 MINOR

- 🟠 **CG-A2** MAJOR — the technician hand-off has no next actor when the CSP is unreachable
- 🟠 **CG-A4** MAJOR — whether CSPs act on the new signal rests on a belief nobody has tested
```

**Verdict** follows from the open gaps:

| Verdict | When |
|---|---|
| `BLOCKS GATE C` | any CRITICAL gap is OPEN |
| `NEEDS DECISIONS` | no open CRITICAL; any MAJOR gap is OPEN |
| `CLEAR` | no open CRITICAL or MAJOR gap |

Then the counts of OPEN gaps by severity. With no open CRITICAL or MAJOR, write the verdict line and `- No CRITICAL or MAJOR gaps found.`

## §1 Coverage map

Built from the diagnosis and the persona **before** the concept is read for answers (customer-concept-gap-finder CG4). One row per thing the concept owes.

```
## §1 Coverage map

| Owed | Item | Covered by | Status | Gap |
|---|---|---|---|---|
| J-F situation | "When I accept a booking late in the evening" | MT-F.1 · CE-1 | ✅ | — |
| J-F action | "I want to tell the customer when I'll come" | MT-F.2 · CE-2 | ⚠️ | CG-A4 |
| RC-A.3 | CSP not told a booking is waiting | CE-1 · MT-F.1 | ✅ | — |
| Actor: Technician | named in D3.4 | absent | ❌ | CG-A2 |
| Hand-off: CSP → Technician | D2.2 | §4 Technician step 1 | ✅ | — |
| PERSONA §5.2 | "fear of looking unreliable in front of the customer" | CE-3 | ✅ | — |
| PERSONA §7.1 | will not call support | — | ❌ | CG-A5 |
| Guardrail 1 | D6.5: cancellations must not rise | §8 guardrail · S-6 | ✅ | — |
```

- **Owed** is one of: `J-<F|E|S> situation|action|benefit` · `RC-<…>` (every final ladder ID, and every lower-ranked segment's `RC-<seg>`) · `Actor: <canonical name>` · `Hand-off: <actor> → <actor>` · `PERSONA §5.<n>` · `PERSONA §7.<n>` · `Guardrail <n>`.
- **Item** quotes or names the source briefly. **Covered by** names the proof link, `CE-` ID or concept section, or `absent`.
- **Status**: `✅` covered on evidence · `⚠️` thin (only on an ASSUMPTION/BELIEF link, or prose with no `CE-`) · `❌` gap. A `❌` row names its gap ID; a `⚠️` row names one when the thinness is itself a gap.

## §2 Gaps

```
## §2 Gaps

| ID | Class | Severity | Where | What the page says | Why it matters | Closes when | Authority | State |
|---|---|---|---|---|---|---|---|---|
| CG-A2 | CG-ACTOR | MAJOR | §4 Technician; RC-A.3 | absent | the job stalls when the CSP is out of reach, and nobody owns the next step | every hand-off in §4 names who acts next when the previous actor does not | concept-format §4 | OPEN |
```

- **ID** `CG-<X><n>`; numbers are never reused. A gap carried from an earlier scan keeps its ID.
- **Class** from customer-concept-gap-finder §4; **Severity** from its §5.
- **Where** — the concept section, `CE-`, JTBD, proof link (`MT-F.2`) or coverage row.
- **What the page says** — a short quote, or `absent`.
- **Why it matters** — one line, the consequence for a user or for the system.
- **Closes when** — a testable condition, never a design (CG1).
- **Authority** — from the class's row in customer-concept-gap-finder §4.
- **State** — `OPEN` · `ACCEPTED — DX-STANCE-CG-<id>, <YYYY-MM-DD HH:MM>` (or `DX-STANCE-JP-<E|S>` for a CG-JTBD gap on that job). ACCEPTED is written only when the concept's §9 or §G already records that stance — the decider accepts in the concept, before the Gate C question, never in this report. MAJOR or MINOR only: a CRITICAL gap cannot be accepted, only closed. A gap accepted after this scan stays OPEN here; `gapcheck.py` reads the stance from the concept for Gate C readiness.

## §3 Classes checked

```
## §3 Classes checked

| Class | Result | Note |
|---|---|---|
| CG-JTBD | NONE | 3 JTBDs, 7 parts checked |
| CG-ACTOR | FOUND 1 | CG-A2 |
| CG-REVERSE | N/A — live-change is false in the concept header | — |
```

Every class in customer-concept-gap-finder §4, in its order. **Result**: `FOUND <n>` (equal to its rows in §2) · `NONE` · `N/A — <reason>`.

## §4 History

```
## §4 History

| ID | First found | Severity then | Fate | Evidence |
|---|---|---|---|---|
| CG-A1 | 2026-10-26 14:02 (DRAFT v1.r2) | CRITICAL | CLOSED in DRAFT v1.r3 | SOLUTION_CONCEPT_A.md §4 Technician step 2 |
```

Every gap from earlier scans of this concept, with its fate: `CLOSED in <version>` · `still OPEN — see §2` · `ACCEPTED — DX-STANCE-CG-<id>`. On the first scan: `First scan — no history.`

## Closed lists

| List | Values |
|---|---|
| Classes | CG-JTBD · CG-CAUSE · CG-PARADIGM · CG-LOOP · CG-ACTOR · CG-PERSONA · CG-EVIDENCE · CG-OWNER · CG-MEASURE · CG-SIDE-EFFECT · CG-REVERSE · CG-CONSISTENCY · CG-SCOPE |
| Severities | CRITICAL · MAJOR · MINOR |
| States | OPEN · ACCEPTED |
| Coverage status | ✅ · ⚠️ · ❌ |
| Verdicts | BLOCKS GATE C · NEEDS DECISIONS · CLEAR |
| Class results | FOUND <n> · NONE · N/A — <reason> |
