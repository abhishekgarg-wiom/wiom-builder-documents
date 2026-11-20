---
name: customer-leading-metric-proof
description: >-
  The LEADING-METRIC lane of the Customer Conceptual Design Agent (Wiom Customer Design Builder V1.0) — derives the leading metrics for one customer-app solution concept from the confirmed problem (DIAGNOSIS) and the concept's JTBD proof, and proves, metric by metric, that the concept will move each one in the right direction before the lagging impact metric moves, anchored to the customer milestone spine — as LEADING_METRICS_<A|B>.md. Defines what to read and why it moves; never event names, dashboards or stop-lines. Use at C3 once per concept after its JTBD proof, whenever a concept changes, or when asked for leading metrics or proof that a metric will move. Trigger on: leading metric, leading indicator, early signal, will this metric move, prove the metric improves, lagging metric, north star, metriccheck.
---

# Customer Leading Metric Proof — what moves first, and why it will move

Status: **DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-26). Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root. The customer builder's copy of the CSP builder's `leading-metric-proof`, adapted to this builder's paths, funnel canon and belief lens; the method, the stress tests and `metriccheck.py` are identical in both builders. Flags: `LM-` (proposed prefix; see §8).

Applying this skill puts you in the **customer-leading-metric-proof lane** (Lane Map in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`). For one concept, you choose the few numbers that will show — within days or weeks, long before the impact metric does — whether the concept is working, and you prove that the concept will move each of them the right way. You define and prove; you never change the concept, and you never design the instrument (customer-measurement-agent does that after Gate C).

## 1. What a leading metric is here

The **lagging metric** is the impact metric the decider confirmed at Gate D (DIAGNOSIS §S3, bank D5.4): the outcome the user gets, read late. A **leading metric** is a number that:

1. **moves early** — readable within days or weeks of the concept going live, before the lagging metric can move;
2. **sits on the proved chain** — it reads a must-be-true condition or a Response link of the concept's `JTBD_PROOF_<X>.md` (an `MT-` ID), so if it does not move, a named link is broken;
3. **counts what the user does or gets** — never what Wiom did (pushes sent, screens shown, tickets closed by us); that is bank D5.4's own push-back test;
4. **is defined exactly** — numerator, denominator, cohort, window, unit, the direction that is good, and its source, named by its exact identifier (`15-Wiom-Evidence-Principles-WIP.md` §4 rule 1);
5. **is hard to move without the outcome moving** — and comes paired with a counter-metric that would show it being gamed;
6. **sits on the customer milestone spine** (Customer Adoption Doctrine §4: model understood → … → First Recharge → recharge continuity). **First Recharge is the acquisition event** (Doctrine 8, LOCKED): a leading metric never counts a booking or an installation as success, and never a number that rises by pressing the customer (the doctrine's no-pressure list).

Pick **one primary** leading metric on the functional JTBD's chain and at most **two secondary** ones (other JTBDs or other links). Three is the ceiling: more numbers dilute attention without adding proof.

## 2. When, where, from what

- **When:** C3, once per concept, after its JTBD proof passes and before the gap scan, which reads this file (customer-conceptual-design-agent C3; `two-concepts.md` §5 step 5). Re-run whenever the concept's Status or the proof's stamp changes; a stale file is `LM-STALE` and never shown as current.
- **Output:** `design-runs/<problem-slug>/LEADING_METRICS_<X>.md`. Format: [`metrics-format.md`](metrics-format.md). Before rewriting, move the old file to `LEADING_METRICS_<X>.<YYYYMMDD-HHMM>.md`.
- **Reads, in full:**
  - confirmed `DIAGNOSIS.md` — §S3 (the impact metric, its baseline, the three benchmarks, the chosen one), D5.4–D5.6, D6.5 guardrails, D1 symptoms (often the first numbers anyone saw), §U;
  - `SOLUTION_CONCEPT_<X>.md` — §4, §6 (`CE-` IDs), §8 (success), §9, §K K7 (pilot and switch-off);
  - `JTBD_PROOF_<X>.md` — every chain row; its **Sensor** column is the first candidate list;
  - `STAGE0_EVIDENCE.md` — E-blocks with past values, cohorts, customer-insight-agent and customer-code-truth-agent findings;
  - `00-shared/rulebook/org-context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` — E1–E8 and §4 (the binding section);
  - `00-shared/rulebook/org-context/01-solution-context/10-Wiom-Systems-Thinking.md` §6 (push to pull, read the slope not the height, silence is data);
  - `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` — §4's stage success metrics, Doctrine 8, §5 (no assumed psychological progress), the no-pressure list;
  - `00-shared/skills/wiom-customer-ux/workflow-inventory.md` and `workflow-funnel-doctrine.md` §5 — expect "uninstrumented": the customer app has shipped no analytics on the last code-verified read (FN-05), so most customer leading metrics are `not instrumented` and become customer-measurement-agent needs;
  - `99-reference/evidence/data-notes/wiom-funnel-denominators.md` and `wiom-prebooking-chat-data-gotchas.md` — the known denominator and period-comparison traps, before any baseline.

## 3. Building it — in this order

1. **Quote the lagging metric** (file §1): DIAGNOSIS §S3's metric by its exact identifier, its baseline, the chosen benchmark and target, and the D6.5 guardrails. Never rename it to read better (E6, §4 rule 1).
2. **List the candidates** (file §2): every Sensor in the proof, plus any D1 symptom that is a rate on the chain. Drop a candidate that fails M-1 (activity, not outcome) or has no `MT-` link, and say which test dropped it.
3. **Define each kept metric** (file §3): numerator, denominator, cohort, window, unit, good direction (↑ or ↓), source (`canonical` system of record · `reported` scorecard · `not instrumented`), baseline (value · source · cohort · window, or `UNKNOWN — <how to get it> · <by when>`).
4. **Prove it will move** — the movement chain, reusing the proof's links, each cited:
   - **Change** — the `CE-` element and what it changes (proof's Change cell, by `MT-` ID);
   - **Response** — who does what differently (proof's Response cell); where it rests on what the customer believes, cite the concept's §L **Belief effect** cell — a belief that holds only on the happy path is not evidence (`SD-BELIEF`);
   - **Metric** — why that response moves this number, in this direction;
   - **Lag** — why this number moving is needed for the lagging metric to move (the condition it reads is a must-be-true for the job), and the expected delay between the two.
   Then the evidence that the metric responds to this kind of change: `DATA` (a past Wiom movement of this metric when a similar lever moved — E-ID), `ANALOGUE` (a comparable Wiom change or a D5.5 benchmark), `BY-CONSTRUCTION` (the concept changes the number directly — allowed only with a counter-metric that shows the outcome moved too), `REPORTED`, or `ASSUMPTION`.
5. **Size the change honestly.** Direction is required. A size is written only when evidence or the D5.5 benchmark grounds it, with its reference; otherwise write `direction only`. Never reconstruct a figure (`15-Wiom-Evidence-Principles-WIP.md` §4 rule 3; `10-Wiom-Systems-Thinking.md` §7 rule 5). Per-1k chat metrics need the app-open denominator for their exact window, supplied externally (data-notes) — never derived from the chat extract.
6. **Make it readable and attributable.** When it can first be read and how often; whether it is instrumented today (inventory, code-truth) — if not, the instrument is a customer-measurement-agent hand-off via concept §12; how the concept's effect is separated from everything else (a pilot cohort against a holdout per K7, or a comparison group), and the known confounders.
7. **Pair a counter-metric** with each leading metric: the D6.5 guardrail it could hurt, or the number that would show it moving without the outcome (a gaming check).
8. **Write the falsifier and the lagging check.** Falsifier: what reading, by when, would show the chain is broken at which `MT-` link. Lagging check: if the leading metric improves but the lagging metric does not by its read date, which link is wrong.
9. **Stress-test** each metric, M-1 to M-8 (file §4), and give its **verdict** (§4 below).
10. **Hand off** (file §5): the primary leading metric, its read date and counter-metric go to concept §8's leading signal; every uninstrumented metric goes to concept §12 as a customer-measurement-agent need — and the assumptions it rests on go to concept §9 — the operator writes those, as a record-only revision (`two-concepts.md` §3).
11. **Run `metriccheck.py`** (§6). Show nothing that fails.

## 4. Verdicts

Per leading metric:

| Verdict | When |
|---|---|
| **WILL MOVE** | It reads an `MT-` link of a JTBD the proof does not mark NOT PROVEN; the movement chain's links rest on evidence (`DATA`, `ANALOGUE`, `REPORTED`, or `BY-CONSTRUCTION` with its counter-metric); the baseline is known; it is instrumented or the instrument is a named customer-measurement-agent need; no stress test fails unanswered |
| **EXPECTED TO MOVE** | As WILL MOVE, except a link rests on `ASSUMPTION` (listed in file §5 with its validation route — usually the pilot read), or the baseline is `UNKNOWN` with a plan and a date |
| **CANNOT SHOW** | No `MT-` link; or the definition is incomplete; or it fails M-1 (activity); or the evidence points the other way; or a stress test fails unanswered |

**The concept's leading-metric verdict** is its primary metric's verdict. A primary metric that is CANNOT SHOW means the concept would ship with no early read on its main job: the decider sees that before Gate C, and the concept is offered only if they accept it in their own words, recorded as `DX-STANCE-LM-F` in concept §9 and §G (`two-concepts.md` §4 C-7).

## 5. Stress tests

| Test | Question | Source |
|---|---|---|
| M-1 Activity, not outcome | Does it count what Wiom did rather than what the customer did or got — or count a booking or installation as success instead of the milestone the doctrine names? A FAIL drops the metric | bank D5.4 *Push back when*; adoption Doctrine 8 |
| M-2 The denominator | Is the denominator stated and fixed? Could it move on its own and fake an improvement? | evidence E2 |
| M-3 Mix | Could a change in who is in the cohort move it with nobody behaving differently? | evidence E3 |
| M-4 Silence | Could it improve because reporting broke, or because the people it counts left? | evidence E4; systems-thinking §6 |
| M-5 Push, or gaming | Can someone move it by pushing, without the outcome moving? Does the counter-metric catch that? | systems-thinking §6 |
| M-6 Lead time | Does it move inside its read window, before the lagging metric? | this skill §1 |
| M-7 Lagging link | Is there evidence or a proved link that its movement leads to the lagging metric, not just alongside it? | evidence §4 rule 4 |
| M-8 Behaviour, not claims about the mind | Does any comprehension or belief it claims rest on behaviour (a Samajh gate, verified behaviourally per Journey Architecture stage 4), not on views, taps, quiz completion or time on screen? | adoption doctrine §5; customer-measurement-agent R4 |

Results: `PASS` · `ANSWERED` (cite where) · `FAIL` · `N/A — <reason>`.

## 6. Mechanical check — `metriccheck.py`

```
python3 01-conceptual-design-agent/skills/customer-leading-metric-proof/metriccheck.py design-runs/<problem-slug> <A|B>
```

It reads `LEADING_METRICS_<X>.md`, `SOLUTION_CONCEPT_<X>.md`, `JTBD_PROOF_<X>.md` and `DIAGNOSIS.md`, and fails when: a stamp is behind (record-only revisions excepted); a section is missing; the lagging metric is not quoted from DIAGNOSIS; there is not exactly one primary or more than three leading metrics; a definition field is empty or the direction is not ↑/↓; a cited `MT-` or `CE-` ID does not exist; an evidence class is outside the closed list; a size is given with no reference; a metric has no counter-metric, falsifier or read date; a stress test is missing or unknown; a verdict breaks §4 (an M-1 FAIL, a missing `MT-` link or an unexplained FAIL must be CANNOT SHOW; an `ASSUMPTION` or `UNKNOWN` baseline cannot be WILL MOVE); the primary metric does not read a J-F link; the receipt disagrees. Record the result in the header: `metriccheck: pending` while drafting, `metriccheck: PASS <ts>` once it passes.

## 7. When a metric cannot be shown

- **The concept changes, not the metric.** Never swap in an easier number, widen a window or redefine a denominator to reach WILL MOVE. If no candidate on the functional chain can be shown, the concept is unmeasurable as written: raise `LM-NO-PRIMARY` and send it back to C3 — a concept change, or a customer-measurement-agent need named in §12.
- **Retry cap:** two revision rounds per concept for the same flag, as for the JTBD proof (customer-jtbd-proof §6); then it goes to the decider as a §10 decision: revise the concept, or accept it as `DX-STANCE-LM-F`.

## 8. Flags — `LM-`

Proposed prefix, recorded in notebook §10 the first time one is raised (mission-notebook §5 adds prefixes only by lock).

| Flag | Raised when | Owner |
|---|---|---|
| `LM-STALE` | a stamp is behind the concept or the proof | customer-leading-metric-proof (re-run) |
| `LM-NO-PRIMARY` | no leading metric on the functional chain can be shown | the concept's lane (C3) |
| `LM-UNINSTRUMENTED-<n>` | metric `LM-<n>` has no instrument today | customer-measurement-agent, via concept §12 |
| `LM-BASELINE-<n>` | metric `LM-<n>` has an `UNKNOWN` baseline | customer-insight-agent (pull it) or the decider (proceed without) |
| `LM-GAMEABLE-<n>` | M-5 shows `LM-<n>` can move without the outcome and no counter-metric catches it | the concept's lane |

## 9. Hard rules

- **LM1. From the chain, not from a menu.** Every leading metric reads an `MT-` link of this concept's proof. A metric that is "usually good to track" but sits on no link is not a leading metric.
- **LM2. Outcomes, not activity** (bank D5.4). What the customer did or got, never what Wiom did — and never a booking or installation dressed as acquisition (Doctrine 8).
- **LM3. Exact identifiers, no reconstructed numbers** (`15-Wiom-Evidence-Principles-WIP.md` §4 rules 1 and 3). A size without a source is not written.
- **LM4. Observation apart from explanation** (§4 rule 4). The definition says what is counted; the chain says why it will move; they are never merged.
- **LM5. Every leading metric has a counter-metric.** A number that can rise while the outcome falls must be watched against the outcome.
- **LM6. Define, never instrument.** No event names, property contracts, dashboards or numeric stop-lines — those are customer-measurement-agent's after Gate C, and stop-lines are confirmed by the decider then.
- **LM7. Mechanically checked.** `metriccheck.py` passes before the file is shown, critiqued or rendered.
- **LM8. The concept changes, not the metric** (§7), within the retry cap.
- **LM9. One output per concept.** Only `LEADING_METRICS_<X>.md`. Never edit the concept, the proof, the diagnosis or another lane's file.
- **LM10. Never overrides the decider.** A metric verdict informs Gate C; the decider chooses.
