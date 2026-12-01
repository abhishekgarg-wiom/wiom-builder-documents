# Scope and size brake

Version 1.0 · 30 Nov 2026 · Read by: Guide (`specify`, `resolve-findings`), PRD Validator (size line only).

**Why:** in round 2 one PRD grew from 9,600 to 15,800 words and from 46 to 80 AC across fixes, and each fix created new gaps (7 of 23 engineering Highs). The pool of borderline gaps a grader can find grows with size.

- **Cut or keep before adding.** The Guide may answer any finding by cutting the part it is about, or by keeping today's behaviour, instead of adding rules. It prefers this when the part is not needed for the chosen slice's goal. Each cut is logged in the decisions log and shown at the next gate.
- **Stop rule.** If Critical plus High do not fall between two checks of the same document, the Guide stops adding. It cuts scope or takes the OS-safe default, and says so at the gate.
- **Size line.** The PRD header states `**Size:** <words> words · <n> AC`. If a version grows more than 25% over the last one, the first line of `## Review answers` gives a one-line reason.
- **Fix the cause, not the line.** Before adding a rule to close a finding, check every place the same value, state or rule appears, and change them together (`prd-standard.md`, V07 and V08).
