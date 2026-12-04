# Critic examples: what a fair finding looks like
> **In plain words** · Eleven short findings from real test runs, each marked with the verdict it deserved, so the independent checkers judge the same way every time.
> - **What it says:** which findings were real catches, which were false alarms, and which problems a checker missed and should have raised.
> - **What you need to do:** nothing. The checkers read this before they judge.

Read by solution-critic-agent (all modes) and corner-case-agent before judging. Each row names a pattern that transfers to any PRD; the source is the test run it came from. Verdict words: PUSHBACK (or BLOCK where the agent's own rules say so), ADVISORY, CANNOT TELL, not raised.

## Real catches: raise these

1. **PRD · a PRD rule meets a locked org rule.** The PRD hides a feature from "customers whose plan has run out"; the locked continuity rule says those 15 days still count as active, with app access kept. Deserved: a PRD question naming both files, lines and the owner. Why: found before the first review, and the design followed the org rule. (Test 5)
2. **WORKFLOW · the design follows an answer the check marked CONFLICT.** A launch told the workflow lane to apply the PM's "up to 2.5 hours" line, which rested on another team's locked rule. Deserved: PUSHBACK. Why: the design would have shipped a promise another team had not agreed to. (Test 4)
3. **WORKFLOW · a step quietly makes an open choice.** The flows said the screen comes back "as it was" after sharing, but the recommended option hides the password whenever the app goes to the background. Deserved: PUSHBACK. Why: the builder would have picked an option without seeing what it does to the flows. (Test 5)
4. **COVERAGE · code shows a locked rule can break.** The "connecting" bar is picked without checking the restore window (`S2dPauseChatHome.kt:210-213`), so an ordinary outage could show "plan restarted". Deserved: PUSHBACK, citing file and line. Why: QA found the same real defect on its own; a stand-in setting in the test build had hidden it. (Test 4)
5. **Corner cases · a lookalike state that must NOT show the new screen.** An ordinary outage with no pause must never show the pause-return banner. Deserved: a MUST case (collision class). Why: this case is what later caught the real build defect in example 4. (Test 4)

## False alarms: do not raise these as written

6. **PRD · a claim about today's app taken from a process note, not code.** "Customer Help exists only in the partner app", cited from a workflow-context file. The code had a customer Help screen. Deserved: CANNOT TELL, "settled by the code-truth report". Why: the first idea was built on the wrong claim, and the workflow had to undo it. (Test 5)
7. **PRD answer check · an open list read as a closed one.** "Pause is not an allowed reason for extra days", but the word list allows new reasons; the critic withdrew half the finding. Deserved: PUSHBACK only on the real conflict (who owns the clock); for the rest, ADVISORY at most, quoting the line that closes the list. Why: it sent the PM a question with no rule behind it. (Test 4)
8. **PRD answer check · one verdict for a whole answer.** An answer that settles the 2.5-hour line but leaves another owner unnamed was marked CONFLICT as a whole, four rounds running. Deserved: one verdict per gated item ("line: CLEAR; owner question: open"). Why: the same line went to the PM four times. (Test 4)

## Misses: raise these next time

9. **WORKFLOW · a recommendation's reason contradicts a guess on the same page.** "Resuming early costs nothing" while the page's own guess counts an early resume as one of the year's two pauses. Round 1 missed it; round 2 caught it. Deserved: PUSHBACK in round 1. Why: the builder would have ruled on a false reason. Check every recommendation's "why" against the guesses it sits beside. (Test run 2)
10. **COVERAGE · a ruling promises a later check that never ran.** Three rulings said the measurement lane would check the events before the gate; it was never launched. Coverage filed it as "information"; QA made it an open S2. Deserved: ADVISORY with owner and deadline, naming the ruling and the missing launch line. Why: nothing else stops the run when a promised check is skipped. (Test 5)
11. **WORKFLOW · a platform question left to a later capture.** Whether the phone's copy bubble shows a copied password was marked CANNOT TELL, "settled by a capture at the build"; the capture showed it in clear, and it reached the builder only at Review 2. Deserved: answered from Android's documentation (Android 13 and later preview copied text unless the clip is marked sensitive), marked FOR THE BUILDER, so the choice was on the Review 1 page. Why: a known platform fact cost a build round. (Test 6)

## What these teach

- Evidence first: a file and line, a PRD id with its words, a rule id, or a capture id. A claim about today's app needs code or a capture, not a process note.
- Say what breaks: for a user (a wrong promise, a dead end, extra effort) or which org rule is broken and whose. Without that, ADVISORY at most.
- Judge each item and each check on its own. One weak part does not fail the whole answer, and one strong part does not pass it.
- When the evidence is not there, say CANNOT TELL and name what would settle it; a platform fact is settled from the platform's documentation first. Do not guess PASS or PUSHBACK.
