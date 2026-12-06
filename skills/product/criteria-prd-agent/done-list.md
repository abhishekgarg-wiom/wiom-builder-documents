# Done-list

The agent and its checkers read this file word for word. The agent works until every check passes or is sent to a human as an open decision. Checkers test the page in front of them, not the writer's word that a check passed.

## Terms used below

- **Core path**: any path that touches money (charge, refund, payout), access to service, a device (install, pickup, return), or the main path the change exists for.
- **Blocker**: on a core path, the engineering or design agent would build different behaviour from what is meant, or would have to ask before building; or a Gate 1 judge would decide on a wrong or missing fact. Everything else is a **note**: logged, does not block.
- **A check fails only when it has a blocker.** Notes never fail a check. These are always notes: the size cap, a role named instead of a person, missing copy or language list, wording, an AC that bundles two actions but is otherwise clear.
- **Missing AC is a blocker** when the case is essential and on a core path, even if the rule text is clear: engineering cannot test what it cannot see.
- **Sent to a human**: an owner question or an OS-owner A/B choice, listed as open on the gate page. A default (A) listed on the gate page also counts, unless it adds a money flow, grant or state, or changes an owner answer: those need the owner's yes before they enter the document.
- **Timer**: any wait, window, retry or resend. Each needs a limit and an outcome when the limit is reached.
- **Evidence**: a code location (repo@commit:file:line) or a data query with its result and run date. A context file, a summary or "as today" is not evidence.
- **Complex flow**: three or more steps or branches, more than one actor or system, a status change, a timer or retry, or money moving.
- **Essential case**: a case that touches money, access, data loss, the main path, or a common user action (such as cancel or move, where the change touches it).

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
- Pass when: options are weighed in order (fix a bug, use an existing config or feature, a small change in one workflow, a new build, do nothing); each option below the chosen one is rejected with evidence; the owner's own idea is one of the options.
- Common miss: "searched, found none" with no search shown; an existing config flag that already does it.

**7. Today's system, from code.**
- Pass when: every behaviour the change touches is located in code, with evidence; what already exists is named; the change does not build a second copy of something that exists.
- Common miss: describing the system from documents; a fix that rests on code nobody read.

**8. What else moves.**
- Pass when: every caller, consumer, Wiom team and old app version the change reaches is listed with its effect, found from code and data; each possible harm has a check metric; work shifted to CSP, customer or support is named; ways a CSP or customer could game the change are named with a guard or an accepted risk.
- Common miss: missing callers in other repos; old app versions; a CSP incentive to game a new grant or payout.

**9. OS rules hold.** (Checked only by the guardrail checker, which reads the OS parts the change touches.)
- Pass when: no CSP or Customer OS rule, state, entity meaning or principle is broken; each conflict goes to the OS owner as A (OS-safe) or B (change the OS), and the plan proceeds on A unless B is approved.
- Common miss: a new state or grant the OS has no place for; a rule the OS owns copied into the PRD with different values.

**10. Strategy and people.**
- Pass when: each strategic trade-off and company model truth holds, or a break is sent to the product leader; the idea fits how the CSP or customer actually behaves (money, time, phone, literacy, trust), quoting the persona file.
- Common miss: a flow that assumes a CSP reads long text or acts at once.

**11. Decisions and defaults visible.**
- Pass when: every owner answer is recorded as given (D), with source; every choice the agent made without asking is listed (A) on the Gate 1 page with its reason.
- Common miss: a default buried in the body that judges never see.

## Before Gate 2: handoff (engineering standards built in)

**12. Traces to Gate 1, with scope fenced.**
- Pass when: each requirement's "Traces to" column names a concept section or a D or A; nothing new appears without the owner's yes; no D or A is contradicted; out of scope is stated.
- Common miss: a fix to a review finding that adds a new money flow, grant or state.

**13. Reads one way.**
- Pass when: every requirement and AC has one reading, with numbers and units; every term is defined and maps to one state or record in code; it states outcomes (what the user sees, the end state, by when), not how to build; nothing a user sees is left to engineering.
- Common miss: one term that maps to several records in code that can disagree.

**14. No clashes.**
- Pass when: no two statements can apply at the same moment with different results. For every pair of rules acting on the same amount, screen, message or state, the checker names a moment where both conditions hold, or shows none exists.
- Common miss: a failure rule and a fallback rule that both fire in one refresh; a rule added in the latest fix that clashes with an older one or an owner answer.

**15. Essential ACs.**
- Pass when: every requirement has AC; every rule on a core path has an AC where it holds; every essential case has an AC; each AC has a start, one action and an observable result with exact values, and has the same people, values, limits and timing as its requirement; no AC tests something no requirement asks for.
- Common miss: a common user action the change touches with no AC; an AC that tests something other than the case it is cited for.

**16. Flows and states.**
- Pass when: every complex flow has a diagram that matches the text, with failure, timeout, duplicate and offline paths where they can happen; every state change has a trigger; every timer has a start, an end and an expiry outcome; every path ends in a named end state; every state, money flow and permission exists in code or the OS today or is approved as new.
- Common miss: a failure branch that skips outcomes; a path the text allows that is missing from the state diagram.

**17. Edge cases and reach.**
- Pass when: every case that can happen on the touched parts has an outcome (errors, retries after partial failure, timeouts, offline, two actions at once, the same action twice, a service down, every party who can start the action); what must never happen is stated (double pay, service cut while paid, device marked returned when not); every surface and old app version reached has stated behaviour.
- Common miss: a later refund or reversal that pays the same thing twice; a second process that starts during a retry.

**18. Ready to build.**
- Pass when: the design brief section asks for exactly what the PRD asks, every user-facing state included; copy exists in every language users need; non-functional needs (scale, timing of messages to users, security, personal data, monitoring) are stated or "none: reason"; rollout says who gets it first and how to switch it off; data changes and dependencies are named with owners; decide-before-build items have an owner (person or role) and a date; the PRD is within the size cap (test only: 8k words, 18 AC); a fresh coding agent reading only the PRD could start without questions.
- Common miss: a value taken by name from another document but never stated.

## Where engineering's standard (PV-01 to PV-32) went
PV-01, 02 to PRD format · PV-03, 04 to 12 · PV-05 to 09 to 13 · PV-10 to 14 · PV-11 to 21 to 15 · PV-22 to 26 to 16 · PV-27, 28 to 17 · PV-29 to 32 to 18

## Checkers
A: 1 to 8 and 11. B: 9 and 10 at Gate 1, and 9 again on changed parts at Gate 2 (the only checker that reads the OS). C: 12 to 18, including the cold-reader test.
