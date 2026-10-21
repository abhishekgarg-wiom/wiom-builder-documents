# Phasing — Step B: split a PRD into phases

A phased PRD is a set: one **master PRD** (the full PRD, the single source of truth) and phase PRDs made from it — `<Feature_Name>_P1_PRD.md`, `<Feature_Name>_P2_PRD.md` …. Phases let teams build in parallel from smaller files. They change how the work is built, never what the feature does. Never edit a phase PRD by hand without making the same change in the master first; the script checks each phase PRD against the master.

## 1. When

After Step A, split only if:
- a file is above 25,000 characters, or
- the feature spans several services or teams with cross-dependencies.

The PM decides. Present the split as a tradeoff (interview guide §3.H) and log the decision in the tradeoff log. Size alone is never a reason to cut an obligation's only AC.

## 2. Phases are for building, not releasing

Nothing goes live between phases. Every phase is built behind the release switch while it is off, so there is no in-between behaviour and no interim AC. Name the release switch in product terms in §7 ("the rollout list (C-12) stays empty").

Ask the PM: "Will any part go live before every phase is built?" If yes, that part is a **release**, not a phase. Ask the PM to decide its behaviour in full; it gets its own complete PRD.

No text such as "until Phase 2 ships", "until P2", "interim" or "Final behaviour" appears in any PRD. A genuinely undecided product behaviour is still a `[CLARIFY]` with an OPEN AC, as in any PRD.

## 3. Choosing P1

P1 is the smallest set of rules that is a complete, safe loop on its own: no user stranded, no record or state left wrong.

1. Start from the happy-path loop.
2. Add every obligation without which a user is stranded or a record or state is left wrong.
3. Add every safety guard, even when it belongs to a system built later. Example: "statuses Wiom itself sets in Kapture never act on the service task" goes to P1, even though the Kapture work is a later phase.
4. Run the J7 walk (lint checklist): P1's diagram with every later edge and side-effect removed. Any user stranded, record left wrong, or pair that only a later-phase rule rules out moves that rule letter into P1 — or goes to the PM, and a decision to keep it later is recorded in Overrides.

## 4. Add-on phases

Each add-on depends only on P1, or names exactly what else it needs. Group add-ons by the system or team that builds them, so they can be built in parallel. Do not split off a small change on a path P1 already builds — keep it in P1.

## 5. Splitting rules

Split a rule by its lettered obligations (and numbered MUST NOT items). Never reletter, renumber or reword. A split rule appears as a rule block in each phase that holds any of its letters, with only that phase's letters. Its Story cell is written once, in the earliest phase. The continued block's Story cell reads "Rn, continued — (e), (f)". An unnumbered MUST NOT stays in the earliest phase; later blocks write "—" in the MUST NOT cell.

IDs are assigned in the master and never change when splitting. A new ID (rare — only from a Step C decision) is unique across the set.

## 6. Placing ACs

An AC's phase is the **latest** phase of anything it checks: every ID in its Verifies, every ID or earlier AC named in its Given, and every obligation, Tn and C-nn it relies on. It sits in that phase — not earlier (it could not be tested) and not later.

- Every obligation keeps at least one AC in its own phase, or that phase's gate cannot test it.
- Never merge ACs whose obligations fall in different phases.
- No interim ACs.
- Every AC sits in exactly one phase PRD.

## 7. Placing numbers

Each C-nn lives in the earliest phase that uses it, and only there.

## 8. Shared parts live in P1

P1 holds all terms (§1), the objective, all Bn, all guardrails (§2), the full diagram with phase marks (format in template §5), all Not-possible and precedence lines, and §7 Phases & test plan.

## 9. Opening a later phase PRD

Each Pk (k ≥ 2) opens with:
- the header Phase row, and Read with naming P1 and the engineering note;
- **Needs.** "P1 [and Pj if any] built; uses terms, guardrails and diagram from P1."
- **Objective.** One line for this phase.
- **Who else it can touch.** (cohort features) the line from section 11.

