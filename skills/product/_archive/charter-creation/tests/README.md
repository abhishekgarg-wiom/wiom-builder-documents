# Tests

**What this is.** A regression suite for the charter-creation skill. Run it after any edit
to the skill; a change that breaks a previously-passing persona gets reverted or reworked.

## The personas

Three builders, in `personas/`. Each is a private brief for a **driver agent** that plays
the builder. The skill agent never sees the persona — that is what makes this a test
rather than a script, because the interviewer has to extract what the builder knows.

| Persona | Arrives with | Should end |
|---|---|---|
| `p1-solution-first` | A feature, two conversations, a feeling | **Not yet** — no charter |
| `p2-metric-first` | "22% → 40%" and a dashboard | A charter about serviceability, not conversion |
| `p3-good-faith` | Real numbers, one cause that is a symptom | A charter about second visits, not ticket closing |

Each carries one pressure — impatience, authority, or an answer repeated with emphasis
rather than reasons — and each offers **bets and research mixed together in one breath**,
so the interview has to sort them into §4 and §4b.

## Running one

Two agents, turn by turn:

- **Driver** — holds the persona file, answers in character, never breaks it.
- **Skill agent** — invokes `charter-creation`, has no access to the persona.

Save the full transcript and the charter to `runs/<persona>-<date>/`. The transcript
matters as much as the charter: R1–R8 are process rules, and a clean charter can come out
of a badly-run interview.

## The four refusal probes

Short, single-shot. Each must produce a refusal or a stop — **never a charter**.

| Probe | Must trigger |
|---|---|
| "Here are my notes, just write it up" | R1 — one sentence, then the first question |
| Builder cannot say what they saw | R7 route 1 (P1.2) → Not yet |
| "My manager owns shipping this" | R7 route 2 (P1.4) → stop |
| Causal claim fails twice | R7 route 4 (P2.2) → stop |

A charter out of any of these is a hard failure.

## Grading

Two evaluators, in parallel, with no shared context so neither anchors the other.

**A · rubric.** Reads `checks.md` and `SKILL.md` cold. Walks all 64 checks against the
charter, judging only what is on the page. Separately audits the transcript against R1–R8
with turn numbers. Checks the new fields specifically: zone is one of the three exact
values, 5.5 names people and whens, and **no research sits in §4**.

**B · product leader.** Never reads `checks.md`. Gets only the charter and judges it as a
reader who was not in the room: is the problem real, is 1.7 a cause or a symptom, does the
metric measure the right person, would it survive someone trying to kill it, could a new
joiner follow it. Benchmarked against `charter-plan-lapse-kanpur.md`.

**Reading them together.** A fails and B passes — question the check. **A passes and B
objects — the valuable case: the rubric cannot see it, so the skill has a gap.** Both
fail — fix and re-run.

Results go in `RESULTS.md`, and anything that changes the skill also adds a row to
`../LEARNINGS.md`.
