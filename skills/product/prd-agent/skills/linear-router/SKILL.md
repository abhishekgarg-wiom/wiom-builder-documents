---
name: linear-router
description: Says where and how the PRD agent posts to Linear and reads replies (issue, statuses, which post goes where). Use when the PRD agent needs to post to Linear or read replies there.
---

# Linear router

Placeholder, 7 Dec 2026. Dhruv will supply the posting rules; until then the defaults below apply. The agent uses only this skill for Linear: it never calls the Linear tool directly with its own choices of team, status or format.

## What the agent asks this skill to do

| Action | When | Default until the rules arrive |
| --- | --- | --- |
| Read the team list | Access check | List teams. Ok if it answers. |
| Create the issue | Gate 1 page ready | One issue per run, in the team the owner named (ask in the problem chat; it does not count against the question limits). Title: "<Idea name>". Status: PRD. Assignee: the problem owner. |
| Post the Gate 1 page | Same time | Gate 1 page as the issue description; a comment tagging each Gate 1 judge (and the OS owner if an OS change is needed) with the decisions asked. |
| Reply on the issue | A judge, OS owner or the owner asks a question there | A reply in that comment's thread, tagging the person who asked. Short; says what changed, if anything. |
| Post a new version of the Gate 1 page | Judges asked for changes; the new version passed A and B's recheck | Replace the issue description with the new page, headed "Version <n>". A comment tagging the judges (and the OS owner if it changed what they answered) that lists what changed. Save the old version in `linear/` first. |
| Remind | Someone tagged has not answered after two working days | One comment tagging only them, repeating the decision asked. Once per person per question. |
| Post the OS question | After the map, if the option needs an OS change | A comment that tags the OS owner, with the cases from the map. |
| Read replies | Each time the agent resumes | Read all comments since the ledger's "Last Linear item read". Copy each into the run folder's `linear/` as `NN-reply-<who>.md`, record each answer as a decision (D) with the comment link, and update the ledger line. |
| Post the PRD for Gate 2 | Handoff checks done | Attach `prd.md` and `map.md`; post the Gate 2 note as a comment tagging the owner. Status stays PRD. |
| Hand off | Owner says yes at Gate 2 | Status: Todo. A comment that names the engineering and design agents' inputs (the PRD; the design brief section). |
| Stop | Not worth doing, or blocked on the OS owner | A comment with the reason; status as the rules say (default: Canceled for not worth doing, PRD for blocked). |

Every post is also saved in the run folder's `linear/` as `NN-<what>.md`, so sub-agents can read the issue without Linear access. Every comment is plain English, short, and says what the reader must do.

**If an action fails** (no such team, status or user; Linear down): try once more, then stop and tell the owner what failed. Never post to a different team or status than the rules say.

## When Linear cannot be reached (offline mode)

Only when a person running a test asks for it: use the `linear/` folder in the run folder as the issue: write each post as a numbered file (`01-gate-1.md`, `02-...`), and read replies from files named `NN-reply-<who>.md`, with no Linear calls. Say in the ledger that the run is in offline mode. Never mix the two in one run.