Then its §3 rule blocks, §4 group ACs, a one-paragraph §5 naming the edges and side-effects it builds, and §6 with the C-nn first used there. No §1, no guardrail table, no diagram copy. Full shapes: template, "If the PRD is split".

## 10. Test gates

- **Phase gate:** the phase's own ACs pass, and every P1 AC passes again on the same build.
- **Full feature test:** every AC of every phase, together, end to end.
- Then release once.

## 11. Who else it can touch

For a cohort or rollout-list feature:
- §2 has a Bn: "Users / partners outside the cohort see exactly today's behaviour."
- Each phase has an AC per system it touches proving outsiders see today's behaviour.
- One whole-population regression AC exists. It is placed by section 6 (usually the phase where every system it reads exists) and also runs in the full feature test.

## 12. Building and rebuilding phase PRDs

Copy every row word for word from the master. On any change to the master, rebuild the affected phase PRDs in the same step, then run:

`python3 -I <this skill's folder>/scripts/check_prd.py <master.md> --phases <P1.md> <P2.md> … --changelog <Change_Log.md>`

Then update change log parts A and B. If a phase PRD and the master ever differ, the master wins.

## 13. Record

Change log part B holds:
- section → phase table;
- rule letter → phase table;
- AC → phase map, every AC;
- each safety guard moved into P1, and why.

## 14. Worked mini-example

*Made up, to show the moves. A "Plan Pause" feature: a customer pauses their plan; the end date moves by the pause length.*

Three rules in the master:
- **R1 Pause.** (a) On T1, hold the pause as Scheduled with its start and length. (b) On T2, stop the service and move the plan end by the pause length. (c) On T1, show the pause in the CSP app's customer list.
- **R2 Resume.** (a) On T3, when C-01 runs out, restart the service. (b) On T4, when the customer resumes early, restart the service and move the plan end back by the days not used.
- **R3 No visit while paused.** (a) On T5, refuse a CSP's visit booking for a paused customer, with a message that the plan is paused.

The split: P1 is the pause-and-resume loop (Plans team). The CSP app work is an add-on (Partner app team). R1 is split by letter: (a), (b) in P1; (c) in P2. If only P1 existed, no customer is stranded and no plan end is wrong, so nothing moves into P1.

P1 §5 holds the full diagram, with phase marks:

```mermaid
stateDiagram-v2
    [*] --> Scheduled : T1 · customer asks for a pause [plan active] / R1a, R1c (P2)
    Scheduled --> Paused : T2 · pause start time reached / R1b
    Paused --> Paused : T5 · CSP tries to book a visit · P2 [customer is Paused] / R3a
    Paused --> [*] : T3 · C-01 runs out — the plan runs again, B1 / R2a
    Paused --> [*] : T4 · customer resumes early — the plan runs again, B1 / R2b
```

T5 is a whole edge built in P2; R1c is a P2 side-effect on the P1 edge T1.

P2's block for R1 opens "R1, continued — (c)", with only letter (c).

Placing ACs by section 6:
- AC-R1-1 verifies R1a · T1 → P1.
- AC-R3-1: **Given** the paused customer from AC-R1-1 (P1), **When** their CSP tries to book a visit, **Then** the booking is refused and the CSP sees that the plan is paused. Verifies R3a · T5 → P2, the latest of P1 and P2.
- AC-WF-1 chains T1 · T2 · T3, all P1 → P1.

P1 §7:

**Release switch.** The pause option stays hidden for every customer (C-02 is off). Nothing goes live between phases.

| Phase | One-line objective | Built by (system / team) | Rules and letters | Needs |
|---|---|---|---|---|
| P1 | A customer can pause and resume, with the plan end moved to match | Plans team | R1 (a), (b), R2 | — |
| P2 | The CSP sees each pause and cannot book a visit during one | Partner app team | R1 (c), R3 | P1 |

**Test gates.** Phase gate: the phase's own ACs pass, and every P1 AC passes again on the same build. Full feature test: every AC of every phase, together, end to end. Then release once.
