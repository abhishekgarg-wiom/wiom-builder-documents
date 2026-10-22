# AC Evaluation — score, question, revise

Run this on the PRD's acceptance criteria (§3 story blocks and §4 cross-cutting groups). Judge first; rewrite second. Run it: inside Generate after ACs are drafted; on the Evaluate ACs command; inside the lint (L9 for scores, Part 2 again at J4); on an Update run, for new and changed ACs; on Restructure, inside Step A; on Find gaps, for ACs a fix or a decision changes; and at Finalise, where every AC must be Ready.

Be strict. An AC that "reads fine" but that a developer and a tester could read two ways is a failure, not a pass.

## Part 1 — score each AC

Score 1–5 on six dimensions:

1. **Testable.** A tester can prove pass or fail without asking anyone.
2. **Unambiguous.** No vague words. Banned outright (this list is the one home of the banned words; the template and the script point here): fast, properly, gracefully, user-friendly, appropriate, correctly, seamless, robust, should handle, "etc.". Quote every one you find. If a quality matters, its number must be stated. Terms follow the Wiom global terminology files (read in Step 0) and §1: a synonym in place of an official term is a vague word too — quote it.
3. **One test.** One Given and one When per AC. The Then may hold several assertions as long as each follows from that one When. Two Whens, a chain of Whens, or a Then that needs a second trigger fails: split it.
4. **Measurable.** Amounts, dates, names and timings are concrete. Configured values cite §6 with the default in brackets — "within C-04 (5 s)". A bare configured number and a placeholder both fail. **Verify the arithmetic:** recompute every date, duration and amount from the AC's stated inputs; two ACs describing the same entity must agree; and at least one example per limit must not divide evenly — round numbers hide rounding rules.
5. **Observable at the right point.**
   - *Existing system touched:* the Then names the exact fact a tester reads — state, stored value, status shown, message — with its expected values, in product words. A table, field, code or setting name in the AC is a failure (it belongs in the engineering note). "Unchanged" with no named fact is a failure. Each such fact has an observation-map row in the engineering note.
   - *New service or feature*: the Then asserts domain-term outcomes — the response, the stored fact, the visible effect, named per §1 and the Wiom global terminology. Naming tables, classes or widgets for the new build is a failure: that design belongs to the implementer.
   - *Regression ACs*: "unchanged" or "as before" must name **what** is observed — a message, a screen, a status, a stored value — in product words, grounded in an engineering-note row. If the unchanged system has no reference, the claim is unverifiable: ask the PM for one or mark the item OPEN.
6. **Complete.** Given carries the precondition as a system condition. When names the actor — a person, a role, or a named clock — and a trigger the tester can cause. "When it succeeds", "when X is checked" and passive Whens fail. If the actor is a role, check the roles excluded do not catch a role permitted elsewhere. Then carries the expected result. Nothing left for the reader to assume.

Verdict per AC: **Ready** (all ≥4) · **Needs work** (any 2–3) · **Reject** (any 1).

## Part 2 — assess the set

- **Missing negative paths:** invalid input, empty state, permission denied, timeout, duplicate submission, concurrency. Check each against §3 and §4; the fixed groups (AC-DUP, AC-RACE, AC-FAIL) should already hold most — name what is absent.
- **Missing edges:** for every limit, the min, max, one below min, one above max, zero and empty cases, plus at the instant and one past for a time limit (AC-BV group; see the keep-list).
- **Duplicate pass.**
  - Compare **every AC with every other AC** (not just new ones), helped by the script's candidate list (S10).
  - **One AC per obligation** by default — each lettered MUST and each MUST NOT item. A second AC for the same obligation needs a branch the first does not test (name it) or a keep-list case. This list is the home of that rule and of the keep-list; other files point here.
  - Same Given (same data) and same When (same actor, trigger, instant) → merge: one AC, all Thens, Verifies is the union. Keep the rule-level ID (AC-Rn-m) over a group ID; otherwise keep the lower ID. Repoint every reference to the removed ID, and log it in change log part A. Never merge across phases.
  - One AC's whole check contained in another's → drop the smaller; add its obligation to the larger's Verifies.
  - A group AC whose case a rule-level AC already tests → drop it; the rule-level AC cites the Gn / C-nn / Bn.
  - **Keep-list (never merged away, never dropped):** exact-boundary values — every AC-BV edge case: the six (min, max, one below min, one above max, zero, empty), plus at the limit or instant and one past; same-instant races; duplicate triggers; configuration changes; range and cross-parameter refusals; and named branches of one obligation.
  - Over-coverage: an obligation with more than one AC, none on the keep-list or a named branch → cut to one.
  - **Before any cut or "drop the smaller":** never cut an AC that is the last AC for any ID in its Verifies (C-nn included) or for any L7 required case (lint checklist), or that uses a different kind of Given data from the AC that would replace it. A keep-list AC is never "the smaller".
  - Two ACs asserting different outcomes for the same condition → contradiction, to the PM.
  - After any cut: run the script; no obligation, guardrail, Tn or Bn may lose its last AC.
- **Unstated assumptions** — anything an AC relies on that no rule, transition or engineering-note reference establishes. These become questions for the PM.
- **Out-of-scope test** — an AC testing behaviour outside the §2 Boundary. Move it out or widen the Boundary, with the PM.

## Part 3 — output

Report in this order:

A. **Scorecard:** AC id | six scores | verdict.
B. **Defects:** each with the exact quoted text and why it fails.
C. **Open questions for the PM,** ranked by risk.
D. **Rewrites** of every non-Ready AC, in Given/When/Then, preserving the original intent and inventing nothing. For an unknown value: if the PM gave a range or direction, take the conservative end and mark it per the skill's marking rule; with no anchor at all, insert `[CLARIFY: …]` — never guess, and never mirror another parameter for symmetry. Treat identically-unanswered questions identically.
E. **Duplicate pass:** pairs found · action (merged / pointed / kept, with reason) · IDs removed.

## Part 4 — the loop

1. Present the report. Put the open questions and `[CLARIFY]` items to the PM.
2. Apply the PM's answers; any AC still holding a `[CLARIFY]` gets Status **OPEN** — it cannot survive finalise (zero OPEN at sign-off).
3. Re-score the revised ACs. Repeat until every AC is Ready, or is OPEN with a `[CLARIFY]` the PM could not answer now. This is how the loop ends in Generate and Update (and on the Evaluate ACs command). Only Ready passes the Finalise gate: an OPEN AC blocks sign-off.
4. Content you supplied in a rewrite that the PM did not state follows the marking rule: `⚠️ *AI GENERATED — review*` plus a row in the review section.

On an Update run, score only new and changed ACs, **and run the duplicate pass of those ACs against the full set** before saving; on Generate, Re-lint and Finalise, score the full set.

Two §3 rules this rubric does not score — the lint owns them: restated guardrails (J5) and mechanism language for the new build (J3). An AC-only run does not clear them.
