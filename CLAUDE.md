# CLAUDE.md

For explicitly selected `wiom-v1/agency-design-pilot/`, follow its selected conceptual or implementation AGENT.md under `wiom-v1/AGENTS.md`; do not route the comparison through legacy orchestration.

For explicitly selected Stage 2 conceptual solution, follow `wiom-v1/AGENTS.md` and `wiom-v1/conceptual-solution/AGENT.md`, starting from the approved problem brief.

For the explicitly selected problem-definition mode, read `wiom-v1/AGENTS.md` and `wiom-v1/problem-definition/AGENT.md`; do not route it through legacy interviews or accepted-problem execution.

If the user selects the parallel `wiom-v1/` workflow, use `wiom-v1/AGENTS.md` as the process contract. Otherwise, for existing V1 missions, start with `skills/wiom-mission/SKILL.md` and `v1/WORKFLOW.md`. The root `AGENTS.md` defines V1 routing. Legacy counts and paths below describe earlier packaging; inspect the filesystem. V1 changes are maintained in `v1/MAINTENANCE.md`.


This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A library of Claude Code **skills, agents and agent operating contracts**, not an application. The deliverables are Markdown files that Claude loads, plus a few small helpers: the plugin build script and two Python mission helpers (`wiom-v1/run.py`, `v1/scripts/wiom.py`). Their checks prove structure, links and source fingerprints only. "Does it work" still means "does Claude find it and follow it", so the real verification is running an agent and reading what it does.

Three generations of process sit side by side, and none replaces the others silently:

| Home | Entry point | Use when |
|---|---|---|
| `wiom-v1/` | `wiom-v1/AGENTS.md` (single process contract), stage mandates in `wiom-v1/problem-definition/` and `wiom-v1/conceptual-solution/` | The user explicitly selects it |
| `v1/` | `skills/wiom-mission/SKILL.md` → `v1/WORKFLOW.md` | Existing V1 missions; the default otherwise |
| `Wiom Design Builder V.0/` | Its own contract | Only on an explicit V.0 request |

Each `wiom-v1` stage has a `builder.json` manifest: its `instructions`, attached `documents` and `read.exclude` prefixes. `./` and `../` paths resolve from the manifest's directory and all other paths from the repo root. **When you add an `_archive/`, `_maintainer/` or evaluator directory, add it to both manifests' exclusions**; `test_builder_manifests.py` fails if you miss one.

The one exception is `serve/`: a small Node server on Railway that publishes selected files to AI agents behind a secret URL. **`serve/publish.txt` decides what is public.** Preview any change with `node serve/server.js --list`. Merging to `main` redeploys it, and `_archive/` must stay excluded. See `serve/README.md`.

## Commands

```bash
./scripts/build-plugin.sh    # regenerate plugin/ — run after adding or removing any skill
```

It prints `validate: N skills, 0 broken, 0 dangling` and **exits 1** on a dangling symlink, a missing `SKILL.md`, broken frontmatter, or a mismatch between a skill's directory name and its frontmatter `name:`.

```bash
python3 wiom-v1/run.py check                                              # links, required files, source drift (CI)
python3 -m unittest discover -s wiom-v1/evaluations -p 'test_*.py' -v     # wiom-v1 tests (CI)
python3 -m unittest discover -s wiom-v1/evaluations -p 'test_builder_manifests.py' -v   # one test file
python3 v1/scripts/wiom.py doctor                                         # v1 sources, skill links, frontmatter
python3 -m unittest discover -s v1/tests -v && node v1/tests/test_starter.js
```

CI (`.github/workflows/parallel-v1.yml`) runs the first two on every PR. `run.py check` fails when a fingerprinted source (`wiom-v1/sources.json`) changes. Review the diff first, then run `python3 wiom-v1/run.py refresh-sources` and commit the updated manifest. Refreshing does not approve the doctrine change. For behavioural changes to `wiom-v1/`, also run `wiom-v1/evaluations/AGENCY_PROBES.md` and attach what you observed to the PR.

`main` is protected. Everything goes through a PR: `git checkout -b <branch>` → commit → `git push -u origin <branch>` → `gh pr create --base main`.

## The layout problem, and the symlink trick

Claude Code scans plugin skills as `skills/*/SKILL.md` — **one level, not recursive**. This repo deliberately nests skills by category (`skills/code-generation/app-skills/…`), so those two facts are in direct conflict.

`plugin/skills/` resolves it: it is a **generated flat tree of relative symlinks**, one per skill, built by `build-plugin.sh` and committed (git preserves symlinks, so they survive clone and install). Never hand-edit anything under `plugin/` — it is wiped and rebuilt. The script refuses to run if `plugin/agents` is a real directory rather than a symlink, on the assumption that someone has put sources inside the generated tree.

A skill's identity is its frontmatter `name:`, not its directory. The build links by the declared name and fails on a mismatch, so the two must agree.

## Not every skill ships

