# Workflow folder writing rules

Every agent that writes or edits a workflow context folder follows this file. It holds the rules every folder
shares: how to write, what counts as a state, the words a folder uses about itself, labels, severity and set
phrasings. Each folder's own words (its rules, branches and the identifiers behind them) live in that folder's
`<SLUG>-TERMINOLOGY.md`, built from `TERMINOLOGY-TEMPLATE.md`; its states live in its `02-lifecycles.md`. Together they keep the words the same, so an agent
that reads two folders never meets two names for one thing.

**Contents:** [Which file wins](#which-file-wins) · [Plain writing](#plain-writing) ·
[No abbreviations](#no-abbreviations) · [States](#states) · [Folder terms](#folder-terms) · [Labels](#labels) · [Severity](#severity) ·
[Switch states](#switch-states) · [Set phrasings](#set-phrasings) · [Writing rules](#writing-rules) ·
[Proposing a new term](#proposing-a-new-term)

## Which file wins

1. `context/00-global-context/Wiom-Operational-Terminology.md` decides every business word: actors, work
   items, money, the customer, the CSP. Its §8 lists retired and banned words. Never use them in prose.
2. `context/00-global-context/Wiom-System-Terminology.md` decides system names and owners (Asset Custody OS,
   TAS, Compensation OS…), acronyms, and what each system owns.
3. **This file** decides the words a workflow folder uses about itself: its parts, its labels, and how it
   phrases common facts.
4. **The folder's `<SLUG>-TERMINOLOGY.md`** decides that workflow's own words: plain names for its rules,
   business branches, actions and records, each with the code identifier behind it. It never redefines a word from
   1–3. **States are the exception:** they keep their exact code values and live in `02-lifecycles.md`.

**Identifiers** (events, parameters, rule codes) keep their code spelling, even when they hold a retired word.
Give each one once, in backticks, in the folder's terminology file. The rest of the folder uses only the plain
name. States follow their own rule, below.

**If two of these files disagree, or a word's meaning or expansion is unclear, ask the owner.** Don't pick one.

## Plain writing

1. **Use a short word, not a long one.**

   | Write | Not |
   |---|---|
   | use | utilise, leverage |
   | show | demonstrate, indicate |
   | about | approximately |
   | end | terminate |
   | help | facilitate |
   | need | require |
   | start | commence, initiate |
   | before | prior to |
   | after | subsequent to |
   | to | in order to |
   | enough | sufficient |
   | about (a topic) | regarding |
   | more | additional |
   | check | validate (except when you quote a check by name) |

2. **Use the active voice. Name who acts.** Write "TAS closes the task", not "the task is closed". If nobody
   knows who acts, say so: "something (UNKNOWN) closes the task".
3. **Cut every word that adds nothing.**
4. **One idea per sentence.** Keep most sentences under 25 words.
5. **No jargon** where a plain word does the job, apart from the terms in the terminology files.

## No abbreviations

Spell every word out. Only two kinds of abbreviation may stay:
1. **Never-expand names** in the terminology files: CSP, TAS, PTL, RWGKN, IVR (the masked-calling system), and OS
   inside a system's name (Asset Custody OS).
2. **Canonical terms that contain one**, exactly as the Operational Terminology file defines them: ISP, ISP plan,
   ISP renewal, NAS ID, PPPoE ID, UPI ID, IVR call, Wiom CX team, TAT breach.

The owner ruled IVR and UPI ID on 2026-10-06; until the global terminology files carry them, this list is the
record.

Everything else is spelled out:

| Don't write | Write |
|---|---|
| SD, CSP SD | Security Deposit (the CSP's) |
| customer SD | customer security deposit |
| CAEO | Customer Access Entitlement OS (owner ruling, 2026-10-06) |
| CRV, RV, FPV | the full name from the System Terminology file (Customer Recharge Validator…) |
| UPI (alone), KYC, OTP, TDS | the words (Unified Payments Interface, identity check, one-time password, tax deducted at source) |
| rule codes (R15, R25) | the plain name from the folder's terminology file |
| ID (alone) | identifier, or the name of the thing (account, order) |
| SLA, TAT (alone) | the committed time, or the turnaround time ("TAT breach" stays: it is canonical) |

A state value (below) and an identifier in backticks in the folder's terminology file are not prose and keep
their code spelling. Diagram
participant ids are not shown to the reader; their labels follow this rule. If an expansion is unclear or
unrecorded, ask the owner. `scripts/lint-folder.sh` reports every other abbreviation as `ABBREV:`.

## States

**A state is a value the code stores in a status field and moves between.** Nothing else is drawn or named as a
state. Never invent one; if a field's values can't be found in code, write `UNKNOWN`.

1. **Write each state as the code's name for the value, in uppercase,** without backticks: DEPLOYED,
   CUSTOMER_RECOVERY_PENDING, PROOF_SUBMITTED. Never an uppercased plain name ("AWAITING RECOVERY"): it looks like
   a code value and isn't one. A state value is exempt from the no-abbreviation rule (an exit stage S4 stays S4).
   When the code doesn't name the value in uppercase (owner ruling, 2026-10-08):
   - a C# or other mixed-case enum, or a lowercase stored string: uppercase the code's name (`Open` → OPEN,
     `pending` → PENDING) and give the exact stored form in the Meaning column ("stored as `pending`");
   - a bare number with no name in code: the field name plus the number (TIER_2), marked "no name in code";
   - a value sent between systems that differs from the stored one: use the stored value; note the other in
     Meaning;
   - one enum shared by several task families or workflows: list every value, and mark those this workflow never
     reaches "reached in other workflows".
2. **Name the lifecycle with the state** wherever another record uses the same word: `Pickup task: FAILED`,
   `Netbox custody: LOST`. In tables and references, always.
3. **Not states:** reasons and resolution types (a pickup closed with resolution "picked"), flags, badges or
   conditions the code computes but doesn't store, money entries, and workflow steps. Show them as conditions on a
   transition, or as plain words. Their code names are identifiers: give each once in the folder's terminology
   file, and use the plain name elsewhere.
   **An app's own display status** (a client enum mapped from the stored state) is not a state either. What the
   actor sees belongs in `01-actions.md`, including any mapping that misleads (an unknown value shown as
   "verification pending").
4. **One field, one lifecycle.** Two status fields on one record are two lifecycles. Another system's copy of the
   same entity is its own lifecycle, with a line on how it stays in step.
5. **Gloss a misleading code word once,** in the lifecycle's states table (IDLE: in the CSP's stock). Then use the
   value.

**References** join the folder's two views. Use exactly these forms:

| Thing | Form | Example |
|---|---|---|
| A state | `Lifecycle: STATE` | Pickup task: IN_PROGRESS |
| A transition | `Lifecycle: FROM → TO` | Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST |
| A new record | `Lifecycle: (new) → TO` | Pickup task: (new) → PENDING_PICKUP |
| An action | `Interface: action` | CSP app: report unable |

This table is the one home of the reference forms. The lint checks that every `Lifecycle: STATE` and
`Lifecycle: FROM → TO` resolves in `02-lifecycles.md`, and that every UPPER_SNAKE word is a known state. It does
not check `Interface: action` references; the checker does.

## Folder terms

| Term | Meaning | Don't write |
|---|---|---|
| **workflow** | One end-to-end flow a case moves through, named by its inventory slug | process, journey (as the name of the whole) |
| **workflow step** | One span of the workflow an actor would recognise, with its own step file. Write "workflow step" on first use in a file, then "step". | stage, phase, card, module |
| **action** | One thing an actor does inside a workflow step | step (for an action) |
| **decision point** | A moment where an actor or a system chooses what happens next | branch or fork (alone); a **business branch** is where the case goes after one |
| **entity** | A business thing the workflow tracks (Netbox, pickup task, connection) | object |
| **lifecycle** | One stored status field of an entity, its states and its transitions. An entity can have several. | state machine (in the folder) |
| **state** | A value the code stores in a status field (see [States](#states)) | status (for a reason or a flag) |
| **transition** | A move from one state to another, with its trigger and condition | |
| **information flow** | What each actor sees or hears, when, and what they can do | UX, experience, UI (when you mean what someone is told) |
| **mismatch** | A moment when what an actor is told differs from what the system knows | discrepancy, inconsistency |
| **interface** | An app, screen, tool, chat or call an actor uses: the "Interface" in `Interface: action` | surface, touchpoint, UI |
| **hand-off** | A point where this workflow passes a case or a record to another workflow, or takes one from it (core §8) | interface or integration (for this), dependency (for the edge itself) |
| **shared record** | A record more than one workflow reads or writes | common data |
| **lever** | A setting or a rule a solution could change | knob, config (alone) |
| **design hazard** | A Critical defect a design must not rely on, extend or expose: a trust or permission gap, money paid wrongly or twice, or a corrupted record | landmine, blocker |
| **issue** | Any defect in what the code does today; all issues live in `_maintainer/issues-register.md` | bug (in the folder), problem (that is the agent's input) |
| **business branch** | A normal way a case leaves the main path (the customer recharges; the CSP reports unable). Kept in the folder, unlike failure handling (see `TEMPLATE.md`, "What goes in"). | exception (for a branch), edge case |
| **systems map** | The core's diagram of apps and systems and what passes between them (no table) | architecture diagram |
| **problem router** | The core's table from reported symptoms to the actor section, lifecycle and workflow steps to read | index, lookup |
| **builder note** | Detail or a defect that changes no design (routing, analytics, wording `TEMPLATE.md` leaves out), kept for the next stage | |
| **interface inventory** | The closed list in `_maintainer/interfaces/` of every interface the workflow touches, each ended as an action row or "not design-level" | surface list |
| **precedent** | Another workflow or module that already meets a similar need | |
| **workflow terminology file** | A folder's `<SLUG>-TERMINOLOGY.md`: its own words, each with its code identifier | glossary, vocabulary |
| **owner** (of a truth) | The system whose record is the source of truth for a fact | master, source system |

## Labels

Use only these, exactly as spelled:

| Label | Meaning |
|---|---|
| `UNKNOWN` | Code doesn't settle it. List it in the step's or the core's unknowns, with who or what can settle it. |
| `inferred` | The author reasoned it from code rather than seeing it directly. Use sparingly. |
| `code default` | A value set in code; production may differ |
| `prod config` | A value read from a production config file in the repo |

Everything else in the folder is what the code shows at the refs read; it needs no label. Never write a number
that only data can give. Never write that behaviour is "fixed" or "required": the global context decides real
limits. Don't label intent ("deliberate", "accidental").

## Severity

Severity is used in `_maintainer/issues-register.md`. Only **Critical** issues appear in the folder, as **design
hazards** (one line each in the step they affect).

| Severity | Meaning | What a solution must do |
|---|---|---|
| **Critical** | A trust or permission gap; money paid wrongly or twice; a record corrupted | Must not rely on it, extend it or expose it more |
| **High** | The flow breaks, stalls, or misleads an actor | Must account for it |
| **Medium** | A real defect with a workaround, or a narrow reach | Should account for it |
| **Low** | A minor gap that still affects a decision | Note it |

Don't write "landmine", "blocker" or "P0".

## Switch states

Use exactly one of these when something is not active:

| Write | Means |
|---|---|
| **removed in code** | The code is deleted or commented out; turning it on needs a release |
| **build flag** | A value fixed when the app or service is built |
| **remote flag** | A value set at run time from outside; give the prod value or write UNKNOWN |
| **off in prod config** | A production config file in the repo turns it off |

Never write a bare "switched off", "disabled" or "turned off".

## Set phrasings

| Fact | Write it like this |
|---|---|
| A change of state | "**Asset Custody OS moves** Netbox custody from CUSTOMER_RECOVERY_PENDING to LOST." Name the system. |
| An event | "**TAS emits** *pickup completed* when the CSP's scan matches." Name the emitter and the moment. |
| What an actor sees | "**The CSP sees** a ₹200 warning **before** choosing a reason." Name the actor and the moment. |
| What an actor is not told | "**Nothing tells** the customer that the refund failed." |
| An absolute | "**On the CSP app's home feed**, only one line shows." Give the scope first. |
| Who handles a leftover case | "**Nobody** handles a final photo rejection: no queue, no alert." Say "nobody" when nobody does. |
| What an app offers | "While Pickup task: IN_PROGRESS is past its deadline, **the CSP app shows no** change or report-unable action for a pickup someone else holds." Say what the actor can and cannot do. |
| A value | "a 7-day deadline (**code default**; prod UNKNOWN)" |
| An identifier | In the folder's terminology file only: "day-15 lapse check · `R15`". Elsewhere, "day-15 lapse check". |
| A clash of meaning | In the terminology file's "Words that clash": "`RECOVERED` · here: the customer kept the service, not the Netbox coming back" |

## Writing rules

1. **Don't coin terms.** Use the terminology files, this file and the folder's terminology file.
2. **Never use a retired or banned term** in prose.
3. **Give an identifier once, in the folder's terminology file**, then use the plain name everywhere. Gloss it there
   when it clashes with a workflow word.
4. **Name the actor and the system** in every sentence about a change of state. Never write "the system".
5. **Use the four switch states,** and no others.
6. **Give every absolute its scope.** "Only", "never", "always", "no record" and "none" say where they hold. A claim
   about a handler holds in every state of the record it receives, or says in which (the handler × state table goes
   in `sources.md`). A claim about an outcome a payout reads covers every sub-status and what it pays. A negative
   about what an actor sees names where it was looked for (the interface inventory), or is UNKNOWN. This rule and
   rule 12 are the one home of the wiring and state-space rules; the prompts point here.
7. **Give every value its source.**
8. **Use the four labels,** exactly as spelled above, and no intent labels.
9. **Describe information, not screens.** No layouts, links or routing; wording only as `TEMPLATE.md` ("What goes
   in", exception 1) allows: quote such a message and say whether the server does it.
10. **Give separate systems separate names.** Don't use near-synonyms such as "the older flow" and "the legacy
    record" for different things.
11. **No abbreviations** beyond the two kinds [above](#no-abbreviations).
12. **Name the live sender and the reader.** A trigger, guard or field is a fact only with what sends or calls it
    and what reads it and acts on it. A guard on a path nothing calls, or a field nobody reads, is written as such.

## Proposing a new term

If no terminology file and not this file has the word you need:
1. use a plain description in the folder;
2. if the word is only this workflow's (a rule, a branch, an action, a record), add it to the folder's
   terminology file (states go in `02-lifecycles.md`, never there);
3. if the word belongs to the business or the platform, list it in the folder's terminology file under
   "Proposed terms", with a one-line definition, and say so in your reply. The orchestrator records it in the
   run's provenance and takes it to the owner.

The owner adds a proposed term to the global terminology file or rules on it. Folders never put a word into the
global files on their own.
