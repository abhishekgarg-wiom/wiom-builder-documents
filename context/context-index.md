# Context index

For a shared organisation-wide synthesis across teams and Agentic Wiom V1/V2/V3, start with
[`organisation/WIOM_ORG_CONTEXT.md`](organisation/WIOM_ORG_CONTEXT.md). Its
[source/conflict register](organisation/SOURCES_AND_DECISIONS.md) preserves source authority
and flags the conflicting CSP primitive codes; its
[setup checklist](organisation/GETTING_STARTED_CHECKLIST.md) separates known context from gaps.
This navigation layer does not replace the precedence rules below or approve draft OS content.

**What this set is.** Everything an agent needs to understand Wiom before proposing anything. You also have code and data; these files say what the code and data mean, what is already decided, and what must not be broken.

## The tiers, and how far each binds

Owner ruling, 2026-10-13. Read this before any other file: it says which files you follow, which you may question, and which you may change.

| Tier | What it holds | How far it binds |
|---|---|---|
| `00-global-context/`, `01-solution-context/` | Decisions and standards: the company, the market, settled tradeoffs and vocabulary; how to decide what to build, the principles, the personas, how to read evidence. | **Follow them.** Challenge one only when there is a strategic change. |
| `02-os-context/` | System governance rules for CSPs (`01-csp-os/`) and customers (`02-customer-os/`): the OS specifications. | **Follow them.** Challenge a rule only if it is logically incoherent or conflicts with operational reality. Any suggestion to change, update, modify or amend a rule needs the owner's approval. |
| `03-interdependence-context/` | How the workflows connect. | **Draft navigation map, 22 October 2026.** Use its cited workflow sources to investigate dependencies; not independently code-validated or new policy. Not yet served by the legacy context server. |
| `04-workflow-context/` | The major workflows between customers and CSPs, as the code runs them today. | **Open to change** and adaptation to meet customer objectives, as long as the change stays within the governing system rules (`02-os-context/`) and the company and strategic context (`00-`, `01-`). |

**Accuracy warning.** The files in `02-os-context/`, `03-interdependence-context/` and `04-workflow-context/` were compiled by agents and may contain inaccuracies. At every stage of use, flag for review any error of interpretation, unclear prose, divergence from known information, or divergence from code. Don't resolve it silently in either direction: say what you found, where, and what it would change.

**If in doubt, load the whole of `00-` and `01-`.** They are small enough to read in one pass. Sampling is what produces confidently wrong answers. The other tiers are loaded on demand. For `02-os-context/`, load the OS that owns the concept (the ownership map in `Wiom-System-Terminology` says which). For `04-workflow-context/`, load a folder only when the question touches that workflow, and then only in part: read `USING-WORKFLOW-CONTEXT.md`, the folder's `00-core.md`, and the workflow steps its problem router points to.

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
| Changing how a system behaves, or checking a rule a design must keep | `Wiom-System-Terminology` (its ownership map names the OS), then that OS's file in `02-os-context/`, plus the side file. A change to the rule itself needs the owner's approval. |
| Working on Netbox recovery — pickup after a connection ends, Netbox custody, the CSP recovery payout or the CSP Security Deposit deduction, the customer security deposit refund | `USING-WORKFLOW-CONTEXT`, then `netbox-recovery/00-core`, then only the workflow steps its problem router points to, **added to** whichever row above fits, and loaded last. The workflow crosses both sides, so a design question loads both side files (`11-Wiom-Customer-OS-Principles-WIP`, `12-Wiom-CSP-OS-Principles-WIP`) and both personas. |
| Working on a service task — a customer's internet problem raised by app, chat, IVR call or the Wiom CX team, the CSP's or Technician's restore work, escalation and platform takeover, a Netbox swap during a service task | `USING-WORKFLOW-CONTEXT`, then `service-task-to-resolution/00-core`, then only the parts its problem router points to, **added to** whichever row above fits, and loaded last. A design question loads both side files and both personas. |
| Working on a booking after the booking fee is paid, up to the address and the connection request: booking groups, the install date for groups that pick it first, the address, a cancel and the booking fee refund | `USING-WORKFLOW-CONTEXT`, then `booking-fee-to-address/00-core`, then only the parts its problem router points to, **added to** whichever row above fits, and loaded last. A design question loads both side files and both personas. |
| Working on an install after the connection request: allocation to a CSP, the install date, the Technician's visit, the customer security deposit, the install Handshake, an install that fails | `USING-WORKFLOW-CONTEXT`, then `address-to-install/00-core`, then only the parts its problem router points to, **added to** whichever row above fits, and loaded last. A design question loads both side files and both personas. |
| Working on customer recharges or the CSP's ISP renewal — the first plan at install, recharges, autopay, grace and lapse, the ISP renewal window, ISP portal automation, the renewal claim and ISP renewal payout | `USING-WORKFLOW-CONTEXT`, then `recharge-to-isp-renewal/00-core`, then only the parts its problem router points to, **added to** whichever row above fits, and loaded last. Keep a customer **recharge** and a CSP's **ISP renewal** apart: they are different events. A design question loads both side files and both personas. |