Only skills under `INCLUDE_ROOTS` in `scripts/build-plugin.sh` ship in the `wiom-android` plugin: currently `skills/code-generation/app-skills`, `skills/code-generation/wiom-design-system` and `skills/wiom-mission`. Read the array rather than trusting this list, and use the build's `validate:` line for the current count. The marketplace (`.claude-plugin/marketplace.json`) also lists a second plugin, `analytics`, which is the `analytics/commands/` slash commands.

| Root | How it reaches users |
|---|---|
| `skills/code-generation/app-skills/`, `skills/code-generation/wiom-design-system/` | `wiom-android` plugin |
| `skills/wiom-mission/` | Plugin, plus repo-local `.claude/skills` and `.agents/skills` symlinks |
| `skills/code-generation/Backend Skills/` | **Nothing**: manual copy only |
| `skills/product/` (`define-objective`, `workflow-context`, `wiom-agents/*`) | Symlink into `~/.claude/skills/` |

The exclusion is deliberate. The script's comment says backend and product skills "would only add token cost to every Android session". The cost is smaller than it sounds, though: only `name` and `description` preload, and the body loads on demand.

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

Required frontmatter is `name` and `description`. `version` appears only on backend skills and nothing reads it.

The `description` decides whether Claude loads the skill at all, so write it as **"\<what it does\>. Use when \<trigger\>."** and pack it with literal trigger words — most descriptions here end with a `Trigger on:` list of identifiers and phrases. **Never summarise a skill's workflow in its description:** an agent that can read the steps in the description will follow those instead of opening the file.

Keep `SKILL.md` under 500 lines and push detail into sibling files linked **one level deep** from it — nested references get partially read. Any reference file over 100 lines needs a table of contents at the top, because an agent previewing it with a partial read otherwise cannot see its scope.

## Vendored Figma skills

The 12 `figma-*` skills are byte-identical copies of upstream, pinned to commit `22b2c566d98880ebdb5a8e48eb2c66c596a6d990`. **Do not hand-edit anything under `figma-*/`** — re-vendor instead. `FIGMA_SKILLS.md` records the pin.

## Agents

The plugin ships the design-lane agents from `Wiom Design Builder V.0/agents/`. The two build-side agents (`figma-analyst`, `ui-builder`) were removed on Sep 30 2026 when development material left the design folder.

For new agents, fields in use are `name`, `description`, `tools` — no `model`. Read-only is enforced by omitting `Edit`/`Write` from `tools`, not by asking.

## Private mission data

`missions/` is gitignored everywhere. Under `wiom-v1/missions/`, only `README.md` and `templates/` are tracked. Briefs and user evidence go in ignored `missions/<case>/` and are never committed by default. A force-add (`git add -f`) or copying the files elsewhere bypasses the ignore, so check the staged diff before committing.

## Agent test runs

`charter-creation` is archived (`skills/product/_archive/`), but its lessons still apply to any agent run under test. Read a run only once it reports complete, because a transcript that is still being written looks full of gaps. Never edit an agent's files while a run is in flight, or the run tests the old files.

## Context that shapes the product skills

`builder-project-docs/project_context/` holds the Builder Mode programme documents. They are the source for what a charter must carry — the zone field and "who this lands on" exist because the programme expects them. Read these before changing anything in `skills/product/`.

`context/` holds the grounding set an agent reads before reasoning about Wiom, in five tiers (owner ruling, 2026-10-13): `00-global-context/` and `01-solution-context/` are decisions and standards, followed and challenged only on a strategic change; `02-os-context/` holds the system governance rules (OS specifications) for CSPs and customers, followed and challenged only if incoherent or in conflict with operational reality, with any change needing the owner's approval; `03-interdependence-context/` is work in progress; `04-workflow-context/` is how the major customer–CSP workflows run in code today, open to change within the tiers above (load-on-demand, pinned to commit SHAs). Files in 02–04 were compiled by agents: flag any error, unclear prose or divergence from code or known information for review. `context/context-index.md` is the entry point — it carries the tier rules, the routing table, the load order and the precedence ladder.

`context/organisation/` adds the shared V1/V2/V3 synthesis (`WIOM_ORG_CONTEXT.md`), its
`SOURCES_AND_DECISIONS.md` register and `GETTING_STARTED_CHECKLIST.md`. It routes to the
authoritative sources; it does not promote working drafts into approved policy.

**Refer to those files by filename, never by number alone.** They have been renumbered before and will be again; a number in a note like this one goes stale silently. Before relying on any filename written here, check the directory — and when files are renamed, renumbered or added, update this section and `context/context-index.md` in the same change.

`skills/{analytics,product,testing}/blank_skills.md` and `agents/blank_agents.md` are empty scaffolding.

Internal use only. `skills/code-generation/wiom-design-system/NOTICE.md` requires written authorization to distribute the design system outside Wiom; `builder-project-docs/README.md` says the same of the Builder Mode material.
