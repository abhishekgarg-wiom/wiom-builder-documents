# Figma MCP Skills — Index

Verbatim copies of Figma's official MCP skills from
<https://github.com/figma/mcp-server-guide/tree/main/skills>.

| | |
|---|---|
| **Pinned upstream commit** | `22b2c566d98880ebdb5a8e48eb2c66c596a6d990` |
| **Upstream release** | Skills v2.2.91 (2026-08-06) |
| **Vendored on** | 2026-08-11 |
| **Contents** | 12 skills, 87 files, 1.6 MB |

All 87 files were verified byte-identical to upstream by git blob SHA. **Nothing was edited** — do
not hand-edit anything under `figma-*/`; re-vendor instead (see [Refreshing](#refreshing) below).

All 12 are symlinked into `.claude/skills/`, so all 12 are live and model-invocable as
`/figma-<name>`. Note `.gitignore` line 19 ignores `.claude/`, so those symlinks were staged with
`git add -f` — same as the pre-existing `android-*` symlinks.

The same text is also served live by the Figma MCP server:
`get_figma_skill(uri: "skill://figma/<name>/SKILL.md")`, index at `skill://index.json`. Prefer the
MCP copy when you specifically want the newest version; these files are the pinned, offline,
diffable copy. **Do not read them via WebFetch** — it returns a summary, not the text.

## Which skill gates which MCP tool

These are hard prerequisites stated by the skills themselves — not suggestions. Loading the skill
after the tool call is too late.

| Before calling this tool | Load this skill first |
|---|---|
| `get_design_context` | `figma-design-to-code` |
| `use_figma` | `figma-use` (**always**) + the domain skill below |
| `create_new_file` | `figma-create-new-file` |
| `generate_diagram` | `figma-generate-diagram` |

`figma-use` is additive, never substitutive: domain skills (`figma-generate-design`,
`figma-generate-library`, `figma-use-figjam`, `figma-use-slides`, `figma-use-motion`) load
*alongside* it.

Worth knowing: the Figma MCP server's own instruction block omits `figma-design-to-code` from its
skill list. The requirement is real regardless — see `figma-design-to-code/SKILL.md:13`.

Each skill also wants its own name passed in the tool's `skillNames` param. That is a
usage-logging parameter only and does not affect execution. Prefix with `resource:` when the skill
came from the MCP resource rather than these local files.

## What matters for this repo (Android / Kotlin / Compose)

| Task | Read |
|---|---|
| Implement a Figma design as Compose | `figma-design-to-code` |
| Push a Compose screen *into* Figma | `figma-use` **+** `figma-generate-design` |
| Build a design system in Figma from code | `figma-use` **+** `figma-generate-library` |
| Figma motion → Compose animation | `figma-implement-motion` |
| Author motion *in* Figma | `figma-use` **+** `figma-use-motion` |
| Architecture / sequence / ERD diagram | `figma-generate-diagram` |
| Map Figma components ↔ composables | See the Code Connect note below |

Activated but unlikely to fire here: `figma-use-figjam`, `figma-use-slides`, `figma-swiftui`,
`figma-code-connect`. `figma-swiftui` targets iOS, but its `references/design-to-code.md` is the
only worked example of a *native mobile* design→code path, so it is a useful analogue for Compose.

## Gotchas worth knowing before reading anything

- **Code Connect is platform-specific.** Kotlin/Compose uses `.kt` files with a `@FigmaConnect`
  annotation (`figma-generate-design/SKILL.md:74` lists every platform). The `figma-code-connect`
  skill teaches the TS/JS parserless template format (`.figma.ts` / `.figma.js`) — so it is **not**
  the authoring guide for this codebase. Its `figma.kotlin` helper only wraps a Kotlin code *string*
  inside a TS template; that is not the same thing as native Kotlin Code Connect. Any form of Code
  Connect needs a Figma Org/Enterprise plan.

- **Two skills genuinely contradict each other on parallelism.** `figma-use/SKILL.md:82` says
  "default to parallel fan-out for any multi-page work — reads and writes alike";
  `figma-generate-library/SKILL.md:138` rule 13 says "NEVER parallelize `use_figma` calls."
  Scope it: parallel fan-out for per-page reads/writes, strictly sequential for design-system
  builds, where state mutations race.

- **Assets: never hand-write or inline SVG from a design.** The asset URL works directly as a `src`
  for an immediate render but **expires in ~7 days** (`figma-design-to-code/SKILL.md:52`). For
  anything you commit, download the exact asset bytes.

- **`figma-use/references/plugin-api-standalone.d.ts` is 452 KB** — 28% of everything vendored here,
  and the definitive Plugin API surface. **Grep it; never read it whole.** Start from
  `plugin-api-standalone.index.md`, which maps every type, method, and property.

## Refreshing

```bash
git clone --depth 1 https://github.com/figma/mcp-server-guide.git /tmp/msg
rm -rf docs/skills/figma-*                       # symlinks in .claude/skills/ survive this
cp -R /tmp/msg/skills/figma-* docs/skills/
git -C /tmp/msg rev-parse HEAD                   # update the pinned SHA in the table above
```

Then `git diff --stat docs/skills/` to see exactly what upstream changed. For reference, between
v2.2.87 (first vendored 2026-07-31) and v2.2.91, 9 of 87 files changed — concentrated in
`figma-use/` and `figma-generate-library/`.

## Not vendored

Upstream also ships `figma-power/` and `workflow-skills/` (`generate-project-plan`,
`video-interaction-mapper`). Neither was requested; fetch from upstream if they become relevant.
