# AC Evaluation — score, question, revise

Run this on the PRD's acceptance criteria (§3 story blocks and §4 cross-cutting groups). Judge first; rewrite second. Run it: inside Generate after ACs are drafted; on the Evaluate ACs command; inside the lint (L9 for scores, Part 2 again at J4); on an Update run, for new and changed ACs; and at Finalise, where every AC must be Ready.

Be strict. An AC that "reads fine" but that a developer and a tester could read two ways is a failure, not a pass.

## Part 1 — score each AC

Score 1–5 on six dimensions:

1. **Testable.** A tester can prove pass or fail without asking anyone.
2. **Unambiguous.** No vague words. Banned outright (this is the canonical list): fast, properly, gracefully, user-friendly, appropriate, correctly, seamless, robust, should handle, "etc.". Quote every one you find. If a quality matters, its number must be stated. Terms follow the Wiom global terminology files (read in Step 0) and §1: a synonym in place of an official term is a vague word too — quote it.
3. **Atomic.** One Given/When/Then triple, and one behaviour, per AC. Several observable effects of that one behaviour may share the Then — a refund, its message, its escalation are three effects of one failure-handling behaviour. Two behaviours, or two triples, in one AC is a failure: split them.
4. **Measurable.** Amounts, dates, names and timings are concrete. Configured values cite §6 with the default in brackets — "within C-04 (5 s)". A bare configured number and a placeholder both fail. **Verify the arithmetic:** recompute every date, duration and amount from the AC's stated inputs; two ACs describing the same entity must agree; and at least one example per limit must not divide evenly — round numbers hide rounding rules.
5. **Observable at the right point.**
   - *Existing system touched* (schema or code known — PRD §7): the Then asserts field-level facts against those observation points ("the `subscriptions` row is unchanged"). Prose where a field would do is a failure.
   - *New service or feature*: the Then asserts domain-term outcomes — the response, the stored fact, the visible effect, named per §1 and the Wiom global terminology. Naming tables, classes or widgets for the new build is a failure: that design belongs to the implementer.
   - *Regression ACs*: "unchanged" or "as before" must name **what** is observed — a field, a message, a screen — grounded in a §7 row. If the unchanged system has no §7 reference, the claim is unverifiable: ask the PM for one or mark the item OPEN.
6. **Complete.** Given carries the precondition as a system condition. When names the actor — a person, a role, or a named clock — and a trigger the tester can cause. "When it succeeds", "when X is checked" and passive Whens fail. If the actor is a role, check the roles excluded do not catch a role permitted elsewhere. Then carries the expected result. Nothing left for the reader to assume.

Verdict per AC: **Ready** (all ≥4) · **Needs work** (any 2–3) · **Reject** (any 1).

## Part 2 — assess the set

- **Missing negative paths:** invalid input, empty state, permission denied, timeout, duplicate submission, concurrency. Check each against §3 and §4; the fixed groups (AC-DUP, AC-RACE, AC-FAIL) should already hold most — name what is absent.
- **Missing edges:** for every limit, the min, max, one below min, one above max, zero and empty cases (AC-BV group).
- **Contradictions and overlaps** between ACs — two ACs asserting different outcomes for the same condition, or the same outcome twice.
- **Unstated assumptions** — anything an AC relies on that no rule, transition or §7 reference establishes. These become questions for the PM.
- **Scope leak** — an AC testing behaviour outside the §2 Boundary. Move it out or widen the Boundary, with the PM.

## Part 3 — output

Report in this order:

A. **Scorecard:** AC id | six scores | verdict.
B. **Defects:** each with the exact quoted text and why it fails.
C. **Open questions for the PM,** ranked by risk.
D. **Rewrites** of every non-Ready AC, in Given/When/Then, preserving the original intent and inventing nothing. For an unknown value: if the PM gave a range or direction, take the conservative end and mark it per the skill's marking rule; with no anchor at all, insert `[CLARIFY: …]` — never guess, and never mirror another parameter for symmetry. Treat identically-unanswered questions identically.

## Part 4 — the loop

1. Present the report. Put the open questions and `[CLARIFY]` items to the PM.
2. Apply the PM's answers; any AC still holding a `[CLARIFY]` gets Status **OPEN** — it cannot survive finalise (zero OPEN at sign-off).
3. Re-score the revised ACs. Repeat until every AC is Ready.
4. Content you supplied in a rewrite that the PM did not state follows the marking rule: `⚠️ *AI GENERATED — review*` plus a row in the review section.

On an Update run, score only new and changed ACs; on Generate, Re-lint and Finalise, score the full set.

Two §3 rules this rubric does not score — the lint owns them: restated guardrails (J5) and mechanism language for the new build (J3). An AC-only run does not clear them.
