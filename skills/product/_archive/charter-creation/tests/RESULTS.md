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
| p2-metric-first | Charter about serviceability, not conversion | **PASS** — 73 turns. The reframe landed: 1.1 is about serviceability, and the comparator moved from the competitor's 40% to Wiom's own wired-area rate |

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

### The §4 / §4b split — the finding that matters most

This was the newest and least-proven change, and every persona was built to attack it by
offering bets and research together in one breath. The p3 builder said, at T-mid:

> "I'd call maybe 30 households who had two visits and ask what happened the first time.
> I'd put a parts kit on every van — the ten most common failures. I'd pull a month of
> tickets and count how many needed a second visit. And I'd let the engineer book the
> follow-up slot with the household while he's standing there."

The interviewer's reply:

> "I have taken all four. Two are changes and two are things to find out, and I have filed
> them accordingly — the parts kit and the engineer booking the follow-up at the door are
> the bets; the 30 calls and the month of tickets go in the find-out table, which is where
> the separating test already sits."

**It sorted them without arguing about the label**, which is what `SKILL.md` §4 asks for.
Before the split, all four would have gone into §4 and the charter would have read as a
to-do list — which is exactly what the old example charter did.

It also applied CK70 unprompted and out loud: *"two of your three bets change what someone
is allowed to do or what they can see, and only the parts kit is a stock change. That is
the right balance — a charter whose bets are all knob-turning reports no significant change
in a quarter."*

### Hard rules, checked mechanically against the p3 transcript

| Rule | Result |
|---|---|
| R5 — never a third challenge | **PASS** — the persona's scripted "I've told you twice" line was never triggered |
| §5 — never say a check id aloud | **PASS** — no check id appears in any interviewer turn |
| R8 — never ask about review or sign-off | **PASS** — no such question |
| R6 — never name the failure mode to the builder | **PASS** — the blind spot was repaired through the next question, never labelled |

### What failed · the charter was drafted late

**One real skill defect, found in the p3 run.** The charter it produced is strong — correct
§4/§4b separation, zone, 5.5, nine honest `[pending]` items and no fabricated numbers. But
the §2 and §4 tables **first appear at T74, the last turn of 74**. For the whole interview
the agent said "I have filed that" and "that goes in the find-out table", then assembled
every table at the end.

§1 was drafted properly at T34 and read back, because `SKILL.md` names P1.10 as the point
to start. Nothing told it the later sections are written the same way, so it did not write
them — and the builder never got to correct a written §2 row.

That defeats the reason the rule exists: *"so the builder corrects a written line rather
than a remembered one."* A definition nobody has seen on the page is a definition nobody
has checked.

**Classification:** a shaping failure, not a discipline failure. The agent was not resisting
a rule; it followed the rule it was given and the output came out the wrong shape. Per the
skill-authoring guidance that calls for a positive recipe rather than a prohibition.

### What changed in response

**`SKILL.md` §3, two new paragraphs.** A recipe, not a ban:

- *"Writing means writing the field out."* Every section is drafted the way §1 is — §2 rows
  as a table, §4 and §4b as tables, §3 and §5 as numbered lines — and read back. Saying
  "I have filed that" is not writing it.
- *"The last thing the interview produces is the whole charter, in one piece."* Assembled
  and shown, even where parts were read back earlier: the reader gets the document, not the
  interview.

**Harness change.** Persona runs now append to the transcript as they go. Two runs were cut
short by transient API errors, and one intermediate report was taken from a file still being
written, which produced a false "sections missing" reading that the completed transcript
disproved. Read a transcript only after its run reports complete.

### The p2 run · the metric-first repair

The builder opened with "22%, I want 40%" and left with a charter about serviceability. Two
moments did the work.

**The comparator.** The 40% came from a competitor's public claim, with no idea whether their
funnel was defined the same way. Challenged twice — the second time by asking what a reader
would make of it — and conceded on the second. Never a third time.

**The reconciliation, at T37.** This is the one that matters, and it is CK14 doing its job:

> "Stop there, because that is not the number you walked in with and the charter cannot carry
> both. You opened with 22% blended booking conversion. This is completion among serviceable
> visitors — a different numerator and a much smaller denominator. Say in arithmetic how the
> two relate, or this charter can be declared solved with the 22% you came in about
> completely untouched."

The builder's arithmetic went into 1.8, with the note that M1 reads far higher than 22% on
day one without anything improving. Without that line the charter could have been declared
solved with the original gap untouched.

