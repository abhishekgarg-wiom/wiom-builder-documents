# Learning ledger — Solution to Design V1.0
> **In plain words** · The agent's memory across runs: how each run went, what keeps going wrong, which changes are being tried, and whether they worked.
> - **What it says:** one run so far (the first CSP run). Its numbers are the bar every later run is measured against. Ten changes from the latest version are being tried.
> - **What's still open:** whether those changes work. The next real run will tell.
> - **What you need to do:** nothing. The learning helper updates this after every run; the procedure owner approves any change it proposes.

Written by learning-agent (`01-solution-to-design-agent/agents/learning-agent.md`) at the end of every run. People may add a line to §2 or §4 by hand.

## §1 Scores by run

From each run's `RUN_SCORE.md` §5. Hours are wall-clock from the start, waiting included.

| Run | Date | Procedure | To review 1 | To review 2 | To review 3 | Asked one by one | With the suggestion | Critic rounds | Deviations | Reconciles + repairs | Feedback lines |
|---|---|---|---|---|---|---|---|---|---|---|---|
| csp-availability-r1 | 2026-11 | v1.4 | about 2 h | about 12 h working (overnight wait besides) | — | about 118 | 115 of about 118 (about 97%) | 3 per critic | 24 (about 9 procedural) | 4 reconcile rounds | — |

The first row is from the run's own record, as `CHANGELOG.md` (v1.5, v1.4) quotes it, not from the scorecard (which did not exist yet). Some of its measures were counted differently; compare with care.

## §2 Recurring problems and the watch list

| # | Problem | Seen in | Strength | Status |
|---|---|---|---|---|
| L-1 | Almost every question took the suggestion: asking them one by one cost hours and changed nothing | csp-availability-r1 | MEASURED (115 of about 118) | on trial: v1.5 delegation and standing lock, v1.6 "accept all suggestions" and at most five per message |
| L-2 to L-4 | Procedural workarounds recorded as deviations | csp-availability-r1 | ONE RUN (about 9 of 24) | on trial: v1.5 |
| L-6 | Lanes flagged each other one hop at a time: four reconcile rounds before the sign-off | csp-availability-r1 | ONE RUN | on trial: v1.5 one reconcile step |
| L-7 | "Select all the recommended options" was treated as a rule-break, and QA held the build on it | csp-availability-r1 | ONE RUN (work held) | on trial: v1.6 R10 and design-qa alias |
| L-8 | The agent's questions, files and step names were too technical for the people running it | first tests of v1.5 (FEEDBACK from the product designer, 2026-12-02) | REPEATED (in every message reviewed) | on trial: v1.6 plain language, plain block on every file |
| W-1 | Watch: does the quick first idea get replies, and do they change Review 1? | — | — | watch (count DIRECTION lines and Review 1 change rounds) |
| W-2 | Watch: how many first-idea cases does the final solution keep, and how many cases are found only later? | — | — | watch |

## §3 Changes on trial

| Change | Since | Measure it should move | Before | Runs since | Verdict |
|---|---|---|---|---|---|
| Delegation and standing lock offered after review 1 | v1.5 | asked one by one | about 118 | 0 | TOO EARLY |
| One reconcile step after E4 and E5 | v1.5 | reconciles + repairs | 4 rounds | 0 | TOO EARLY |
| At most five decisions per message; "accept all suggestions" is a ruling | v1.6 | asked one by one; deviations | about 118; 24 | 0 | TOO EARLY |
| Two rounds, then the person (R14) | v1.6 | critic rounds | 3 per critic | 0 | TOO EARLY |
| Model per lane | v1.6 | to review 2 (hours); model raised | about 12 h | 0 | TOO EARLY |
| One agent for screen order and parts (F2 with F3) | v1.6 | to review 2 (hours) | about 12 h | 0 | TOO EARLY |
| Quick first idea as a clickable prototype | v1.6 | review 1 change rounds; directions; cases found late | — | 0 | TOO EARLY |
| Review 1 screens start from the first idea | v1.6 | to review 1 (hours) | about 2 h | 0 | TOO EARLY |
| Plain language for people; plain block on every file | v1.6 | feedback lines about clarity | — | 0 | TOO EARLY |
| Goal-and-user check in the workflow critic | v1.6 | review 1 change rounds | — | 0 | TOO EARLY |
| Instructions split by phase | v1.6 | rework from missed rules; to review 1 (hours) | 94 KB read for phase 1 | 0 | TOO EARLY |
| Shorter first-idea page (8 cases, 5 big questions) | v1.6 | directions on the first idea; feedback lines about length | 21 cases, 12 questions on one page (test run) | 0 | TOO EARLY |
| Review 1 message short by placement; every open item a choice on the page | v1.6 | replies at review 1; feedback lines about length | about 45-line message (test run 2) | 0 | TOO EARLY |
| PRD checked against the org's locked rules | v1.6 | conflicts found before review 1 vs later | 1 found only by chance (test run 2) | 0 | TOO EARLY |
| Scorecard counts replies, not ruling lines | v1.6 | — (fixes the measure itself) | 3 miscounts (test run 2) | 0 | TOO EARLY |

## §4 Proposals decided

| Proposal | Decision | By | When | Why |
|---|---|---|---|---|
| — | | | | |
