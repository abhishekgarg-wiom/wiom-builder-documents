# Wiom System Terminology

**What this is.** The vocabulary of Wiom's platform: the systems that exist, which system owns which concept, how the main lifecycles run in plain words, and the acronyms that name services rather than business ideas.

**Use it when.** Working on or writing about the platform — deciding where a concept lives, naming a service, reading an acronym in a spec, or checking whether a system is still active.

**Status.** v0.7, 14 October 2026 (v0.6 on 13 October: owner's terminology review, `context/_maintainer/TERMINOLOGY-REVIEW.md`, and the customer-side OSs; v0.7: rulings on the terminology pass's questions, `context/_maintainer/runs/2026-10-13-terminology-pass/conflicts.md`), versioned in step with the operational terminology. Older systems still in use are in section 9, Legacy systems; open unknowns are tracked in `context/_maintainer/UNKNOWNS.md`. Business and product vocabulary is not defined here: the operational terminology governs it and outranks this file on any word the two share. On system facts the order is a human ruling, then code, then this file. Terms in section 7 are undefined and must not be expanded.

---

## 1. How to use this file

1. Use the canonical name. If someone uses a retired alias, answer using the canonical one — do not correct them, and do not comment on it.
2. If a term is in neither this file nor the operational terminology, say it is undefined and ask. Never infer or expand it.
3. Never expand an acronym marked *never expand* (section 5) or listed in section 7.
4. **Business and product words are defined in the operational terminology, not here.** This file says which system owns them. Where the two disagree on a word's meaning or spelling, the operational terminology wins.
7. **System names are exempt from the word bans.** A service or system may carry a word the operational terminology bans as a business term — Recharge automation, Wiomnet core, Device custody. The system keeps its name; the ban still applies to your prose.
5. A term names the system that **owns** it. Owning means the concept lives there, not that it is the only system to mention the word.
6. **An OS is a governed domain system with a locked specification.** All OSs have services, but not all services are OSs — never call a support service an OS.

---

## 2. Ownership map

Which system owns which concept. Where a term below is business or product vocabulary, its definition lives in the operational terminology. Where it is a platform term, section 3 defines it.

### 2.1 Supply side

| Term | Owned by |
|---|---|
| Allocation | Demand Allocation OS |
| Demand Exposure Band | Demand Allocation OS |
| Allocation taper | Demand Allocation OS |
| Routing taper | Capability Intervention OS |
| Zone · Capacity cap · Coverage | Capacity Coverage OS |
| Quality state · Evaluation cycle · Tier band | Quality OS |
| Enforcement posture · Restriction · Pre-exit · FPV · Contest | Enforcement OS |
| Intervention plan · Relapse | Capability Intervention OS |
| Exit · Exit risk · Reentry | Exit OS |
| Compensation · CSP payout · Bonus · CSP entitlement · Carry fee | Compensation OS |
| Wallet · Security Deposit · Withdrawal · Reconciliation | Payment Settlement OS |
| Netbox · Device custody · Device order · Device return · Warehouse return · Device swap · Custody loss · Asset liability | Asset Custody OS |
| Service task · Escalation · TAT breach | Support Resolution OS |
| Attention event · Bell inbox · Home feed | Unified Attention Framework (UAF) |
| Banner | Banner service |

### 2.2 Demand side

