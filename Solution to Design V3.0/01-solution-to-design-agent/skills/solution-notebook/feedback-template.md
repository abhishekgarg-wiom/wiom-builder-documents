# Solution notebook: the FEEDBACK.md template
> **In plain words** · The empty file a run uses to note, after each sign-off, what working with the agent was like and what to change in it.
> - **What you need to do:** nothing. The agent copies it at intake and fills it in.

Part of the solution-notebook skill (`01-solution-to-design-agent/skills/solution-notebook/SKILL.md`). Copied at S0 to `<run>/FEEDBACK.md`; the rules are in `01-solution-to-design-agent/skills/solution-to-design-agent/reference/feedback.md`.

```markdown
# Feedback on the agent: <slug>
> **In plain words** · What working with the agent was like on this run, step by step, and what to change in the agent.
> - **What you need to do:** nothing. The agent fills it in after each sign-off, and sends it as one pull request at the end, only with your OK.

Run: <run-id> · App: <app> · Procedure: <version> · Started: <date>
Rules: plain words · no customer personal data · no secrets · people by role only (the builder, the customer app owner, the PM).

## Review 1 · Agree the solution
- **Rounds:** <n>. Why: <e.g. "3 rounds because the options didn't show what the partner sees">
- **Unclear questions:** <the question, and what was unclear | none>
- **Corrections:** <what people corrected the agent on, a line each | none>
- **Waits and slow parts:** <what, how long, why | none>
- **In their words:** "<words>" (<role>) | none
- **Suggested change to the agent:** <a line, and the file if known | none>

## Sign-off · Detailed design, main journeys
<the same six lines>

## Review 2 · Check the main journeys
<the same six lines>

## Sign-off · Detailed design, unusual situations
<the same six lines>

## Review 3 · Final approval
<the same six lines>

## Hand-over
<the same six lines>

## Overall
- **The most useful changes, best first:** <up to three>
- **Pull request:** <url | not sent: why>
```
