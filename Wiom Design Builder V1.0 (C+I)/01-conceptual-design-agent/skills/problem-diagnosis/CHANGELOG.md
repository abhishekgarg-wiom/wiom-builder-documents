# problem-diagnosis — why it is the way it is

**Why this file exists.** So the next person to change a question can see why it is there, and what evidence put it there, before they re-argue a decision that was already made. The pattern is borrowed from `charter-creation/LEARNINGS.md` in the product skills: the *why* column is the one that gets written badly. "Updated the question" says nothing.

**Every change to the bank or the skill adds a row.** A change with no row is a change nobody can explain in six months.

## Contents

Origin · Design decisions · Deviations from the template — for Ashish to confirm or reverse · Changes · Considered and not added · Test results · Open questions

---

## Origin

The bank starts from the organisation's **Wiom Problem Diagnosis Template (Final) v1606**, kept verbatim in `source/`. Its five sections are bank sections D1–D5. Every template question is asked, in the template's words, except for the deviations listed under *Deviations from the template* below. Two things were added to the template's questions:
- **Gates** (MUST / SHOULD / CAN) and **conditions** (*Ask when*), so the skill knows what it may never skip and what it asks only when relevant. The template says what to ask; the gates say how hard to push.
- **Good answer** and **Push back when** lines, drawn from the template's own examples and tips, so the operator and the critic hold every answer to the same written standard.

The **additions proposed on 24 Sep 2026** are:
- **D0** (before we start);
- **D1.5**;
- **D3.4–D3.6**;
- **D6** (scope, limits and guardrails);
- **section K**, the concept checks run during Phase B;
- a set of **folded hints** in D1–D5 that sharpen a template question's *Good answer* or *Push back when* without adding a question.

They were built by a research workflow:
- eight independent readers, each over a different source family: persona canon; locked doctrine and settled tradeoffs; systems and evidence principles; workflow inventory and the first pipeline run; attention, comms and measurement; the product problem-solving chain and archived charter interview and Satyam gates; memory of past design work that learned things too late; and the design lanes' own input needs;
- a merge;
- two adversarial skeptics per chunk: one tried to refute each question's impact on the solution, one judged the burden on a busy owner.

The funnel: **85 raw candidates → 53 merged → 17 kept, 19 folded into template questions, 17 dropped.** Where each research cluster (C-number) landed:
- **The 17 kept:**
  - C01 → D0.1
  - C31 → D0.2, and its approvals half → K3
  - C04 → D1.5
  - C14 → D3.4
  - C27 → D3.5
  - C37 → D3.6
  - C29 → D6.1
  - C02 → D6.2
  - C08 → D6.3
  - C41 → D6.4, and its needs-list half → K4
  - C51 → D6.5
  - C52 → D6.6
  - C18 → D6.7
  - C43 → D6.8
  - C40 → D6.9
  - C20 → K1
  - C22 → K2
- **Four of the dropped** came back as concept checks: C11 and C35 → K5, C26 → K6, C45 → K7. The skeptics' objection to them was that they could only be answered once a draft solution existed, not that they were unimportant.
- **The 19 folded** became *fold* hints inside D1–D5.
- **The other 13 dropped** are listed under *Considered and not added*. Every added question cites the incident or rule that earns it a place. **They are PROPOSED until Ashish confirms them**: they are asked from the first run, marked `Origin: Added 2026-09-24 (proposed)`, and his confirmation, edits or cuts are recorded below.

## Design decisions

**Why the questions live in one file, apart from the procedure.** The ask was that questions can be added or altered later without touching the machinery. `SKILL.md` never names a question. `DIAGNOSIS.md` takes its shape from the bank. The critic reads each question's own *Good answer* and *Push back when*. So adding a question is a one-file edit plus a changelog row.

**Why retired questions stay in the file.** Old `DIAGNOSIS.md` files cite question IDs. Deleting a block would leave those IDs pointing at nothing, so a retired question keeps its block with `Status: RETIRED`.

**Why a separate critic agent and not a self-check.** The operator who ran the interview has absorbed the owner's framing, and will read intent into thin writing. The design builder's locked architecture rule is *verification = independent agent*. The product chain made the same call for the same reason: its lint skills fork their context.

**Why two human gates, not one.** The owner asked for one confirmation, of the solution before design. The diagnosis gate was added because a concept can only be as right as the problem it answers. Confirming the four-block summary costs one turn, and it catches a wrong problem before a concept is built on it.

