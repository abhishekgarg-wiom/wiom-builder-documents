# Done-list

The agent and its checkers read this file word for word. The agent works until every check passes or is sent to a human as an open decision. Checkers test the page in front of them, not the writer's word that a check passed.

Contents: Terms · Before Gate 1 (checks 1 to 11) · Before Gate 2 (checks 12 to 17) · Where engineering's standard went · Readers and checkers

## Terms used below

- **Core path**: anything that touches money (charge, refund, payout), service state, a device (install, pickup, return), the CSP, what the customer sees, or the main path the change exists for. This is engineering's reading, and it is wide on purpose.
- **Blocker**: on a core path, the engineering or design agent would build different behaviour from what is meant, or would have to ask before building; or a Gate 1 judge would decide on a wrong or missing fact. Everything else is a **note**: logged, does not block.
- **A check fails only when it has a blocker.** Notes never fail a check. These are always notes: length, a role named instead of a person, missing copy or language list, wording, a test that bundles two results but is otherwise clear.
- **A missing row or test is a blocker** on a core path, even if the outcome seems plain: engineering cannot build or test what it cannot see.
- **Sent to a human**: an owner question, an OS-owner A/B choice, or a fact only a named person or team has, listed as open on the gate page. A default (A) listed on the gate page also counts, unless it adds a money flow, grant or state, or changes an owner answer: those need the owner's yes before they enter the document (at Gate 1, asked on the page).
- **Timer**: any wait, window, retry or resend. Each needs a limit and an outcome when the limit is reached.
- **Evidence**: a code location (repo@commit:file:line) or a data query with its result and run date. A context file, a summary or "as today" is not evidence.
- **Map item**: a state, event, call, screen or caller listed in `map.md`.
- **New behaviour (N)**: a new state, rule, money move, message or screen the change adds.
- **Reach**: the map items a change or option can meet.

## Before Gate 1: problem, solution, guardrails

**1. Who and what.** Names who struggles to do what, today versus expected, with examples.
- Pass when: a reader can name the person, the moment, and what goes wrong, and each example has evidence.
- Common miss: describing the missing feature ("no pause button") instead of the harm.

**2. A problem, not a solution.** The problem stands without the proposed solution.
- Pass when: removing the owner's solution from the text leaves a real harm with a consequence.
- Common miss: a goal or measure that only the owner's solution can meet ("pause usage rises").

**3. Size and cause.** How big it is, and why it happens.
- Pass when: size has a count, a denominator and a source; the cause has evidence; at least one rival cause was tested; a bug on the path was searched for and the search is shown.
- Common miss: a big number with no denominator; a cause asserted from one example.

**4. Success measure.** How we will know it worked.
- Pass when: the measure counts the problem for the people named; it has baseline, source, target, window; the volume in the window can show the target above normal week-to-week movement; the event or record needed to measure it exists in code or is a stated requirement.
- Common miss: a measure that needs an event nobody logs.

**5. Solution fits the cause.**
- Pass when: a reader can trace cause, then change, then measure, and the change acts on the cause named in check 3.
- Common miss: a solution aimed at a symptom while the stated cause stays untouched.

**6. Simplest option.**
- Pass when: options are weighed in order (fix a bug, use an existing config or feature, a small change in one workflow, a new build, do nothing); each option below the chosen one is rejected with evidence; the owner's own idea is one of the options; each option shows its reach, counted from code.
- Common miss: "searched, found none" with no search shown; an existing config flag that already does it.

**7. Today's system, from code.**
- Pass when: every behaviour the change touches is located in code, with evidence; what already exists is named; the change does not build a second copy of something that exists.
- Common miss: describing the system from documents; a fix that rests on code nobody read.

**8. What else moves.**
- Pass when: every caller, consumer, Wiom team and old app version the change reaches is listed with its effect, found from code and data; each possible harm has a check metric; work shifted to CSP, customer or support is named; ways a CSP or customer could game the change are named with a guard or an accepted risk.
- Common miss: missing callers in other repos; old app versions; a CSP incentive to game a new grant or payout.

**9. OS rules hold.** (Checked only by the guardrail checker, which reads the OS parts the change touches.)
- Pass when: no CSP or Customer OS rule, state, entity meaning or principle is broken. Each conflict goes to the OS owner. The plan proceeds on the OS as it is, unless the OS owner has written the changed rule text on the issue; a promise to change is not enough.
- Common miss: a new state or grant the OS has no place for; a rule the OS owns copied into the PRD with different values.

**10. Strategy and people.**
- Pass when: each strategic trade-off and company model truth holds, or a break is sent to the product leader; the idea fits how the CSP or customer actually behaves (money, time, phone, literacy, trust), quoting the persona file.
- Common miss: a flow that assumes a CSP reads long text or acts at once.

