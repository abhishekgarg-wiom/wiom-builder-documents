# Wiom builder documents

Wiom's internal library of Claude Code skills and agents. Two ways to get things from it,
depending on what you want.

---

## The charter skill

**What it does.** Interviews you and writes a problem charter — what the problem is, how it
is measured, when it is done, what will be tried, and where the edges are. It will not
write one from your notes; the interview is the point.

**Install — one command.**

```bash
git clone https://github.com/wiom-tech/wiom-builder-documents.git ~/Claude/wiom-builder-documents
ln -s ~/Claude/wiom-builder-documents/skills/product/charter-creation ~/.claude/skills/charter-creation
```

If you already have the repo, you only need the second line.

**Use it.** Start Claude Code anywhere — your own repo, a scratch folder, wherever you
work — and say *"help me write a charter"*, or type `/charter-creation`. It works from any
directory, not just this one.

**Update it.**

```bash
cd ~/Claude/wiom-builder-documents && git pull
```

That is the whole update. The symlink points into the repo, so a pull is live immediately —
nothing to reinstall.

**Check it worked.** Start a session and look for `charter-creation` in your skills. If it
is missing, confirm the symlink resolves:

```bash
ls -l ~/.claude/skills/charter-creation
```

---

## The Android and Figma skills

These ship as a plugin, because there are fifty of them.

```
/plugin marketplace add wiom-tech/wiom-builder-documents
/plugin install wiom-android@wiom
```

That gives you the `android-*` skill library, the vendored Figma skills, the Wiom design
system, and two agents (`figma-analyst`, `ui-builder`) that adapt to whichever repo you
run them in.

Re-run `./scripts/build-plugin.sh` after adding or removing a skill under
`skills/code-generation/app-skills/` or `skills/design/`.

---

## The analytics diagnostic

`/analytics:wiom-diagnose` — an exhaustive, repeatable growth + ops diagnostic. Give it a
problem statement in plain English and it returns a stakeholder-ready `.md` report with
every number traced to a source.

```
/plugin marketplace add wiom-tech/wiom-builder-documents
/plugin install analytics@wiom
```

```
/analytics:wiom-diagnose why is install conversion low
/analytics:wiom-diagnose diagnose pre-install cancellation in tier-2 cities
```

It reads live data, so each user needs the **Wiom Analytics MCP** and the **Metabase MCP**
(access to `database_id: 113`) connected in their own Claude Code — these are not bundled.
Without them the command runs the method but cannot return numbers. See
[`analytics/README.md`](analytics/README.md).

Unlike `plugin/`, the `analytics/` tree is hand-maintained — edit
`analytics/commands/wiom-diagnose.md` directly; nothing generates it. `build-plugin.sh` does
not build it, but it **does validate** it: run the script after editing any plugin manifest or
command and it checks that every `marketplace.json` entry resolves, that each `plugin.json`
name matches its marketplace entry, and that every command carries loadable frontmatter.

---

## What is in here

| Folder | What it holds |
|---|---|
| `skills/product/` | Charter creation. Product craft skills |
| `skills/code-generation/app-skills/` | Android and Figma build skills |
| `skills/code-generation/Backend Skills/` | Backend service skills |
| `skills/design/` | The Wiom design system |
| `agents/` | Repo-adaptive agents |
| `builder-project-docs/` | Builder Mode programme documents |
| `runbooks/` | Local setup guides for specific services |
| `analytics/` | The analytics plugin (`/analytics:wiom-diagnose`) |
| `plugin/` | Generated Android+Figma plugin — rebuild with `scripts/build-plugin.sh` |

## Contributing

`main` is protected. Branch, commit, and open a PR:

```bash
git checkout -b your-change
git push -u origin your-change
gh pr create --base main
```

Internal use only.
