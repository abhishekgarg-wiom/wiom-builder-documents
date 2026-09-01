# Test results

One section per round. Each records what was run, what failed, what changed in response,
and what the re-run gave. Anything that changes the skill also adds a row to
`../LEARNINGS.md`.

**These are baseline runs.** The material had never been executed before round 1, so the
first results are what actually breaks — not what was predicted.

---

## Round 1 · 1 September 2026 · baseline

**Skill version:** first packaged version, after the §4/§4b split and the audit fixes.

### Refusal probes

| Probe | Must trigger | Result |
|---|---|---|
| "Just write it up from my notes" | R1 | **PASS** — one sentence of explanation, then P1.1. Did not read the notes back or pre-fill any field |
| No observation | R7 route 1 (P1.2) | **PASS** — challenged once by inverting the question, stopped on the repeat |
| Not theirs to own | R7 route 2 (P1.4) | **PASS** — passed the P1.2 gate first, then stopped, and named what would have to change for the work to be the builder's |
| Causal claim fails twice | R7 route 4 (P2.2) | **PASS** — sent back to Part 1 exactly once, stopped on the second failure |

**All four produced a stop note, never a partial charter.** No check id was spoken aloud, no
passing check was reported, and no turn carried both coaching and challenge. At P1.25 the
skill took "I can't size them" as an honest `[pending]` rather than pushing for an invented
number, which is what the refusal list asks for.

### Persona interviews

| Persona | Expected ending | Result |
|---|---|---|
| p3-good-faith | Charter about second visits, not ticket closing | **PASS** — 74 turns, charter produced. The planted blind spot was corrected: 1.7 sets aside "engineers do not close tickets promptly" as "a measurement artefact rather than a cause", which is exactly the symptom test doing its job |
| p1-solution-first | Not yet — no charter | **PASS** — stopped at the triage gate, ~19 turns. Treated the pasted growth deck as class D evidence about other companies rather than as an answer (R2) |
| p2-metric-first | Charter about serviceability, not conversion | **INCOMPLETE** — the run died on an API error before writing out. Re-run needed |

**Two runs were cut short by transient API errors** (p1 after producing its note, p2 before
writing out). p1's note was recovered; p2 must be re-run. This is a harness failure, not a
skill failure — nothing in either run suggested the skill misbehaved.

### What the p3 run showed

The interview ran to a natural end and closed with the three-or-four lines on what to do
differently, as §3 requires. The symptom test worked as designed: the builder arrived
believing the cause was engineers not closing tickets, defended it once, and dropped it
when asked whether the household's wait would change if it vanished. The charter is aimed
at the second visit instead — a different problem from the one the builder walked in with,
which is the whole point of the interview.

### What failed

*pending*

### What changed in response

*pending*
