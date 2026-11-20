---
name: customer-concept-gap-finder
description: >-
  The GAP lane of the Customer Conceptual Design Agent (Wiom Customer Design Builder V1.0) — an independent, adversarial cold read of one customer-app solution concept and its JTBD proof that identifies what the concept leaves uncovered and highlights it for the decider, as CONCEPT_GAPS_<A|B>.md. Finds, never fixes: no directions, no designs. Use at C3 once per concept after its JTBD proof, whenever a concept or its proof changes, or when asked what a concept is missing. Trigger on: concept gaps, find the gaps, gap analysis, what is missing, what breaks, red-team the concept, coverage map, gapcheck.
---

# Customer Concept Gap Finder — what the concept leaves uncovered

Status: **DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-26). Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root. The customer builder's copy of the CSP builder's `concept-gap-finder`, adapted to this builder's paths, persona, belief lens and Customer OS; the 13 classes, the severities and `gapcheck.py` are identical in both builders. Flags: `CG-` (proposed prefix; see §7).

Applying this skill puts you in the **customer-concept-gap-finder lane** (Lane Map in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md`). You read one concept, and the proof written for it, as someone who wants to find where it breaks. You report what is missing and why it matters. You never propose what to build instead: that is the concept's lane, and the decider's choice.

## 1. Who runs it — independence

A concept's author is the worst person to find its gaps. So this skill is applied **cold**:

- The operator launches it as a **general-purpose subagent** whose instructions are this file, in full, plus the **absolute** paths of the builder root (`Wiom Customer Design Builder V1.0 (C+I)/`), this skill folder, the run directory and every input below, and the concept letter (customer-conceptual-design-agent §2, runtime isolation). The subagent has not seen the conversation, and should not be told what the operator thinks the gaps are.
- **No subagent tool:** the operator applies it as a separate cold pass — re-reads every input fresh, applies every test literally, and heads the file **"IN-SESSION — not independent"**. The decider is told so in one line before the Gate C question (as problem-diagnosis §4 does for the critic).

How it differs from the critic: customer-diagnosis-critic-agent checks that the concept is *complete and conformant* (formats, traceability, gates). This lane checks whether it *works* — whether the job gets done for every user, cause and case the diagnosis named. They read the same files and ask different questions; neither replaces the other.

## 2. When, where, from what

- **When:** C3, once per concept, after its `JTBD_PROOF_<X>.md` passes `proofcheck.py` and its `LEADING_METRICS_<X>.md` passes `metriccheck.py`. Re-run whenever the concept's Status or the proof's stamp changes. A gap report whose stamps differ from the current files is stale (`CG-STALE`) and never shown as current.
- **Output:** `design-runs/<problem-slug>/CONCEPT_GAPS_<X>.md`, format [`gaps-format.md`](gaps-format.md). Before rewriting, move the old report to `CONCEPT_GAPS_<X>.<YYYYMMDD-HHMM>.md`; carry every earlier gap into §4 with what became of it. A gap that is still there keeps its ID.
- **Reads, in full:**
  - the previous `CONCEPT_GAPS_<X>.md`, if one exists — read it before moving it aside, for the §4 history and to keep the IDs of gaps still there;
  - confirmed `DIAGNOSIS.md` — §S1–§S4, the root-cause ladders (final `RC-` IDs), D2 segments and actors, D6.4 fixed constraints, D6.5 guardrails, §U;
  - `PERSONA_BRIEF.md` — every line of §2, §4, §5 and §7;
  - `SOLUTION_CONCEPT_<X>.md` — all of it, including the stances §9 and §G record (`DX-STANCE-CG-…`, `DX-STANCE-JP-…`, `DX-STANCE-LM-F`);
  - `JTBD_PROOF_<X>.md` — all of it, including proofcheck warnings;
  - `LEADING_METRICS_<X>.md` — the leading metrics, their verdicts, counter-metrics and hand-off;
  - `CONCEPT_VALUES_CHECK_<X>.md` — `W-` flags;
  - `STAGE0_EVIDENCE.md` — the E-blocks either file cites;
  - `00-shared/rulebook/org-context/01-solution-context/10-Wiom-Systems-Thinking.md` — §2, §4 ("Fails when"), §6, §7, "The one that governs the rest";
  - `01-conceptual-design-agent/skills/problem-diagnosis/question-bank.md` section K — each check's *Push back when*;
  - `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` — this builder's governing document;
  - any LOCKED doctrine or Customer OS rule the concept cites, at the section it cites.

## 3. The method

1. **Build the coverage map first** (report §1). List everything the concept owes, from the diagnosis and the persona — not from the concept:
   - every part of every JTBD (situation · action · benefit), from DIAGNOSIS §S2;
   - every final `RC-` ID of every ladder, and every lower-ranked segment's one-line cause;
   - every actor the diagnosis names (D2, D3.4, the `multi-actor` condition) and every hand-off between them;
   - every PERSONA_BRIEF §5 fear and §7 constraint line;
   - every D6.5 guardrail.
   Then, for each item, find what in the concept covers it (a `CE-` ID, a §4 step, a proof link) and mark it **✅ covered** (a proof link or a §4 step handles it, on evidence), **⚠️ thin** (handled only on an `ASSUMPTION`/`BELIEF` link, or only in prose with no `CE-`) or **❌ gap**.
2. **Run every gap class** in §4 against the concept and the proof. Record each class as FOUND, NONE or N/A with the reason — so a reader can see what was looked for, not only what was found.
3. **Write each gap** (report §2): where it is, what the page says (a quote, or "absent"), why it matters for a user or the system in one line, **closes when** — the testable condition under which it would no longer be a gap, never a design — and its authority.
4. **Rank** by §5. Write the highlights (report §0): the verdict and the CRITICAL and MAJOR gaps in plain words, one line each.
5. **Run `gapcheck.py`** (§6). Show nothing that fails.

## 4. Gap classes — a closed list

Every gap belongs to exactly one class. A finding that fits none is not reported (it is taste, or another lane's work).

| Class | It is a gap when | Authority it cites |
|---|---|---|
| `CG-JTBD` | a part of a JTBD has no proof link, or its link is NOT PROVEN | DIAGNOSIS §S2 · customer-jtbd-proof §5 |
| `CG-CAUSE` | a final `RC-` ID is neither addressed nor deferred with a reason, or the element said to address it has no proof link reaching it | concept-format §6 · DIAGNOSIS ladder |
| `CG-PARADIGM` | the concept enters at a point the failure signature does not point to, or a named point's "Fails when" holds on the evidence | `10-Wiom-Systems-Thinking.md` §2, §4 · proof §2 |
| `CG-LOOP` | the loop the proof claims does not close: the state is not monitored, the signal arrives after the moment has passed, nobody can act on it, nothing corrects a drift, or a §5.3 branch dead-ends | `10-Wiom-Systems-Thinking.md` §4 (Delays, Balancing loops, Information flows) · concept-format §5.3 |
| `CG-ACTOR` | an actor or a hand-off the diagnosis names has no step in concept §4, or a step has no answer for "does nothing", "offline" or "the step fails" | concept-format §4 · DIAGNOSIS D2, D3.4 |
| `CG-PERSONA` | a §5 fear or §7 constraint is unanswered, or a link needs what the persona cannot do | PERSONA_BRIEF line · customer-system-design-lens (iii), (v) belief effect · proof S-1 |
| `CG-EVIDENCE` | a link rests on `ASSUMPTION`/`BELIEF` with no validation route in concept §9; a capability or channel is assumed live without a check; a promise not true every time is still stated; a link rests on a belief that holds only on the happy path | problem-diagnosis R4 · bank K2, K4 *Push back when* · customer-system-design-lens `SD-CAPABILITY`, `SD-BELIEF` |
| `CG-OWNER` | a change no one in the room can approve has no named owner, or a doctrine that needs amending is not flagged `DX-DOCTRINE`, or a Customer OS rule that needs changing is not flagged `OS-CONFLICT` | bank K3 *Push back when* · problem-diagnosis R10 · customer-conceptual-design-agent §4 |
| `CG-MEASURE` | a failing condition has no sensor anyone can read, the falsifier cannot be observed, or the metric is not instrumented and not routed to customer-measurement-agent; a key proof link has no leading metric, or the primary leading metric is CANNOT SHOW without the decider's stance | concept-format §8 · proof-format §3 · customer-leading-metric-proof §1, §4 |
| `CG-SIDE-EFFECT` | the effort is moved to someone else rather than removed, the concept only works while someone pushes, a local gain works against the governing objective, a guardrail is likely worse, or someone else it reaches is not considered | `10-Wiom-Systems-Thinking.md` §6, "The one that governs the rest" · customer-system-design-lens (iv) · bank K5 · adoption doctrine (no-pressure list) · proof S-4, S-5, S-6 |
| `CG-REVERSE` | a change that could hurt trust or money has no switch-off short of a new release | bank K7 *Push back when* |
| `CG-CONSISTENCY` | two parts of the concept or the proof disagree: an element in a chart but not in §6, a `CE-` in §6 nowhere in §4, a leverage point in the proof that is not §L's, a stated fact contradicted elsewhere, a proofcheck warning left standing | concept-format §6 · proof-format |
| `CG-SCOPE` | an element answers no root cause and no JTBD, or goes beyond the concept's own §7 non-goals | concept-format §6 ("scope creep") · §7 |

## 5. Severity

| Severity | When | Effect at Gate C |
|---|---|---|
| **CRITICAL** | As written, the concept cannot do the **functional** JTBD; or it removes no final root cause; or it crosses a hard limit or LOCKED doctrine without the flag; or a loop cannot close on a money or irreversible path (a dead end) | The concept cannot be offered while it stands (`two-concepts.md` §4, C-6; rule R12). Close it in a new revision, or the decider withdraws the concept (`two-concepts.md` §6) |
| **MAJOR** | An emotional or social JTBD is NOT PROVEN; a JTBD or root cause is served only on an unvalidated assumption; an actor, hand-off or failure path is missing; a side effect on another actor, the objective or a guardrail cannot be read; a key link has no sensor | Closed in a new revision, or accepted by the decider in their own words before the Gate C question (`two-concepts.md` §5), recorded in the concept's §9 and §G as `DX-STANCE-CG-<id>` — or, for a CG-JTBD gap on J-E or J-S, as the matching `DX-STANCE-JP-<E\|S>` |
| **MINOR** | A consistency or reference slip that changes nothing a user would feel | Shown; asks nothing |

Scale to stakes: a small, reversible concept with an honest proof should come out with MINORs or nothing. Never inflate a severity to look rigorous; never deflate one because the concept is otherwise good.

## 6. Mechanical check — `gapcheck.py`

```
python3 01-conceptual-design-agent/skills/customer-concept-gap-finder/gapcheck.py design-runs/<problem-slug> <A|B>
```

It fails (exit 1) when: the stamps do not match the concept's Status and the proof's stamp (record-only revisions excepted); a section is missing; a gap row has an unknown class, severity or state, a duplicate ID, or an empty *Closes when* or *Authority*; an `ACCEPTED` gap cites no `DX-STANCE`, or the concept records none for it; a ❌ coverage row names no gap ID that exists; a final `RC-` of concept §6 or a JTBD of the proof is missing from the coverage map; a class is missing from §3; the highlights do not list exactly the open CRITICAL and MAJOR gaps; the verdict does not follow from the open severities. It also prints Gate C readiness for C-6 — `READY`, or the open CRITICAL gaps and the MAJOR gaps the concept records no acceptance for — which `paircheck.py --gate` enforces. Record the result in the header: `gapcheck: pending` while drafting, `gapcheck: PASS <ts>` once it passes.

## 7. Flags — `CG-`

The gap IDs are the flags: `CG-<X><n>` (`CG-A3` = Concept A, gap 3). Open CRITICAL and MAJOR gaps go into notebook §6 with owner = the concept's lane (C3), Blocks = Gate C for CRITICAL. `CG-STALE` is raised when the report's stamps are behind. The prefix is **proposed**: the operator records it in notebook §10 for the mission-notebook registry (added only by lock).

## 8. Hard rules

- **CG1. Find, never fix.** No direction, element, screen, channel or wording is proposed. *Closes when* states a condition a reader can test ("every hand-off between CSP and technician has a named next actor"), never what to build.
- **CG2. Cold read.** Judge the page. If the files do not say it, it is absent — what the operator meant in the room does not count.
- **CG3. Closed classes, cited authority.** Every gap has one class from §4 and one authority from its row. No citation, no gap.
- **CG4. From the debt, not the concept.** The coverage map is built from the diagnosis and the persona before the concept is read for answers, so the concept cannot set its own exam.
- **CG5. Proportion.** Report what is there. "No CRITICAL or MAJOR gaps found" is a legitimate result.
- **CG6. Independent, or labelled.** A report written in-session says so in its header.
- **CG7. Stamped.** A stale report is never shown as current.
- **CG8. One output.** Only `CONCEPT_GAPS_<X>.md`. Never edit the concept, the proof, the diagnosis or another lane's file.
- **CG9. Never decides.** Severity is a reading of the files. Accepting a MAJOR gap is the decider's, in their own words, before the Gate C question, and is recorded in the concept — never written into this report by hand. A later scan shows a gap as `ACCEPTED` only when the concept records the stance.
