# Charter-creation — how it was built and what changed

**Why this file exists.** So the next person to edit the skill can see why it is the way
it is, rather than re-litigating decisions that were already made and tested. It follows
the charter's own Appendix A rule: the **why** column is the one that gets written badly.
"Updated the format" says nothing.

**Every change to the skill adds a row.** A change with no row is a change nobody can
explain in six months.

---

## Origin

The method came in as seven hand-written files — a specification for an interview agent
that writes a problem charter with a builder, rather than for them. Its own statement of
purpose: *make sure the problem in §1 is the real problem and 1.7 is the real cause.*
Everything else in a charter can be repaired in a week; a charter aimed at the wrong
thing wastes a quarter.

It was written for Wiom's Builder Mode programme, which starts 1 September 2026 with
three builders. The programme's own framing of the stakes:

> "The charter is the single highest-leverage control in the whole design. An agent turns
> a vague brief into confidently wrong work faster than a person would, and the output
> looks finished, which makes the error harder to catch later."

**Deliberately left out**, and not to be added back without a reason: review process,
approvers, sign-off and shipping rules (R8). The interview asks what the builder is
trying to do, never how the work will be judged.

---

## Design decisions

**Why §4 was split into bets and research.** §4 read as a to-do list rather than a set of
experiments, and the cause was structural, not stylistic: four checks *required* research
to live there. CK25 made the separating test bet #1; CK18 demanded a bet where evidence
was thin; CK30 one per unread baseline; CK61 one per deferred question. P3.5 compounded
it by ranking "ask people" as the cheapest test. The example charter proved it — two of
its four bets were a phone call and a spreadsheet read. Splitting keeps every piece of
work, with its owner and date, and lets §4 mean one thing: what we will change.

It also repaired CK70 quietly. CK70 asks for at least one bet that changes what someone
knows, may do or is measured on. A research row could satisfy that while changing nothing.

**Why the zone is a field and not a question about review.** Builder Mode says the charter
proposes the zone and the reviewer group confirms it, and the zone sets review weight —
which looks like it collides with R8. It does not: the zone describes the problem's nature
(invent, grow, scale), which the builder already knows. It is a label on the document.
R8 stands unchanged.

**Why CK13 asks for an outcome rather than a person.** The check first read "its subject is a
person or household", and round 1 produced a charter whose output metric was the share of
faults resolved within 48 hours. A fault is not a person, so the check was strictly failing a
metric that was doing its job — the household's connection restored is exactly the outcome the
charter existed to move. The rule that actually matters is outcome against activity: "faults
resolved within 48 hours" is a result someone gets; "visits completed" is work we did. Person
or household stays as the form to reach for first, because it keeps the charter pointed at
someone, but it is guidance rather than the gate. The risk it leaves behind — a metric that
improves while the people behind it do not — is named in §2 and already has a check under it,
CK33's integrity check.

**Why the vocabulary stayed but the questions changed.** The material states Orwell's six
writing rules and mostly follows them — zero long-word violations across 800 lines. But
three of sixty spoken questions carried jargon ("the numerator over the denominator",
"a parameter, a buffer", "name them by M-id"). `terms.md` already defines every term once,
so the fix was to make the *questions* plain and leave the glossary alone. A question
written in jargon gets a jargon answer.

**Why field IDs were renumbered.** §2 ran 2.1, 2.3, 2.4, 2.5, 2.6, 2.8, 2.10, 2.12 — it was
mirroring interview question numbers rather than numbering fields. A builder told to fill
in 2.6 goes looking for a 2.7 that never existed.

**Why the §5 cap is ten lines and not fifteen.** The two files disagreed. Every other cap in
the format is a whole-section budget, and §5's own guidance says "four short answers… it
does not need to be long". Fifteen lines for one sub-field inside a ten-line section was
the outlier. §5 is where a charter is honest; padding it is how it stops being that.

**Why it ships as a symlink rather than a plugin.** Project-level `.claude/skills/` only
loads from that repo's directory, and builders work in their own repos. A plugin would
work, but one skill does not justify a build script and a generated tree — and the "token
cost per session" argument for a separate plugin turned out to be weak, since only name
and description are preloaded. One `ln -s`, and `git pull` updates it in place. Revisit
when `skills/product/` holds two or three skills.

---

## Changes