If no row fits, the question may not need this set at all. Answer it directly.

## Load order

Terminology first — otherwise everything downstream is mis-said. Then `00-Wiom-Company-Context` for the limits, `02-Wiom-Strategic-Tradeoffs` for what is already settled, then the side-specific pair, then `10-Wiom-Systems-Thinking` last among the `00-` and `01-` files: it is scaffolding over the rest, and its section on limits assumes the company context is already known. `01-Wiom-Market-Context` and `03-Wiom-Platform-Overview` are load-on-demand: the first for positioning questions, the second when you need the shape of the system before reasoning about a part of it. The OS specifications in `02-os-context/` come next, when the question touches a system: they say how that system must behave. Workflow files come last, also on demand, after the principles and rules they are judged against: a workflow file says what the code does, and the tiers above say whether that is right.

## When two files disagree

1. **`Wiom-Operational-Terminology` wins on any word.** Scoped to vocabulary only. Identifiers — metric, column, table, event, API field, repo path — are exempt and quoted verbatim, per rule 9 of that file.
2. **Hard limits** — the cash-flow-fit and platform tests in `00-Wiom-Company-Context` section 5, and the structural boundary in its section 7. Crossing one is never a recommendation; it is a question for a person.
3. **Settled positions** — `02-Wiom-Strategic-Tradeoffs`, plus the settled-questions sections of `11-Wiom-Customer-OS-Principles-WIP` and `12-Wiom-CSP-OS-Principles-WIP`. Reversing one is an escalation with a named trigger, not a proposal.
4. **Binding sections** — each solution-context file fences its binding rules in one numbered section and says so in its preamble. These govern method within the above.
5. **System governance rules** — the OS specifications in `02-os-context/`. They govern how each system must behave, within 1–4. A design keeps them; changing one needs the owner's approval.
6. **Everything else** is a reasoning aid, and is meant to be argued with.

**Workflow files sit outside this ladder for policy.** They describe what is implemented, not what should be, so they never settle a question of policy or principle. Where a workflow file shows the code doing something an OS rule in `02-os-context/` forbids or doesn't provide for, that is a divergence to flag, not a new rule. Rule 1 still applies to them: `Wiom-Operational-Terminology` wins on any word in a workflow file. On what the code does today, a workflow file outranks `03-Wiom-Platform-Overview`, and the code outranks both. Each workflow folder records the commit SHAs it was read at in `_maintainer/provenance.md` (not loaded by agents); code that has moved on since wins. Their labels (**UNKNOWN**, `inferred`, `code default`) mean what `USING-WORKFLOW-CONTEXT.md` says; they never state production configuration, which is out of scope. Workflow folders never say what is fixed: that comes from the tiers above. Do not fill an UNKNOWN from a spec or a default.

**Redesign first; escalate only where no redesign works within the hard limits.** These are sequential, not alternative.

## What each tier holds

`00-global-context/` is what is true about Wiom — the company, the market, the settled choices, the vocabulary. It changes rarely.

`01-solution-context/` is how to decide what to build. It carries the thinking tools, the customer- and CSP-side principles, the personas, and how to read evidence.

`02-os-context/` is the system governance layer: one specification per OS, each saying what the system owns, its invariants and its rules. `01-csp-os/` holds the 13 CSP-side OSs; `02-customer-os/` holds the 8 customer-side OSs, **all work in progress and prone to change** (owner, 2026-10-13). The status in each file's name or title (Locked, Draft, First Human Reviewed Draft, Human Verified) is its own; the binding force comes from this index. Abbreviations the customer OSs use (ARR, B2I, CM, RS, SQ, SI) are defined in `Wiom-System-Terminology` §2.3 and §5.

