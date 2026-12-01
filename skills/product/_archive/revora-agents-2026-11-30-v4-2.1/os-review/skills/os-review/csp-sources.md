# CSP OS sources

Contents: 1 Where to read · 2 Source files · 3 Who owns what · 4 Which sections for which check · 5 Constitution, architecture and SLA · 6 Known problems in these sources

## 1. Where to read

All CSP sources are in `wiom-tech/wiom-builder-documents`, branch `main`. Every path below was checked to exist at commit `1708d63f1f8e939bf8c7b6c154deabd99d884f79` (28 Nov 2026); always record the commit you actually read in `**OS versions:**`.

Use only these 14 files plus the two terminology files (`context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`; the operational one outranks the principles file on wording). If a check seems to need another file, say so under `## Problems found in the sources` instead of opening it.

## 2. Source files

| File | What it owns |
| --- | --- |
| `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` | The four gate tests (§2), how the bar works (§3), allowed and banned friction (§4), the eleven primitives (§5), conditions on a price change (§6), the ten constraints (§7), settled questions (§8), drift signs (§9), CSP language lock (§10), and how to use it all (§11, the only binding section). Always read |
| `context/02-os-context/01-csp-os/Asset_Custody_OS_v2.md` | Custody state of every Wiom-owned NetBox, from request to write-off or decommission |
| `context/02-os-context/01-csp-os/Capability_Intervention_OS_v2.md` | Correcting a CSP's capability failures before enforcement or exit |
| `context/02-os-context/01-csp-os/Capacity_Coverage_OS_v2.md` | Where service is possible, which CSPs may serve each area, how much load each can take, redundancy |
| `context/02-os-context/01-csp-os/Compensation_OS_v3.md` | What a CSP is owed: the sole authority for CSP monetary entitlement |
| `context/02-os-context/01-csp-os/Connection_Lifecycle_OS_v2.md` | What a connection is, and its lifecycle states |
| `context/02-os-context/01-csp-os/Customer_Access_Entitlement_OS_v2.md` | Whether a customer has internet right now: one answer all surfaces read |
| `context/02-os-context/01-csp-os/Demand_Allocation_OS_v2.md` | Who serves a connection now: allocation and reallocation of demand to CSPs |
| `context/02-os-context/01-csp-os/Enforcement_OS_v2.md` | A CSP's eligibility posture from sustained quality and integrity (FPV) events |
| `context/02-os-context/01-csp-os/Exit_OS_v2.md` | How a CSP leaves: exit types, risk model, exit states |
| `context/02-os-context/01-csp-os/Payment_Settlement_OS_v4.md` | Wallet changes, withdrawals, freeze and exit settlement. "Moves money. It does not decide money" |
| `context/02-os-context/01-csp-os/Quality_OS_v2.md` | Scoring connection and CSP service quality into a periodic verdict |
| `context/02-os-context/01-csp-os/Support_Resolution_OS_v2.md` | Intake, classification, routing and closure of service complaints |
| `context/02-os-context/01-csp-os/Visibility_OS_v2.md` | What each party can see: projections of system state and access rules |

Section names and numbers vary between files (`§1`, `S1`, `Section 1`). Find them by heading. Read large files one section at a time.

| File | Objective | Scope / boundary | Primitives | States | Invariants | Non-goals (or the "does not" list) | Parameters | Interfaces | Structural assumptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Asset_Custody | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Capability_Intervention | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Capacity_Coverage | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Compensation | §1 | none: use §1 and §8 | §2 | §3, §7 | §9 | §12 | §4 | §8 | none |
| Connection_Lifecycle | S1 | S2 | S3 | S4 | S6 | S9 | none | S5 | none |
| Customer_Access_Entitlement | Section 1 | §0 | Section 2 | Sections 3, 6 | Section 9 | Section 12 | none | Section 8 | none |
| Demand_Allocation | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Enforcement | Section 1 | none: use Section 1 and Section 8 | Section 2 | Sections 3, 6 | Section 9 | Section 12 | none | Section 8 | none |
| Exit | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Payment_Settlement | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Quality | Section 1 | none: use Section 1 and Section 9 | Section 2 | Sections 3, 7 | Section 10 | none | none | Section 9 | none |
| Support_Resolution | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |
| Visibility | §1 | §2 | §3 | §4 | §8 | §2 | §5 | §7 | §10 |

## 3. Who owns what

Ownership comes from each OS's Objective and Scope & Boundary (its "does" and "does not" lists). Short guide:

