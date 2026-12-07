# The PRD changes, or the PRD is wrong
> **In plain words** · What to do when the PRD changes during a run, or turns out to be wrong.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the Solution to Design procedure (`01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`), §11, moved here. Read it only when the router (§6) or a stretch tells you to. Section and rule numbers point into the core file.

- **A question for the PRD owner.** Any lane may find something only the PRD can settle: a rule missing, two rules in conflict, a rule the app cannot honour (code-truth evidence), a state with no exit. You record it as `PRD-<n>` (§6 ledger, owner = the PRD owner) and log `PRD QUESTION …`. You never answer it, never design around it as if answered, and never edit the PRD. Flows that do not depend on it go on (R2).
- **An answer.** Logged verbatim (`PRD ANSWER …`). An answer that changes a rule makes the trace, the workflow and everything after them STALE where touched (R5): S1 updates the trace, S4 amends the workflow, and the builder confirms the amendment (Gate W·V for the changed part only: the workflow, and the storyboard screens it touches, redrawn as a new storyboard version) before the lanes re-run.
- **A new PRD version.** Copy it into `source/` beside the old one (never over it), log `PRD CHANGED …`, and ask the builder once: "Switch the run to v<new>?" Their words are recorded. On a yes, S1 re-runs, the trace's diff drives a workflow amendment, and the stages it touches go STALE. The build of the old version stays on its own branch.
- **The workflow is wrong, not the PRD.** Back to solution-workflow-agent: a new workflow version, the critic, the page, the builder's yes, then STALE downstream.
