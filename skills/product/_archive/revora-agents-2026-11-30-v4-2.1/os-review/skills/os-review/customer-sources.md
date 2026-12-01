# Customer OS sources

Contents: 1 Where to read · 2 Source files · 3 Who owns what · 4 Which sections for which check · 5 Constitution, architecture and SLA · 6 Known problems in these sources

## 1. Where to read

The Customer OS is engineering's repo `wiom-tech/customers-os`, folder `os-specs/`, branch `main`, and nothing else. Read at commit `94a5929a7881383f88bb7b5431867cc30d4c1801` (28 Nov 2026, ruling #26) when these notes were written; always record the commit you actually read in `**OS versions:**`.

**Never** read `context/02-os-context/02-customer-os/` in `wiom-builder-documents`: it is the June 2026 generation, with different states and rules, and engineering does not use it.

Also on the customer side, from `wiom-builder-documents`: `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` (working draft, only section 9 binds; the rest is reasoning) and the two terminology files. Where file 11 and `customers-os` differ, `customers-os` wins.

In `## Files read`, write these files as `customers-os:os-specs/<file>.md`.

## 2. Source files

All 15 files exist at the commit above.

| File | What it owns |
| --- | --- |
| `README.md` | What the folder is (a byte-for-byte copy of the owner's PRD kit), which file holds what, and the change history. Read first |
| `global-rules-and-gates.md` | What all eight OSes share: §1 Format (what a rule and a state are), §2 Constitution (C1–C4, P1–P13, entity tiers, the four gates), §3 entities overview and the service instance's states, §4 the 45 global rules, §5 merged rules, §6 what changed in each OS file, §7 where every rule lives, §9 every ruling and what is still open |
| `entity-register.md` | Every customer-side entity, its identifier, what it is and its owner (§1), the facts each stores (§2), and the shared value lists: booking endings, refund statuses, ledger, refund reasons, obligation statuses (§3). Wins over every other file for entities and attributes |
| `invariants.md` | INV-01 to INV-19: promises that hold in every state, on every screen and in every workflow (§3), how a PRD answers them in its invariant matrix (§2), and rejected candidates (§4) |
| `exceptions.md` | Every approved EX- record: which build step breaks which invariant or rule, what the customer sees instead, who approved it, until when, and its review date |
| `ancillary-services.md` | The backend services outside the OSes that workflows call (polygon, serviceability, offer, payment, Kapture, the CSP connection request) |
| `milestones.md` | What M1–M6 carry. Not part of the kit copy; context for a PRD's milestone cut only, never a rule |
| `cm-rules-and-gates.md` | CM OS: the person (`customer_id`), person states CREATED, ACTIVE, EXITED, the person-level ledger, identity and phone binding |
| `b2i-rules-and-gates.md` | B2I OS: mints the service instance at final booking intent; the install journey on the booking (BOOKING_DETAILS_PENDING to INSTALL_COMPLETED or NOT_ACTIVATED) |
| `continuity-rules-and-gates.md` | Continuity OS: the live service instance's lifecycle (FUNDED_ACTIVE, FUNDED_INACTIVE, RESERVATION_WINDOW, RESERVATION_EXPIRED, CLOSURE_COMPLETED, TRANSFER_COMPLETED), postures, the customer entitlement |
| `closure-rules-and-gates.md` | Closure OS: the ending of a service that reached ACTIVE, the five closure conditions, and a closure's custody outcome (two machines that must not be merged) |
| `recovery-rules-and-gates.md` | Recovery OS: the recovery case in four dimensions, closure readiness and escalation |
| `sq-driver-rules-and-gates.md` | SQ Driver: quality truth on the connection, emitted at the service instance; monitoring and quality states |
| `rs-rules-and-gates.md` | RS OS: the relationship classification, a classifier that never acts |
| `arr-rules-and-gates.md` | ARR OS: the at-risk resolution case and its four terminal outcomes |

Each per-OS file has the same shape: a one-line doctrine quote and governed entity at the top, `## Entity and attributes`, `## States` (qualify, disqualify, clock), `## Rules`, and `## Changed by the split`. Recovery has dimensions instead of one state table.

## 3. Who owns what

Use this to find the owning OS of each part (SKILL step 4). The full answer is `entity-register.md` §1, Owner column, which wins.

| Entity or fact | Owner | Read |
| --- | --- | --- |
| Person (`customer_id`), phone binding, person state, person-level ledger (refunds, obligations), trust signal stored | CM OS | `cm-rules-and-gates.md`; CM-24 in `global-rules-and-gates.md` §4.5 |
| Booking (`booking_id`) and its status | Booking service, outside the OSes; B2I runs the install journey on it (`b2i_state`) | `global-rules-and-gates.md` §2 entity tiers note; CM-17 |
| Service instance: mint, si:ATTEMPTING, si:NOT_ACTIVATED | B2I OS | `b2i-rules-and-gates.md`; `global-rules-and-gates.md` §3.1 |
| Service instance from si:ACTIVE; customer entitlement; posture | Continuity OS | `continuity-rules-and-gates.md` |
| Ending of a live service (si:CLOSURE_COMPLETED), closure custody outcome | Closure OS | `closure-rules-and-gates.md` |
| Recovery case | Recovery OS | `recovery-rules-and-gates.md` |
| Quality reading on the connection | SQ Driver | `sq-driver-rules-and-gates.md` |
| Relationship classification; at-risk case | RS OS; ARR OS | `rs-rules-and-gates.md`; `arr-rules-and-gates.md` |
| Connection (`connection_id`), Netbox (`netbox_id`) | CSP side: consumed, never authored | `global-rules-and-gates.md` §2 entity tiers; then `csp-sources.md` |
| Payments, refunds paid out | Payment service (no Payment OS); CM holds what is owed | `ancillary-services.md`; CM-24 |

## 4. Which sections for which check

| Check | Read |
| --- | --- |
| `objectives` | The doctrine quote and governed entity at the top of each touched OS file; `global-rules-and-gates.md` §4.8 RS-02/03 (each OS optimises the truth it holds, never an outcome) and ARR-26 (doctrine wins over operations) |
| `principles` | `global-rules-and-gates.md` §2 Constitution (C1–C4) and Operating principles (P1–P13); `11-Wiom-Customer-OS-Principles-WIP.md` section 7 settled questions and section 9 (binding) for reasoning |
| `primitives` | `global-rules-and-gates.md` §2 Entity tiers, "What each OS keys to", the person / service split note, and the four gates |
| `rules` | `invariants.md` §3 (every INV row: statement, precise form, scope); `global-rules-and-gates.md` §4 global rules; `## Rules` in each touched OS file; `exceptions.md` §2 for any EX record the document cites |
| `capability` | `## Entity and attributes` of each touched OS file (what it already does); `ancillary-services.md`; `global-rules-and-gates.md` §2 four gates |
| `states` | `## States` of each touched OS file (qualify, disqualify, clock, `terminal`); `global-rules-and-gates.md` §3.1 service-instance states and the "Terms the rules use"; §1 Format (transitions live in the workflow layer; what qualifies a state does not) |
| `entities` | `entity-register.md` §1 and §2 (wins); §3 shared value lists for any status or reason the document names |
| `source-of-truth` | Constitution C1; `invariants.md` INV-09 (one published truth) and INV-01/INV-02 (money owed); CM-24; `entity-register.md` §1 Owner column |
| `terms` | `entity-register.md` names and value lists; state names with prefixes (`si:`, `b2i:`, `con:`, `clo:`, `cm:`) in `global-rules-and-gates.md` §3.1; banned words in CON-13 ("lapsed customer"), B2I-28 and CLO-30 (leakage vs churn), INV-07; the two terminology files |
| `ac-vs-os` | For each AC: the state's qualify and disqualify cells, the rule it touches, the INV precise form (Show, Hold/block, Always), and `entity-register.md` §3 value lists |
| `domain` | `global-rules-and-gates.md` §2 "What each OS keys to" and the split test at the top of the file (a rule about one OS lives in that OS); each OS file's doctrine quote ("does not …") |
| `architecture-sla` | Section 5 below |

## 5. Constitution, architecture and SLA

- **Constitution:** `global-rules-and-gates.md` §2 "The constitutional layer" (C1 Canonical Customer Truth, C2 System-Owned Failure, C3 Restorative Recovery, C4 Clarity of State), then "Operating principles" (P1–P13), "Entity tiers" and "The four gates". Cite C-rules by name: the same section warns that the Constitution document numbers them differently. File 11's "four that do not bend" is a third, older wording; `customers-os` wins.
- **Architecture:** not covered by the sources. The per-OS files say they are derived from "Architecture v2.2 and ESR v2.5", but neither document is in `os-specs/`. The nearest architecture limits in the sources are the entity tiers and keys (`global-rules-and-gates.md` §2) and §1 "What is not in here" (event payload schemas are not an OS matter).
- **SLA:** rules that name a service level or a clock are in scope: B2I-21 and CLO-24 ("within SLA"), SQ-17 and INV-14 (detection and Wiom's case clocks run day and night; a CSP's field-work clock may count only working hours), and the Clock column of each OS's `## States`. **Values are not covered by the sources:** every threshold, window and duration lives in the parameter registry (SPR), referenced by ID only (`global-rules-and-gates.md` §1 Rules; P2).

So on the customer side, `architecture-sla` checks the SLA rules and clocks above, and reports `not covered by the sources` for any architecture limit or service-level value.

## 6. Known problems in these sources

Name one of these under `## Problems found in the sources` only when a verdict depends on it.
- `global-rules-and-gates.md` is headed "draft for review" and `invariants.md` "v1.1 for review". The README says the Markdown files are the OS, and engineering validates against them: treat their rows as rules unless a row is unsettled (AGENTS.md section 6).
- `exceptions.md` §1 says "CHECK FAILED — see the build report". Before relying on an EX record, confirm its status and `review_by` in §2 yourself; lower confidence by one step.
- §9 "Calls made while writing this" rows are marked "Applied — strike if wrong": settled, one step lower confidence.
- Owner role for the Gate 1 OS-owner question: each file's header line names its owner (`owner …`); `invariants.md` §3 names an owner per invariant; `exceptions.md` §4 lists owners of exception records.
- `entity-register.md` has no Product entity, while B2I-25 says `product_id` (§9 N6). The register wins.
- The CSP OS `Customer_Access_Entitlement_OS_v2.md` also speaks of customer access, while here Continuity OS owns the customer entitlement. If a verdict depends on which one owns a fact, report both and give `CANNOT DETERMINE`.