| Fact or decision | Owner |
| --- | --- |
| What a connection is and its state | Connection Lifecycle OS |
| Which CSP serves a connection; routing | Demand Allocation OS |
| Where service is possible, who may serve an area, load limits | Capacity Coverage OS |
| What a CSP is owed | Compensation OS |
| Moving money in and out of the CSP wallet | Payment Settlement OS |
| Quality verdict for a connection or a CSP | Quality OS |
| Consequences of patterns (eligibility posture) | Enforcement OS |
| Correcting capability before consequences | Capability Intervention OS |
| How a CSP leaves | Exit OS |
| NetBox custody | Asset Custody OS |
| Whether a customer has internet right now | Customer Access Entitlement OS |
| Complaint intake to closure | Support Resolution OS |
| Who can see what | Visibility OS |
| The person, the booking, the service instance, the customer ledger | Customer OS (`customer-sources.md`) |

## 4. Which sections for which check

| Check | Read |
| --- | --- |
| `objectives` | Objective of each touched OS; principles §2 (the four gate tests, in order, all four) |
| `principles` | Principles §2 to §4, §7 (ten constraints), §8 (settled questions), §11 (binding); the touched OS's Trade-offs only to see what it already chose |
| `primitives` | Principles §5 (eleven primitives) and §6 (price changes); the touched OS's Primitives section to see which it implements |
| `rules` | Invariants of each touched OS; principles §3 ("Discretion is a design signal") for any run-time judgement or exception |
| `capability` | Scope & Boundary, Primitives and Interfaces of each OS that might already provide the capability |
| `states` | States & Transitions (or State Definitions plus Transition Logic) of each touched OS; any manual gate the OS decides automatically |
| `entities` | Objective and States of the owning OS: what the entity is and what each state means |
| `source-of-truth` | Scope & Boundary "does not" lists, Interfaces (who publishes, who consumes), Invariants about single authority (for example Compensation §1 "no other OS may independently determine what a CSP is owed") |
| `terms` | Principles §10 language lock and §11 point 5; the two terminology files; state and entity names as each OS file spells them |
| `ac-vs-os` | For each AC: the touched OS's States, Invariants, Parameters (by ID), and CSP-facing communication sections (Compensation §11, Customer Access Entitlement Section 11, Enforcement Section 11, Quality Section 12) |
| `domain` | Objective and Scope & Boundary of the OS the part sits in and of the OS whose job it does; Non-goals |
| `architecture-sla` | Section 5 below |

## 5. Constitution, architecture and SLA

- **Constitution:** there is no single CSP constitution file. The nearest is the principles file: the four gate tests (§2), eleven primitives (§5) and ten constraints (§7). Some OS files mark a primitive or parameter "Constitutional" (for example Capability Intervention §5: P104 "is Constitutional-tier and cannot be changed without OS amendment"); treat those as rules.
- **Architecture:** no architecture document is in the sources. The nearest are each OS's Structural Assumptions (§10), Interface Contract (§7) and Wave Assignment & Dependencies (§6). A document that breaks a stated structural assumption or interface ownership fails `architecture-sla`. Asset Custody's "SD Architecture Amendment" is PENDING text: unsettled.
- **SLA:** service-level windows are named parameters in each OS's Parameters & Thresholds section (SPR-registered), and clocks in its States (for example Support Resolution §4 first-response and resolution windows, `P_SR_RESPONSE_WINDOW`, P91/P92). A parameter value may change: a different value is a Medium finding naming the parameter ID and its owning OS, unless the parameter is Constitutional-tier, or the document removes or bypasses the window or clock, which is High (Critical on money or service state).

So on the CSP side, `architecture-sla` checks stated parameters, clocks, structural assumptions and interfaces, and reports `not covered by the sources` for any architecture limit none of them states.

## 6. Known problems in these sources

Name one of these under `## Problems found in the sources` only when a verdict depends on it.
- Every OS file is "Locked + Amendments Merged" with a `## For human review` list at the end (3 to 15 items) and inline `[FOR HUMAN REVIEW — see #N]` and `PENDING` marks. That text is unsettled (AGENTS.md section 6).
- Unsettled sections by name: Customer Access Entitlement Appendices A–C ("Proposed … Amendment") and Appendix D (Open Items); Support Resolution "Open Items" and "Pending amendments not yet reflected in the locked body"; Demand Allocation Appendices C, D and E (TBD).
- The principles file is a working draft dated 14 Sep 2026; only §11 binds. Its §11 also says never to cite the file or its codes to whoever asked: keep citations in the Evidence column only.
- Primitive codes (P1, P4 …) differ between versions and clash with parameter IDs. Name primitives; never cite a code alone.
- The files are named v2, v3, v4, but cite each other by older versions.
- No CSP OS covers install task execution (the technician's work at the customer's home). For such a part, `capability`, `rules` and `states` report `not relevant: no CSP OS covers install execution` with that evidence, and the part is judged on the principles file and `domain` only, at medium confidence.
- No CSP OS file names its owner. For the Gate 1 OS-owner question write `CSP OS owner for <OS name>: not named in the OS file; reviewers group to name one`.
- `Customer_Access_Entitlement_OS_v2.md` overlaps the Customer OS Continuity OS on the customer entitlement (`customer-sources.md` section 6).
