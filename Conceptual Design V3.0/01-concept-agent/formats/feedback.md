# FEEDBACK.md: what the run taught about the agent, and the pull request at the end
> **In plain words** · Each run keeps a short file of what working with the agent was like, in the problem owner's words, and sends it to the agent's repo as one pull request at the end, only with the problem owner's OK.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the Conceptual Design V3 procedure (`01-concept-agent/skills/concept-agent/SKILL.md`), steps 1, ★ and 8. The same loop as Solution to Design V3 (its `reference/feedback.md`).

## 1. The file
- `<run>/FEEDBACK.md`, started at step 1 from the template in §4. It stays in the run dir until the pull request; it is never published as a page.
- **Plain words.** **No customer personal data** (names, phone numbers, addresses, account or booking ids). **No secrets** (tokens, keys, private links). **People named by role** (the problem owner, a reviewer, the customer app owner), never by name.
- `python3 01-concept-agent/checks/conceptcheck.py feedback <run>/FEEDBACK.md` must pass before it is sent.

## 2. After each checkpoint
Right after ★ Check the problem, after ★ Pick, and when a run stops for good, fill that section:
- **Rounds:** how many rounds, and why.
- **Unclear questions:** each question the problem owner or a reviewer found unclear, and what was unclear.
- **Corrections:** what people corrected the agent on.
- **Waits and slow parts:** what took long, from the notebook's times.
- **In the problem owner's words:** what they said about the agent itself (from their replies and Note: lines), quoted, by role.
- **Suggested change to the agent:** one or two, a line each, naming the file when known.

Nothing to say: write "nothing new". Log `FEEDBACK UPDATED <step>`.

## 3. At the end: ask, then one pull request
1. Fill "Overall". Then ask the problem owner one HARD RULE question in the hand-off message:
   **How was working with the agent, and may I send this run's lessons (no names, no customer data) to the agent's repo?**
   A: send it as it is (suggested) · B: send it, with my note: "<their words>" · C: do not send it.
   Their note goes into "In the problem owner's words" under Overall. Nothing is sent before A or B; C is logged `FEEDBACK PR not sent: "<words>"`.
2. On A or B, in `<run>/_scratch/feedback-repo/`:
   - `gh repo clone wiom-tech/wiom-builder-documents . -- --depth 1` (without write access: `gh repo fork wiom-tech/wiom-builder-documents --clone`).
   - `git switch -c concept-feedback/<run-id>`; copy `FEEDBACK.md` to `Conceptual Design V3.0/feedback/<run-id>.md`; commit only that file; `git push -u origin concept-feedback/<run-id>`.
   - `gh pr create --repo wiom-tech/wiom-builder-documents --base main --head <owner>:concept-feedback/<run-id> --title "Concept feedback: <run-id>" --body "<two plain lines: the problem, the most useful suggested change>"`.
   - Log `FEEDBACK PR <url>` and give the link.
3. `<run-id>` is the run's slug and start date (`netbox-return-20261209`). One pull request per run; a later update goes to the same branch.
4. No `gh`, no network or no access: say so in one line, keep the file, log `FEEDBACK PR not sent: <why>`.

This pull request is the only write the agent makes to any repo, and it carries only `Conceptual Design V3.0/feedback/<run-id>.md`.

## 4. The template
```markdown
# Feedback on the agent: <slug>
> **In plain words** · What working with the concept agent was like on this run, and what to change in it.
> - **What you need to do:** nothing. The agent fills it in after each checkpoint and sends it as one pull request at the end, only with your OK.

Run: <run-id> · App: <app> · Agent: <version, commit> · Started: <date>
Rules: plain words · no customer personal data · no secrets · people by role only.

## ★ Check the problem
- **Rounds:** <n>. Why: <reason>
- **Unclear questions:** <the question, and what was unclear | none>
- **Corrections:** <a line each | none>
- **Waits and slow parts:** <what, how long, why | none>
- **In the problem owner's words:** "<words>" | none
- **Suggested change to the agent:** <a line, and the file if known | none>

## ★ Pick
<the same six lines>

## Overall
- **Time:** <start to agreed concept> · **Rounds of feedback:** <n> · **Questions asked:** <n>
- **In the problem owner's words:** "<their answer at the end>" | none
- **The most useful changes, best first:** <up to three>
- **Pull request:** <url | not sent: why>
```