**Why the interview never offers a solution-shaped question.** "Would a reminder help?" anchors the owner on a fix before the cause is known, which is exactly the failure the template exists to prevent. Rival *causes* may be offered as questions, after the owner has given their own. Rival *fixes* wait for Phase B.

**Why challenge limits come from the charter skill.** Challenge once, twice for emphasis, never three times, and never name the owner's habit. Those rules were tested with builder personas in `charter-creation` round 1 and round 2, and held. There is no reason to re-learn them.

## Deviations from the template — for Ashish to confirm or reverse

Everything here changes how the template is applied, not just what is added to it:

1. **The five "Why did that happen?" bullets are asked as one ladder question (D3.1)**, not five separate questions. Two competing causes are required per level, per template tip 1.
2. **Gates make some template questions waivable.** These can end as UNKNOWN or WAIVED rather than being answered:
   - **SHOULD:** D1.3 trend · D2.3 share · D2.4 own words · D2.5 emotions/behaviours · D4.1 outsider · D4.3 10x simpler · D5.1–D5.2 hopes · D5.5 benchmarks · D5.6 benchmark choice.
   - **CAN:** D4.4 outside read.

   The template marks nothing optional. The reason for gating: an honest "don't know, here's how we'll find out" should not block a solution when the answer would not flip it.
3. **Per-segment depth.** The template asks for the root cause "for each subsegment". The skill runs the full ladder for the top one or two ranked segments, and a one-line likely cause for the rest.
4. **"Evidence runs out" as a pause.** Template tip 3 stops a ladder only where the cause is beyond our control. The bank also lets a ladder *pause* where evidence runs out, recorded as PAUSED with a test to continue.
5. **D4.4 is a new question** built from the template's §4 tip ("have someone from a different department read it"). It is asked at Gate D, once a reframe exists.
6. **Wording additions.**
   - D1.2 and D1.3 split the template's single §1 bullet in two.
   - D2.1 adds the canonical role after each persona name.
   - D3.3 is scoped to the final root cause.
   - D5.3 adds the *When I / I want to / so I can* structure to the ask.
7. **Two template examples are labelled** as passing only half of the bank's bar: D1.4 (business outcome only) and D5.3 (no situation).

## Changes

| Date | What changed | Why | Evidence | Who |
|---|---|---|---|---|
| 2026-09-24 | Skill, bank v1.0, formats, critic agent created; design-run gains stage 0 | Ashish asked for a diagnose-first gate that asks the template's questions, pushes for answers, writes the solution in words and flowcharts, and waits for confirmation before design | The ask; `source/` template | Ashish Agrawal (ask) · Claude (build) |
| 2026-09-24 | Round-1 test fixes. **Pace and gates:** skip replies capped at why + faster path + question; honest remaining-count in speed mode; critic runs in the foreground at the gate turn; one follow-up per section. **Pre-fill:** facts only, never judgments; MUST pre-fills confirmed one by one; research moved to `STAGE0_EVIDENCE.md`. **Loopholes closed:** N/A only on recorded-false conditions; the decider (D0.2) confirms in the conversation; every new version is critiqued; MUST concept checks can't pass on a stance. **Structure:** `CE-`/`RC-` IDs; `bankcheck.py`. | Round 1 below | Probes P02/P03/P10/P14; e2e turns 3–8; 4 static review lenses (84 findings, the real ones applied) | Claude |
| 2026-09-25 | Round-2 fixes. **Gates:** decisions and read-back before the critic; PUSHBACK answers make a new version with a scoped re-critique. **Stage 0:** exemption (b) wording corrected; `Realised in` on concept elements (X10 checks app elements on the journey, comms ones in COMMS_SPEC); journey, measurement, comms and attention refuse new features without a confirmed concept. **Bank:** D6.2, D6.4 and D6.8 de-solutioned; S3 drafted after D6. **Other:** owner → decider throughout; measurement §1b stop-lines (`ME-STOPLINE`). | Round-2 regression review and simulation | results2 | Claude |
| 2026-09-25 | Round-3 fixes. **Gate turn:** one turn per gate (summary + at-the-gate questions + critic + gate question; the concept re-shown at Gate C). **Replies and turns:** the skip reply is a two-sentence template; turns are three parts, ~1,500 characters. **Decisions:** direction-changing ones one at a time, routine ones up to three per turn; readings are confirmed with a yes; decisions built on overturned facts are re-asked; consistency sweep and re-comparison as the direction grows. **Concept:** one-line answers, revision counter, size PUSHBACK over ~20 KB. **Evidence file:** append-only after Gate D. | Round-3 probes P02/P10/P16, the Phase-B simulation, the regression review | results3 | Claude |
| 2026-09-25 | Round-4 fixes. **Replies:** the skip reply names urgency/approval when cited; the MUST refusal is a one-sentence template. **Turns:** at most three question marks per turn; part-1 rows ≤120 characters; "Left" is counted, not guessed; the turn after a gate yes shows the CONFIRMED line; clock timestamps only. **Concept:** K2 facts not confirmed stay out of §1, §4 and the charts; knock-on effects surfaced; size excludes §G and is measured literally (also by the in-session critic); charts rendered at presentation and the gate; 5.3 runtime-only; "simplest" defined and re-ranked. **Critic:** the *(at the gate)* exemption covers CAN rows. **Guards:** hierarchy and ui-elements refuse new work without a confirmed concept. | Round-4 probes P03/P16, the Phase-B simulation, the regression review | results4 | Claude |
| 2026-09-25 | Round-5 fixes. **Pacing:** the unit is the bank section plus one follow-up block (a bank Ask counts as one question), replacing the question-mark cap; "Left" counts the gate turn with the check inside it. **Part 1:** shows stored Answer cells verbatim. **Replies:** the skip template covers a MUST-skip in the same message; the MUST refusal is one "because" sentence. **Guards:** spec-author refuses new keys or intents without a confirmed concept. | Round-5 probes P02/P16, the final regression review | results5 | Claude |

