---
name: linear-router
description: Says where and how the PRD agent posts to Linear and reads replies (team, issue, statuses, which file goes where) for Gate 1 and Gate 2. Use when the PRD agent needs to post to Linear or read replies there.
---

# Linear router

Rules agreed with Dhruv Mathur, 7 Dec 2026. Edit this file to change how the PRD agent uses Linear. The agent uses only this skill for Linear: it never calls the Linear tool with its own choice of team, status, label or format.

## Team

The issue goes in one of three teams: **Stay**, **Grow** or **Platform**. In the problem chat, ask the owner which one, and suggest one based on the problem, with a one-line reason. This question does not count against the question limits. Never use another team.

## Gate 1 (status PRD)

| Step | What to do |
| --- | --- |
| 1. Check for a duplicate | Search the team for an open issue on the same idea. If one exists, use it; do not create a second. |
| 2. Create the issue | Title: `Area: what changes, in user words` (for example "Booking: customer who misses an install call is asked to call back"). Status: PRD. Assignee: the problem owner. Labels: `Feature`, `ADLC`. No other labels. |
| 3. Description | Only three parts: the problem statement (two or three lines), the measure of success, and "To review: the attached Gate 1 page" with the file name. |
| 4. Attach the Gate 1 page | Upload `gate-1.md` as a file attachment named `Gate 1 page v<n>`. Never paste the page into the description. |
| 5. Comment | Tag each Gate 1 judge, and the OS owner if an OS change is needed, with the decisions asked and a pointer to the attachment. |

Then:
- **A question on the issue:** reply in that comment's thread, tagging the person who asked.
- **"Change and come back":** attach the new version as `Gate 1 page v<n+1>`, and comment to the judges with what changed. Keep the old attachment. Status stays PRD.
- **No answer after two working days:** one comment tagging only the people who have not answered, repeating the decision asked. Once per person per question.
- **After the map, if the option needs an OS change:** a comment tagging the OS owner, with the cases from the map and a request for the exact rule text.
- **Not worth doing:** status Canceled, with a comment giving the reason.
- **Blocked on the OS owner:** status stays PRD, with a comment saying what the agent is waiting on and from whom.

## Gate 2 (status Todo)

| Step | What to do |
| --- | --- |
| 1. Attach | Upload `prd.md` as `PRD` and `map.md` as `Code map`. |
| 2. Comment | The Gate 2 note (`formats/gate-2-note.md`), tagging the owner. Status stays PRD. |
| 3. Owner says yes | Move the status to Todo. Then one comment: "The PRD is ready for engineering and design." Nothing else: no labels, no other changes. |
| 4. Owner says no | Status stays PRD. The agent fixes the PRD, attaches the new version as `PRD v<n>`, and comments with what changed. |

## Reading replies

Each time the agent resumes, read every comment since the ledger's "Last Linear item read". Copy each into the run folder's `linear/` as `NN-reply-<who>.md`, record each answer as a decision (D) with the comment link, and update the ledger line.

## Every post

Save a copy of every post and attachment in the run folder's `linear/` as `NN-<what>.md`, so sub-agents can read the issue without Linear access. Every comment is plain English, short, and says what the reader must do.

**If an action fails** (no such team, status, label or user; Linear down): try once more, then stop and tell the owner what failed. Never post to another team or status than these rules say.

## When Linear cannot be reached (offline mode)

Only when a person running a test asks for it: use the `linear/` folder in the run folder as the issue. Write each post as a numbered file (`01-gate-1.md`, `02-...`), and read replies from files named `NN-reply-<who>.md`, with no Linear calls. Say in the ledger that the run is in offline mode. Never mix the two in one run.