**11. Decisions and defaults visible.**
- Pass when: every owner answer is recorded as given (D), with source; every choice the agent made without asking is listed (A) on the Gate 1 page with its reason.
- Common miss: a default buried in the body that judges never see.

## Before Gate 2: handoff (engineering's standards built in)

**12. Scope fenced.**
- Pass when: every new behaviour (N) traces to a Gate 1 section, a D or an A; no D or A is contradicted; out of scope is stated; a new money flow, grant or state has the owner's yes.
- Common miss: a fix that quietly adds a new behaviour.

**13. Map complete and true.**
- Pass when: every map item has a code location that shows it, and the fact stated is what the code does (checker M opens each one); the merge note shows every item from both readers' maps kept; every item of `lifecycle-events.md` has a map ID or a reason with evidence why the change cannot meet it; callers in other repos and old app versions are searched for, and the search is shown.
- Common miss: an event dropped as "not reached" with no evidence; a second record that holds the same fact and can disagree.

**14. Grid complete.**
- Pass when: every new behaviour meets every map state, event and call in a row, an "unchanged" line or a "does not meet" line with evidence (skill `prd-grid-check` passes, and the checker tests each line by looking for a moment where it is false); every screen, message, caller and old version the change alters is named in a row; every call has a failure row with a retry limit and, at the limit, an end state and a person or team who is told (a log line alone fails); every timer has a start, a limit and an outcome at the limit; every row ends in a named end state; what must never happen has `never` rows (double pay, service cut while paid, device marked returned when not); the same action twice, two parties at once, and each party who can start an action have rows.
- Common miss: a "does not meet" reason that is true for the main path only; a later refund or reversal that pays the same thing twice.

**15. Each row reads one way.**
- Pass when: every cell has exact values, units, states and message keys; every term is in Terms and maps to one code record; cells state outcomes, not how to build; nothing a user sees is left to engineering; every core-path row has a Test a tester can run from the row alone.
- Common miss: one term that maps to several records that can disagree; "as today" with today's behaviour not stated.

**16. One home, no clashes.**
- Pass when: no two rows can apply at the same moment with different results (the checker names, for each pair of rows that act on the same amount, screen, message or state, a moment where both hold, or shows none exists); no section outside the grid, and no "does not meet" line, states behaviour the grid lacks or contradicts; the diagram's arrows all carry row IDs.
- Common miss: a rule added in the latest fix that clashes with an older row or an owner answer; a design brief that asks for a state no row produces.

**17. Ready to build.**
- Pass when: the design brief lists every screen and message in the grid by row, with copy in every language users need; non-functional needs are stated or "none: reason"; rollout says who gets it first and how to switch it off; data changes and dependencies have owners; decide-before-build items have an owner and a date; every state, money flow and permission exists in code or the OS today or is approved as new; the OS change the PRD rests on, if any, is named with its text and who merges it; a fresh coding agent reading only the PRD could start without questions.
- Common miss: a value taken by name from another document but never stated.

## Where engineering's standard (PV-01 to PV-32) went
PV-01, 02 to the PRD format · PV-03, 04 to 12 · PV-05 to 09 to 15 · PV-10 to 16 · PV-11 to 21 to 14 and 15 (each core-path row is its own test) · PV-22 to 26 to 14 and the Flow section · PV-27, 28 to 13 and 14 · PV-29 to 32 to 17. Engineering's OS checks (OS-01 to OS-12) to 9, run row by row.

## Readers and checkers
All are fresh sub-agents with no view of the writer's reasoning. Their briefs are in `helpers/`.

| Who | When | Checks |
| --- | --- | --- |
| A | Gate 1 page drafted | 1 to 8 and 11 |
| B | Gate 1 page drafted; grid ready. The only one who reads the OS | 9 and 10 at Gate 1; 9 row by row on the grid |
| Second map reader | After Gate 1 | Builds its own map, without seeing yours |
| M | Merged map saved (may read both readers' maps, to test the merge) | 13 |
| G | Grid ready; finished PRD | 12, 14, 15 and 16 on the grid; 17 on the finished PRD |
| Cold reader | PRD finished, after G | The last item of 17 (could a fresh coding agent start without questions) |

Rounds: A and B check the Gate 1 page once, then recheck only what changed, up to three times while the blocker count falls. M checks the map once. G and B check the grid once, then recheck only the changed list, up to three times while the blocker count falls. G checks the finished PRD once for 17; if a later fix changes rows, G and B recheck those rows once. The last recheck is clean, or each blocker left waits on a named person.