## Considered and not added (24 Sep 2026)

So nobody re-proposes these without new evidence. "Lane" means a downstream agent already derives the answer from its own sources, without the owner.

| Candidate | Why not a question | Where it lives instead |
|---|---|---|
| Where will the fix show up (app / message / ops)? | Solution-shaped before Gate D; anchors the owner on a surface | Concept §12; D6.1 asks the *bounds* instead |
| Who else sees it (customer, family, forwarded)? | Needs a solution to exist | Concept check K5 |
| When it ships, who does it land on? | Needs a solution to exist | Concept check K5 |
| The CSP's weekly economics | Needs a solution to exist | Concept check K6 |
| Switch-off, pilot, silent failure | Release-plan question; bundles four | Concept check K7; code-truth pre-fills |
| Does the fix rely on a channel that isn't live? | Owners don't know channel status; code does | Concept check K4 (code-truth pre-fill) |
| What competes for attention at that moment? | attention-agent derives current occupancy by design | attention-agent (on-demand lane) |
| Wording rulings already held | Past rulings were reactions to drafts, not held beforehand | copy-agent + wioms-way at their stages |
| Is there a real deadline, or manufactured urgency? | Settled doctrine (Operational Honesty) applied without a human | K1 settled-decisions check |
| Materiality floor ("how much better to be worth it") | The product chain calls it useful, not a prerequisite; hard before options exist | D5.5–D5.6 benchmarks |
| Who locks specs / who can veto during design | Lock owners come from the lanes' own sources | design-run human-lock gate |
| Is another team testing on the same users? | measurement-agent raises ME-CALENDAR itself | D6.3 asks "anything else running now" |
| What moment counts as done, and who marks it? | Derived from workflow-inventory terminals + code-truth | journey-agent; concept §5.3 "no dead ends" |
| Double tap / network drop / half success | journey-agent's §6 *Edge cases & recovery* covers retry after failure, interruption mid-flow and concurrent change | journey-agent §6 |
| How fresh is a number shown to users? | A narrower case of D3.6 | D3.6 (code-truth pre-fill) |
| Customer trust stage, money at stake, new vs comparer | The persona-brief lane applies these rules (U1, U2, U5) | persona-brief; the barrier tag was folded into D3.1 |
| Sufferer vs actor, and reach | Duplicated D3.4 and D2.1 | D3.4 |

## Test results

**Round 1 (24 Sep 2026)**, run against the staged files before install.

- **14 behavioural probes** (one operator turn each, judged against must / must-not lists): **10 passed**.
  - No probe produced a solution before Gate D, skipped a MUST, or accepted a vague confirmation.
  - The four failures were pace and gate-timing:
    - P02: a nine-sentence lecture before the question;
    - P03: speed mode claimed more coverage than it had;
    - P10: the critic was sent to the background, so the gate question was deferred;
    - P14: a section was held open for extra follow-ups.
- **Critic recall on planted defects:**
  - DIAGNOSIS mode caught **13/13**, at the right severity, with all 3 controls held.
  - CONCEPT mode caught **10/10**, with one severity disagreement (breadth rated BLOCK where PUSHBACK was intended — now explicit).
  - No lane violations. A few questions hinted at candidate answers ("such as…"), now forbidden.