`03-interdependence-context/` now maps shared records and documented hand-offs across five workflow folders. Start with [its README](03-interdependence-context/README.md) when assessing effects across workflows. It is a source-derived draft, not a complete or code-validated dependency graph; read its gaps and cited sources before relying on an edge.

`04-workflow-context/` is how one end-to-end workflow actually runs in code today, written for an agent choosing the conceptual design of a solution to a problem: actors, systems and interfaces, the journey with its business branches, the information each actor sees, rules, timers and money, design hazards, hand-offs to other workflows, and unknowns. One folder per workflow: `00-core.md` (always read; it has a systems map, a journey diagram and a problem router), `01-actions.md` (the front end: what each actor does on which interface, when, what it triggers, what they see), `02-lifecycles.md` (the back end: each entity's stored status fields, with states as exact code values, and their transitions), `<SLUG>-TERMINOLOGY.md` (that workflow's own words; read when a word is unclear) and `steps/` (one per workflow step, each led by a sequence diagram; read the ones the router points to). Defects below Critical live in the folder's `_maintainer/issues-register.md`, which agents don't load. `USING-WORKFLOW-CONTEXT.md` says how to use them. Made and verified with the `workflow-context` skill (`skills/product/workflow-context/`). A folder goes stale as code ships, so check its **As of** date before relying on it.

In the `00-` tier, unnumbered files are cross-cutting and load first. Workflow folders are unnumbered too; they are named for their workflow and load after everything else. The numbering is deliberately non-contiguous; gaps do not indicate a missing file.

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

**`02-os-context/01-csp-os/`** (CSP side; governance rules, compiled by agents and partly human reviewed)

| File | What it holds |
|---|---|
| `Asset_Custody_OS_v2` | Asset Custody OS (v2.0 locked, amendments merged): Netbox custody, device orders, returns, swaps, custody loss, asset liability. |
| `Capability_Intervention_OS_v2` | Capability Intervention OS (v2.0): intervention plans for underperforming CSPs, routing taper, relapse. |
| `Capacity_Coverage_OS_v2` | Capacity Coverage OS (v2.0): zones, capacity caps, coverage. |
| `Compensation_OS_v3` | Compensation OS (v3.0): CSP payouts, Bonus, CSP entitlement, carry fee. |
| `Connection_Lifecycle_OS_v2` | Connection Lifecycle OS (v2.0): connection states, activation, pause, deactivation, CSP reassignment. |
| `Customer_Access_Entitlement_OS_v2` | Customer Access Entitlement OS (v2.0): customer access, supply obligations. |
| `Demand_Allocation_OS_v2` | Demand & Allocation OS (v2.0): allocation, Demand Exposure Band, allocation taper. |
| `Enforcement_OS_v2` | Enforcement & FPV OS (v2.0): enforcement posture, restriction, FPV, contest. |
| `Exit_OS_v2` | Exit OS (v2.0): CSP exit, exit risk, reentry, settlement on exit. |
| `Payment_Settlement_OS_v4` | Payment Settlement OS (v4.0): wallet, Security Deposit, withdrawal, reconciliation. |
| `Quality_OS_v2` | Quality OS (v2.0 with the v1.16.3 amendment): quality state, evaluation cycle, tier band. |
| `Support_Resolution_OS_v2` | Support & Resolution OS (v2.0): service tasks, escalation, TAT breach. |
| `Visibility_OS_v2` | Visibility OS (v2.0): read models and role-scoped views. |

**`02-os-context/02-customer-os/`** (customer side; governance rules; **all work in progress and prone to change**)

| File | What it holds |
|---|---|
| `wiom-cust-arr-os-v2.0-locked-20260616` | At-Risk Resolution OS (ARR OS), v2.0: at-risk customer cases (formerly Retention OS). |
| `wiom-cust-b2i-os-v5.1-locked-20260701` | Booking-to-Install OS (B2I OS), v5.1: the customer's journey from booking to install. |
| `wiom-cust-closure-os-v3.0-locked-20260622` | Customer Closure OS, v3.0 (titled DRAFT): closing a customer relationship. |
| `wiom-cust-continuity-os-v2.0-locked-20260615` | Continuity OS, v2.0: the continuity posture applied to a customer. |
| `wiom-cust-customer-management-os-v2.1-locked-20260701` | Customer Management OS (CM OS), v2.1: the customer and person record; mints the service instance. |
| `wiom-cust-recovery-os-v3.0-locked-20260622` | Recovery OS, v3.0 (titled DRAFT): restorative orchestration after a service failure. |
| `wiom-cust-relationship-state-os-v2.0-locked-20260615` | Relationship-State OS (RS OS), v2.0: classifying the customer relationship's state. |
| `wiom-cust-sq-driver-os-v2.0-locked-20260616` | Service Quality Driver (SQ Driver), v2.0: the service quality truth for each service instance. |

