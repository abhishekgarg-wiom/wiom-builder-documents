# CLAUDE.md

For explicitly selected `wiom-v1/agency-design-pilot/`, follow its selected conceptual or implementation AGENT.md under `wiom-v1/AGENTS.md`; do not route the comparison through legacy orchestration.

For explicitly selected Stage 2 conceptual solution, follow `wiom-v1/AGENTS.md` and `wiom-v1/conceptual-solution/AGENT.md`, starting from the approved problem brief.

For the explicitly selected problem-definition mode, read `wiom-v1/AGENTS.md` and `wiom-v1/problem-definition/AGENT.md`; do not route it through legacy interviews or accepted-problem execution.

If the user selects the parallel `wiom-v1/` workflow, use `wiom-v1/AGENTS.md` as the process contract. Otherwise, for existing V1 missions, start with `skills/wiom-mission/SKILL.md` and `v1/WORKFLOW.md`. The root `AGENTS.md` defines V1 routing. Legacy counts and paths below describe earlier packaging; inspect the filesystem. V1 changes are maintained in `v1/MAINTENANCE.md`.


This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A library of Claude Code **skills and agents**, not an application. There is no build, no test suite and no runtime — the deliverables are Markdown files that Claude loads, plus the shell script that packages them. "Does it work" means "does Claude find it and follow it", so the only real verification is running a skill and reading what an agent does with it.

The one exception is `serve/`: a small Node server on Railway that publishes selected files to AI agents behind a secret URL. **`serve/publish.txt` decides what is public.** Preview any change with `node serve/server.js --list`. Merging to `main` redeploys it, and `_archive/` must stay excluded. See `serve/README.md`.

## Commands

```bash
./scripts/build-plugin.sh    # regenerate plugin/ — run after adding or removing any skill
```

It prints `validate: N skills, 0 broken, 0 dangling` and **exits 1** on a dangling symlink, a missing `SKILL.md`, broken frontmatter, or a mismatch between a skill's directory name and its frontmatter `name:`. That validation pass is the closest thing here to a test suite.

`main` is protected. Everything goes through a PR: `git checkout -b <branch>` → commit → `git push -u origin <branch>` → `gh pr create --base main`.

## The layout problem, and the symlink trick

Claude Code scans plugin skills as `skills/*/SKILL.md` — **one level, not recursive**. This repo deliberately nests skills by category (`skills/code-generation/app-skills/…`), so those two facts are in direct conflict.

`plugin/skills/` resolves it: it is a **generated flat tree of relative symlinks**, one per skill, built by `build-plugin.sh` and committed (git preserves symlinks, so they survive clone and install). Never hand-edit anything under `plugin/` — it is wiped and rebuilt. The script refuses to run if `plugin/agents` is a real directory rather than a symlink, on the assumption that someone has put sources inside the generated tree.

A skill's identity is its frontmatter `name:`, not its directory. The build links by the declared name and fails on a mismatch, so the two must agree.

## Not every skill ships

81 `SKILL.md` files exist; 49 reach users through the plugin.

| Root | Skills | How it reaches users |
|---|---|---|
| `code-generation/app-skills/` | 33 | `wiom-android` plugin |
| `code-generation/wiom-design-system/` | 17 | `wiom-android` plugin |
| `code-generation/Backend Skills/` | 30 | **Nothing** — manual copy only |
| `product/` | 1 | Symlink into `~/.claude/skills/` |

`INCLUDE_ROOTS` in the build script is `("code-generation/app-skills" "design")`. The exclusion is deliberate — the comment explains that backend and product skills "would only add token cost to every Android session" — but note the cost is smaller than it sounds: only `name` and `description` preload, and the body loads on demand.

**`Backend Skills` has a space in its directory name.** Quote your paths — an unquoted `for f in $(find skills …)` splits it in two and silently skips all 30. They are also outside `INCLUDE_ROOTS`, so they currently ship nowhere.

## Two distribution paths, and when each applies

**Plugin** (`/plugin marketplace add wiom-tech/wiom-builder-documents` then `/plugin install wiom-android@wiom`) — worth the machinery for a library of skills.

**Symlink** — one command, works from any directory, and `git pull` updates it in place:

```bash
ln -s ~/Claude/wiom-builder-documents/skills/product/charter-creation ~/.claude/skills/charter-creation
```

