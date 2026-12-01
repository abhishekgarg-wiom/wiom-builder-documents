---
name: post-to-linear
description: The only way the Guide writes to Linear. Makes one of the posts or comments the contract allows, creating the issue at the first post, and never posts the same thing twice. Use when a Guide step needs a Gate 1 post, a Gate 2 post, a small-path post, or a Linear comment to the owner or a gate.
---

# Post to Linear

Contract 4. No other skill, step or tool call writes to Linear. Reading issues and comments is allowed anywhere; creating, posting, commenting, editing or attaching happens only here.

## 1. The allowed posts

Refuse anything not in this table. A refusal is not a reason to post something else: end `Next: blocked: post not allowed: <what was asked>`.

| Kind | When | Content | Issue | Who it is for |
| --- | --- | --- | --- | --- |
| `gate-1` | Full path, no Linear issue yet, concept passed its fix loops or got verdict `stop` (`guide:reviewed`), and no open `guess` For `owner` on a core product choice (contract 7) | Concept + Reviewer review + OS review of the same version; the Reviewer verdict (with the owner's view if `stop`); carried open items, Medium and Low owner findings included | Creates the issue (see 3) | Reviewers group: go, rework once, stop; product leader breaks ties |
| `gate-2` | PRD passes `--final` (`guide:reviewed`) | PRD + design brief (same N) + latest code facts + the engineering questions list | Existing | Problem owner approves; then engineering and design |
| `small-path` | Change request has zero blocking findings, verdict `small-ok`, passes `--final` | Change request + code facts + Reviewer review + OS review; @-mentions the code owner | Creates the issue | Receiving team's code owner: signs off, changes asked, switch to full, stop |
| `owner-questions` | After the issue exists: questions to the owner, product choices only | The grouped questions, plain words, options and what each means | Existing (comment) | Problem owner |
| `re-submission` | A new concept after Gate 1 rework, added scope, or a switch to full on an existing issue; a revised change request after changes asked; a PRD after Gate 2 changes asked | The new version + its reviews; what changed, by finding or ask | Existing (comment) | The same gate |
| `ask-gate` | Gate intake found `unclear`, a missing answer, or a tie | The exact question to the gate, naming the open items or people | Existing (comment) | The gate, product leader or code owner |
| `reply` | A short answer to an owner comment, or the gate outcome in plain words after gate intake | One to three sentences; no files | Existing (comment) | Problem owner |

Owner questions before the issue exists go in chat, never to Linear.

## 2. Before posting: never twice

1. Read the run state's `Linear posts:` line. Each entry is `<kind> <document>-v<N> <YYYY-MM-DD>`, e.g. `gate-1 concept-v2 2026-11-28`.
2. If an entry with the same kind and the same document version exists, do not post. `owner-questions`, `ask-gate` and `reply` count as the same when the same open item IDs were already asked and nothing new came since.
3. If `Linear issue:` is set, also read the issue's comments and look for this post (the run state may have missed it if a run failed after posting). If found, record it in the run state and do not post again.
4. `gate-1`, `gate-2` and `small-path` happen once each per issue. A later Gate 1 or Gate 2 round is a `re-submission`.
5. Check the content: each file named in the table exists, matches the version, and passed its check (`--final` where the table says so). If not, `Next: blocked: <file> not ready for <kind>`.

## 3. Creating the issue

1. Only for `gate-1` or `small-path`, and only when the run state says `Linear issue: none`. Before creating, search Linear for an issue with the same idea title made by this workflow; if one exists, use it and record it.
2. Team: the Linear team named in the agent's Revora setup (contract 15). If none is set: `Next: blocked: no Linear team set for posts`.
3. Title: the idea title. Description: a few lines in plain words (the problem, the chosen option, what the gate must decide), then a collapsible `Agent notes` section listing the attached files.
4. Write the issue ID into `Linear issue:` right away.
5. After a switch to the full path, the issue already exists: the concept goes to Gate 1 as a `re-submission` comment on it (contract 4).

## 4. Writing the post

- Plain words (`writing-rules.md`). Lead with what the reader must do and by when they can see it.
- Attach exactly the files the table names for this kind, nothing more. No file attachments outside these posts.
- Gate posts list each open item put to the gate (ID, item, For) and each open Critical or High finding, and ask for an answer to each: `accepted as open` or a decision, from the person its For names.
- The `small-path` post @-mentions the code owner from the change request's `**Code owner:**` line. If none was found (contract 4: `CODEOWNERS`, else the team of the most frequent recent committers to the touched paths), the post asks the reviewers group to name one.
- **OS owner at Gate 1** (contract 4): for every core `CANNOT DETERMINE` or kept conflict (option B) in the OS review, the `gate-1` post or Gate 1 `re-submission` names the OS owner (by role from the OS file, or asks the reviewers group to name one) and asks the OS question.
- Questions to the owner: one product choice each, with options. Never a technical question.

## 5. After posting

1. Add the entry to `Linear posts:`. Set `Waiting on:` (`gate — <gate>` or `owner — <skill>: <OI IDs>`) and Stage (`gate-1`, `gate-2` or `sign-off` for the three posts; unchanged for comments).
2. Write and check the run state.
3. The run state ends `Next: wait`. Tell the owner (chat before Gate 1) what was posted where.

If Linear cannot be reached: post nothing, change nothing else in the run state, and end it `Next: blocked: Linear unavailable`.
