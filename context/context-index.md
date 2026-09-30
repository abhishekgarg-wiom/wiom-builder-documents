# Context index

For a shared organisation-wide synthesis across teams and Agentic Wiom V1/V2/V3, start with
[`organisation/WIOM_ORG_CONTEXT.md`](organisation/WIOM_ORG_CONTEXT.md). Its
[source/conflict register](organisation/SOURCES_AND_DECISIONS.md) preserves source authority
and flags the conflicting CSP primitive codes; its
[setup checklist](organisation/GETTING_STARTED_CHECKLIST.md) separates known context from gaps.
This navigation layer does not replace the precedence rules below or approve draft OS content.

**What this set is.** Everything an agent needs to understand Wiom before proposing anything. You also have code and data; these files say what the code and data mean, what is already decided, and what must not be broken.

**If in doubt, load the whole set.** The `00-` and `01-` tiers are small enough to read in one pass. Sampling is what produces confidently wrong answers. Workflow files in `02-workflow-context/` are the exception: they are long, and are loaded only when the question touches that workflow.

Files are referenced by **filename**, never by number alone — numbers get renumbered, and a stale number is a silent error.

---

## Start here, by what you are doing

| If you are… | Load |
|---|---|
| Naming anything, or writing prose about Wiom | `Wiom-Operational-Terminology`, then `Wiom-System-Terminology` |
| Asking why a number moved | `15-Wiom-Evidence-Principles-WIP`, then `10-Wiom-Systems-Thinking`, then the side file |
| Designing or reviewing a customer-facing change | `00-Wiom-Company-Context`, `02-Wiom-Strategic-Tradeoffs`, `11-Wiom-Customer-OS-Principles-WIP`, `14-Customer-Persona` |
| Designing or reviewing a CSP-facing change | `00-Wiom-Company-Context`, `02-Wiom-Strategic-Tradeoffs`, `12-Wiom-CSP-OS-Principles-WIP`, `13-CSP-Persona` |
| Deciding which problem to solve, or whether a fix is worth building | `10-Wiom-Systems-Thinking`, then the side file |
| Judging whether something is already settled | `02-Wiom-Strategic-Tradeoffs`, plus the settled-questions section of the side file |
| Writing a strategy or positioning argument | `00-Wiom-Company-Context`, `01-Wiom-Market-Context`, `02-Wiom-Strategic-Tradeoffs` |
| Getting your bearings on how the system fits together | `03-Wiom-Platform-Overview`, then the side file |
| Working on Netbox recovery — pickup after a connection ends, Netbox custody, the CSP recovery payout or the CSP Security Deposit deduction, the customer security deposit (customer SD) refund | `netbox-recovery`, **added to** whichever row above fits, and loaded last. The workflow crosses both sides, so a design question loads both side files (`11-Wiom-Customer-OS-Principles-WIP`, `12-Wiom-CSP-OS-Principles-WIP`) and both personas. A question only about what the code does can start from the file itself. |

If no row fits, the question may not need this set at all. Answer it directly.

## Load order

Terminology first — otherwise everything downstream is mis-said. Then `00-Wiom-Company-Context` for the limits, `02-Wiom-Strategic-Tradeoffs` for what is already settled, then the side-specific pair, then `10-Wiom-Systems-Thinking` last among the `00-` and `01-` files: it is scaffolding over the rest, and its section on limits assumes the company context is already known. `01-Wiom-Market-Context` and `03-Wiom-Platform-Overview` are load-on-demand: the first for positioning questions, the second when you need the shape of the system before reasoning about a part of it. Workflow files are also load-on-demand, and come after the principles they are judged against: a workflow file says what the code does, and the principles say whether that is right.

## When two files disagree

