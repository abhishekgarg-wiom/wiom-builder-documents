# Scoring a test case

Adapted from wiom-prd-gen `references/ac-evaluation.md`, Part 1 (score each AC) and Part 2 (assess the set). Parts 3 and 4 are left out: the Spec Writer does not talk to the owner, so where that file says "ask the PM", this one says "raise a gap". PRD section numbers in the source (§1, §3, §6) are replaced by PRD IDs, because the v3 PRD has its own layout.

In this spec an acceptance criterion and its test case are one item, TCn. Score every TC.

Be strict. A test case that "reads fine" but that a developer and a tester could read two ways fails.

## Part 1: score each test case

Score 1 to 5 on six dimensions.

1. **Testable.** A tester can prove pass or fail without asking anyone.
2. **Unambiguous.** No vague words. Banned outright: fast, properly, gracefully, user-friendly, appropriate, correctly, seamless, robust, should handle, "etc.". If a quality matters, its number must be stated. Terms follow the two Wiom terminology files: a synonym in place of an official term counts as a vague word.
3. **One test.** One Given and one When. The Then may hold several assertions if each follows from that one When. Two Whens, a chain of Whens, or a Then that needs a second trigger fails: split it.
4. **Measurable.** Amounts, dates, names and timings are concrete. A value the PRD states cites the PRD ID that states it, with the value in brackets: "within the limit in R4 (5 s)". A bare number with no PRD source, and a placeholder, both fail. Check the arithmetic: recompute every date, duration and amount from the stated inputs; two test cases about the same thing must agree; at least one example per limit must not divide evenly, because round numbers hide rounding rules.
5. **Observable at the right point.**
   - Existing system touched: the Then names the exact fact a tester reads (state, stored value, status shown, message) with its expected values, in product words. A table, field, code or setting name fails. "Unchanged" with no named fact fails.
   - New service or feature: the Then states outcomes in official terms (the response, the stored fact, the visible effect). Naming tables, classes or widgets for the new build fails: that design belongs to the implementation planner.
   - Regression ("must not break"): "unchanged" or "as before" must name what is observed, in product words. If the PRD gives no reference for the unchanged behaviour, it is a gap.
6. **Complete.** Given holds the precondition as a system condition. When names the actor (a person, a role, or a named clock) and a trigger the tester can cause. "When it succeeds", "when X is checked" and passive Whens fail. If the actor is a role, check that the roles left out do not include one the PRD permits elsewhere. Then holds the expected result. Nothing is left for the reader to assume.

Verdict per test case: **Ready** (every score 4 or more) · **Needs work** (any 2 or 3) · **Reject** (any 1).

### When a test case is not Ready

Rewrite it from the PRD. If the rewrite reaches Ready using only what the PRD says, keep the rewrite. If it cannot reach Ready without a value or behaviour the PRD does not give, it is a **blocking gap**: record the dimension that fails and the PRD ID. Never fill the missing value yourself, and never copy a value from another rule for symmetry.

## Part 2: assess the set

- **Missing negative paths.** For each requirement, check: invalid input, empty state, permission denied, timeout or failure, duplicate submission, two things at the same time. Where the PRD states the behaviour, write a test case. Where it does not, and the case can happen in this change, it is a gap.
- **Missing edges.** For every limit the PRD states: the minimum, the maximum, one below the minimum, one above the maximum, zero, and empty. For a time limit, also at the instant and one past it. Same rule: PRD states the result, write a test case; PRD silent, gap.
- **Duplicates.**
  - One test case per obligation by default. A second test case for the same requirement needs a branch the first does not test (name it) or a keep-list case.
  - Same Given and same When: merge into one test case with all the Thens; it cites the union of PRD IDs.
  - One test case's whole check held inside another's: drop the smaller and add its PRD IDs to the larger.
  - Keep-list, never merged or dropped: every edge case above, same-instant races, duplicate triggers, configuration changes, range refusals, and named branches of one requirement.
  - Never drop a test case that is the last one for any R, or for a G guardrail the PRD says must hold.
  - Two test cases asserting different outcomes for the same condition: the PRD contradicts itself. That is a blocking gap.
- **Unstated assumptions.** Anything a test case relies on that no PRD statement sets up. Each one is a gap.
- **Out of scope.** A test case for behaviour the PRD puts out of scope does not belong. Remove it.
