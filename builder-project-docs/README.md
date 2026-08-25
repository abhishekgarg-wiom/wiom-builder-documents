# Builder Project Docs

Briefs and supporting documents for **Wiom Builder Mode** — the September programme in which three builders each own one problem, from question to measured result.

> **Internal use only.** These documents name individuals and describe internal targets. Do not distribute outside the Wiom organization.

---

## Documents

| Document | What it is |
| --- | --- |
| `ProblemsBrief.html` | The problem brief given to the three Builder Mode participants |

`ProblemsBrief.html` is self-contained — open it directly in a browser, no server or build step needed.

---

## What's in the brief

**Where the three problems sit.** All three are stretches of one customer journey:

```
App install → First booking → Address given → Slot agreed → Visit done
```

| Owner | Problem | Mode |
| --- | --- | --- |
| Saurabh Jain | App install to first booking | 1 → 10 · Grow |
| Smit Patel | Getting a usable address after the booking | 10 → 100 · Scale |
| Saurabh Goyal | Getting customer and technician to agree before the visit | 0 → 1 · Invent |

Because each person's work changes who reaches the next person's step, the brief asks everyone to measure their own stretch and record what arrived at it — never the total.

**Each problem is written as:** the problem itself, what *done looks like*, the surfaces you will touch, and where review support comes from.

**Before building:** talk to the teams who already live with the problem, go and look for yourself, sharpen the broad statement into something specific and measurable, write a charter, and present it for sign-off. Nothing gets built without a signed charter.

**Through September:** ship weekly, write your own tests, measure your own step, record what came in the door, share the test calendar, and instrument before you ship.

The problem statements are deliberately broad. They are starting points, not specifications — the first job is to find the specific, solvable problem inside one.

---

## Adding to this folder

`main` is protected, so changes go through a pull request:

```bash
git checkout -b your-branch-name
# add or edit documents here
git add builder-project-docs/
git commit -m "Describe your change"
git push -u origin your-branch-name
gh pr create --base main
```

When you add a document, add a row to the table above so this stays a useful index.
