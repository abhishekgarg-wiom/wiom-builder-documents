# Using workflow context to solve a problem

**Status:** DRAFT. For an AI agent that has a problem statement and is choosing the **conceptual design** of a
solution in a Wiom workflow. The next stage plans the implementation and reads the code for detail: exceptions,
the mechanics of failure handling, field-level behaviour, effort. Folders do carry what each actor is told when
something fails, who holds the case after, and races that drop or corrupt a record.

## What you have

| Source | What it tells you |
|---|---|
| `context/04-workflow-context/<workflow>/` | How one workflow works today: actors and the apps and screens they use, systems, the journey and its branches, what each actor sees, each record's states, rules, money, design hazards, unknowns |
| `context/00-*` and `context/01-*` | What Wiom is, hard limits, settled positions, principles, personas, terms, systems thinking, evidence rules. Read only what the table below names. |
| Interdependence context | How workflows connect. A [source-derived draft map](../03-interdependence-context/README.md) joins five folders. Use it to locate neighbours, then verify the cited hand-offs (core §8); it is not a complete or independently code-validated graph. |
| Data (through the data connector) | What actually happens: volumes, rates, times, live settings |
| Code (next stage) | Everything else |

Never load anything under `_archive/` or `_maintainer/`.

A workflow folder describes the system **as built**. It isn't a requirement, and it doesn't prove what happens in
the field.

## How to read a workflow folder

1. **Read `00-core.md` in full:** actors, the systems map, the journey with its branches, the **problem router**,
   the entity index, what drives behaviour, the hand-offs to other workflows, the unknowns.
2. **Follow the router.** It names, for each kind of symptom:
   - an **actor section** in `01-actions.md` (the front end: what that actor can do on which interface, when, what
     it triggers, and what they see);
   - a **lifecycle** in `02-lifecycles.md` (the back end: a record's states, what moves it, under what condition,
     and what else moves with it);
   - **2–3 workflow steps**, plus the step upstream of the one where the problem shows. Start each with its
     sequence diagram.
   Read only those first; don't read every step. Say which parts you read.
3. **States are exact code values** (CUSTOMER_RECOVERY_PENDING, PROOF_SUBMITTED), written with their lifecycle
   (`Netbox custody: LOST`). Follow a reference (`Lifecycle: FROM → TO`, `Interface: action`) to its row for the
   condition, the trigger and what else moves.
4. **Respect each step's design hazards.** A design must not rely on, extend or expose them. Elsewhere a folder
   may cite a lesser defect by id with its severity ("ISS-BOOKING-70 (High)"); the sentence says what you need, and
   the register itself is for the implementation stage.
5. **If a word is unclear,** look it up in the folder's `<SLUG>-TERMINOLOGY.md`, then the global terminology files.
6. **Don't guess to fill a gap.** If your files don't answer something, read one more step and say which gap it is
   for. If none does, record it as an assumption, a data query, or a question for the implementation stage.

## Which folder, and problems that cross folders

| Folder | Covers | Hands off to |
|---|---|---|
| `booking-fee-to-address/` | From the booking fee payment, through the install date (groups that pick it first) and the address, to the connection request; the booking fee refund on any cancel | the connection request → `address-to-install`; J3's first plan, paid at booking, and the Acquisition Offer → `recharge-to-isp-renewal` |
| `address-to-install/` | From the connection request to the install completing (Installation ISP Renewal Payout triggered) or failing | a cancel's booking fee refund → `booking-fee-to-address`; the first plan and the Installation ISP renewal proof → `recharge-to-isp-renewal`; the customer security deposit, the Netbox and a never-installed connection's end → `netbox-recovery`; problems after install → `service-task-to-resolution`; the Installation ISP Renewal Payout's verification and release → earnings (no folder) |
| `recharge-to-isp-renewal/` | The first plan, every customer recharge, and the CSP's ISP renewal for the connection | a lapse (pickup) and a rescue → `netbox-recovery`; a connection paused for a missed ISP renewal → `service-task-to-resolution` |
| `service-task-to-resolution/` | A customer's internet problem from intake to resolution, including escalation and a Netbox swap (the app swap and Wiom Hub's swap) | a swapped-out Netbox, and a Wiom Hub swap's custody and carry-fee effects → `netbox-recovery`; an expired plan → `recharge-to-isp-renewal`; the quality and breach signals → Quality OS and earnings (no folder); shifting → `shifting-flow` (no folder) |
| `netbox-recovery/` | Getting the Netbox back after a connection ends, the CSP's money for it, the customer security deposit refund | a lapse and a recharge during a pickup (rescue) ↔ `recharge-to-isp-renewal`; a deactivation or warehouse return ending open service tasks → `service-task-to-resolution`; CSP exits, carry fee, dues and the deposit at exit → exit and earnings (no folder) |

`context/context-index.md` says each folder's status. A folder that did not pass its test is still the best map, but
check a fine point against the code at the next stage before a design rests on it.

When a problem crosses folders:
1. Start in the folder where the symptom shows; read its core's hand-offs table (§8).
2. Open the other folder's core, then only the part the hand-off names. Both folders use the same lifecycle names and
   state values for a shared record (Connection, Netbox custody, Customer access), so a reference in one resolves in
   the other.
