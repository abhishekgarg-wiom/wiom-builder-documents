# Two concepts, one choice — this builder's overlay on problem-diagnosis

Status: **DRAFT — awaiting Ashish Agrawal's lock** (written 2026-10-26). Paths are relative to the *Wiom Customer Design Builder V1.0 (C+I)* folder root.

## Contents

1. Why this file exists
2. The pair
3. Format rules for the two concept files
4. Gate C, as this builder reads it — and rule R12
5. Phase B, as this builder reads it
6. Withdrawing a concept
7. Promotion at Gate C
8. Mechanical checks
9. Runs from before the pair

---

## 1. Why this file exists

The CSP builder (`wiom-tech/wiom-builder-documents` → `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/` — its home since the 2026-10-15 rename; the Lane Map's CSP row still gives the older `Wiom Design Builder V1.0 (C+I)/` name, and `_build/VENDORED.md` still vendors from `Wiom Design Builder V.0/`) changed its conceptual stage on 2026-10-26: C3 writes **two** genuinely different concepts, proves each against the JTBDs, scans each for gaps, and the decider confirms one at Gate C. This builder runs the same architecture.

In the CSP builder those rules live inside problem-diagnosis (its `concept-format.md` "Two concepts", `SKILL.md` §4 and §7, rule R12). Here problem-diagnosis is **vendored byte-identical** and never edited (`_build/VENDORED.md`), so the same rules live in this overlay, beside the procedure that applies them (`SKILL.md` in this folder). Read the vendored files through this overlay, exactly as §L is read through `customer-system-design-lens` §1: where the vendored text says "the concept", "`SOLUTION_CONCEPT.md`" or "the recommended direction" during C3–C4, read it per concept as below. Where this file and a vendored file disagree on the two-concept rules, **this file governs in this builder** — the disagreement is the declared vendor gap (`_build/VENDORED.md`, item 4), not a conflict to resolve mid-run.

## 2. The pair

From the §3 directions, after the lens has been applied to each:
- **Concept A** develops the operator's leading direction (or combination).
- **Concept B** develops the strongest direction that works through a **different mechanism**: a different chain, and a different leverage point, a different actor whose behaviour changes, or a different realisation (app, chat, comms, ops, policy, backend).
- A pair that differs only in UI or chat treatment, wording, or the scope or phasing of one mechanism is one concept, not two. `CONCEPT_COMPARISON.md` §P1 records the difference test ([`comparison-format.md`](comparison-format.md)).
- Prefer a pair that spans the trade-off the decider actually faces — for example the simplest direction against the deeper-leverage one, or an app change against a non-app one.
- **Direction numbers, concept letters.** §3 and §L number their directions `1`, `2`, `3` …; the letters A and B belong to the concepts only.
- **Only one concept** (`DX-SINGLE-CONCEPT`, raised in the remaining concept's §F with its reasons; comparison-format, last section) in three cases only:
  - fewer than two directions can remove the ranked cause inside the boundaries (each other one crosses a hard limit or a Customer OS rule with no redesign, needs an owner who has said no, or reaches no root cause) — write `SOLUTION_CONCEPT_A.md` alone, with `Concept: A of 1`, and give the reason for each excluded direction;
  - the decider withdrew a concept that could not be offered (§6);
  - a C3 amendment after Gate C (`SKILL.md` §4 step 5).

## 3. Format rules for the two concept files

Each concept is a complete `SOLUTION_CONCEPT_<X>.md` per the vendored `concept-format.md`, with §L placed between §11 and §12 per `customer-system-design-lens` §1. On top of that:

- **Header.** `Status:` is `DRAFT v<n>.r<k>` · `CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>` · `NOT CHOSEN v<n> at Gate C, <YYYY-MM-DD HH:MM>`. Add `Concept:     <A|B> of 2 — <a short plain-words name>` (`A of 1` under `DX-SINGLE-CONCEPT`). Each concept has its own version and revision. After Gate C, `SOLUTION_CONCEPT.md` adds one line under `Status:` — `Chosen:     Concept <X> — <name>, from SOLUTION_CONCEPT_<X>.md (CONCEPT_COMPARISON.md DECIDED v<n>)` — and is otherwise identical to the chosen file.
- **Shared sections**, written once and copied **word for word** into both files: the `Built on:` and `Decider:` header lines, the carried risks under the header, §2, §3 and the §L table. §2 names every root cause **either** concept goes after; each concept's §6 says which it answers and which it defers. A change to a shared section is made in both files in the same turn and bumps both revisions. Once a concept is NOT CHOSEN or withdrawn it is frozen, and this rule no longer binds the concept that carries on.
- **The concept's own sections**: §1, §4–§12, §K, §F, §G, the `Status:`, `Concept:` and `Concept conditions:` lines, and §L's closing paragraph, which becomes **Why this concept holds** (`customer-system-design-lens` §3).
- **§3 Verdict** is one of `Concept A` · `Concept B` (`Concept A (part)` for each direction of a combination) · `Deferred — §11`.
- **§4 opening** names the direction this concept develops and why it was worth developing. The recommendation *between* the two lives in `CONCEPT_COMPARISON.md` §P4, never here.
- **§11** lists the sibling concept's direction as `developed as Concept <Y>`, so the chosen file still records the road not taken.
- **Element IDs.** Each file numbers its own `CE-<n>` from 1. Where both concepts are in view (the comparison, the board, a critique), qualify them: `A:CE-3`.
- **Companions, per concept:** `JTBD_PROOF_<X>.md` (customer-jtbd-proof), `LEADING_METRICS_<X>.md` (customer-leading-metric-proof), `CONCEPT_GAPS_<X>.md` (customer-concept-gap-finder), `CONCEPT_VALUES_CHECK_<X>.md` (customer-wioms-way). The pair as a whole has `CONCEPT_COMPARISON.md`. A companion stamped with an older revision than its concept is stale — unless every revision in between is record-only.
- **Record-only revisions.** A write that only (a) records a decider's answer, stance or accepted gap in §K, §10, §9, §F or §G, or (b) carries the proof's §6 assumptions and sensors, or the leading metrics' §5 hand-off, into §8, §9 and §12 word for word, changes nothing the proof, the leading metrics, the gap scan or the comparison read. It bumps the revision as every write does, and is logged in that concept's §G as `- <YYYY-MM-DD HH:MM> · v<n>.r<k> — record-only: <what was recorded>`. Companions stay current across record-only revisions; the checkers read those lines. Any other write is a content revision and makes every companion stale.
- **Archived copies.** Versioned files — the concepts, the comparison, the board — are archived as `<NAME>.v<n>.md` (`.html`) before a new version overwrites them; reports re-run per revision — the proofs, leading metrics and gap reports — as `<NAME>.<YYYYMMDD-HHMM>.md`. Never overwrite and never delete.
- **Lean.** Each concept stays under ~15 KB, not counting §G (vendored problem-diagnosis §7, "Keep the concept lean").

## 4. Gate C, as this builder reads it — and rule R12

Vendored problem-diagnosis §4 lists C-1 to C-4 for one concept. Here they read as below. C-1 to C-3 and C-5 to C-7 hold for **each concept offered** (a concept that fails one is fixed, or withdrawn on the decider's word, before the gate question); C-4 is the choice.
- **C-1.** `SOLUTION_CONCEPT_A.md` and `SOLUTION_CONCEPT_B.md` are each complete (vendored `concept-format.md`, §L per the lens, §3 above), built on the confirmed diagnosis version; `CONCEPT_COMPARISON.md` is complete per `comparison-format.md`; `paircheck.py` passes. (One concept only under a recorded `DX-SINGLE-CONCEPT`.)
- **C-2.** Every ACTIVE concept check (bank section K) whose condition holds has a result in that concept's §K. A MUST check that raised a decision needs the decider's answer; a stance only on SHOULD checks.
- **C-3.** The CONCEPT critique of the current pair passes for that concept and for the pair checks (customer-diagnosis-critic-agent). A concept whose critique is BLOCK is not offered: it is fixed, or withdrawn on the decider's word (§6).
- **C-4.** The decider has **explicitly** confirmed one concept by name. Record `CONCEPT CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>` with their words, where v<n> is the chosen concept's version and the words name it.
- **C-5.** The concept's `JTBD_PROOF_<X>.md` is current and passes `proofcheck.py`, and its functional JTBD is not NOT PROVEN. An emotional or social JTBD that is NOT PROVEN passes only as a recorded `DX-STANCE-JP-<E|S>`, carried in concept §9 (customer-jtbd-proof §6).
- **C-6.** The concept's `CONCEPT_GAPS_<X>.md` is current and passes `gapcheck.py`; it has no OPEN CRITICAL gap, and every OPEN MAJOR gap is closed in a new version (and re-scanned) or accepted by the decider in their own words before the gate question (§5), recorded as `DX-STANCE-CG-<id>` in concept §9 and §G (customer-concept-gap-finder §5). 
- **C-7.** The concept's `LEADING_METRICS_<X>.md` is current and passes `metriccheck.py`, and its primary leading metric is not CANNOT SHOW — or the decider has accepted that in their own words before the gate question (§5), recorded as `DX-STANCE-LM-F` in concept §9 and §G (customer-leading-metric-proof §4). `paircheck.py <run-dir> --gate` checks C-5 to C-7 for every concept offered.

**The gate question.** "Which concept do you confirm for design — A, <name>, or B, <name>?" answered "A" (or "B, <name>"). "Looks ok", "both are good", "you pick", a thumbs-up to a long message, or silence do **not** count: ask again. A merge ("A, but with B's CE-2") is a change, not a confirmation — a new version of the base concept, proved, scanned and critiqued before the question is asked again. "Neither" returns to C3 with the reason in the comparison's §G.

**The gate turn** (vendored §4, read per pair): the concept-check, §10 and gap decisions are settled first (§5 step 6), and `paircheck.py --gate` passes. Then run the critic on the current pair and, in the same turn, show — on the board where the environment can render it — the comparison's §P2 table; for each concept, its §1 paragraph, its to-be and system flowcharts, its proof receipt, its leading-metric receipt (the primary metric, its verdict and first read), its gap highlights and its belief claim (§L Belief effect); and the comparison's §P4 recommendation. Then put the critic's questions, or ask the gate question.

**R12. Two concepts, one choice.** Phase B offers two genuinely different concepts, each with its own JTBD proof, leading metrics and gap scan — or one, only under a recorded `DX-SINGLE-CONCEPT` with its reasons. The decider chooses one by name; only the promoted `SOLUTION_CONCEPT.md` goes downstream. The operator never picks, merges or withdraws a concept on the decider's behalf, and never offers a concept whose functional JTBD is NOT PROVEN or that carries an open CRITICAL gap. It binds alongside the vendored R1–R11 (`SKILL.md` CR1).

## 5. Phase B, as this builder reads it

The vendored §7 steps, read per pair (`SKILL.md` C3 gives the operator's order):
1. **Read what binds you** — unchanged (through `SKILL.md` §5's alias note).
2. **Generate at least three genuinely different directions** — unchanged.
3. **Compare and choose the pair.** Apply customer-system-design-lens to every direction (the §L table). Where §7 says "recommend one direction", choose Concept A and Concept B (§2) and record every other direction as deferred.
4. **Write both concepts** — shared sections once, word for word (§3); then, per concept, the vendored step 4 in order, plus §L's closing paragraph.
5. **Check, prove and scan each concept**, in this order: (a) the concept checks (bank section K) per concept — where the bank says "the recommended direction", read "this concept's direction"; a check with the same result for both is recorded in both and its decision asked once; (b) the values verdict per concept (customer-wioms-way); (c) the JTBD proof (customer-jtbd-proof, `proofcheck.py`); (d) the leading metrics (customer-leading-metric-proof, `metriccheck.py`) — one primary metric on the functional chain, at most two secondary, each proved to move the good way before the impact metric, anchored to the milestone spine; (e) the cold gap scan (customer-concept-gap-finder, `gapcheck.py`) — close what can be closed in a new revision, then re-prove, re-measure and re-scan, **at most two revision rounds per concept** for the same flag; (f) the comparison (`CONCEPT_COMPARISON.md`, `paircheck.py`).
6. **Present the pair and settle the decisions.** First presentation: the comparison's §P2 and §P4; per concept its §1, flowcharts, proof receipt, primary leading metric, gap highlights and belief claim; the directions table; the risks carried from the diagnosis. Then settle the concept-check and §10 decisions and every open MAJOR gap, `JP-` flag and `LM-` flag that reached the decider. **A MAJOR gap is accepted, an emotional or social JTBD accepted as NOT PROVEN, or a primary leading metric accepted as CANNOT SHOW, here — before the gate question, never in it** — recorded as `DX-STANCE-CG-<id>`, `DX-STANCE-JP-<E|S>` or `DX-STANCE-LM-F` in that concept's §9 and §G with the decider's words. Recording an answer or a stance without changing anything else is a record-only revision (§3). A decision on one concept is not a decision on the other; where it applies to both, the decider says so and it is recorded in both. Ask one at a time any decision that could change a concept's direction or which concept the comparison recommends.
7. **The Gate C turn** (§4): `paircheck.py --gate`; critic on the current pair; the pair re-shown; the gate question. After the yes, promote (§7).
8. **Iterate.** Every change to a concept after a critique makes a new revision of that concept; its proof, leading metrics and gap scan are re-run, the comparison re-derived, and every new pair is critiqued before a gate question is asked (a re-run may be scoped to the changed concept). Typo and formatting fixes, stance-only entries and record-only revisions skip the re-run.

## 6. Withdrawing a concept

Withdrawing is the decider's call, never the operator's (R12). When a concept cannot be offered — its critique is BLOCK, its functional JTBD is NOT PROVEN, or it has an open CRITICAL gap, after the two-round cap — ask the decider: fix it, or withdraw it? On "withdraw": move `SOLUTION_CONCEPT_<X>.md` and its companions aside as `<NAME>.WITHDRAWN.v<n>.md`; raise `DX-SINGLE-CONCEPT` in the remaining concept's §F with the decider's words in §G and the finding it rests on (critique row, `CG-` ID or `JP-` flag); update the comparison (comparison-format, last section). The remaining concept keeps its letter.

## 7. Promotion at Gate C

After the decider's explicit choice, in the same turn:
1. the chosen file's `Status:` becomes `CONFIRMED v<n> by <name>, <YYYY-MM-DD HH:MM>`; the other's becomes `NOT CHOSEN v<n> at Gate C, <YYYY-MM-DD HH:MM>`;
2. the chosen file is copied to `SOLUTION_CONCEPT.md`, adding only the `Chosen:` line under `Status:`; `CONCEPT_VALUES_CHECK_<X>.md` is copied byte for byte to `CONCEPT_VALUES_CHECK.md`;
3. `CONCEPT_COMPARISON.md`'s `Status:` becomes `DECIDED v<n> — Concept <X> confirmed by <name>, <YYYY-MM-DD HH:MM>`, and its `Compares:` line carries both new Status values;
4. `paircheck.py <run-dir> --promoted` must pass; log `APPLIED concept promotion (Gate C) — out: SOLUTION_CONCEPT.md v<n> = SOLUTION_CONCEPT_<X>.md; not chosen: Concept <Y> v<m>`.

From then on, `SOLUTION_CONCEPT.md` is the concept every downstream lane reads, exactly as for a single-concept run. The not-chosen concept and all companions are frozen with it (problem-diagnosis R11).

## 8. Mechanical checks

The four scripts are byte-identical to the CSP builder's; run them from the builder root:

```
python3 01-conceptual-design-agent/skills/customer-conceptual-design-agent/paircheck.py design-runs/<problem-slug> [--gate | --promoted]
python3 01-conceptual-design-agent/skills/customer-jtbd-proof/proofcheck.py design-runs/<problem-slug> <A|B>
python3 01-conceptual-design-agent/skills/customer-leading-metric-proof/metriccheck.py design-runs/<problem-slug> <A|B>
python3 01-conceptual-design-agent/skills/customer-concept-gap-finder/gapcheck.py design-runs/<problem-slug> <A|B>
```

`paircheck.py` verifies the shared sections are identical, §3's verdicts name both concepts, the pair is not a UI-only variant, the comparison and every companion are current; `--gate` checks C-5 to C-7; `--promoted` checks the promotion. All four pass before any presentation, critic run, board render or Gate C turn (`SKILL.md` CR11).

## 9. Runs from before the pair

A run confirmed with one `SOLUTION_CONCEPT.md` and no pair is not made STALE by these rules, just as a bank change never makes a confirmed diagnosis STALE (problem-diagnosis R11), and I0's gap test does not count the missing pair as a gap. **Any re-entry at C3 on such a run** — reuse with gaps (`SKILL.md` §4 step 2; every V.0 run takes this path, having no §L) or a return-path amendment — continues under today's rules in single mode, so Gate C can run: the old concept becomes `SOLUTION_CONCEPT_A.md` (`Concept: A of 1`) under `DX-SINGLE-CONCEPT` (reason: re-entry on a confirmed pre-pair concept); it gets what I0 found missing (§L, the values check), its JTBD proof, leading metrics and gap scan, and a single-mode comparison; then C4, Gate C and promotion as for any concept. No Concept B is written unless the decider asks for a fresh pair. Without this, the pair checks (`SKILL.md` CR11) and the two-concept board could never pass for a reused run.
