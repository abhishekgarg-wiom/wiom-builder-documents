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

## Contributing

`main` is protected. Branch, commit, and open a PR:

```bash
git checkout -b your-change
git push -u origin your-change
gh pr create --base main
```

Internal use only.
