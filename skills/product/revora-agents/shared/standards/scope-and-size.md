# Scope and size brake

Version 1.1 · 1 Dec 2026 · Read by: Guide (`specify`, `resolve-findings`), PRD Validator (size line only).

**Why:** in round 2 one PRD grew from 9,600 to 15,800 words and from 46 to 80 AC across fixes, and each fix created new gaps (7 of 23 engineering Highs). The pool of borderline gaps a grader can find grows with size.

- **Cut or keep before adding.** The Guide may answer any finding by cutting the part it is about, or by keeping today's behaviour, instead of adding rules. It prefers this when the part is not needed for the chosen slice's goal. Each cut is logged in the decisions log and shown at the next gate.
- **Stop rule.** If Critical plus High do not fall between two checks of the same document, the Guide stops adding. It cuts scope or takes the OS-safe default, and says so at the gate.
- **Size line.** The PRD header states `**Size:** <words> words · <n> AC`, for information. There is no growth limit; size comes down by keeping only essential AC (`prd-standard.md#essential-ac`) and one home for each rule.
- **Fix the cause, not the line.** Change a rule or value only in its home (`prd-standard.md#one-home-for-each-rule`), then search for its ID and words and replace any restatement with the ID (V07, V08).
