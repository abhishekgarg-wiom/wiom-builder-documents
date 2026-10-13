# SOLUTION_CONCEPT.md — output format

The file Phase B writes into the run directory, only after `DIAGNOSIS.md` is CONFIRMED. Keep it under ~15 KB, not counting §G; detail goes to `STAGE0_EVIDENCE.md`. It is the solution **in words and flowcharts**: what changes for the user and the system, and why. The decider (D0.2) confirms it before any design work starts.

**The concept stops where design starts.** Its flowcharts show user tasks, decisions and system events. They never show screens, slot order, components, tokens, copy strings or motion. Those belong to the Implementation Design Agent's I-stages, which turn this concept into screens once it is confirmed. A concept that draws a screen has made journey-agent's decision for it.

## Contents

1. Header
2. §1 The solution in one paragraph
3. §2 The problem it solves
4. §3 Directions considered
5. §4 How the recommended direction works
6. §5 Flowcharts
7. §6 Traceability
8. §7 What this is not
9. §8 How we'll know it worked
10. §9 Assumptions and risks
11. §10 Decisions the decider still has to make
12. §11 Deferred directions
13. §L System-design lens
14. §12 Design hand-off
15. §K Concept checks
16. §F Open flags · §G Gate log

---

## Header

```
# Solution Concept — <problem-slug>

Status:     DRAFT v<n>.r<k>  |  CONFIRMED v<n> by <decider name>, <YYYY-MM-DD HH:MM>   (r = revision, bumped on every write)
Built on:   DIAGNOSIS.md v<n>, CONFIRMED <date>   ← must match the confirmed version
Decider:    <name from DIAGNOSIS D0.2>
Concept conditions: promise=… · csp-effort=… · live-change=…   (the bank's *(concept)* conditions, settled against this draft)
```

If `DX-WAIVED-*` flags exist, list them directly under the header as **Risks carried from the diagnosis**, before anything else.

## §1 The solution in one paragraph

Plain words, five sentences at most, no IDs and no gating notes. Say who does what differently, and what changes around them to make that happen. Someone outside the team should follow it: the template's reframing test applies here too.

## §2 The problem it solves

Quote the confirmed Problem Reframe Summary (DIAGNOSIS §S1) and the functional JTBD (§S2) by reference. Then name the root cause(s) this concept goes after, by their DIAGNOSIS ladder ID (`RC-A.3` = segment A, level 3; diagnosis-format §4).

## §3 Directions considered — at least three, genuinely different

| # | Direction | Mechanism: which root cause it removes, and how | JTBD served | Touchpoints (app / call / SMS / ops / policy…) | Needs from outside design | Doctrine fit | Effort · reversibility | Main risk | Verdict |
|---|---|---|---|---|---|---|---|---|---|

The set **must** include:
- **The owner's requested solution**, if they brought one (DIAGNOSIS §0), judged on the same columns.
- **The simplest direction**, drawn from the diagnosis answer whose *Feeds* names "concept §3 simplest direction" (today D4.3). "Simplest" means the fewest approvers and dependencies among the directions that remove the ranked cause. Re-rank it whenever a direction gains a dependency. If that answer was UNKNOWN or waived, build the simplest direction yourself and say so.
- **At least one direction that is not an app change** — process, policy, ops, pricing, incentive or communication — or one line explaining why no such direction can touch this root cause.

Two directions that differ only in UI treatment count as one. A shortfall the decider holds against the critic's breadth PUSHBACK is recorded as `DX-STANCE` and carried in §9; §3 then counts as complete for Gate C-1. **Mechanism** must name a cause and a chain. "Improves awareness" is not a mechanism. "The CSP learns the payout date before the customer asks, so the call that triggers the ticket never happens" is.

**Doctrine fit** cites the LOCKED doctrine by file and section. A direction that needs a locked doctrine changed is marked `needs amendment` and raises `DX-DOCTRINE`. It is not quietly designed around.

## §4 How the recommended direction works

Name the recommended direction (or combination) and the reason in two or three sentences. Then describe it **step by step for each actor** the diagnosis named (Customer · CSP · Technician · Wiom ops · backend), in the order things happen. Include what happens when a step fails, when the user does nothing, and when they are offline or out of reach.

## §5 Flowcharts

Mermaid, inside the file, so they survive in git and render on GitHub. A chart that will not render counts as missing. Show them to the owner **rendered** whenever the environment can (a visual widget, or an HTML artifact when the owner asks for a shareable page), at least in the first presentation and the Gate C turn. If you can render-check a chart, you can render it. Otherwise show them as a Mermaid code block. Always keep the file copy.

**5.1 Today (as-is)** — the flow where the problem happens. Failure points are marked with the root-cause ID that produces them.

**5.2 Proposed (to-be)** — the same flow with the concept in place. Every changed node is marked with the root-cause ID it answers.

**5.3 System & decision flow** — only when the concept has triggers, conditions, timers or more than one actor. Show who acts, what decides the branch, and every escape path. No branch may end in a dead end. Runtime branches only: project conditions ("Ravi confirms", "ships after") go in §4, not in the chart.

Conventions, so every concept reads the same way:

```mermaid
flowchart TD
  A([Customer books a connection]) --> B{CSP accepts within 2h?}
  B -- yes --> C[CSP calls customer]
  B -- no --> X[/Booking waits — RC-A.2: CSP not told it is waiting/]
  C --> D([Install visit happens])
  classDef fail fill:#fde2e2,stroke:#c0392b;
  classDef fix fill:#e3f4e8,stroke:#1e8449;
  class X fail;
```

- `([ … ])` start and end · `[ … ]` a task someone does · `{ … }` a decision · `[/ … /]` a failure point (as-is) · mark changed nodes with `class <id> fix` (to-be).
- **Label each node with who acts**, when it isn't obvious: `CSP: calls customer`.
- **A node is a task, decision or event — never a screen.** Write "CSP sees the booking is waiting", not "Home banner with CTA". An as-is failure node may quote today's words in five words or fewer. To-be nodes, system nodes and §4 name information, never a component or a string.
- Keep each chart to roughly 15 nodes. Split by actor or phase rather than drawing one huge chart.

## §6 Traceability

Two tables, and neither may have gaps. Every concept element carries a stable ID, `CE-<n>`. journey-agent cites these IDs against its screens, and design-qa checks the mapping mechanically.

```
| CE | Concept element | Realised in (app / comms / ops / policy / backend) | Root cause(s) answered | JTBD served | Diagnosis IDs it rests on |
| CE-1 | CSP learns the settlement day for each payout | app | RC-A.2 | Functional | D3.1, D3.6 |
| CE-4 | Support gives the same answer, with the bank reference | ops | RC-A.2 | Emotional | D3.5 |
```

```
| Root cause | Addressed by | or: Deferred — why, and where it goes instead |
```

*Realised in* tells each downstream lane what is theirs. journey-agent maps the `app` elements, comms-agent the `comms` ones, and the rest go to their owners in §12. An element with no root cause and no JTBD is either scope creep or a missing diagnosis answer: remove it, or go back to the diagnosis. A root cause with no element and no deferral is an unexplained gap.

## §7 What this is not

Non-goals and explicit exclusions, in a few bullets. They bound the design run, and journey-agent treats them as limits.

## §8 How we'll know it worked

From DIAGNOSIS §S3: the impact metric, its baseline, the chosen benchmark and target, at least one guardrail (what must not get worse), a leading signal readable within days, and the read date. If the metric is not instrumented today, or that is unknown, say so and route it to measurement-agent in §12.

## §9 Assumptions and risks

Every diagnosis UNKNOWN, WAIVED item or `[ASSUMPTION]` this concept depends on, with its validation route. Then the concept's own risks: what could go wrong for the user, for the CSP's business, for trust, or with money, and what limits the damage (a flag, a pilot cohort, a rollback path).

## §10 Decisions the decider still has to make

Numbered and phrased as questions. Ask them per SKILL §7 step 6: one at a time when an answer could change the direction or crosses a settled decision; routine ones up to three per turn.

## §11 Deferred directions

Every §3 direction not recommended, with the one-line reason and the condition under which it should be reconsidered.

## §L System-design lens

How each §3 direction would work as a system, and why the recommendation holds, written at C3 while the directions are compared (SKILL §7 step 3). Its format and method live in `01-conceptual-design-agent/skills/system-design-lens/SKILL.md`; follow them there. §L counts toward the ~15 KB budget at the top of this file.

## §12 Design hand-off

The input to the C5 hand-off (`MISSION_NOTEBOOK.md` §7) and to the Implementation Design Agent.

- **Target app(s) and surfaces in scope**, with the implementation-design-agent Scope rule applied (for example `O-NO-COPY-LANE` for a standalone customer or technician app).
- **I-stages to run**, and any skips with their skip rule.
- **On-demand lanes needed**: attention-agent (anything that interrupts) · comms-agent (out-of-app messages) · measurement-agent (a metric is claimed or a funnel changes) · code-truth-agent (the concept assumes something exists in code) · insight-agent (evidence gaps) · language-agent (a term question).
- **Constraints for journey-agent**: existing workflow slugs and states from `workflow-inventory.md`, the non-goals in §7, and what the server owns versus the app.

## §K Concept checks

One row per ACTIVE check in the bank's section K whose condition holds. Conditions that don't hold are listed as `N/A — <reason>`.

```
| Check | Result (pre-filled by the operator / lane) | Decision asked | Decider's answer (one line; verbatim words live in §G) | Status |
|---|---|---|---|---|
| K1 Settled decisions | Touches: CSP collecting money (12-CSP-OS §8) | Design around, or take a case to <owner>? | "Design around it" | RESOLVED |
| K2 Facts & promises | "credit within 24h" — not true every time (finance unconfirmed) | — (dropped from the concept) | — | RESOLVED |
```

Status is **RESOLVED** (the decider answered, or there was nothing to decide) or **STANCE** (the decider declined to decide — **SHOULD checks only**, recorded with `DX-STANCE-K<n>` and carried in §9). A check whose Gate is MUST in the bank passes only with the decider's answer when it raised a decision ("checked: none found" is RESOLVED). An open or STANCE MUST check blocks Gate C.

## §F Open flags · §G Gate log

Same conventions as `diagnosis-format.md` (§F and §G). Concept-level flags also carry `DX-`.