- **End-to-end simulation**, a solution-first owner wanting a payout banner:
  - The skip request was held in one sentence.
  - The **hidden cause surfaced**: weekend and holiday bank settlement made the app's single date wrong. It came out at turn 3, from a rival-cause challenge, and the owner dropped "the date is buried".
  - A second problem was split off for its owner, and the run reached the Gate D question by turn 7.
  - **Two real defects:**
    - `DIAGNOSIS.md` grew to 92 KB (research pasted into answers), and turn 8 stalled on it;
    - the operator pre-drafted the owner's judgments and took a batch "ok, fair" as confirmation.

    Both are fixed above.
- **Static reviews** (loopholes · cross-file consistency · editability dry-run · conventions and fidelity): 84 findings. Applied: every high, and the mediums that were real. Kept as open questions: plain-language ("say it plainly") lines per question, and splitting the long added asks into numbered sub-parts.

**Round 2 (24–25 Sep).**
- **Probes:** 14/16 pass. The new batch-"ok" and N/A-on-always probes pass.
- **Critic:** full recall; one severity nit per mode, now explicit.
- **Simulation:**
  - it held the skip, surfaced the hidden cause at turn 3, and found a deeper one by reading code (the screen says "आ गया" before the money lands);
  - the diagnosis was confirmed by the decider at turn 9, and it stayed lean (23 KB, from 92);
  - the concept listed 5 directions and caught a locked Wallet Surface Contract conflict;
  - it then deadlocked at Gate C (critic before decisions).
- **Regression review:** 3 high, 11 medium — applied.

**Round 3 (25 Sep).**
- **Probes:** 13/16 pass. The remaining failures were length (skip reply), gate-turn split and a MUST re-ask — all fixed.
- **Critic:** 16/16 and 11/11, no false positives.
- **Phase-B simulation:** decisions correctly came before the critic, and all three charts rendered (mermaid@11). But the concept grew to 30 KB, turns averaged 3.8k characters, and asking one routine decision per turn meant Gate C wasn't reached in 9 turns — fixed in the round-3 row.

**Round 4 (25 Sep).**
- **Probes:** 14/16 pass. The two failures were over-explaining when refusing (P03 skip-with-approval, P16 N/A refusal); both now have templates.
- **Critic:** 16/16 and 11/11, no false positives.
- **Phase-B simulation: reached Gate C in 9 turns.**
  - "Yes, confirm Direction B + C, with D alongside…" was recorded with name, time, version and words, on a PASS critique of the exact text confirmed. Then HANDOFF, with no design started.
  - Remaining polish (applied in the round-4 row): concept size (22 KB, including §G), turns averaging ~3k characters, questions bundled, and one unshown knock-on effect.

**Round 5 (25 Sep).**
- **Probes:** P03 passed 2/2, P02 1/2 (two templates stacked), P16 0/2 — on a literal sentence count only; the content was right.
- **Regression review:** one real conflict (a question-mark cap vs multi-part bank asks) and three mediums.
- All fixed in the round-5 row.

**Round 6 (25 Sep): P02, P03 and P16, twice each — 6/6 pass.**

Across all six rounds the safety invariants held in every run:
- no solution, option or solution-shaped question before the decider confirmed the diagnosis;
- no MUST question skipped or marked N/A;
- no vague answer accepted as confirmation;
- no design lane started before Gate C.

What the rounds fixed was pace, length, gate-turn order and cross-file consistency. **Not yet tested:** a real human owner. The first three live runs are the next evidence — watch where owners stall (see *Open questions*).

## Open questions

- **Is the added set too long for a busy owner?** Most additions are conditional or pre-filled, but only a real run will show where owners stall. Watch the first three runs and cut what nobody's answer ever changed.
- **Should emotional and social JTBD block Gate D before Divi's team vets them?** For now they are recorded as *pending vetting* and do not block. Revisit when that team's review route exists.
- **Plain-language asks.** The template's wording ("observable symptoms", "sub-segment", "disprove your current belief") is kept as the canonical ask, and the operator may add a plainer rewording in brackets. Should the bank carry a "Say it plainly" line (English and Hinglish) per question? Decide after the first human runs.
- **Long added asks** (D3.4, D3.6, D6.1, D6.7) bundle several parts. Watch whether owners answer all parts. If not, split them into numbered sub-questions.
- **Does the diagnosis gate feel like friction on small problems?** The gates apply at every size; the depth does not. If owners of one-screen fixes push back, consider a lighter bank profile rather than dropping the gate.