Symlinked skills are officially supported: Claude Code follows the link and reads `SKILL.md` from the target. Prefer this for a single skill; a build script and a generated tree are not worth it for one.

**Project-level `.claude/skills/` is not an option here.** It loads only from the directory Claude was started in and its parents, and the people using these skills work in their own repos.

## Writing a skill

Required frontmatter is `name` and `description` — all 81 skills carry both. `version` appears only on backend skills and nothing reads it.

The `description` decides whether Claude loads the skill at all, so write it as **"\<what it does\>. Use when \<trigger\>."** and pack it with literal trigger words — most descriptions here end with a `Trigger on:` list of identifiers and phrases. **Never summarise a skill's workflow in its description:** an agent that can read the steps in the description will follow those instead of opening the file.

Keep `SKILL.md` under 500 lines and push detail into sibling files linked **one level deep** from it — nested references get partially read. Any reference file over 100 lines needs a table of contents at the top, because an agent previewing it with a partial read otherwise cannot see its scope.

## Vendored Figma skills

The 12 `figma-*` skills are byte-identical copies of upstream, pinned to commit `22b2c566d98880ebdb5a8e48eb2c66c596a6d990`. **Do not hand-edit anything under `figma-*/`** — re-vendor instead. `FIGMA_SKILLS.md` records the pin.

## Agents

The plugin ships the design-lane agents from `Wiom Design Builder V.0/agents/`. The two build-side agents (`figma-analyst`, `ui-builder`) were removed on Sep 30 2026 when development material left the design folder.

For new agents, fields in use are `name`, `description`, `tools` — no `model`. Read-only is enforced by omitting `Edit`/`Write` from `tools`, not by asking.

## charter-creation

The one product skill, and the only one with a test harness. `skills/product/charter-creation/` runs a 61-question interview that produces a problem charter; its 64 checks in `checks.md` are a machine-gradeable rubric.

Two conventions worth knowing before editing it:

- **`LEARNINGS.md` records why the skill is the way it is.** Every change adds a row with its evidence. Read it before re-litigating a decision — several were made from test findings, not preference.
- **`tests/personas/` is a regression suite.** Three builder personas driven by agents, plus four refusal probes. Re-run them after any edit; a change that breaks a previously-passing persona gets reverted or reworked. `tests/runs/` is gitignored.

Two things learned the hard way, in `LEARNINGS.md` and worth repeating: read a test run only once it reports complete (a transcript still being appended to reads as full of gaps), and never edit the skill while a run is in flight, or the run tests the old files.

## Context that shapes the product skills

`builder-project-docs/project_context/` holds the Builder Mode programme documents. They are the source for what a charter must carry — the zone field and "who this lands on" exist because the programme expects them. Read these before changing anything in `skills/product/`.

`context/` holds the grounding set an agent reads before reasoning about Wiom, in five tiers (owner ruling, 2026-10-13): `00-global-context/` and `01-solution-context/` are decisions and standards, followed and challenged only on a strategic change; `02-os-context/` holds the system governance rules (OS specifications) for CSPs and customers, followed and challenged only if incoherent or in conflict with operational reality, with any change needing the owner's approval; `03-interdependence-context/` is work in progress; `04-workflow-context/` is how the major customer–CSP workflows run in code today, open to change within the tiers above (load-on-demand, pinned to commit SHAs). Files in 02–04 were compiled by agents: flag any error, unclear prose or divergence from code or known information for review. `context/context-index.md` is the entry point — it carries the tier rules, the routing table, the load order and the precedence ladder.

`context/organisation/` adds the shared V1/V2/V3 synthesis (`WIOM_ORG_CONTEXT.md`), its
`SOURCES_AND_DECISIONS.md` register and `GETTING_STARTED_CHECKLIST.md`. It routes to the
authoritative sources; it does not promote working drafts into approved policy.

**Refer to those files by filename, never by number alone.** They have been renumbered before and will be again; a number in a note like this one goes stale silently. Before relying on any filename written here, check the directory — and when files are renamed, renumbered or added, update this section and `context/context-index.md` in the same change.

`skills/{analytics,product,testing}/blank_skills.md` and `agents/blank_agents.md` are empty scaffolding.

Internal use only. `skills/code-generation/wiom-design-system/NOTICE.md` requires written authorization to distribute the design system outside Wiom; `builder-project-docs/README.md` says the same of the Builder Mode material.
