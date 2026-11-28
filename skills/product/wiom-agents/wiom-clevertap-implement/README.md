# wiom-clevertap-implement

A Claude Code skill: the **CleverTap implementor agent**. A developer runs it on their feature
branch just before handing the build to Product for UAT. It reads the ticket's PRD and the
PM's answers, the Figma designs and the branch's code changes, decides which CleverTap events
and properties the feature needs, adds them on the same branch with unit tests, and writes
the CleverTap section of the PR.

Product writes no separate CleverTap requirements, and nobody has to remember to instrument.

## Where it fits

| Stage | Who | What happens |
|---|---|---|
| PRD | Product | PRD attached to the Linear / GitHub ticket. Any analytics clause ("no new event", "mark X") is part of it. Answers in the ticket thread count |
| Build | Developer | Builds the feature on `feature/<TICKET-ID>-…` |
| **Before UAT** | Developer runs **this agent** | Ticket from the branch name → latest PRD + comments → Figma → branch diff → derived spec → code + tests on the same branch → spec check → PR section |
| Review | Developer | Reviews the agent's commit, merges it into the feature PR |
| UAT | Product | Checks the events listed in the PR section in the CleverTap **Test** project |
| Live | Product | The PM skill's audit (schema export → reconcile + grade) |

If the PM already wrote a spec with `wiom-clevertap-instrumentation`
(`analytics/specs/<feature>/ct_spec.csv`), the agent implements that instead (spec mode).

## What it never does

- Adds an event a PRD clause forbids. It suggests it in the PR instead.
- Renames, removes or moves an existing event.
- Instruments outside the branch's changes.
- Blocks UAT: disagreements take the safe default and are listed under "Needs the PM".
- Merges, or pushes without the developer asking.

## What it asks the developer

Only when it can't find something itself:
- the ticket link, if the branch name has no ticket id
- the PRD, if the ticket's can't be read
- Figma access, if a link exists but the Figma tool isn't connected; or the Figma link, if
  none is anywhere ("no design change" is a valid answer)

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Derive mode (D0–D8) and spec mode (I0–I7) |
| `derive.md` | Reading the ticket, the PRD's analytics clauses, moments → spec rows; worked example |
| `naming_playbook.md` | Reuse-first decision order and naming (shared with the PM skill) |
| `implement.md` | Per-app code recipes (CSP detailed; Technician, Customer) |
| `spec_contract.md` | Spec location and columns (`Spec ID`, `Source`, `Status`, `Check`, `Evidence`) |
| `pr_template.md` | The CleverTap section of the feature PR |
| `rules.md`, `app_profiles.md`, `verify.md` | Shared with the PM skill |
| `scripts/ct_diff_scope.js` | What the branch adds or changes: screens, routes, actions, API calls, analytics lines. `--gate` for advisory CI |
| `scripts/ct_spec_check.js` | Spec vs code, and code vs base branch. Exit 1 on missing, partial, unplanned or removed |
| `scripts/ct_catalog.js`, `ct_lint_spec.js`, `ct_logcat_check.js` | Shared with the PM skill |

## Install in an app repo

Copy the folder into the repo's `.claude/skills/wiom-clevertap-implement/`, and add to the
repo's `CLAUDE.md`:

> Before a feature branch goes to Product for UAT, run the `wiom-clevertap-implement` skill on
> it.

Optional advisory CI step, which flags a branch that adds screens or API calls with no
CleverTap change and no spec:

```
node .claude/skills/wiom-clevertap-implement/scripts/ct_diff_scope.js --repo . --base origin/development --gate
```

Needs Node.js, the Linear MCP connector (or `gh` for GitHub issues), and the Figma Dev Mode MCP
server for designs. A JDK and Gradle are needed only to run the generated tests locally.
