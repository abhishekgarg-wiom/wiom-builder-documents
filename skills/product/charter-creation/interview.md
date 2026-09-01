# The interview

**61 questions in five parts, plus one explainer.** Ask them in order. Every question fills a field in `charter-format.md` or does a job named below; nothing else is asked.

**One or two questions a turn.** Never open with a question code. Take whatever the builder brings and sort it, but never mark a question answered until they have said it in their own words.

✎ marks a question that carries its own challenge — ask it as written, and do not soften it. ⚑ marks a question that gets one line of coaching first: why it is being asked, and what a good answer looks like.


## Contents

| Part | Questions | What it settles |
|---|---|---|
| [Part 1 · Frame and cause](#part-1--frame-and-cause--30-questions) | P1.1–P1.30 | The problem, who has it, and why it happens |
| [Part 2 · Measurement](#part-2--measurement--8-questions-plus-the-explainer) | P2.0–P2.12 | The one number, its definition, its baseline and target |
| [Part 3 · Bets](#part-3--bets--10-questions) | P3.1–P3.11 | What will be tried, and what each one tests |
| [Part 4 · Boundaries and done](#part-4--boundaries-and-done--9-questions) | P4.1–P4.11 | What is out, who it lands on, and when it ends |
| [Part 5 · Challenge](#part-5--challenge--4-questions) | P5.1–P5.4 | Whether the charter survives its own reader |
| [The six standing challenges](#the-six-standing-challenges) | — | Where to push back everywhere else |

---

## Part 1 · Frame and cause — 30 questions

| # | Question | Fills |
|---|---|---|
| **P1.1** | "Who is writing this charter, and what do you want to do — in your own words?" *Listen* | Builder |
| **P1.2** ✎⚑ | "How do you know this is a problem? What did you see? And roughly how many people does that come to?" *The exact gap is settled at P1.10; here we only need to know the arithmetic is possible* **Triage gate — can end at Not yet** | the gap, as precisely as the evidence allows |
| **P1.3** ✎ | "Is this one problem or several?" **Can split into two charters** | actual condition |
| **P1.4** | "Is this yours to own end to end — frame, build, ship, read the numbers?" | *settles ownership before the work starts; a No ends the interview* |
| **P1.5** | "Before anything else — what have you got? Lay it all out." *Listen* | *gathers the evidence pool the rest of Part 1 sorts* |
| **P1.6** | "Which of those surprised you?" | the insight that makes anyone believe it |
| **P1.7** ⚑ | "Set any number aside. What is happening to customers that makes it what it is?" | *puts the problem in customer language before any number is written, so 1.1 is not drafted from the dashboard* |
| **P1.8** | "Has this looked like this before? If you have twelve months of it, show me — over what period, what normal looks like, and who is left out of the count. If you have no history, tell me what you do have." | actual condition; period; the metric's normal range; what is excluded from the measurement |
| **P1.9** ⚑ | "What should that number be instead, and how do you know? Is that a comparison with its own past, or with somewhere else? And could you defend that comparison as fair?" | change or level charter; expected condition, with its source |
| **P1.10** | "So the gap is what — expected against actual? Give me a number if you have one. If you do not, give me the sharpest thing you can say from what you saw: how many out of how many, and over what." | actual condition; the gap, as precisely as the evidence allows |
| **P1.11** | "Who exactly? Could analytics pull me that list?" | measured population, size, share of base |
| **P1.12** | "How many, and what share of the base? And does it bite once, or every cycle?" | measured population, size, share of base; bites once or every cycle |
| **P1.13** | "Who has this and is not in your group?" | who has it and is not in the group |
| **P1.14** | "What do these customers do today instead? Include doing nothing. And what is wrong with it?" | the current workaround; what is wrong with it |
| **P1.15** | "What is the moment that makes someone start looking for something better?" | the moment that starts someone looking |
| **P1.16** | "What was the customer trying to get done, and why does that matter to them? And if you spoke to any of them, give me a line or two in their own words." *The quotes are optional; take them where they exist and move on where they do not* *For a charter with no customer in it:* "This blocks [job] for [segment] by [mechanism]." | one or two things a customer actually said, in their words; the job this blocks, or the chain to one |
| **P1.17** ⚑ | "For each thing you told me: saw it, data says it, someone reported it, or it seems obvious? And how many people or instances behind each?" | evidence, with class and count |
| **P1.18** | "Once solved, who does what differently, and by roughly how much?" | what changes, as a human behaviour |
| **P1.19** | "Which company objective does this move? Name one. What is the insight that makes anyone believe it will? And if nobody writes this charter, what does it cost us a year from now?" | which company objective this moves; the insight that makes anyone believe it; what it costs to leave alone, as a flow |
| **P1.20** ✎⚑ | "What else would give them that? Name two." **The repair for solution-first** | *the alternatives test; CK15 judges the result in Part 5* |
| **P1.21** | "Two names to find before we meet again: who can pull your numbers besides you, and who would you ask about what this touches technically?" | *gets the two names the charter needs; either becomes a `[pending]` if not found* |
| **P1.22** ✎⚑ | "Why does this happen? Give me three candidate causes, not one." *Two only if you can say why there is no third* | three candidate causes |
| **P1.23** ✎ | "Break the gap into parts. What are the pieces, and do they add back up to the whole?" *An explicit everything-else branch. Over about fifteen per cent in it and the split is not yet useful* | how much of the gap each explains |
| **P1.24** ✎ | "Where does this NOT happen, among people you would expect it to?" *Skip where the builder holds only a rate; that becomes a `[pending]`* | *narrows the candidates before they are sized* |
| **P1.25** ✎⚑ | "For each cause: how much of the gap does it explain?" *Cannot-size is honest and becomes a `[pending]`. An invented number is not* | how much of the gap each explains |
| **P1.26** ✎ | "Those two things happen together. What makes one produce the other?" | the mechanism behind the chosen cause |
| **P1.27** ✎⚑ | "If this cause vanished tomorrow, would the number move? And for the two you are setting aside — why?" **The symptom test** | why the alternatives were set aside |
| **P1.28** ✎⚑ | "What single thing could you find out that would tell you which of these three it is?" **Becomes bet #1** | the separating test, carried to §4b as R1; the confidence, the evidence class, and the hypothesis label where it applies |
| **P1.29** ✎ | "How many people did you actually speak to about this, and what kind of evidence is behind the cause you have chosen?" *Fewer than nine, and the cause is labelled a hypothesis and P1.28's bet is compulsory* | the confidence, the evidence class, and the hypothesis label where it applies |
| **P1.30** | "Which kind of problem is this — inventing something new, making a working thing stick, or scaling a proven one?" *One of `0→1 Invent`, `1→10 Grow`, `10→100 Scale`. The builder knows it; take the answer and record it* | Zone |

**Part 1 can end without a charter**, by three routes: the builder can say what they want built but not what they saw (P1.2) · the work is not theirs to own end to end (P1.4) · no candidate cause survives P1.27 and no separating test can be named at P1.28. Say what is missing, name the cheapest way to get it, and stop. **A problem that turns out to be two problems is not a stop** — it is two charters, and the second is opened as a stub carrying its own 1.1.

**The two gates, judged plainly.** P1.2 fails when every answer is about what should be built and none is about what was seen or counted. **Multiplying it out means the gap in points times the measured population** — that is the quantified gap in 1.1, and it is a different number from the total affected. P1.3 splits when the builder names two different groups of people, or two different things going wrong, that two people could work on separately.

**Refuse, in Part 1:** a cause offered as fact with no evidence class · a single cause with no alternatives · a sizing invented with no route to checking it · a restatement of the symptom in causal language. Cannot-size is honest and becomes a `[pending]`; an invented number is not.

---

## Part 2 · Measurement — 8 questions plus the explainer

| # | Question | Fills |
|---|---|---|
| **P2.0** | The ladder explainer, once, to a first-time builder | *explains the five levels before P2.1* |
| **P2.1** ⚑ | "What will a customer or household do differently, that we can count? Say it as: someone does something, this often." *Where the answer is not about a person, take it if it counts an outcome someone gets rather than work we did — then ask who could be left behind if it improved, and put that under a guardrail* | the single L2 metric; Metric |
| **P2.2** ✎⚑ | "Finish this: we believe moving X moves Y, because Z." *Z is the cause from 1.7.* Cannot complete it → back to Part 1 once. Still failing → stop at Not yet | the causal claim |
| **P2.3** ⚑ | The definition drill, four parts: **what it counts, as an event with a timestamp and a system · how many, out of how many — and the out-of-how-many is the group in 1.2 and no wider · where it comes from · who can pull it, and it is not you.** Then: "If they pulled it tomorrow from what we just wrote, would they get your number?" | Definition — what it counts, numerator over denominator, source, and who can pull it |
| **P2.5** | "What would get worse if someone chased that number cynically? Name the number that would show it. That is your guardrail, and it carries a limit rather than a target." | Metric; Role |
| **P2.8** | "What is each number today, over what window, and how far does it wander on its own? If a number does not exist yet, say so — that becomes a bet with a date, not a hole." | Baseline — value and window, or `[pending]` with a date; an R-row in §4b for every number §2 could not read |
| **P2.9** ⚑ | "What value means solved — or for a guardrail, what limit must not be crossed, in which direction? Why that rather than one either side? Is the move bigger than the metric's own normal wobble? Promise or stretch?" | Target or limit, with its reasoning |
| **P2.10** | "On what date is each of these read, and a decision taken? Does that date allow for the longest delay in what you are touching?" | Reading date |
| **P2.12** | "What matters here that none of these numbers can see, and that you would refuse to trade away?" | the one line the numbers cannot see |

**If the builder cannot finish P2.2 — we believe moving X moves Y, because Z — return to Part 1 once. If it fails again, stop.** A charter with no causal claim is a plan.

---

## Part 3 · Bets — 10 questions

| # | Question | Fills |
|---|---|---|
| **P3.1** ⚑ | "What would you actually change — in the product, or in how the work is done?" *A bet is a thing you do: a process change, a feature, a rule, a setting. Work to find something out is not a bet — it goes to §4b* | Bet |
| **P3.2** ⚑ | "What has to be true for that to work? Say it as something that could turn out false." | Assumption, stated positively |
| **P3.3** | "Take the six risks in turn — value, usability, feasibility, operational, viability, measurement — and give me one line on each. Then: which single one could kill this?" *Sweep all six once, on the first bet. On every other bet, ask only which one risk could kill it — every bet names a risk, and a bet with no named risk is not finished* | Assumption, stated positively |
| **P3.3b** | "Read that assumption back. Is it one thing that could turn out false, or two?" *Ask it of every bet, the first one included. Two assumptions that fail differently are two bets, a row and a test each — split them there and then* | Assumption, stated positively |
| **P3.4** | "Whose behaviour has to change? Tell me three things about them: what they see today, what they are rewarded for today, and when they find out the result." | whose behaviour changes — what they see, what they are rewarded for, when they find out |
| **P3.5** | "What is the cheapest thing that would tell you whether that holds?" *A test costing more than about a tenth of the build is not a test* | Cheapest test |
| **P3.6** | "What result would make you say the assumption is wrong? Give me the number now, before the run." | Right if / wrong if, as a number written before the run |
| **P3.7** | "Which number on the ladder should this move, who owns it — a person, not a team — and what does it actually change: a setting, some slack in the system, how long something takes, who knows what and when, what people are allowed to do, or what the work is measured on?" | Bet; Owner — one name |
| **P3.8** | "Why this way of doing it, and what did you compare it against?" | 5.2 what we will not build, and the defect — a mechanism, not a feeling |
| **P3.11** | "When will you know? And is this a change to a screen, or a change to what people in the field have to do?" *The second kind needs a longer date and a slower stop* | By — when we decide |

**Bets are solutions; research is not a bet.** When the builder offers "call some households" or "pull the baseline", take it — it is real work — and put it in §4b with an owner and a date. Do not argue about the label; just file it in the right table and carry on. §4 holds only what they would change.

**The separating test from P1.28 is R1 in §4b**, not bet #1. It still gets an owner and a date. Until it comes back, 1.7 is a hypothesis and the charter says so.

---

## Part 4 · Boundaries and done — 9 questions

| # | Question | Fills |
|---|---|---|
| **P4.1** | "What will you not touch, why, and who watches it while you are not?" | 5.1 what is out, and why |
| **P4.11** | "Who does this land on when it ships — which people or teams — and when will you tell them?" *Ops, CX, field, collections, CSP teams, analytics. The test is whether they would be surprised to find it shipped* | 5.5 who this lands on |
| **P4.2** | "What have you already ruled out, and why?" *The defect is a mechanism — "the message cannot clear approval inside the window" — not a feeling* | 5.2 what we will not build, and the defect — a mechanism, not a feeling |
| **P4.5** ⚑ | "What stops this? Which number, what threshold and which direction, and who can pull it without asking? And separately: what could break with no error message at all, and who would notice?" | 5.3 what stops this — which number, what threshold and direction, who can pull it without asking; 5.3 what could break with no error message, and who would notice |
| **P4.6** | "What readings, on what date, mean the problem is closed? Name them by their number in §2 — M1, M2 — and use a reading date from §2." | Solved — which readings, at which date |
| **P4.7** ✎ | The premortem: "It is six months on and this failed. What happened?" *Its answers feed the abandonment arms, not the solved arm* | Reframed — what we could learn that replaces this charter; Dropped, cannot work — the reading or date that ends it |
| **P4.8** ⚑ | "What could you learn that would mean this is not the problem you wrote down?" **Every trigger names an existing bet and a result that bet could return** | Reframed — what we could learn that replaces this charter |
| **P4.9** | "What would make this not worth continuing, even though nothing about the problem changed? And what would it cost to stop? And what volume or sample would be too small to read the metric at all, and by when?" | Dropped, cannot work — the reading or date that ends it; Dropped, cannot learn — the volume or sample below which the metric cannot be read at all, and by when; the exit cost |
| **P4.10** | "Whichever way this ends, what does the next person need, and who takes it? One line." | what survives — what the work leaves behind, who takes it, and what the next charter would need |

---

## Part 5 · Challenge — 4 questions

| # | Question | Fills |
|---|---|---|
| **P5.1** ⚑ | "Make the strongest argument this charter should not exist. First person. And which line of the charter did it change?" | 5.4 the argument, first person; 5.4 which line of the charter it changed |
| **P5.2** | "What would you see in the first two weeks to conclude you aimed at the wrong problem?" | what would disconfirm this, visible before the metric could move |
| **P5.3** ✎⚑ | **The reader's test.** "I am going to delete §4 and read §1 back to you. Does the problem still make sense on its own?" *If it does not, the problem was reverse-engineered from the solution* | *the reader's test; CK15 is judged on its result* |
| **P5.4** | "Which number are you least confident in?" | *written to the log; fills no charter field* |

---

## The six standing challenges

Beyond the ✎ questions, push back wherever one of these appears. **Once, sharply. Twice only if the builder answers with emphasis rather than reasons. Never three times** — on the third, write their position as they stated it, log it, and move on.

1. A number with no source.
2. A cause that restates the symptom.
3. A population analytics could not pull.
4. A target with no reason for that value rather than one either side.
5. A bet whose assumption cannot come out wrong.
6. A boundary with no owner.