3. Say which effects you checked across folders and which you didn't; the draft interdependence map helps locate sources but does not establish that an effect was checked.

**Two habits that test solvers needed:**
- **Check the problem's own claims** against the folder before designing; reporters are often wrong about how the
  system works.
- **Read what each actor is told**, not only what the server does. The actions files' "Where that differs from the
  truth" column holds the gaps between an app's message and the record behind it; most real problems start there.

## The questions

This table is the one home of the ten questions; the skill's other files point here. Answer all ten. The folder carries the first four; the rest come from the sources named. Read the sources named for the question you are answering, not every global file.

| # | Question | Where to answer it |
|---|---|---|
| Q1 | **Where does this problem live?** Which workflow step, actor, action and record. | Core §2–§5; the actor's section in `01-actions.md`; the lifecycle in `02-lifecycles.md`; step §1–2 |
| Q2 | **Why does it happen?** The rules, timers, incentives, state conditions and information flow that produce the behaviour. | Core §7 and §9; actions (what each actor sees, and where that differs from the truth); transition conditions; step §2 diagram, §3 rules and money, §6 hazards, §7 unknowns |
| Q4 | **What else moves if I change it?** Links to other records, systems, workflows and money. | Core §3 systems map, §8 hand-offs; lifecycles ("Also moves"); step §3 and §5 |
| Q10 | **Is this the right place to intervene?** A problem may show at one hand-off but start upstream. Could removing the need for a step work better than improving it? | Core §4 journey; step §4 levers and §5 upstream, downstream and precedents; `01-solution-context/10-Wiom-Systems-Thinking.md` |
| Q3 | **What can change, and what can't?** | `00-global-context/00-Wiom-Company-Context.md` (hard limits; the cash-flow-fit and platform tests), `00-global-context/02-Wiom-Strategic-Tradeoffs.md` (settled positions), the binding sections of `01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` and `12-Wiom-CSP-OS-Principles-WIP.md`, and the one OS file in `02-os-context/` that owns the record your design changes (System Terminology §2, the ownership map, names the system; the file carries its name). A design keeps that OS's rules; where the folder shows the code breaking one, flag the divergence |
| Q5 | **What's already broken or unknown nearby?** | The design hazards (core §7, step §6), any issue a folder cites with its severity, and the unknowns (step §7, core §9); the issues register itself is for the implementation stage |
| Q6 | **How would we know it worked?** | Data (through the data connector): name the metrics or queries |
| Q7 | **Is the benefit worth the total cost?** Building it, running it, and the work it shifts onto other people. | The principles files above; give a rough judgement and leave the estimate to implementation planning |
| Q8 | **What happens outside the normal case?** Exceptions, abuse, partial completion, failure. Who handles what's left? | The folder's actions (what each actor is told on failure, who holds the case) and its design hazards; name the other cases you expect, and the implementation stage settles them in code |
| Q9 | **What do we know, and what are we assuming?** Which uncertain assumption could overturn the solution? | `01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; data |

Other global files, when needed:
- wording: `00-global-context/Wiom-Operational-Terminology.md` (and `Wiom-System-Terminology.md` for systems);
- what an actor will actually do: `01-solution-context/13-CSP-Persona.md` and `14-Customer-Persona.md`;
- how the platform fits together: `00-global-context/03-Wiom-Platform-Overview.md`.

## What the labels mean

| Label | Meaning | How to treat it |
|---|---|---|
| `UNKNOWN` | Code doesn't settle it | Ask, or query data. Never fill it with a default. |
| `inferred` | The folder's author reasoned it from code | A hypothesis: check it before it carries weight |
| `code default` | The value the service uses when no environment sets one. The folders never state what production sets: production configuration is out of scope | Treat it as the code's value, not the live one |

**Main path.** Where a remote flag or an experiment picks the path, the folder describes the path the `code default`
takes as the main path and the others as business branches (an owner ruling). A
feature that exists in code but is off by default is a branch, not the norm: check which before a design rests on it.

Unlabelled facts are what the code shows at the date read. The folder never says what is fixed: decide that from
the files named under Q3.

## Reasoning beyond the code

People act on what they gain or lose and on what they can see, and they work around gaps.
- **Play each actor.** Use the personas and the core's actors. Ask what a CSP owner, a Technician or a customer
  would actually do, given what they're told. Look for workarounds.
- **Check core §9 (unknowns, and where reality may differ)** against data.
- **Built doesn't mean it fires.** A flow that looks complete in code may stall in practice.

## What to produce

1. **Answers to Q1–Q10**, citing the folder sections, diagrams or global files used.
2. **At least three options:** one that removes or merges a step, and one at a different place in the journey.
3. **The recommended option**, as changes to rules, states, information flow, money and who does what (not code),
   with what else moves (Q4), a rough cost and the work it shifts (Q7), and the cases outside the normal path you
   expect (Q8).
4. **Known and assumed** (Q9): the assumption that could overturn it, and the data queries that would test it.
5. **Questions for a person**, and **what the implementation stage must confirm in code.**
