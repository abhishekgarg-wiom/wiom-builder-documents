# Builder Project Docs

This is the folder for the **Builder Mode** project.

It holds the agents, skills and context files that builders need to own a problem and build the solution end to end — from sharpening the question through to a measured result.

> **Internal use only.** Do not distribute outside the Wiom organization.

---

## What belongs here

| Type | Purpose |
| --- | --- |
| **Agents** | Agent definitions builders use while working on their problem |
| **Skills** | Claude Code skills specific to the Builder Mode project |
| **Context** | Background material builders need in order to work independently |
| **Briefs** | The documents handed to builders |

## Contents

| Document | What it is |
| --- | --- |
| `ProblemsBrief.html` | The problem brief given to Builder Mode participants. Self-contained — open it in a browser |

---

## Adding to this folder

`main` is protected, so changes go through a pull request:

```bash
git checkout -b your-branch-name
# add or edit files here
git add builder-project-docs/
git commit -m "Describe your change"
git push -u origin your-branch-name
gh pr create --base main
```

Add a row to the contents table when you add a document, so this stays a useful index.