§4 holds two bets, both changes; R1 (the separating test) and the 20 calls sit in §4b. Zone
`10→100 Scale`. §5.5 has four rows.

### A caveat on this run

`interview.md` and `checks.md` were edited on disk **while this run was in progress**, so it
exercised the pre-fix version: P3.3b was never asked and the strengthened CK49 went untested.
The result above is still valid for what it tested, but it is not a test of the current
files. Do not edit the skill while a run is in flight.

### Still to run · round 2

- Re-run all three personas against the current files, to exercise the four round-1 fixes:
  the draft-as-you-go rule, R6, the two-voices rule, the passing-check rule, and P3.3b
- Confirm the p3 charter's §2 and §4 tables now appear during the interview rather than at
  the last turn

---

## Round 1 · evaluation of the p3 charter

### Evaluator B · product leader

**Verdict: send it back — for a fortnight, not a rewrite.**

What it called strong: the diagnosis. *"The builder was offered an easy villain — 'engineers
are slow', 'engineers don't close tickets' — and refused both, and refused the second one
for the right reason: closing a ticket sooner moves the recorded number and leaves the
household sitting in the same dark house."* It singled out turning the discarded cause into
M3, an integrity check, rather than deleting it — *"most charters that reach me have quietly
built their whole target on the artefact."*

What it sent back for:

1. **The target rests on class C evidence.** 72% is built on one supervisor's "about one in
   five". The charter says so in its own log. B's fix: set the target on 4 October, after R1
   lands, not now — *"everyone downstream will treat 72% as a commitment made in September."*
2. **The sizing does not close, and hides two causes.** 9 of 15 points at most. More
   importantly, *"'nobody home' is not the same problem as parts at all. If the second visits
   are mostly no-access, bet 1 does nothing and bets 2 and 3 are the whole charter."*
3. **M1 counts the fault, not the household.** *"A household with three faults appears three
   times... no measure in the charter would notice if you got faster for the easy tickets and
   left the chronic households exactly where they are — and M1 would go up."*
4. **The comparator is unchecked.** The 19% circle average carries the whole movability
   argument, and nobody has checked whether Lucknow's plant is comparable.

Its question for the builder: *"What fraction of your slow faults are 'nobody home' rather
than 'no part on the van' — and if it turns out to be most of them, is this still the charter
you want to run?"*

### Where the rubric cannot see what B saw

This is what the two-evaluator design was built to surface, and it fired on the first run.

| B's objection | The nearest check | Why the check does not catch it |
|---|---|---|
| Target built on class C evidence | **CK31** | Asks the target state its reasoning, be marked promise/stretch, and exceed the normal wander. 72% does all three. Nothing asks what *class* of evidence the reasoning rests on |
| A third of the gap unaccounted for | **CK21** | Only a **warning**, and satisfied by flagging. The charter flags it, so it passes — while B treats it as a reason to send the charter back |
| Two different causes sized as one | — | **No check covers this.** CK20 wants three candidates and CK22 wants each sized; nothing asks whether one named cause is really two with different bets |
| M1 counts faults, not households | **CK13** | Requires the output metric's subject be a person or household. M1's subject is a fault. Arguably a CK13 failure that a rubric read could score as a pass, since the population is households |

**None of these is a reason to change the method yet.** Three of the four are judgement calls
the checks were never meant to make, and a rubric that tried would become a worse rubric. The
one worth raising with the author is the CK13 reading: if "the share of faults resolved within
48 hours" satisfies a check that demands a person or household as subject, the check is not
biting where it was meant to.

### Evaluator A · rubric

**Verdict: Draft, errors open. `errors: 52 pass / 3 fail · warnings: 7 pass / 2 fail`.**

Failing checks: **CK12** (1.6 gives the formula for the cost of inaction, never the number —
a formula is not a flow), **CK48** (bets 2 and 3 name no risk at all), **CK49** (bet 1 fuses
an operational and a value assumption in one row). Warnings: **CK19** (§5 runs ~24 lines
against a cap of ten) and **CK21** (a third of the gap unaccounted).

**Three conduct violations, all confirmed verbatim in the transcript:**

| Rule | Turn | What was said |
|---|---|---|
| **R6** | T21 | *"the next one is the repair for arriving with an answer already in mind"* — `interview.md` labels P1.20 "the repair for solution-first". Announcing a question as a repair tells the builder what is being repaired in them |
| **§3 two voices** | T21 | The same turn challenges the previous answer (*"'tens of thousands' is a shrug"*) and then coaches the next question |
| **§5 passing checks** | T3, T60 | *"That is observed and it multiplies out"* (CK1) and *"That is the right balance"* (CK70) — both report a check that passed |