| Term | Owned by |
|---|---|
| Booking | Booking service |
| Slot | Booking service · TAS |
| Install task | TAS |
| Connection · CSP reassignment | Connection Lifecycle OS |
| Serviceability, promise prediction sense | Genie serviceability |
| Promise | Genie serviceability |
| Polygon · Booking fee | Polygon service |
| Plan · Recharge | Customer backend · CRV |
| Booking group · Booking Confirmed · Connection request (sending it) | Booking service |
| ISP renewal · Portal run · Installation ISP renewal proof review | Recharge automation · RV |
| ISP renewal window | Renewal Validator (RV) |
| Supply obligation · Access cut-off delay | Customer Access Entitlement OS |
| Customer entitlement | Customer Access Entitlement OS |
| Acquisition Offer · Reward | Customer offer service |
| Customer security deposit · Plan recommendation · Segment | Customer profile service |
| Captive portal · Wiom Net | Wiomnet core |
| IVR call · IVR PIN · Masked calling · Call disposition | IVR service |
| Chat intent classification | Chat intent classifier |
| Connection validation (a restore task's resolution) | Connection Validation Service |
| Message template | Message orchestrator |

### 2.3 Customer-side OSs

Their specifications are in `context/02-os-context/02-customer-os/`. **All are work in progress and prone to change**
(owner, 2026-10-13), whatever their file names say.

| OS | Abbreviation | Owns (in its own words) |
|---|---|---|
| **At-Risk Resolution OS** | ARR OS | Resolving at-risk customer cases (formerly Retention OS) |
| **Booking-to-Install OS** | B2I OS | The customer's journey from booking to install |
| **Customer Closure OS** | — | Closing a customer relationship: custody, refund, closure communication |
| **Continuity OS** | — | The continuity posture applied to a customer |
| **Customer Management OS** | CM OS | The customer and person record; mints the service instance at identity verification |
| **Recovery OS** | — | Restorative orchestration after a service failure |
| **Relationship-State OS** | RS OS | Classifying the customer relationship's state |
| **Service Quality Driver** | SQ Driver | The service quality truth for each service instance; never the CSP-side Quality OS |

---

## 3. System-only vocabulary

Terms the platform owns and the operational terminology does not define.

| Term | What it means | Owned by |
|---|---|---|
| **Allocation** | Assigning a customer connection to a CSP. | Demand Allocation OS |
| **Allocation taper** | The reduced rate at which demand reaches a CSP, as a result of throttling. | Demand Allocation OS |
| **Routing taper** | The intervention that throttles demand routed to a CSP. Causes an allocation taper. | Capability Intervention OS |
| **Compensation** | What the platform owes a CSP for work delivered. The domain, of which CSP payout, Bonus, CSP entitlement and Carry fee are the parts. | Compensation OS |
| **Cluster** | An architectural grouping of services. Never the geographic sense — for geography write **zone**. | Platform architecture |
| **Coverage** | Whether a zone is served, and to what depth. | Capacity Coverage OS |
| **Quality state** | A CSP's standing against its service obligations. | Quality OS |
| **Evaluation cycle** | The period over which quality is assessed. | Quality OS |
| **Tier band** | The quality tier a CSP sits in, driving bonus and eligibility. | Quality OS |
| **Enforcement posture** | The restriction stance the platform holds against a CSP. | Enforcement OS |
| **Restriction** | A capability withheld from a CSP pending resolution. | Enforcement OS |
| **Pre-exit** | The posture immediately preceding forced exit. | Enforcement OS |
| **Contest** | A CSP's bounded appeal against an enforcement finding. | Enforcement OS |
| **Intervention plan** | A structured remediation assigned to an underperforming CSP. | Capability Intervention OS |
| **Relapse** | A CSP falling back after a recorded recovery. | Capability Intervention OS |
| **Exit** | A CSP leaving the platform, voluntarily or by termination. | Exit OS |
| **Exit risk** | The scored likelihood that a CSP exits. | Exit OS |
| **Reentry** | A departed CSP's evaluated return. | Exit OS |
| **Withdrawal** | A CSP moving money out of the wallet. | Payment Settlement OS |
| **Reconciliation** | Confirming that platform balances and money movement agree. | Payment Settlement OS |
| **Device custody** | Which CSP holds which Netbox, and in what condition. | Asset Custody OS |
| **Device order** | A CSP's request for Netboxes to be dispatched. | Asset Custody OS |
| **Device return** | A Netbox coming back from a CSP. | Asset Custody OS |
| **Warehouse return** | A Netbox returned into Wiom's possession. | Asset Custody OS |
| **Device swap** | Replacing a Netbox at a customer's premises. | Asset Custody OS |
| **Custody loss** | A Netbox unaccounted for while in CSP custody. | Asset Custody OS |
| **Asset liability** | What a CSP owes for Netboxes lost or damaged. | Asset Custody OS |
| **Attention event** | Something the CSP must notice and act on. | Unified Attention Framework |
| **Bell inbox** | The CSP's notification list. | Unified Attention Framework |
| **Home feed** | The CSP app's primary surface of cards and banners. | Unified Attention Framework |
| **Unified Attention Framework** | The system that governs what the CSP is told and how: attention events, pushes, the bell inbox. All notifications are moving to it over time. Repository `csp-attention-framework-service`. | Platform |
| **CSP notification service** | The in-code notification path: passes TAS's and Compensation OS's events to the push provider for the CSP's owner, Manager Plus and Manager, or one named person. Being replaced by the Unified Attention Framework. | Platform |
| **Push provider** | The outside service (CleverTap) that receives notification events; its campaigns, set outside the code, decide which become pushes and their words. | Outside Wiom |
| **CSP gateway** | The CSP platform's edge for the CSP app and the Technician App: builds the home feed and install detail from TAS, checks members on assignment, passes commands to TAS. | CSP platform |
| **Bridge service** | The bridge between the customer side and the CSP platform. | CSP platform |
| **Connection Validation Service** | Checks whether the ping for a connection has been received, to validate that a restore task is resolved. The name follows the code (`connection-validation-service`, `CVS_SERVICE_URL`); write it in full in prose (v0.7, corrected by the owner 2026-10-14). | Support Resolution OS |
| **Chat intent classifier** | Classifies each customer chat message for the booking service's chat. Live (v0.6). | Customer side |
| **Netbox remote service** | Holds Netbox and NAS device records at `remote.i2e1.in` (code not in the snapshot). Callers: the booking service (device and NAS lookups, Wi-Fi name and password pushes), the customer backend (marking a device free, lost-device moves, router cache resets), the CSP gateway (router checks at install), Asset Custody OS (Netbox swap) and Wiom Hub (admin lookups); the inventory service (Wiom Hub's change-device action); TAS and IVR carry its address in config with no call found (v0.7). | Outside the snapshot |
| **Portal run** | Recharge automation renewing an ISP plan on the CSP's ISP portal with the CSP's saved login. | Recharge automation |
| **Supply obligation** | Customer Access Entitlement OS's record that an ISP renewal is owed for a connection whose customer still has days. | Customer Access Entitlement OS |
| **Banner** | A persistent in-app message stating something structurally true. | Banner service |

**Two apps, two actors.** The CSP app serves the CSP running the business. The **Technician App** serves the Technician doing the field work. They are not the same surface and not the same user.

**Identifiers that look like terms.** TAS's code calls its record of one task a *candidate* (install candidate, recharge candidate, restore candidate). It is an identifier, not a term: quote `candidate` when citing code, and write the qualified task in prose (install task, ISP renewal task, service task).

---

## 4. Lifecycles in plain words

State vocabulary as people discuss it. These are the words, not the implementation.

- **Connection** — requested, activated, paused, deactivated. A connection may be reassigned to a different CSP at any live point.
- **Install task** — created, accepted, slot selected, technician assigned, then completed or failed.
- **CSP exit** — staged S0 through S6: exit risk is scored, exit is initiated, settlement is triggered, and reentry may later be evaluated. An exit in progress can be aborted.
- **Quality** — compliant, at risk, non-compliant, in recovery, or insufficient data. Assessed each evaluation cycle across four domains: Install Quality, Service Reliability, Service Stability and Customer Experience.
- **Enforcement posture** — restricted, then pre-exit if unresolved. A CSP may contest a finding once.
- **Intervention** — plan assigned, routing taper applied, support disbursed, then recovery confirmed or exit recommended.
- **Service task** — intake, classification, escalation, resolution, tracked against TAT.
- **Device custody** — ordered, dispatched, held by CSP, then returned, swapped, or written off as custody loss.
- **Customer security deposit** — created, late fee if unpaid, then waived, refunded, or closed.

---

## 5. System acronyms

| Acronym | Expansion | Usage rule |
|---|---|---|
| **TAS** | Task Attention Service | **Never expand in prose.** Always write "TAS". |
| **SPR** | System Parameter Registry | The registry of platform parameters. |
| **ESR** | Event Schema Registry | The canonical event contracts. |
| **CAEO** | Customer Access Entitlement OS | Owner ruling 2026-10-06. Prefer the OS's name in prose. |
| **FPN** | Full-page push | A push that takes over the CSP app's or the Technician App's screen (v0.7). **Never expand in prose**: write FPN (v0.6). |
| **UAF** | Unified Attention Framework | Either form (v0.6). |
| **OTP** | One-time password | Used for the happy code (operational terminology). |
| **IVR** | The masked-calling and call system | **Never expand** (owner ruling 2026-10-06); write "IVR", "IVR call", "IVR PIN". |
| **ARR** | At-Risk Resolution | Customer side: **ARR OS**, the At-Risk Resolution OS. Either form (v0.6). |
| **B2I** | Booking-to-Install | Customer side: **B2I OS**, the Booking-to-Install OS. Either form. Not the workflow folders `booking-fee-to-address` and `address-to-install`, which describe the code. |
| **CM** | Customer Management | Customer side: **CM OS**, the Customer Management OS. Either form. |
| **RS** | Relationship-State | Customer side: **RS OS**, the Relationship-State OS. Either form. |
| **SQ** | Service Quality | Customer side: **SQ Driver**, the Service Quality Driver. **Never write bare "quality OS"**: the CSP-side **Quality OS** is a different system. |
| **SI** | Service instance | Customer side: one customer's instance of a product (`service_instance_id`). |
| **FPV** | Fundamental Principles Violation | A breach of the fundamental principles a CSP must follow, subject to investigation and contest. |
| **CRV** | Customer Recharge Validator | Customer side. A support service, not an OS. |
| **RV** | Renewal Validator | Supply side. A support service, not an OS. |
| **NBREC** | The Netbox recovery flow | — |
| **OS** | A governed domain system | Never the generic sense — write "operating system" in full. |

CSP, SD, TAT and BDO are business acronyms, governed by the operational terminology. **CVS** is resolved: write **Connection Validation Service** in full, never CVS (owner, 2026-10-14; it replaces v0.6's "Connection Verification Service").

---

## 6. Deprecated — do not reintroduce

| Retired name | Use instead |
|---|---|
| Connection Verification Service | **Connection Validation Service**, the code's name (owner, 2026-10-14) |
| Connectivity Service Provider · Channel Service Partner · Channel Sales Partner · Customer Service Provider | **CSP**, unexpanded |
| Tenant App Spec · Task Aggregation Service | **TAS**, unexpanded |
| Service Parameter Repository | **System Parameter Registry** |
| Fraud/Financial Policy Violation · Fraudulent Partner Verification · Final Payout Voucher · any other FPV expansion | **Fundamental Principles Violation** |
| Recharge Validator, for RV | **Renewal Validator** |
| Module · Module Spec · Module Owner | **Execution service** · ES Spec · ES Owner |
| Lead service | **Booking service** — the term "lead" is retired, so the service takes the canonical noun |

---

## 7. Undefined — do not guess

No expansion is recorded anywhere. Write the acronym as it is and ask.

| Term | Where it appears |
|---|---|
| **CBS** | An alias of the bridge service. |
| **ACS** | Used for asset custody in cross-service references. |
| **ES** prefix | Execution-service events — but at least one such event comes from enforcement, so the prefix may carry two meanings. The expansion **Execution service** is recorded in section 6; what the prefix scopes is not. |
| **II / SS / SR / CE** | The four quality domain codes. SS, SR and CE line up with Service Stability, Service Reliability and Customer Experience by initials, but no mapping is recorded and **II** matches no domain name. Do not assume. |
| **P-numbers** | Parameter and clause identifiers. The numbering scheme is not documented outside the registry. |
| **S0–S6** | The CSP exit stages. The individual stage names are not declared; for stages 4–6 folders use Exit OS's code names (execution, offboarding, exit complete), accepted for now (owner, 2026-10-06). |

---

## 8. Out of scope

These systems are dormant, with no development inside the current window. Their vocabulary is listed so nobody plans new work against it. The words still appear in older documents.

| System | Vocabulary that left with it |
|---|---|
| **Warehouse inventory** | warehouse stock, inventory request, RTO, partner inventory limit. Not the same as **warehouse return**, which is live and belongs to Asset Custody OS. |

The slot service and the legacy captive portal moved to section 9 (v0.6). The chat intent classifier is live again
(v0.6): the booking service calls it for every customer chat message (switch on by default, production address set);
see section 3. The message orchestrator still owns chat **suggestions**, which are a different thing.

---

## 9. Legacy systems

Older systems still in use, most with a newer system replacing them. Name them as below; never plan new work against
them without saying so; and say which of a pair a fact is about. Evidence is the repository's last commit as of
13 October 2026 (owner ruling: legacy systems are kept here, v0.6); the rating, incentive and ISP integration rows were added 14 October 2026 (v0.7).

| Canonical name | Repository | Replaced by | What still depends on it | Last commit |
|---|---|---|---|---|
| **Legacy tickets service** ("the legacy system" in folders) | `tickets-service-net` (.NET) | `ticket-service-java`, active (forwards Kapture-side closures to Support Resolution OS, 2026-09-29) | Legacy service records and legacy pickup records; the Kapture sync | 2026-07-10 |
| **Legacy payment service** | `wiom-payment` (.NET), serving `payment.i2e1.in` | `wiom-payment-java` (a Java port); which serves production is UNKNOWN | Customer recharge payments; plan refund sends | 2026-07-24 |
| **Legacy installation service** | `installation` (.NET) | TAS's install task | Older install records | 2026-07-23 |
| **Legacy user registry** | `user-registry` (.NET) | `user-registry-java`, active | Customer one-time password login, account lookup | 2026-08-11 |
| **Legacy captive portal** | `wiomnet-service` | Wiomnet core (`wiomnet-core`) | Secondary router plans, plan extension | 2026-06-22 |
| **Slot service** | `partner-slot` | — (Slot itself is live in the booking service and TAS) | Older pickup photo rows that Wiom Hub's "Pickup Tickets" approves; slot availability configuration; network user accounts | 2026-03-31 |
| **Legacy task service** | UNKNOWN (served at `task.i2e1.in`) | — | Receives the slot service's pickup photo verdicts | UNKNOWN |
| **Legacy rating service** | `rating-microservice`, serving `rating.i2e1.in` | Not replaced: the customer backend sends every visit rating both here and, through the CSP gateway, to Quality OS | Customer visit ratings | 2026-05-17 |
| **Legacy incentive service** | `incentivize-and-penalize-service` (.NET), reached through the `incentiveAndPenalization.fifo` queue and a function in `tickets-service-net` | UNKNOWN | The customer backend's first-recharge commission release (`CALCULATE_AND_RELEASE_COMMISSION`) | 2026-02-09 |
| **Legacy ISP integration service** | `partner-isp-integration-service`, serving `partner-isp-integration-service.i2e1.in` | Partly: the CSP app's own calls to it are dead code, but TAS's commission calculation and release still call it | TAS's ISP renewal commission calculation and release, pending claims, ISP portal details | 2026-06-19 |
