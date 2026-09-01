# The checks

**64 checks. 55 are errors and 9 are warnings.** An error must be fixed. A warning may be overridden, and the builder's reason goes in the log.

**17 run during the interview** — marked ★ — judged from what is on the page. Report a failing check once, when its part of the interview ends, and say whether the builder can close it now or it becomes a `[pending]`. **Never report a check that passes.**

**Run all of them once the charter is drafted, and run them cold** — judge only what is on the page. The rest do not report during the interview; **After part** records the earliest point at which the answer exists.

| # | Check | Class | After part | Live | Satisfied by |
|---|---|---|---|---|---|
| **CK1** | The problem is observed, and the arithmetic multiplies out | error | 1 | ★ | P1.10, P1.2 |
| **CK2** | One problem — no compound hiding a second charter | error | 1 | ★ | P1.10, P1.3, P1.8 |
| **CK3** | 1.1 carries all eight required elements, and where the gap is not a number it says what it is and how it was seen | error | 1 | ★ | P1.10, P1.17, P1.2, P1.3, P1.8, P1.9 |
| **CK4** | 1.1 contains no cause, no solution, no blame, no unsupported adjective | error | 1 | ★ | P1.10, P1.3, P1.8 |
| **CK5** | 1.1 says whether it is a change or a level charter, states the normal range, and measures the gap against the matching comparator | error | 1 | ★ | P1.8, P1.9 |
| **CK6** | Where the builder could not defend the comparator as fair, the log says so | warning | 1 |  | P1.9 |
| **CK7** | 1.2 names a measured population with its share of the base, who is excluded, and whether it bites once or every cycle | error | 1 | ★ | P1.11, P1.12, P1.13 |
| **CK8** | Every figure in 1.1, 1.2 and 1.6 carries an evidence class and a count, and §1 holds either a first-hand source or a line saying none exists and what will be done | error | 1 | ★ | P1.17 |
| **CK9** | 1.3 states the workaround, what is wrong with it, and the moment that starts someone looking | error | 1 |  | P1.14, P1.15 |
| **CK10** | 1.4 names a job that would still be the job if the product vanished, or carries the sentence “this blocks [job] for [segment] by [mechanism]” instead | warning | 1 |  | P1.16 |
| **CK11** | 1.5 names a person doing something differently, and by roughly how much — not a system state, a launch, or a capability | error | 1 |  | P1.18 |
| **CK12** | 1.6 names one company objective, an insight that is a fact rather than a restatement, and a cost stated as a flow | error | 1 |  | P1.19, P1.6 |
| **CK13** | Exactly one output metric, at L2. Its subject is usually a person or household; where it is not, it still counts an outcome someone gets, never an activity, a step or a system state | error | 2 | ★ | P2.1, P2.5 |
| **CK14** | The causal claim is present and its third clause is the diagnosis from 1.7 | error | 2 | ★ | P2.2 |
| **CK15** | The reader's test — §1 still reads correctly with §4 deleted | error | 5 | ★ | P1.10, P1.20, P1.3, P1.8, P5.3 |
| **CK16** | §1.1 to 1.8 carry no metric definition, no baseline, no target, no solution and no boundary. 1.1's own actual condition, gap and normal range are required and are not a baseline. 1.9 may name a bet, because a signal visible in two weeks usually comes from one | error | 5 |  | P1.10, P1.3, P1.8, P5.3 |
| **CK17** | 1.9 is present, and its signal is visible before the metric could move | error | 5 |  | P5.2 |
| **CK18** | Where fewer than nine conversations back the cause, §4b carries a row that closes the gap | error | 3 |  | P1.28, P1.29 |
| **CK19** | Prose follows the writing rules | warning | 5 |  | the agent |
| **CK20** | 1.7 names three candidate causes, or two with a reason there is no third | error | 1 | ★ | P1.22 |
| **CK21** | The decomposition reconstructs the whole, with everything-else under about fifteen per cent or flagged | warning | 1 |  | P1.23, P1.25 |
| **CK22** | Each candidate carries a sizing, or an explicit `[pending]` with a route to getting it | error | 1 | ★ | P1.23, P1.25 |
| **CK23** | Each candidate states what makes one thing produce the other, not that they move together | warning | 1 |  | P1.26 |
| **CK24** | 1.7's cause is not a restatement of the symptom, and the alternatives say why they were set aside | error | 1 | ★ | P1.27 |
| **CK25** | 1.7's separating test is R1 in §4b, with a named owner and a date | error | 3 |  | P1.28, P3.11, P3.7 |
| **CK26** | 1.7 carries its confidence and evidence class, and the hypothesis label sits on 1.7, not on 1.8 | error | 1 | ★ | P1.28, P1.29 |
| **CK27** | The output metric is M1 and no other row claims that role | error | 2 | ★ | P2.1 |
| **CK28** | Eight definition fields on the output metric, six on the rest, every row with a reading date, six rows or fewer | error | 2 |  | P2.10, P2.3 |
| **CK29** | Every baseline carries a window and a value, or a status saying why not | error | 2 |  | P2.8 |
| **CK30** | Every not-yet-instrumented baseline carries a date and a matching row in §4b | error | 3 |  | P2.8, P3.1 |
| **CK31** | The target states its reasoning, is marked promise or stretch, is expressed as a movement where the baseline is unread, and exceeds the metric's normal range | error | 2 |  | P2.9 |
| **CK32** | At least one guardrail, and it can plausibly move | error | 2 |  | P2.5 |
| **CK33** | At least one integrity check sits under the output metric, not only under a guardrail | error | 2 |  | P2.5 |
| **CK35** | Only the output metric carries a target | error | 2 |  | P2.5, P2.9 |
| **CK36** | Grain is consistent between baseline and target, and the metric says whether it is a snapshot or a cohort | error | 2 |  | P2.3 |
| **CK37** | The denominator states entry and exit rules; where nobody can say whether this charter changes them, that question is a dated bet | error | 2 |  | P2.3 |
| **CK38** | The definition names who can pull the number, and it is not the builder alone | error | 2 |  | P2.3 |
| **CK40** | The guardrail carries a limit with its direction, and the output metric's target says why that value rather than one either side | error | 2 |  | P2.9 |
| **CK41** | §2 names one thing that matters which the numbers cannot see, stated once and only here | error | 2 |  | P2.12 |
| **CK42** | 3.1 names the readings that mean solved, by M-id, at a reading date from §2 and not restated differently | error | 4 |  | P4.6 |
| **CK43** | 3.2 names something that could be learnt that would replace this charter, and every trigger names an existing bet and a result it could return | error | 4 |  | P4.7, P4.8 |
| **CK44** | §3 carries both abandonment arms — cannot work and cannot learn — and every arm and trigger carries a state and a date | error | 4 |  | P4.6, P4.7, P4.8, P4.9 |
| **CK45** | The exit cost is stated | warning | 4 |  | P4.9 |
| **CK46** | 3.6 names what the work leaves behind, who takes it, and what the next charter would need | error | 4 |  | P4.10 |
| **CK47** | Each reading date allows for the longest delay in what is being touched — a monthly cycle cannot be read in a fortnight | warning | 4 |  | P2.10 |
| **CK48** | Every bet states one assumption, positively, and names one of the six risks — every bet, not only the first | error | 3 |  | P3.2, P3.3 |
| **CK49** | A bet carrying more than one risk is split — a row and a test each. A right-if/wrong-if carrying two separate verdicts is the tell | error | 3 |  | P3.2, P3.3, P3.3b |
| **CK50** | Every bet names a person as owner, not a team | error | 3 |  | P3.7 |
| **CK51** | Right if / wrong if carries a number, written before the test runs | error | 3 |  | P3.6 |
| **CK53** | Each test costs about a tenth of its build or less | error | 3 |  | P3.5 |
| **CK54** | Bets overlap rather than reading as phases | warning | 3 |  | P3.11 |
| **CK56** | Every bet needing changed behaviour states what that actor sees, is rewarded for, and when they find out | error | 3 |  | P3.4 |
| **CK60** | A bet that changes what people in the field do carries a longer horizon than one that changes a screen | warning | 3 |  | P3.11 |
| **CK61** | Every question §2 deferred appears in §4b, dated | error | 3 |  | P2.8, P3.1 |
| **CK62** | Each 5.2 row states the defect as a mechanism, not a feeling | error | 4 |  | P3.8, P4.2 |
| **CK63** | Each 5.1 row says what is out and why | error | 4 |  | P4.1 |
| **CK64** | No bet whose only mechanism is training, reminding or holding someone to account. Repeating a message is not a bet; changing who knows what, and when, is | error | 3 |  | P3.1, P3.7 |
| **CK67** | 5.3 names the number, the threshold with its direction, who can pull it without asking, and what could break with no error | error | 4 |  | P4.5 |
| **CK68** | 5.4 is first person and names the charter line it changed | error | 5 |  | P5.1 |
| **CK69** | The To confirm block lists every [S] and [pending] item, and is empty before the charter goes Active | error | 5 |  | the agent |
| **CK70** | The bets are not all parameter changes — at least one changes what someone knows, may do, or is measured on | error | 3 |  | P3.1, P3.7 |
| **CK71** | The zone is present and is exactly one of `0→1 Invent`, `1→10 Grow`, `10→100 Scale` | error | 1 | ★ | P1.30 |
| **CK72** | 5.5 names at least one person or team the change lands on, each with when they hear | error | 4 |  | P4.11 |
| **CK73** | §4 holds no research — every bet is a change to the product or the operation, and anything to be found out sits in §4b | error | 3 | ★ | P3.1, P1.28, P2.8 |
