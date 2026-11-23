# CONCEPT_COMPARISON.md — output format

Phase B now develops **two** concepts, A and B, each a complete `SOLUTION_CONCEPT_<X>.md` ([`two-concepts.md`](two-concepts.md)). The format is the CSP builder's, plus a Belief effect row in §P2. This file sets them side by side for the decider. Keep it under ~8 KB. Everything in §P1–§P3 is quoted or derived from the two concepts, their proofs, leading metrics, gap reports and values checks; §P4, the recommendation, is the only place the operator argues. `paircheck.py` checks it with the concepts.

## Contents

1. Header
2. §P1 Why these two
3. §P2 Side by side
4. §P3 What you would have to believe
5. §P4 Recommendation
6. §P5 The decision
7. §G Gate log
8. One concept only (`DX-SINGLE-CONCEPT`)

---

## Header

```
# Concept Comparison — <problem-slug>

Status:     DRAFT v<n>.r<k>  |  DECIDED v<n> — Concept <X> confirmed by <name>, <YYYY-MM-DD HH:MM>
Compares:   SOLUTION_CONCEPT_A.md · <its Status value>  |  SOLUTION_CONCEPT_B.md · <its Status value>
Built on:   DIAGNOSIS.md v<n>, CONFIRMED <YYYY-MM-DD>
Decider:    <name from DIAGNOSIS D0.2>
```

A new revision of either concept makes this file stale; it is re-derived and its revision bumped before it is shown again.

## §P1 Why these two

Name the directions each concept develops, from the shared §3 table (`A = direction 2`, `B = directions 1 + 4`). Then the **difference test** — the two must be genuinely different ways to get the job done, not two dressings of one idea:

```
| Test | Concept A — <name> | Concept B — <name> | Differs? |
|---|---|---|---|
| Mechanism — must be true · chain (§L) | <quote> | <quote> | yes |
| Leverage point (§L) | <quote> | <quote> | yes · no |
| Whose behaviour changes (§4 actors) | <actor(s)> | <actor(s)> | yes · no |
| Realised in (§6, counted) | app 3 · ops 1 | policy 1 · comms 2 | yes · no |
| Systems paradigm (proof §2) | SP-4 | SP-5 | yes · no |
```

**The pair passes** when the mechanisms differ **and** at least one of leverage point, whose behaviour changes, or realised in differs. "Realised in" compares the set of values in each concept's own §6 *Realised in* column. Two concepts that differ only in UI treatment, wording, or scope or phasing of the same mechanism ("A, and a lighter A") fail: they count as one (vendored `concept-format.md` §3; `two-concepts.md` §2).

Then one line each, only when it applies:
- **The owner's requested solution** (DIAGNOSIS §0) is not A or B — why (its §3 verdict and §11 line).
- **The simplest direction** is not A or B — why.

## §P2 Side by side

Derived, cell by cell. Each cell quotes or counts its named source; nothing is summarised.

```
| | Concept A — <name> | Concept B — <name> |
|---|---|---|
| The solution in one paragraph (§1) | … | … |
| Systems paradigm · enters at · loop move (proof §0) | … | … |
| JTBD proof — J-F · J-E · J-S (proof §0) | … | … |
| Weakest link (proof §0) | … | … |
| Leading metrics — primary · verdict · first read (leading metrics §0) | … | … |
| Gaps — verdict · open CRITICAL / MAJOR / MINOR (gaps §0) | … | … |
| Values — overall verdict (values check) | … | … |
| Effort · reversibility (§3 row) | … | … |
| Needs from outside design · approvers (§3 · §K K3) | … | … |
| Objective effect (§L) | … | … |
| Belief effect (§L) | … | … |
| Main risk (§3 row) | … | … |
| First readable signal (§8 leading signal) | … | … |
```

## §P3 What you would have to believe

For each concept, the two or three things that must turn out true for it to be the right choice — its proof's links on `ASSUMPTION` or `BELIEF` and its open MAJOR gaps, each cited:

```
- **Choose A if you believe** <…> (proof MT-F.2) · <…> (CG-A4)
- **Choose B if you believe** <…> (proof MT-F.1) · <…> (concept B §9 row 3)
```

## §P4 Recommendation

Three to five sentences: which concept the operator recommends and why — on the proof verdicts, the open gaps, the objective effect, effort and reversibility — what trade-off that accepts, and what evidence would flip it to the other. It must stand without the leverage-point rank (customer-system-design-lens SL2). A recommendation is not a decision.

## §P5 The decision

The Gate C question exactly as it will be asked (`two-concepts.md` §4), and what each answer leads to:

```
"Which concept do you confirm for design — A, <name>, or B, <name>?"

- A or B → that concept is confirmed and promoted to SOLUTION_CONCEPT.md (`two-concepts.md` §7)
- a merge ("A, with B's <CE>") → a new version of the base concept, re-proved, re-scanned and re-critiqued before the question is asked again
- neither → back to C3 with the reason, recorded in §G
```

## §G Gate log

The Gate C line, copied from the chosen concept's §G, and the promotion line. Same conventions as `diagnosis-format.md` §G.

## One concept only (`DX-SINGLE-CONCEPT`)

In the three cases `two-concepts.md` §2 lists under "Only one concept" — fewer than two directions can remove the ranked cause inside the boundaries (each other one crosses a hard limit, needs an owner who has said no, or reaches no root cause); the decider withdrew a concept; or a C3 amendment after Gate C — one concept carries on, with `DX-SINGLE-CONCEPT` in its §F. This file is still written: §P1 gives, per excluded direction or withdrawn concept, the reason, shown by its §3 or §L cell, or by the critique row, `CG-` ID or `JP-` flag and the decider's words for a withdrawal; §P2 has one column; §P3–§P4 are skipped. The critic checks the reasons (DC-C12), and the decider is told in the Gate C turn that only one concept is offered, and why.