**`03-interdependence-context/`** (work in progress)

| File | What it holds |
|---|---|
| `README` | Draft scope, visual map and use instructions. |
| `HANDOFFS` | Nine paired workflow relationships and change-impact checks. |
| `SHARED-RECORDS` | Owners and distinct records participating across workflows. |
| `GAPS` | Unmapped counterpart areas and validation needed. |
| `sources.json` | Source hashes/dates and the complete 67-row hand-off inventory. |

**`04-workflow-context/`** (open to change within the tiers above; compiled by agents)

| File | What it holds |
|---|---|
| `USING-WORKFLOW-CONTEXT` | **DRAFT.** How a solving agent uses a workflow folder: what to load, what the labels mean, the questions to answer before recommending, reasoning beyond the code, and what to produce. Read it before any workflow folder. |
| `netbox-recovery/` | **DRAFT, not locked; passed its test (revise, 2026-10-15).** Netbox recovery (NBREC): a recovery starting (a customer return, a lapse past the grace period, a customer or CSP exit), the CSP pickup task, field recovery and photo proof, reversal on recharge or cancel, the CSP recovery payout and the ₹200 non-recovery charge, the customer security deposit refund (two release routes), and the Netbox after recovery, including the legacy pickup system alongside it. `00-core.md` with a systems map, a journey diagram and a problem router; `01-actions.md` (9 actors); `02-lifecycles.md` (16 lifecycles); `NETBOX-RECOVERY-TERMINOLOGY.md`; eight workflow steps, each with a sequence diagram and its Critical design hazards. Values are code defaults; production configuration is out of scope. |
| `service-task-to-resolution/` | **DRAFT, not locked; passed its test (revise, 2026-10-15).** A customer's internet problem from intake (customer app, chat, IVR call, Wiom CX team via Kapture) to resolution: the service task in Support Resolution OS and TAS, the CSP's and Technician's restore work, the escalation ladder and platform takeover, a Netbox swap (the app swap and Wiom Hub's swap) and its self-attestation, reopen, and how the case reaches Quality OS. Outage detection is out. `00-core.md` (systems map, journey, router), `01-actions.md` (6 actors), `02-lifecycles.md` (14 lifecycles), `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, seven workflow steps. Many apps' messages promise things the server doesn't do; the actions file records each. |
| `booking-fee-to-address/` | **DRAFT, not locked; PASSED 2026-10-10 (two passing rounds, 0/0/2 and 0/0/1) after the split from booking-to-install and the skill evolution.** From the booking fee payment, through the install date (groups that pick it first) and the customer's address, to the booking sent to CSP OS as a connection request; and the booking fee refund on any cancel. `00-core.md`, `01-actions.md`, `02-lifecycles.md`, `BOOKING-FEE-TO-ADDRESS-TERMINOLOGY.md`, six workflow steps. |
| `address-to-install/` | **DRAFT, not locked; PASSED 2026-10-10 (two passing rounds, 0/1/6 and 0/0/3; round 1's major fixed and held) after the split from booking-to-install and the skill evolution.** From the connection request, through allocation to a CSP, the install date, Technician assignment and the on-site steps (customer security deposit, install Handshake), to the install completing (the install payout triggered) or failing. `00-core.md`, `01-actions.md`, `02-lifecycles.md`, `ADDRESS-TO-INSTALL-TERMINOLOGY.md`, seven workflow steps. |
| `recharge-to-isp-renewal/` | **DRAFT, not locked; PASSED 2026-10-10 (two passing rounds, 0/0/3 and 0/0/4) after the revise under the evolved skill.** From the first plan the install creates through every customer recharge to the CSP's ISP renewal for that connection: payments, autopay, grace and lapse, the ISP renewal window and obligation, ISP portal automation, the renewal claim and the ISP renewal payout. `00-core.md`, `01-actions.md` (6 actors), `02-lifecycles.md` (21 lifecycles), `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, eight workflow steps. Check the provenance's round record before relying on a fine point. |
