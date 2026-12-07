---
name: linear-router
description: Says where and how the PRD agent posts to Linear and reads replies (issue, statuses, which post goes where). Use for every Linear action in a PRD run, so the Linear rules can change in this one file.
---

# Linear router

Placeholder, 7 Dec 2026. Dhruv will supply the posting rules; until then the defaults below apply. The agent uses only this skill for Linear: it never calls the Linear tool directly with its own choices of team, status or format.

## What the agent asks this skill to do

| Action | When | Default until the rules arrive |
| --- | --- | --- |
| Read the team list | Access check | List teams. Ok if it answers. |
| Create the issue | Gate 1 page ready | One issue per run, in the team the owner named (ask in the problem chat; it does not count against the question limits). Title: "<Idea name>". Status: PRD. Assignee: the problem owner. |
| Post the Gate 1 page | Same time | Gate 1 page as the issue description. |
| Post the OS question | After the map, if the option needs an OS change | A comment that tags the OS owner, with the cases from the map. |
| Read replies | Each time the agent resumes | Read all comments since the last one the ledger records. Record each answer as a decision (D) with the comment link. |
| Post the PRD for Gate 2 | Handoff checks done | Attach `prd.md` and `map.md`; post the Gate 2 note as a comment tagging the owner. Status stays PRD. |
| Hand off | Owner says yes at Gate 2 | Status: Todo. A comment that names the engineering and design agents' inputs (the PRD; the design brief section). |
| Stop | Not worth doing, or blocked on the OS owner | A comment with the reason; status as the rules say (default: Canceled for not worth doing, PRD for blocked). |

Every comment is plain English, short, and says what the reader must do.

## When Linear cannot be reached (offline mode)

If the access check finds no Linear, or a person running a test asks for it, use a `linear/` folder in the run folder as the issue: write each post as a numbered file (`01-gate-1.md`, `02-...`), and read replies from files named `NN-reply-<who>.md`. Say in the ledger that the run is in offline mode. Never mix the two in one run.
