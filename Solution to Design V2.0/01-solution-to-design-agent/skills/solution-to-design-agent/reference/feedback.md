# FEEDBACK.md: what each step taught about the agent, and the pull request at the end
> **In plain words** · Each run keeps a short local file of what working with the agent was like, step by step, and sends it to the agent's public repo as one pull request at the end, only with the runner's OK.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the Solution to Design procedure (`01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`), §6 and phase 4. Read it at the first step boundary and at the end of the task. Ruled by the procedure owner, Abhishek Garg, on 2026-12-07.

## 1. The file

- `<run>/FEEDBACK.md`, started at S0 from `01-solution-to-design-agent/skills/solution-notebook/feedback-template.md`. It stays on the machine of the person running the agent, in the run dir. It is never published as a page.
- **Plain words.** **No customer personal data** (names, phone numbers, addresses, account or booking ids). **No secrets** (tokens, keys, private links). **People named by role** (the builder, the customer app owner, the PM), never by name: a `FEEDBACK` line copied in keeps its words and swaps the name for the role.

## 2. At every step boundary

Right after each sign-off is recorded (Review 1 passed, Sign-off · main journeys, Review 2, Sign-off · unusual situations, Review 3, the hand-over), and when a run stops for good, fill that step's section of the template:

- **Rounds:** how many rounds the review needed, and why ("Review 1 needed 3 rounds because the options didn't show what the partner sees").
- **Unclear questions:** each question a person found unclear, and what was unclear.
- **Corrections:** what people corrected the agent on.
- **Waits and slow parts:** what took long, from the gate-log times.
- **In their words:** the step's `FEEDBACK` lines, by role.
- **Suggested change to the agent:** one or two, in a line each, naming the file when known.

Nothing to say: write "nothing new". Log `FEEDBACK UPDATED <step>`.

## 3. At the end of the task: one pull request

After X2 (the learning helper reads `FEEDBACK.md` beside the gate log), or when the run is stopped for good:

1. Read `FEEDBACK.md` once more against §1, and fill its "Overall" section.
2. Ask the builder one line: "May I send this run's lessons about the agent (no names, no customer data) to the agent's repo (wiom-tech/wiom-builder-documents)? Reply **OK** or **no**." Link the file. Nothing is sent before their OK; a no is logged `FEEDBACK PR — not sent: "<words>"`.
3. On their OK, in `<run>/_operator/scratch/feedback-repo/`:
   - Clone `wiom-tech/wiom-builder-documents` (`gh repo clone wiom-tech/wiom-builder-documents . -- --depth 1`). Without write access to it, `gh repo fork wiom-tech/wiom-builder-documents --clone` instead.
   - `git switch -c feedback/<run-id>`; copy `FEEDBACK.md` to `Solution to Design V2.0/feedback/<run-id>.md`; commit only that file; `git push -u origin feedback/<run-id>`.
   - `gh pr create --repo wiom-tech/wiom-builder-documents --base main --head <owner>:feedback/<run-id> --title "Feedback: <run-id>" --body "<two plain lines: what the run was, the most useful suggested change>"`.
   - Log `FEEDBACK PR <url>`.
4. `<run-id>` is the run's slug and start date (`pause-plan-20261207`). One pull request per task: a later update for the same task is pushed to the same branch.
5. No `gh`, no network or no access: say so in one line, keep the file, and log `FEEDBACK PR — not sent: <why>`.

This push is the one exception to R11, and it carries only `Solution to Design V2.0/feedback/<run-id>.md`.