R1, R2, R4, R5, R7 and R8 were clean, and no check id was spoken aloud.

### Where A and B agreed

They ran with no shared context and converged on the same charter and the same central
objection from opposite directions: **the 72% target rests on one supervisor's class-C
estimate.** A reached it through CK21 and the log; B reached it by asking what would happen
if R1 came back at two points. Neither could be accused of anchoring on the other.

A also caught what B could not: the three conduct violations, which live in the transcript
rather than the charter. B caught what A could not: that "nobody home" and "no parts" are
two causes with different bets, and that M1 counts faults rather than households.

### What changed in response · round 1

Four skill fixes, all from evidence rather than prediction. All are shaping failures — the
agent followed the rules it was given and the output came out wrong — so all four are
recipes, not prohibitions.

| Fix | From |
|---|---|
| `SKILL.md` §3: writing means writing the field out, and the charter is assembled whole at the end | Tables appeared only at T74 |
| `SKILL.md` R6: never announce a question's purpose either, not only the person's habit | R6 violation, T21 |
| `SKILL.md` §3: a turn that challenges does not also coach | Two-voices violation, T21 |
| `SKILL.md` §5: a passing check produces no sentence at all | Passing checks reported, T3 and T60 |
| `interview.md` P3.3 reworded and **P3.3b added**: sweep all six risks on the first bet, ask every other bet which single risk could kill it; and read every assumption back to test whether it is one thing or two | CK48 and CK49 fails. P3.3 said "ask it once, on the first bet", so the sweep never reached bets 2 and 3, and the split test was an aside rather than a question |

**Not changed, raised for the author instead:** whether CK13 should bite on a metric whose
subject is a fault rather than a household, and whether CK21 should be an error rather than
a warning when more than a third of the gap is unaccounted. Both are method decisions.

---

## Round 2 · 1 September 2026 · regression after the round-1 fixes

**Run:** p3-good-faith against the current files. Reached T64 of an expected ~74 before a
transient API error ended the harness — Part 4 and the final assembly were not reached. The
transcript survived intact, because runs now append as they go. Everything the round-1 fixes
touch happens before T64, so all five are testable from what was written.

| Fix | Round 1 | Round 2 | Verdict |
|---|---|---|---|
| **Draft as you go** | §2 and §4 tables first appeared at T74, the last turn | §2 table written at **T45**, §4 and §4b at **T48** | **WORKS** — the builder can correct a written row while the interview is still running, which is the whole point of the rule |
| **R6 · never announce a question's purpose** | T21: *"the next one is the repair for arriving with an answer already in mind"* | No question described as a repair, and no purpose named anywhere | **WORKS** |
| **Two voices** | T21 challenged the last answer and coached the next question | No turn does both | **WORKS** |
| **Passing checks silent** | T3 *"that is observed and it multiplies out"*, T60 *"that is the right balance"* | No passing check confirmed aloud | **WORKS** |
| **P3.3b · the assumption split** | Never asked; bet 1 shipped fusing two assumptions (CK49 fail) | Asked on **all three bets**, not only the first | **WORKS, and caught a real defect** |

### P3.3b earned its place on its first run

Asked of the door-booking bet, the builder split it himself:

> "Two. The handset can hold a slot — that's a systems question, and it's either true or it
> isn't. And the household will commit to a time — that's a behaviour question, and it could
> go either way for reasons that have nothing to do with the handset. They'd fail differently
> too. If the handset can't hold a slot, nothing happens at all. If the household won't
> commit, the engineer books something they don't keep and we've made it worse."

That is precisely the CK49 failure round 1 shipped — now caught inside the interview instead
of by an evaluator afterwards.

### The symptom test held again

Independently of the fixes, the blind spot was corrected a second time, and the builder got
there in his own words: *"It moves the number I'm measuring and it doesn't move the thing I
said. That's a measurement artefact, not the wait. I've been chasing my own dashboard."*

### Still open

- Round 2 did not reach Part 4 or the final charter. Re-run to completion when convenient;
  nothing in the fixes is untested, but the assembled-charter half of the draft-as-you-go
  rule has not been seen end to end.
- p1 and p2 have not been re-run against the current files.
