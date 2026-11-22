---
name: customer-jtbd-proof
description: >-
  The PROOF lane of the Customer Conceptual Design Agent (Wiom Customer Design Builder V1.0) — proves that a customer-app solution concept does each job-to-be-done in the confirmed diagnosis, and names the systems-thinking paradigm it works through (where the failure lives, where the concept enters, which loop it closes), as JTBD_PROOF_<A|B>.md. Mechanism reasoning only; never screens, chat states, components or copy. Use at C3 once per concept, whenever a concept changes, or when asked to prove a concept against its JTBDs. Trigger on: JTBD proof, prove the concept, does this solve the job, which systems paradigm, systems thinking, leverage point, causal loop, proof chain, proofcheck.
---

# Customer JTBD Proof — does this concept do the job, and through which system move?

Status: **DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-26). Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root. The customer builder's copy of the CSP builder's `jtbd-proof`, adapted to this builder's paths, persona and belief lens; the method and `proofcheck.py` are identical in both builders. Flags: `JP-` (proposed prefix; see §8).

Applying this skill puts you in the **customer-jtbd-proof lane** (Lane Map in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`). For one concept, you write the argument that it does each job-to-be-done the decider confirmed at Gate D, and you say through which part of Wiom's systems-thinking method it works. You prove; you never change the concept. When a link fails, the concept changes (a new revision, by its own lane) or the proof says NOT PROVEN.

## 1. What "proof" means here

A concept cannot be proven true before it ships. What can be proven is that **the argument is complete, grounded and catchable**:

- **complete** — every condition the job needs is listed, and each one that fails today is made true by a named concept element;
- **grounded** — every link rests on evidence, or is labelled an assumption with a way to test it;
- **catchable** — every link says what we would see if it is wrong (a falsifier) and what early signal would show it working (a sensor).

So a proof is an argument that can fail, not a forecast. It is built the way a harness is built around an agent: each JTBD becomes a **bounded contract** with a completion criterion; each link gets a **sensor**; the format is **enforced mechanically** (`proofcheck.py`), not only described; the result carries a **receipt** a reader can audit in ten seconds; and a failure **changes the system** (the concept), never the test.

## 2. When, where, from what

- **When:** C3, once per concept, after the concept checks and the values verdict (customer-conceptual-design-agent C3 steps 4–5) and before the leading metrics (`customer-leading-metric-proof`, C3 step 7), which build on its chain, and the gap scan (`customer-concept-gap-finder`, C3 step 8). Re-run it whenever that concept's Status changes; a proof whose stamp differs from the concept's Status is stale (`JP-STALE`) and is never shown as current.
- **Output:** `design-runs/<problem-slug>/JTBD_PROOF_<X>.md`, `<X>` = the concept letter (`A`, `B`). Format: [`proof-format.md`](proof-format.md). Before rewriting an existing proof, move it to `JTBD_PROOF_<X>.<YYYYMMDD-HHMM>.md` (customer-conceptual-design-agent §2: never overwrite, never delete).
- **Reads, in full:**
  - confirmed `DIAGNOSIS.md` — §S2 (the JTBDs, quoted, never reworded), §S3 and D6.5 (success and guardrails), the root-cause ladders (`RC-` IDs, with their evidence and disproof), §U;
  - `PERSONA_BRIEF.md` — §2 the moment, §5 fears, §6 motivations, §7 constraints (cite as `§5.2` = second line). Post-install moments are U5 extrapolations marked `[ASSUMPTION]` (customer-persona-brief): a Response that rests on one is `ASSUMPTION`, never `PERSONA`;
  - `SOLUTION_CONCEPT_<X>.md` — §4, §5, §6 (the `CE-` IDs), §8, §9, §L (the lens rows, including the **Belief effect** cell of the direction this concept develops), §K;
  - `STAGE0_EVIDENCE.md` — E-blocks, including code-truth findings;
  - `00-shared/rulebook/org-context/01-solution-context/10-Wiom-Systems-Thinking.md` — §2 where to enter, §4 the twelve points and their "Fails when", §6 push to pull, §7 working rules (the binding section), "The one that governs the rest";
  - `org-context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` then the folder its router names, and `00-shared/skills/wiom-customer-ux/workflow-inventory.md` — for what exists today;
  - `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` — this builder's governing document, read on every run.

## 3. The systems paradigm — a closed key

The owner's word for this is "which paradigm of systems thinking the concept solves through". Here it means **which part of Wiom's systems-thinking method the concept works through**. It is not Meadows' point #2 "Paradigm", which is only one possible answer (SP-7).

The key below adds nothing to `10-Wiom-Systems-Thinking.md`. It gives each row of its §2 "Where to enter" table a code, so two operators name the same thing the same way. The file stays the authority (customer-system-design-lens SL6); read its sections, never this table, for what each point means and when it fails.

| Code | Systems paradigm | Failure signature — the §2 row, as the file words it | Enters at (§4) | Questions the proof answers, from the file's own text |
|---|---|---|---|---|
| SP-1 | Re-set the number | "A number or threshold is set wrong, and everyone can see it" | Parameters · Buffers | Is the number the cause, with the mechanism around it sound? Has it been reset before? (§4 Parameters, "Reach for it when" / "Fails when") |
| SP-2 | Fix the timing | "The system keeps overshooting and correcting, or the same fix keeps being reapplied" | Delays · Balancing loops | How long from acting to seeing, against how fast things change? Is the delay fixed from outside? (§4 Delays) |
| SP-3 | Tame the compounding loop | "Something is growing or collapsing faster than anyone intended" | Reinforcing loops · Balancing loops | Which loop compounds? Does the concept slow it, or brake against it? (§4 Reinforcing loops) |
| SP-4 | Close the feedback loop | "Someone acts against their own interest, or nobody reacts to something plainly visible in the data" | Information flows | Does the signal reach the actor today? Will it reach someone with the power to act? (§4 Information flows, "Fails when") |
| SP-5 | Change what the rules pay for | "Everyone is following the rules and the outcome is still wrong" | Rules · Goals | Does the rule produce the behaviour? Who can change it (K3)? Is it a rule Wiom has settled (§5)? |
| SP-6 | Let the people closest adapt | "The people inside the structure cannot change it" | Self-organisation · Rules | Can the people closest see the fix but not make it? (§4 Self-organisation) |
| SP-7 | Re-aim the goal | "Every part is performing and the whole still produces the wrong result" | Goals · Paradigm | Which sub-goal bends the system, and is the goal above it one Wiom has already chosen (§5)? If so, it is an escalation (§7 rule 3) |
| SP-0 | Direct fix | none of the rows fits (§2, last line) | none — direct fix (§7 rule 6) | What is the direct cause → effect chain? Declining the lens is a correct use of it |

**How to name it.** Read the failure signature from the diagnosis, not from the concept: which §2 row do the symptoms (D1), the impact (D2) and the ladders (D3) show? Cite the answer IDs. Take one row, or two if both fit, and say which mechanism each explains (§2). Then read the concept's own lens row (`SOLUTION_CONCEPT_<X>.md` §L, the leverage-point cell of the direction this concept develops) and check whether **the concept enters where the failure lives**.

If it enters elsewhere, or a named point's "Fails when" holds on the evidence, write MISMATCH and say, with E-IDs, why the concept still reaches the cause. An unexplained mismatch leaves the JTBDs that rest on it NOT PROVEN (`JP-PARADIGM-MISMATCH`). That is **this skill's standard of proof, not a rule of the systems-thinking file**: §2 only says where to look first, and an argument that names a lever must show the lever can work here. Only §7 of the file binds.

**Two more frames from the same file are read alongside, as advice:** §6 *push to pull* (stress test S-4) and *the one that governs the rest* — repeated manual effort marks a missing loop (the manual-effort locator in proof §1, stress test S-5). The file offers them as ways of thinking, so a FAIL on S-4 or S-5 raises a flag for the decider (`JP-PUSH`, `JP-EFFORT-MOVED`) and never decides a verdict.

## 4. Building the proof — in this order

The order is the method. Writing the conditions before reading the concept's elements is what stops the proof from restating the concept.

1. **Map the system today** (proof §1). From the ladders only: the actors, the stocks that build up, the flows, the information that does or does not reach each actor, the rules, the delays. Draw it as a causal-loop chart (proof-format §1) and mark the broken or missing link with its `RC-` ID. Name who absorbs the difference by hand today, citing the answers that show it.
2. **Name the systems paradigm** (proof §2), per §3 above. Check every named point against its §4 "Fails when" with evidence: for SP-4, show the signal does not already arrive; for SP-1, show the number is not one that keeps being reset.
3. **Write each JTBD as a contract** (proof §3). Quote the JTBD from DIAGNOSIS §S2 verbatim. Write **Done when**: what the user would notice once the job is done, from the JTBD's "so I can" and the S3 metric — never a feature.
4. **List what must be true — before looking at the concept.** From first principles (`org-context/organisation/WIOM_ORG_CONTEXT.md` §10; customer-system-design-lens lens (i)): the fewest conditions the job needs, each tied to a part of the JTBD (situation · action · benefit). A condition that names a concept element, a channel or a surface is rewritten. Mark each one *holds today* or *fails today*, citing the diagnosis.
5. **Now map the concept onto the conditions.** For every condition that fails today, write the chain in three links, each with its own evidence:
   - **Change** — which `CE-` element changes which system element, through which point and loop move. Evidence that the system can do it: `EXISTS` (code-truth E-ID or inventory slug), `NEW` (to be built, with its K4 row) or `ASSUMPTION` (believed, unverified → `SD-CAPABILITY`).
   - **Response** — who then does what differently. Evidence of that behaviour: `SAW`, `DATA`, `REPORTED`, `PERSONA` (a brief line tagged [SOURCE]), `BELIEF` or `ASSUMPTION`. Where the response rests on what the customer believes, cite the concept's §L **Belief effect** cell: a belief that holds only on the happy path, or that needs chat to carry a truth the pinned context does not state, is not evidence (`SD-BELIEF`).
   - **Outcome** — which part of the JTBD becomes true.
   Then the **falsifier** (what we would see if the link is wrong) and the **sensor** (the leading signal, when it can be read, who reads it).
6. **Draw the system with the concept** (proof §4): the same chart, with the closed or changed link marked by its `CE-` ID.
7. **Stress-test the chain** (proof §5), S-1 to S-7. A test that breaks a link with nothing answering it makes that JTBD NOT PROVEN.
8. **Give the verdicts** (proof §6, and the receipt in §0), by the rules in §5 below. Carry every assumption to concept §9 and every sensor to concept §8 or §12 — the operator writes those, not you.
9. **Run `proofcheck.py`** (§7). Show nothing that fails.

## 5. Verdicts

Per JTBD:

| Verdict | When |
|---|---|
| **PROVEN** | Every condition is listed; every condition failing today has a Change link to an existing `CE-`; every Change is `EXISTS` or `NEW`; every Response is `SAW`, `DATA`, `REPORTED` or `PERSONA`; every failing condition has a falsifier and a sensor; Match is MATCH, or MISMATCH explained with E-IDs; no stress test S-1–S-3 or S-6–S-7 fails unanswered |
| **PROVEN ON ASSUMPTIONS** | As PROVEN, except at least one link rests on `ASSUMPTION` or `BELIEF`, or a failing condition has no readable sensor (`none — JP-NO-SENSOR-<MT>`) — and each such link is listed in this proof's §6 with its validation route (the operator then carries it into concept §9, a record-only revision) |
| **NOT PROVEN** | Any condition failing today has no concept element; or an assumption has no validation route; or a mismatch is unexplained; or a stress test S-1–S-3 or S-6–S-7 fails unanswered; or a falsifier is already observed in the evidence |

Overall verdict = the weakest JTBD verdict. A JTBD the diagnosis marked N/A (with its reason) is listed as N/A and does not count.

**Most honest proofs will read PROVEN ON ASSUMPTIONS.** A behaviour that has not happened yet can rarely be SAW. That verdict is not a weakness to hide; it is the list of things the pilot must check.

## 6. When the proof fails

- **The concept changes, not the proof.** Never reword a JTBD, soften a condition, or drop one to reach PROVEN. A failing link goes back to the concept's lane as `JP-UNPROVEN-<J>`; the operator revises the concept (a new revision), and this proof is re-run.
- **Retry cap.** At most **two revision rounds per concept** to clear the same `JP-` flag. After that, stop revising: the flag goes to the decider as a concept §10 decision — change the concept's direction, withdraw the concept from the pair (the decider's word; `two-concepts.md` §6, "Withdrawing a concept"), or, for an **emotional or social** JTBD only, accept the concept as NOT PROVEN for it (a recorded `DX-STANCE-JP-<E|S>`, carried in concept §9).
- **The functional JTBD NOT PROVEN** can never be accepted: the concept is not offered at Gate C as it stands (`two-concepts.md` §4, C-5; rule R12).
- **A pattern, not a one-off.** When the same kind of link fails in two runs, add a row to this skill's change log proposal (operator records it in notebook §10 for the skill owner). Every failure should leave the method better.

## 7. Mechanical check — `proofcheck.py`

Rules that matter are both written here and enforced by a script. Run it from anywhere:

```
python3 01-conceptual-design-agent/skills/customer-jtbd-proof/proofcheck.py design-runs/<problem-slug> <A|B>
```

It reads `JTBD_PROOF_<X>.md`, `SOLUTION_CONCEPT_<X>.md` and `DIAGNOSIS.md` and fails (exit 1) when: the stamp does not match the concept's Status (record-only revisions excepted); a section is missing; a §S2 JTBD has no contract, or is marked N/A when the diagnosis states it; a chain row has an empty cell or an evidence class outside the closed lists; a `CE-` or `RC-` ID does not exist in its source; the quoted leverage cell is not this concept's own §L row; a named point's "Fails when" holds while Match reads MATCH; more than three leverage points are named (10-Wiom-Systems-Thinking §7 rule 2); the paradigm code is not in §3's key; a stress test is missing or has an unknown result, or an advisory FAIL raises no flag; a verdict breaks the §5 rules; the overall verdict is not the weakest. It **warns** when a `CE-` element claims a JTBD in concept §6 but no link of that JTBD uses it — a candidate gap for the gap scan.

Record the result in the proof header: `proofcheck: pending` while drafting, `proofcheck: PASS <ts>` once it passes. A proof that fails is never shown, critiqued or put on the board.

## 8. Flags — `JP-`

Raised in the proof's §6 and copied into notebook §6 by the operator. The prefix is **proposed**: mission-notebook §5 says a new prefix is added to its registry only by lock, so the operator records the proposal in notebook §10 the first time one is raised.

| Flag | Raised when | Owner |
|---|---|---|
| `JP-STALE` | the proof's stamp ≠ the concept's Status | customer-jtbd-proof (re-run) |
| `JP-UNPROVEN-<J>` | JTBD `<J>` (F, E or S) is NOT PROVEN | the concept's lane (C3 revision) |
| `JP-PARADIGM-MISMATCH` | the concept enters at a point the failure signature does not point to, unexplained | the concept's lane |
| `JP-NO-SENSOR-<MT>` | a failing condition has no sensor anyone can read — written `none — JP-NO-SENSOR-<MT>` in its Sensor cell; caps the verdict at PROVEN ON ASSUMPTIONS | the concept's lane → customer-measurement-agent via §12 |
| `JP-CONFLICT` | a link serving one JTBD breaks another (S-3) | the decider (§10) |
| `JP-EFFORT-MOVED` | the manual effort is moved to another actor, not removed (S-5) | the decider (§10) |
| `JP-PUSH` | the concept only works while someone keeps pushing (S-4) | the decider (§10) |

## 9. Hard rules

- **JP1. Prove, don't persuade.** A link is a causal claim with evidence and a falsifier. "Easier", "clearer", "builds trust" are not links.
- **JP2. The JTBD is quoted, never reworded** to fit the concept (problem-diagnosis R11: confirmed files are immutable).
- **JP3. Conditions before concept.** Must-be-true conditions are written from the JTBD and the ladders before the concept's elements are mapped onto them. A condition that names a feature, channel or surface is rewritten.
- **JP4. Rank never proves.** No verdict rests on how high a leverage point sits (customer-system-design-lens SL2; `10-Wiom-Systems-Thinking.md` §3).
- **JP5. Evidence or assumption.** Never invent a number, state, channel or behaviour (problem-diagnosis R4). `EXISTS` needs an E-ID or an inventory slug; nothing is `EXISTS` from a document or a mock alone.
- **JP6. Mechanically checked.** `proofcheck.py` passes before the proof is shown, critiqued or rendered.
- **JP7. The concept changes, not the proof** (§6), within the retry cap.
- **JP8. Stay in lane.** Tasks, decisions, system events and information — never screens, chat states, slots, components, tokens, strings or motion (problem-diagnosis R9). A belief is named, never worded. Charts follow concept-format §5's node rule.
- **JP9. One output per concept.** Only `JTBD_PROOF_<X>.md`. Never edit the concept, the diagnosis or another lane's file while holding this pen.
- **JP10. Never overrides the decider.** A proof informs Gate C; the decider chooses.
