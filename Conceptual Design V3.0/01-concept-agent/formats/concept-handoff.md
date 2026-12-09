# CONCEPT.md: the hand-off to Solution to Design V3
> **In plain words** · The one file Solution to Design needs: the problem and the agreed concept, in plain words. It is the PRD with the solution decided.

Written at step 8, quoted from the confirmed diagnosis and the promoted concept (never re-worded into something new). `conceptcheck.py handoff <run>/CONCEPT.md` checks the sections below are there and filled.

```markdown
# Concept: <problem title>
> **In plain words** · <two lines: the problem and the agreed concept>
> - **Agreed by:** <decider>, <date>: "<their words>"
> - **App:** <customer app | CSP app | both, primary first>

## 1. The problem
Who has it, what goes wrong, why (the root cause), and the goal: <metric> from <today> to <target> by <when>.

## 2. The customer's jobs
Functional, emotional, social: one line each.

## 3. The agreed concept
Its name, the solution in words, and its steps (the proposed flow), numbered, each naming who acts. The draft screens (`drafts/`) and the prototype link, marked as rough drafts.

## 4. What changes in today's app
One line per screen it touches: the screen (`today/<id>.png`), and what changes there. No new screens are drawn here: Solution to Design designs them.

## 5. Outside the app
Each change needed in a backend, an OS rule, a message template or another team, with its owner. Or "None".

## 6. Rules it must keep
Guardrails, doctrines and OS rules it relies on, cited.

## 7. The number that moves first
The leading metric, its counter-metric, and when it is first read.

## 8. Open questions and known gaps
Each with who answers it. Accepted gaps say who accepted them.

## 9. Not chosen
The other concept in one line, and why it was not picked.

## 10. Sources
The diagnosis file, and the run's concept files (paths).

## 11. Alignments (facts)
Each agreement with an owner: the suggestion, the conflict (the rule or concern it went against), what was agreed, the owner, who reported it, when, their words, the link (or "no link"). Settled facts: Solution to Design does not re-ask them.

## 12. Open alignment and decisions against the critic
Each open item: what, the owner to align with, what to ask. Each decision against the critic: the concern and the decider's reason. Or "None".
```
