# Customer OS sources

Contents: Where to read · Source files · Who owns what · Which sections for which check · Parameters · Precedence · Unsettled text · Language lock · Known problems

## Where to read

- `customers-os`, and only: `os-specs/*.md`, `proposals/register.md`, `proposals/entity-model-rulings.md`. Checked at commit `94a5929a7881383f88bb7b5431867cc30d4c1801`. Never the repo's `workflows/`, `prd/`, `consumer-feedback/` or other `proposals/` files: they are another team's build documents, not the OS.
- Context files: `11-Wiom-Customer-OS-Principles-WIP.md` and the two terminology files. The operational terminology file outranks file 11 on wording.
- **Never** `02-os-context/02-customer-os/` in the context files. It is the June 2026 generation, with other states and rules, and engineering does not use it.

In `## Files read`, write customers-os files as `customers-os:<path>`, and the others by their file name.

## Source files

| File | What it owns |
| --- | --- |
| `os-specs/README.md` | What the folder is (a byte-for-byte copy of the owner's PRD kit), which file holds what, the change history. Read first |
| `os-specs/global-rules-and-gates.md` | What all eight OSes share: §1 Format (what a rule and a state are), §2 Constitution (C1–C4, P1–P13, entity tiers, the four gates), §3 entities overview and the service instance's states, §4 the global rules, §5 merged rules, §6 what changed in each OS file, §7 where every rule lives, §9 every ruling and what is still open |
| `os-specs/entity-register.md` | Every customer-side entity, its identifier, what it is and its owner (§1), the facts each stores (§2), and the shared value lists: booking endings, refund statuses, ledger, refund reasons, obligation statuses (§3). Wins for entities and attributes |
| `os-specs/invariants.md` | INV-01 to INV-19: promises that hold in every state, on every screen and in every workflow (§3), how a PRD answers them (§2), rejected candidates (§4) |
| `os-specs/exceptions.md` | Every EX- record: which build step breaks which invariant or rule, what the customer sees meanwhile, who approved it, until when, review date |
| `os-specs/ancillary-services.md` | Backend services outside the OSes that workflows call (polygon, serviceability, offer, payment, Kapture, the CSP connection request) |
| `os-specs/milestones.md` | What M1–M6 carry. Context for an exception's dates only, never a rule |
| `os-specs/cm-rules-and-gates.md` | CM OS: the person (`customer_id`), person states, the person-level ledger, identity and phone binding |
| `os-specs/b2i-rules-and-gates.md` | B2I OS: mints the service instance at final booking intent; the install journey on the booking |
| `os-specs/continuity-rules-and-gates.md` | Continuity OS: the live service instance's lifecycle, postures, the customer entitlement |
| `os-specs/closure-rules-and-gates.md` | Closure OS: the ending of a service that reached ACTIVE, the closure conditions, a closure's custody outcome (two machines never merged) |
| `os-specs/recovery-rules-and-gates.md` | Recovery OS: the recovery case in four dimensions, closure readiness, escalation |
| `os-specs/sq-driver-rules-and-gates.md` | SQ Driver: quality truth on the connection, emitted at the service instance |
| `os-specs/rs-rules-and-gates.md` | RS OS: the relationship classification, a classifier that never acts |
| `os-specs/arr-rules-and-gates.md` | ARR OS: the at-risk resolution case and its terminal outcomes |
| `proposals/register.md` | Accepted amendments (`AMD-…`), parameters (`PROPOSED-WFnn-Pnn`) and events, each with its governor ruling and date |
| `proposals/entity-model-rulings.md` | Owner rulings every Customer OS PRD cites (E1–E21, W-rows, MS-rows, build order B-1 onward). Later rows win where they conflict |
| `11-Wiom-Customer-OS-Principles-WIP.md` | The filter (§2), the four that do not bend (§3), commitment or setting (§4), the eleven principles (§5), what we owe (§6), settled questions (§7), drift signs (§8), how to use it all (§9, the only binding section) |

Each per-OS file has the same shape: a one-line doctrine quote and governed entity at the top, `## Entity and attributes`, `## States` (qualify, disqualify, clock), `## Rules`, `## Changed by the split`. Recovery has dimensions instead of one state table. The header line of each file names its author; the OS owner is in `shared/os-owners.md`.

## Who owns what

Use this to find the owning OS of each part. The full answer is `entity-register.md` §1, Owner column, which wins.

| Entity or fact | Owner | Read |
| --- | --- | --- |
| Person (`customer_id`), phone binding, person state, person-level ledger (refunds, obligations), stored trust signal | CM OS | `cm-rules-and-gates.md`; CM-24 in `global-rules-and-gates.md` §4.5 |
| Booking (`booking_id`) and its status | Booking service, outside the OSes; B2I runs the install journey on it (`b2i_state`) | `global-rules-and-gates.md` §2 entity tiers note |
| Service instance: mint, si:ATTEMPTING, si:NOT_ACTIVATED | B2I OS | `b2i-rules-and-gates.md`; `global-rules-and-gates.md` §3.1 |
| Service instance from si:ACTIVE; customer entitlement; posture | Continuity OS | `continuity-rules-and-gates.md` |
| Ending of a live service (si:CLOSURE_COMPLETED); closure custody outcome | Closure OS | `closure-rules-and-gates.md` |
| Recovery case | Recovery OS | `recovery-rules-and-gates.md` |
| Quality reading on the connection | SQ Driver | `sq-driver-rules-and-gates.md` |
| Relationship classification; at-risk case | RS OS; ARR OS | `rs-rules-and-gates.md`; `arr-rules-and-gates.md` |
| Payments, refunds paid out; parameters the register gives to "Payment OS" | Payment service (no Payment OS file); CM holds what is owed. Write `(owner: Payment OS, register)` and judge such a part on its register row, the Constitution and `domain` | `ancillary-services.md`; CM-24 |
| Connection (`connection_id`), Netbox (`netbox_id`); what a CSP does, earns, sees or is told | CSP side: consumed, never authored | Write an `os-side` finding if `Side:` lacks the CSP side |

## Which sections for which check

| Check | Read | Look for |
| --- | --- | --- |
| `objectives` | The doctrine quote and governed entity at the top of each touched OS file; `global-rules-and-gates.md` §4.8 RS-02/03 and ARR-26 | An OS aimed at an outcome (retention, recharge rate, save rate, NPS) instead of the truth it holds; "B2I OS captures truth. It does not manufacture conversions." |
| `principles` | `global-rules-and-gates.md` §2 Constitution (C1–C4) and Operating principles (P1–P13); file 11 §3, §5, §7 and §9 as reasoning | A break of a C-rule or P-principle; a reopened settled question (auto-confirm on silence, a save rate, flagging non-recharge, telling them they are at risk, an offer to leavers, the survey score as an input, prioritising high-value customers); value that disappears without a decision |
| `primitives` | `global-rules-and-gates.md` §2 Entity tiers, "What each OS keys to", the person / service split note, the four gates | Memory, ledger and trust on the person; quality, posture, classification and custody on one service instance; `product_id` fixed on a service instance; the service instance minted by B2I at final intent, never at login |
| `rules` | `invariants.md` §3 (each INV row: statement, precise form, scope); `global-rules-and-gates.md` §4; `## Rules` of each touched OS file; `exceptions.md` §2 for any EX record the document cites; `register.md` and `entity-model-rulings.md` for any later ruling on the rule; `register.md` for any number (`#parameters`) | The INV precise form (Show, Hold or block, Always); an EX record that is not in force or does not match |
| `capability` | `## Entity and attributes` of each touched OS file; `ancillary-services.md`; `global-rules-and-gates.md` §2 four gates | A second copy of something an OS or ancillary service gives; new OS content that passes none of the four gates (state, event, invariant, doctrine) belongs in a workflow |
| `states` | `## States` of each touched OS file (qualify, disqualify, clock, `terminal`); `global-rules-and-gates.md` §3.1 and §1 Format | Transitions belong to the workflow and are free; what qualifies or disqualifies a state, and terminal states, are not |
| `entities` | `entity-register.md` §1 and §2 (wins); §3 value lists for any status or reason the document names; `entity-model-rulings.md` | Booking vs service instance; si:ACTIVE vs con:FUNDED_ACTIVE; NOT_ACTIVATED vs closure; a sum owed put on the service instance instead of the person's ledger |
| `source-of-truth` | Canonical Customer Truth (C1); `invariants.md` INV-09, INV-01, INV-02; CM-24; `entity-register.md` §1 Owner column | A second record of a fact or a sum owed |
| `terms` | `entity-register.md` names and value lists; state names with prefixes in `global-rules-and-gates.md` §3.1; the terminology files | `#language-lock` |
| `ac-vs-os` | For each AC: the state's qualify and disqualify cells, the rule it touches, the INV precise form, `entity-register.md` §3 value lists | An AC whose Given, Then, status or message differs from the OS |
| `domain` | `global-rules-and-gates.md` §2 "What each OS keys to" and the split test at the top of the file; each OS file's doctrine quote | Closure judging departure; RS acting; a rule about one OS placed in another |
| `architecture-sla` | SLA rules and clocks: B2I-21, CLO-24, SQ-17, INV-14, the Clock column of each `## States`; `global-rules-and-gates.md` §2 entity tiers and §1 "What is not in here" | Architecture limits and service-level values are not in these sources: report `not covered by the sources` for them |

## Parameters

The OS files hold no values: "Categories Are Doctrine. Thresholds Are Parameters." (P2). Rules cite a parameter by ID only.

- **Accepted values** are in `proposals/register.md`, kind `parameter`: ID (`PROPOSED-WFnn-Pnn`), summary with value, class (`Fixed` or `Configurable` with a range, where stated), owning OS, governor ruling and date.
- **`CP-…` parameters** are named in rules but their values sit in the locked specs, which are not in your sources: name the ID; the value is `not covered by the sources`.

**The allowed range** (`prd-os-review-core/checks.md#rules`): the stated `Configurable` range; where none is stated, any value a new governor ruling in `register.md` may set. A rule that fixes the category itself (what is measured, or that a clock exists) is doctrine, not a parameter.

| A value change | Verdict and Rule | Who answers |
| --- | --- | --- |
| Inside a stated `Configurable` range | `PASS WITH CONDITIONS`; `os-parameter` | `OS owner`: the condition names the parameter ID (no new ruling needed); on the small path the OS owner signs off (`contract#ids-and-open-items`, small-path sign-off rule) |
| Outside a stated `Configurable` range | `CONFLICT`; `os-rule` (`checks.md#rules`) | by `prd-os-review-core` |
| A change to a `Fixed` value, or to one with no stated range (accepted or `CP-…`) | `PASS WITH CONDITIONS`; `os-parameter` | `OS owner`: a new governor ruling in `register.md` |
| A new number the document makes up that a rule says must be a parameter | `PASS WITH CONDITIONS`; `os-parameter` | `OS owner`: propose it as a parameter of the owning OS |
| A change that removes or bypasses a clock, or turns a parameter into doctrine (or the reverse) | `NEEDS AMENDMENT` (or `CONFLICT` before option B); `os-rule` (`os-rule-asserted` on service state, `os-money` on money) | by `prd-os-review-core` |

A value that moves money (a fee, refund or debit amount) is owner-list item 3: Who answers `owner`, and the finding names the Customer OS owner too. The level still follows the table.

## Precedence

From `customers-os` `CLAUDE.md`, less the workflow PRDs, which are not your sources:
1. The OS wins over the document. Nothing the document says excuses a difference, with one exception: an EX record in `exceptions.md` that is in force (`#unsettled-text`) and whose `breaks` and *where* match the part. Cite its EX ID.
2. `proposals/register.md` and `proposals/entity-model-rulings.md` win over `os-specs/` where a ruling is newer than the rules files: compare the ruling's date with the rules files' change history in `os-specs/README.md` and `global-rules-and-gates.md` §9. Inside the rulings file, later rows win.
3. Inside `os-specs/`: `entity-register.md` wins for entities and attributes; `global-rules-and-gates.md` wins for its rules and the shared sections (Format, Constitution); each OS file wins for its own rules, states and gates.
4. `customers-os` wins over file 11 where they differ: engineering builds against it.
5. Across sides, the owner of the entity wins. The customer side consumes the connection and the Netbox and never authors them.
6. If two sources still disagree, do not pick one. List it under `## Problems found in the sources`, give the part `CANNOT DETERMINE`, Who answers `OS owner`.

B2I: trust `b2i-rules-and-gates.md` on the state model (slot chosen at payment). Older slot-proposal states in any other text are void.

Cite C-rules by name with the number ("Canonical Customer Truth (C1)"): `global-rules-and-gates.md` §2 warns that two numberings are in use.

## Unsettled text

Not a rule, and not refused either:
- rule rows tagged `revisit` (or `r` in a live-rules list);
- items in `global-rules-and-gates.md` §9 "Still open";
- an amendment, parameter or event ID (`PROPOSED-…`, `AMD-…`) that `register.md` does not show as `Accepted`. A rule that only cites a parameter ID is settled; the value may not be in the sources.

**Exception records.** An EX record excuses a break only if its status is `on hold` or `permanent`, its `review_by` has not passed without renewal, and its `breaks` and *where* match the part. A `proposed` record, or one past `review_by`, excuses nothing: the break is a `CONFLICT`.

File 11 is a working draft: only §9 binds; the rest is a way of reasoning. A finding that rests only on its reasoning sections takes one step lower confidence and says so. Its §9 also says never to cite it to whoever asked: keep it in the Evidence column only.

## Language lock

Entity and state names as `entity-register.md` and the OS files spell them, with prefixes where they could be confused (`si:ACTIVE`, `b2i:INSTALL_COMPLETED`, `con:FUNDED_ACTIVE`, `cm:ACTIVE`). Never "lapsed customer" (CON-13). Churn only on `si:CLOSURE_COMPLETED`; NOT_ACTIVATED is leakage (B2I-28, CLO-30). No "at risk" or "in resolution" shown to a customer (RS-08, INV-07).

## Known problems

Name one under `## Problems found in the sources` only when a verdict depends on it; otherwise it may go under `## Notes for the OS owner` if this idea is the first to meet it.
- `global-rules-and-gates.md` is headed "draft for review" and `invariants.md` "v1.1 for review". The README says the Markdown files are the OS, and engineering validates against them: treat their rows as rules unless a row is unsettled.
- `exceptions.md` says its checker can fail. Before relying on an EX record, confirm its status and `review_by` yourself, and lower confidence by one step.
- `global-rules-and-gates.md` §9 rows marked "Applied — strike if wrong" are settled, at one step lower confidence.
- `entity-register.md` has no Product entity, while B2I-25 says `product_id`. The register wins.
- The CSP OS `Customer_Access_Entitlement_OS_v2.md` also speaks of customer access, while here Continuity OS owns the customer entitlement. If a verdict depends on which owns the fact, give `CANNOT DETERMINE`, Who answers `OS owner`, and write an `os-side` finding if `Side:` lacks the CSP side.
- The owner of every Customer OS is in `shared/os-owners.md` (`prd-os-review-core`). A name in a file's header line is its author, not the person who answers OS questions.
