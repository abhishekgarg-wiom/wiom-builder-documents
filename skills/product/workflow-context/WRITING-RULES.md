# Workflow folder writing rules

Every agent that writes or edits a workflow context folder follows this file. It holds the rules every folder
shares: how to write, what counts as a state, the words a folder uses about itself, labels, severity and set
phrasings. Each folder's own words (its rules, branches and the identifiers behind them) live in that folder's
`<SLUG>-TERMINOLOGY.md`, built from `TERMINOLOGY-TEMPLATE.md`; its states live in its `02-lifecycles.md`. Together they keep the words the same, so an agent
that reads two folders never meets two names for one thing.

**Contents:** [Which file wins](#which-file-wins) · [Plain writing](#plain-writing) ·
[Abbreviations](#abbreviations) · [States](#states) · [Folder terms](#folder-terms) · [Labels](#labels) · [Severity](#severity) ·
[Switch states](#switch-states) · [Set phrasings](#set-phrasings) · [Writing rules](#writing-rules) ·
[Proposing a new term](#proposing-a-new-term)

## Which file wins

1. `context/00-global-context/Wiom-Operational-Terminology.md` decides every business word: actors, work
   items, money, the customer, the CSP. Words never to use in prose: its §8 (deprecated terms, and the "Banned,
   never used" line under it), and the "Banned:" and "Deprecated:" notes in every row's Usage rule cell.
2. `context/00-global-context/Wiom-System-Terminology.md` decides system names and owners (Asset Custody OS,
   TAS, Compensation OS…), acronyms, and what each system owns. Its §6 lists retired system names and expansions;
   its §9 names the legacy systems.
3. **This file** decides the words a workflow folder uses about itself: its parts, its labels, and how it
   phrases common facts.
4. **The folder's `<SLUG>-TERMINOLOGY.md`** decides that workflow's own words: plain names for its rules,
   business branches, actions and records, each with the code identifier behind it. It never redefines a word from
   1–3. **States are the exception:** they keep their exact code values and live in `02-lifecycles.md`.

**Shared words.** A word two folders use has **one home**: the upstream folder, by the direction of core §8's
hand-off (the folder that hands the case on). The other folder's terminology row gives the plain name and "see
`<folder>` terminology" instead of a definition, so the two can't drift apart. One identifier gets the same plain
name in every folder; `scripts/lint-terms.py` reports a split as `TERMSPLIT:`. If two folders already disagree:
where the names are wordings of one meaning, the home folder's name wins and the other row links to it; where the
identifier is a different thing in each folder (two services' flags of one name), each row says so and names the
other folder; where the two names are both reasonable and mean the same, ask the owner.

Owner rulings that are not terms (scope, what counts as a defect, how a flow is described) are in
`context/_maintainer/RULINGS.md`. They bind every folder.

**Identifiers** (events, parameters, rule codes) keep their code spelling, even when they hold a retired word.
Give each one once, in backticks, in the folder's terminology file. The rest of the folder uses only the plain
name. A service or repository name may appear only there, in the Identifier column, behind a plain name. States
follow their own rule, below.

**Operational Terminology wins on any word** (`context/context-index.md`, rule 1). **Ask the owner** when a global
file disagrees with the code, when two folders name one thing differently, or when a word's meaning or expansion is
unclear. Don't pick one.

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

## Abbreviations

**Use an abbreviation only where a terminology file defines it,** and follow that file's usage rule for it. Wiom
uses some abbreviations every day, and spelling them out reads worse.

An abbreviation may be written when it is one of these:
1. **A term or acronym in the global terminology files**: CSP, TAS, IVR, FPN, UAF, OTP, PayG, RWGKN, TAT, NAS ID,
   UPI ID, ISP renewal and the rest of their tables. Follow each one's usage rule: never expand the never-expand
   ones (CSP, TAS, IVR, FPN, PTL, RWGKN); qualify SD with its payer (the checker checks this); write TAT only with
   both ends of the leg; write **UPI ID**, never UPI alone.
2. **A code the workflow uses as a name**, defined in §1–3 of the folder's terminology file with its meaning:
   booking groups (J2, J3, I3), rule codes, stage codes. Define it there once; then use it. A term listed only under
   "Proposed terms" is not yet defined.
3. **A common abbreviation with its standard meaning**: SMS, PIN, PDF, URL, API, GST, KYC, TDS, PAN.

Everything else is spelled out, or, if Wiom uses it, defined in the folder's terminology file (and proposed for a
global file if it isn't only this workflow's). Never invent an abbreviation, and never expand one a terminology file
says not to. If an expansion is unclear or unrecorded, ask the owner.

A state value (below) and an identifier in backticks are not prose and keep their code spelling. Diagram participant
ids are not shown to the reader; their labels follow this rule. `scripts/lint-folder.sh` reports an abbreviation that
no terminology file defines as `ABBREV:`.

## States

**A state is a value the code stores in a status field and moves between.** Nothing else is drawn or named as a
state. Never invent one; if a field's values can't be found in code, write `UNKNOWN`.

1. **Write each state as the code's name for the value, in uppercase,** without backticks: DEPLOYED,
   CUSTOMER_RECOVERY_PENDING, PROOF_SUBMITTED. Never an uppercased plain name ("AWAITING RECOVERY"): it looks like
   a code value and isn't one. A state value keeps its code spelling (an exit stage S4 stays S4).
   When the code doesn't name the value in uppercase:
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
| **lead** | A checker's or grader's finding, for the author to re-derive from code. Maintainer and run files only, never a folder's main files, where "lead" is a retired business word (Operational §8: use Booking). | |

## Labels

Use only these, exactly as spelled:

| Label | Meaning |
|---|---|
| `UNKNOWN` | Code doesn't settle it. List it in the step's or the core's unknowns, with who or what can settle it. |
| `inferred` | The author reasoned it from code rather than seeing it directly. Use sparingly. |
| `code default` | The value the service uses when no environment sets one: the in-repo base config's fallback (`${X:6}` in `application.yml` → 6) where one exists, else the literal in the source. Profile files (`application-prod.*`, `-qa`) are production configuration, out of scope (`TEMPLATE.md` rule (4)). Where the fallback and the literal differ, the folder states the fallback and `_maintainer/builder-notes.md` records the literal. |

Write `code default` in backticks, as the lint checks. Everything else in the folder is what the code shows at the refs read; it needs no label. Never write a number
that only data can give. Never write that behaviour is "fixed" or "required": the global context decides real
limits. Don't label intent ("deliberate", "accidental").

## Severity

Severity is used in `_maintainer/issues-register.md` (heading format and status words: `TEMPLATE.md`,
"_maintainer"). **Critical** issues appear in the folder as **design hazards**: one line each in step §6 and core
§7. Elsewhere in the main files, any issue may be cited by id **with its severity**: "ISS-BOOKING-70 (High)". A
withdrawn issue is never cited.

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
| **remote flag** | A value set at run time from outside; its live value is out of scope (`TEMPLATE.md` rule (4)) |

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
| A value | "a 7-day deadline (`code default`)" |
| An identifier | In the folder's terminology file only: "day-15 lapse check · `R15`". Elsewhere, "day-15 lapse check". |
| A clash of meaning | In the terminology file's "Words that clash": "`RECOVERED` · here: the customer kept the service, not the Netbox coming back" |

## Writing rules

1. **Don't coin terms.** Use the terminology files, this file and the folder's terminology file.
2. **Never use a retired or banned term** in prose.
3. **Give an identifier once, in the folder's terminology file**, then use the plain name everywhere. Gloss it there
   when it clashes with a workflow word.
4. **Name the actor and the system** in every sentence about a change of state. Never write "the system".
5. **Use the switch states above,** and no others.
6. **Give every absolute its scope.** "Only", "never", "always", "no record" and "none" say where they hold. A claim
   about a handler holds in every state of the record it receives, or says in which (the handler × state table goes
   in `sources.md`). A claim about an outcome a payout reads covers every sub-status and what it pays. A negative
   about what an actor sees names where it was looked for (the interface inventory), or is UNKNOWN. This rule and
   rule 12 are the one home of the wiring and state-space rules; the prompts point here.
7. **Give every value its source and its unit as the binding code reads it.** A Spring `Duration` given a bare
   number with no unit is read as milliseconds: 86400 is 86 seconds, not a day. `scripts/duration-bindings.py`
   lists such bindings in a snapshot.
8. **Use the labels above,** exactly as spelled, and no intent labels.
9. **Describe information, not screens.** No layouts, links or routing; wording only as `TEMPLATE.md` ("What goes
   in", exception 1) allows: quote such a message and say whether the server does it.
10. **Give separate systems separate names.** Don't use near-synonyms such as "the older flow" and "the legacy
    record" for different things.
11. **Abbreviations only where a terminology file defines them** ([above](#abbreviations)).
12. **Name the live sender and the reader.** A trigger, guard or field is a fact only with what sends or calls it
    and what reads it and acts on it. A guard on a path nothing calls, or a field nobody reads, is written as such.
    **Live** means a caller or sender exists in the code read at the pinned refs; whether it runs in production is
    out of scope (`TEMPLATE.md` rule (4)).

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