1. **`Wiom-Operational-Terminology` wins on any word.** Scoped to vocabulary only. Identifiers — metric, column, table, event, API field, repo path — are exempt and quoted verbatim, per rule 9 of that file.
2. **Hard limits** — the cash-flow-fit and platform tests in `00-Wiom-Company-Context` section 5, and the structural boundary in its section 7. Crossing one is never a recommendation; it is a question for a person.
3. **Settled positions** — `02-Wiom-Strategic-Tradeoffs`, plus the settled-questions sections of `11-Wiom-Customer-OS-Principles-WIP` and `12-Wiom-CSP-OS-Principles-WIP`. Reversing one is an escalation with a named trigger, not a proposal.
4. **Binding sections** — each solution-context file fences its binding rules in one numbered section and says so in its preamble. These govern method within the above.
5. **Everything else** is a reasoning aid, and is meant to be argued with.

**Workflow files sit outside this ladder for policy.** They describe what is implemented, not what should be, so they never settle a question of policy or principle. Rule 1 still applies to them: `Wiom-Operational-Terminology` wins on any word in a workflow file. On what the code does today, a workflow file outranks `03-Wiom-Platform-Overview`, and the code outranks both. Each workflow file records the commit SHAs it was read at, where they are known, and names the repos it could not pin; code that has moved on since wins. Their own **UNKNOWN** and **SPEC-ONLY** labels mean what they say. Do not fill an UNKNOWN from a spec or a default.

**Redesign first; escalate only where no redesign works within the hard limits.** These are sequential, not alternative.

## The three tiers

`00-global-context/` is what is true about Wiom — the company, the market, the settled choices, the vocabulary. It changes rarely.

`01-solution-context/` is how to decide what to build. It carries the thinking tools, the customer- and CSP-side principles, the personas, and how to read evidence.

`02-workflow-context/` is how one end-to-end workflow actually runs in code today — triggers, states, money, rules, known gaps and open questions — read against pinned commits. One file per workflow. It goes stale as code ships, so check its **As of** date and SHAs before relying on it.

In the `00-` tier, unnumbered files are cross-cutting and load first. Workflow files are unnumbered too, but they are named for their workflow and load after everything else. The numbering is deliberately non-contiguous; gaps do not indicate a missing file.

## The files

**`00-global-context/`**

| File | What it holds |
|---|---|
| `00-Wiom-Company-Context` | What Wiom is and is not, its purpose, model truths, the tests a recommendation must pass, and the figures that may be stated. |
| `01-Wiom-Market-Context` | How the market works, who is in it, and why incumbents cannot simply copy this. |
| `02-Wiom-Strategic-Tradeoffs` | The choices already made, and what each one costs. |
| `03-Wiom-Platform-Overview` | The lay of the land: the apps, who uses them, and what the platform is responsible for. Orientation, never the authority on what exists. |
| `Wiom-Operational-Terminology` | Canonical business and product vocabulary. Outranks every other file on any word. |
| `Wiom-System-Terminology` | Canonical platform vocabulary. |

**`01-solution-context/`**

| File | What it holds |
|---|---|
| `10-Wiom-Systems-Thinking` | Where a problem lives and how much a proposed solution would change. Twelve places to intervene in a system. |
| `11-Wiom-Customer-OS-Principles-WIP` | The principles governing any change on the customer side. |
| `12-Wiom-CSP-OS-Principles-WIP` | The principles governing any change on the CSP side. |
| `13-CSP-Persona` | The two shapes of person inside the CSP app, and the order they ask questions in. |
| `14-Customer-Persona` | The two shapes of the customer buying decision, and the order they ask questions in. |
| `15-Wiom-Evidence-Principles-WIP` | How to read a number before reasoning from it. |

**`02-workflow-context/`**

| File | What it holds |
|---|---|
| `netbox-recovery` | **DRAFT, not locked.** Netbox recovery (NBREC) as implemented in code: the triggers (§3), the CSP pickup task, Netbox custody states, the ₹50 recovery payout, the ₹200 non-recovery deduction from the CSP Security Deposit, and the customer security deposit (customer SD) refund. Also covers the legacy pickup system that runs alongside it. Most amounts and timers are code defaults, and production values are unconfirmed. Read its "How to use this file" section, §15 (known gaps) and §17 (open questions) before reasoning from any number or timer, and §9.6 before any claim about timers firing in production. |