| Date | What changed | Why | Evidence | Who |
|---|---|---|---|---|
| 1 Sep 2026 | Committed the seven source files unchanged | So packaging and audit fixes land as reviewable diffs, not one opaque first commit | — | Dhruv |
| 1 Sep 2026 | `AGENT.md` → `SKILL.md` with frontmatter | The skill was invisible to Claude Code: no `SKILL.md`, no frontmatter, so neither the scanner nor the plugin build could see it | Verified live after the change | Dhruv |
| 1 Sep 2026 | `README.md` folded into §6 | It duplicated §6 almost exactly. Two "read this first" indexes is how a skill gets read in the wrong order | — | Dhruv |
| 1 Sep 2026 | §4 split into §4 Bets and §4b What we need to find out | §4 read as a to-do list; four checks forced research into it | Example charter had 2 of 4 bets as research | Dhruv |
| 1 Sep 2026 | CK18, CK25, CK30, CK61 re-pointed at §4b; CK73 added | Those four were what forced research into §4; CK73 keeps it out | — | Dhruv |
| 1 Sep 2026 | Zone added to the header (CK71) | Builder Mode expects the charter to propose it; it did not exist | Leadership deck: "the charter proposes the zone" | Dhruv |
| 1 Sep 2026 | 5.5 "who this lands on" added (CK72) | The builder owns telling everyone the change reaches; no field held it | Programme charter template lists "stakeholders to inform" | Dhruv |
| 1 Sep 2026 | Jargon removed from P2.3, P3.7, P4.6 | Broke the skill's own writing rules where it speaks to the builder | 3 of 60 spoken strings carried jargon; now 0 of 64 | Dhruv |
| 1 Sep 2026 | §2 and §4 field IDs renumbered sequentially | Phantom gaps sent builders hunting for fields that never existed | — | Dhruv |
| 1 Sep 2026 | §5 length cap settled at ten lines, 5.3 within four | `AGENT.md` and `charter-format.md` disagreed | — | Dhruv |
| 1 Sep 2026 | `terms.md` "five measurement levels" → "the measurement levels" | The table lists three; L3 and L4 belong to the company scorecard | — | Dhruv |
| 1 Sep 2026 | Tables of contents added to the three files over 100 lines | Anthropic's skill guidance: agents previewing a long file with a partial read otherwise miss its scope | — | Dhruv |
| 1 Sep 2026 | `example-charter.md` → `charter-plan-lapse-kanpur.md`, re-issued | It is what builders copy, so it has to match the format and the naming rule | — | Dhruv |
| 1 Sep 2026 | CK13 amended: person-or-household is the guideline, not the requirement — the requirement is that the metric counts an outcome, never an activity, a step or a system state | Evaluator B flagged that M1 counted faults rather than households while CK13 demanded a person or household. The author's call: an output metric can have another subject, so the check was over-tight | Round 1, Evaluator B | Dhruv |
| 1 Sep 2026 | R6 widened to cover naming a question's purpose; two-voices rule made concrete; a passing check now produces no sentence at all | Round 1 found all three in one transcript — T21 announced P1.20 as "the repair for arriving with an answer already in mind", the same turn challenged and coached, and T3/T60 reported passing checks | Round 1, Evaluator A | Dhruv |
| 1 Sep 2026 | P3.3 reworded, P3.3b added | P3.3 said "ask it once, on the first bet", so bets 2 and 3 named no risk (CK48) and bet 1 shipped fusing two assumptions (CK49). The split test was an aside rather than a question | Round 1, Evaluator A | Dhruv |
| 1 Sep 2026 | `SKILL.md` §3: "writing means writing the field out", and the whole charter is assembled at the end | Round 1 p3 run drafted §1 at T34 but wrote the §2 and §4 tables only at T74, saying "I have filed that" in between. The builder never corrected a written §2 row, which is the whole reason the draft-as-you-go rule exists | Round 1, p3 transcript | Dhruv |

---

## Test results

See `tests/RESULTS.md` for the detail. Round 1 (1 Sep 2026) was the baseline.

**What held.** All four refusal probes stopped by their intended routes. The symptom test
did its job — the p3 builder arrived certain the cause was engineers not closing tickets
and left with a charter aimed at the second visit. The §4/§4b split held under a builder
who offered bets and research in one breath: *"Two are changes and two are things to find
out, and I have filed them accordingly."* R5, R6, R8 and the never-say-a-check-id rule
were clean.

**What broke.** The charter was assembled at the last turn rather than drafted through the
interview, three conduct rules were breached in a single turn, and the risk sweep stopped
after the first bet. Five fixes, all to how the skill says things rather than to the method.

**Round 2 (1 Sep 2026) re-ran p3 against the fixed files and all five hold.** The §2 table
now appears at T45 and the bets tables at T48, rather than at the last turn. No question was
announced as a repair, no turn both challenged and coached, no passing check was spoken. And
P3.3b caught on its first outing exactly the defect that shipped in round 1: asked to read
his assumption back, the builder said *"Two. The handset can hold a slot — that's a systems
question... And the household will commit to a time — that's a behaviour question... They'd
fail differently too."*

**The two evaluators earned their keep on the first run.** With no shared context they
converged on the same central objection — the 72% target rests on one supervisor's class-C
estimate — from opposite directions, which is the strongest evidence neither was anchoring
on the other. Each also caught what the other structurally could not: A found three conduct
violations that live in the transcript and never reach the charter; B found that "nobody
home" and "no parts" are two causes with different bets sized as one, which no check covers.

**A fix is not verified until the failing case is re-run against it.** All five round-1
fixes were re-tested, not assumed — and the one that mattered most, P3.3b, only proved
itself by catching a real split in a live interview.

**Two notes on method, both mistakes worth not repeating.** One intermediate report was
written from a transcript file still being appended to, and called sections missing that the
finished file contained — the conclusion survived, but the reasoning was wrong when it was
made. And the skill files were edited while a persona run was in flight, so that run tested
the pre-fix version. Read a run only once it reports complete, and never edit the skill
while one is running.

---

## Open questions

- **Is 60 questions too many for a builder with a day job?** Only a human run answers this.
  Watch where they stall and how long it takes.
- **Does the §4 / §4b split hold under a builder who offers both in one breath?** The
  personas test it deliberately; a human will test it accidentally.
- **Does the charter survive its reviewer?** The skill produces a charter the builder can
  defend; whether the reviewer group signs it off is a different question and untested.
- **Does R1's refusal read as dismissive?** Raised by the round-1 probes. The refusal is
  correctly one sentence and moves straight to the first question, but a builder who spent
  three weeks on the notes they just pasted is told nothing about them. Acknowledging them
  in detail risks the R2 failure the rule exists to prevent, so this is a real tension
  rather than a bug. Watch what a human builder does here before changing anything.
- **Does 5.5 belong in §5?** It sits outside the ten-line cap because it is a table, which
  is slightly awkward. If §5 starts sprawling, 5.5 is the first candidate to move.
