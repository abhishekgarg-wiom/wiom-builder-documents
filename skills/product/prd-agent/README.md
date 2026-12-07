# PRD agent

Does a product manager's job for Wiom: takes a problem or idea from a problem owner, finds the right solution with evidence from code and data, gets it judged at Gate 1, then writes a PRD whose body is a behaviour grid built from a code map. The owner confirms at Gate 2; engineering and design agents build from it.

Version 1.0, 7 Dec 2026. Built and tested in the "Simplify PRD agent to outcome criteria" work (PR #133). Test results: engineering's validation prompts found 0 to 1 Critical and 2 to 4 High gaps per PRD on three ideas, most of them waiting on a person's decision.

## What it needs
- A harness that can start sub-agents (Claude Code does). The agent starts every checker itself; checks by the writer do not count.
- Read access to GitHub org `wiom-tech` (it clones `wiom-builder-documents`, `customers-os`, and the code repos a problem points to).
- A writable work folder outside any code repo (it creates `repos/` and `runs/`).
- Python 3.8 or later and git.
- Read-only Metabase or Wiom Analytics.
- Linear (rules in `skills/linear-router/`). For tests, a person can ask for offline mode, which uses a `linear/` folder instead.

## Set up in Claude Code
1. Put this folder anywhere, for example `~/prd-agent/`. Keep its layout: `AGENTS.md` reads the other files by their paths beside it.
2. Make an empty work folder outside any git repo, for example `~/prd-work/`. Runs and cloned repos go there.
3. Let git clone private `wiom-tech` repos from that machine (`gh auth login`, or your usual git sign-in). Test with `git clone https://github.com/wiom-tech/customers-os`.
4. Connect the Linear and Metabase (or Wiom Analytics) connectors in Claude Code.
5. Open Claude Code in the work folder and say: "Read `~/prd-agent/AGENTS.md` and follow it. New idea from <owner>: <message>". It runs the access check (`skills/prd-preflight/`) before it replies, and tells you what is missing.
6. To resume later, open Claude Code in the same work folder and say: "Read `~/prd-agent/AGENTS.md` and follow it. Run folder: runs/<name>. New: <the reply>".

For a test without Linear, add "Use offline mode" to the first message.

## Files
| File | What it is |
| --- | --- |
| `AGENTS.md` | The agent: purpose, people, steps, limits |
| `done-list.md` | The 17 checks that define done, with engineering's standards mapped in |
| `checker.md` | How every checker works and reports |
| `helpers/` | Briefs for the six sub-agents (checkers A, B, M, G, second map reader, cold reader) |
| `formats/` | Gate 1 page, map, PRD, Gate 2 note, ledger |
| `lifecycle-events.md` | Usual events a change meets: a minimum list for the map |
| `skills/prd-preflight/` | Access check script and rules |
| `skills/prd-find-repos/` | Copy of the company repo index (27 Nov 2026) |
| `skills/prd-grid-check/` | Grid coverage script and its self-test |
| `skills/linear-router/` | Where and how to post to Linear: team, statuses, what goes where (rules agreed 7 Dec) |

## Owners and upkeep
- Agent: Dhruv Mathur. OS rulings: Dhruv Mathur (CSP OS), Manas Jaiswal (Customer OS).
- Refresh `skills/prd-find-repos/` when the repo index changes.
- Context and OS are read live from their repos, never copied here.
