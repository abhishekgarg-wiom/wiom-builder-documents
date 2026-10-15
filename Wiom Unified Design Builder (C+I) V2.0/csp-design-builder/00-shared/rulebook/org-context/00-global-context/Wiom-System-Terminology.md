# Wiom System Terminology

**What this is.** The vocabulary of Wiom's platform: the systems that exist, which system owns which concept, how the main lifecycles run in plain words, and the acronyms that name services rather than business ideas.

**Use it when.** Working on or writing about the platform — deciding where a concept lives, naming a service, reading an acronym in a spec, or checking whether a system is still active.

**Status.** v0.5, 23 August 2026, versioned in step with the operational terminology. Business and product vocabulary is not defined here: the operational terminology governs it and outranks this file on any word the two share. On system facts the order is a human ruling, then code, then this file. Terms in section 7 are undefined and must not be expanded.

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
| Attention event · Bell inbox · Home feed | Attention framework |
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
| ISP renewal | Recharge automation · RV |
| Customer entitlement | Customer Access Entitlement OS |
| Welcome offer · Reward | Customer offer service |
| Customer security deposit · Plan recommendation · Segment | Customer profile service |
| Captive portal · Wiom Net | Wiomnet core |
| IVR call · Masked calling · Call disposition | IVR service |
| Message template | Message orchestrator |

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
| **Attention event** | Something the CSP must notice and act on. | Attention framework |
| **Bell inbox** | The CSP's notification list. | Attention framework |
| **Home feed** | The CSP app's primary surface of cards and banners. | Attention framework |
| **Banner** | A persistent in-app message stating something structurally true. | Banner service |

**Two apps, two actors.** The CSP app serves the CSP running the business. The other app serves the Technician doing the field work. They are not the same surface and not the same user. That second app has no canonical name — see the operational terminology's unresolved list, and do not invent one.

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
| **CAEO** | Customer Access & Entitlement Obligation | Owns customer access state. Note the expansion says Obligation while the ownership map names a Customer Access Entitlement OS — unresolved, do not silently pick one. |
| **FPV** | Fundamental Principles Violation | A breach of the fundamental principles a CSP must follow, subject to investigation and contest. |
| **CRV** | Customer Recharge Validator | Customer side. A support service, not an OS. |
| **RV** | Renewal Validator | Supply side. A support service, not an OS. |
| **NBREC** | The Netbox recovery flow | — |
| **OS** | A governed domain system | Never the generic sense — write "operating system" in full. |

CSP, SD, TAT and BDO are business acronyms, governed by the operational terminology.

---

## 6. Deprecated — do not reintroduce

| Retired name | Use instead |
|---|---|
| Connectivity Service Provider · Channel Service Partner · Channel Sales Partner · Customer Service Provider | **CSP**, unexpanded |
| Tenant App Spec · Task Aggregation Service | **TAS**, unexpanded |
| Service Parameter Repository | **System Parameter Registry** |
| Fraud/Financial Policy Violation · Fraudulent Partner Verification · Final Payout Voucher · any other FPV expansion | **Fundamental Principles Violation** |
| Recharge Validator, for RV | **Renewal Validator** |
| SQ Driver | **Quality OS** |
| Module · Module Spec · Module Owner | **Execution service** · ES Spec · ES Owner |
| Lead service | **Booking service** — the term "lead" is retired, so the service takes the canonical noun |

---

## 7. Undefined — do not guess

No expansion is recorded anywhere. Write the acronym as it is and ask.

| Term | Where it appears |
|---|---|
| **CVS** | Verification in support resolution. |
| **CBS** | An alias of the bridge service. |
| **ACS** | Used for asset custody in cross-service references. |
| **ES** prefix | Execution-service events — but at least one such event comes from enforcement, so the prefix may carry two meanings. The expansion **Execution service** is recorded in section 6; what the prefix scopes is not. |
| **II / SS / SR / CE** | The four quality domain codes. SS, SR and CE line up with Service Stability, Service Reliability and Customer Experience by initials, but no mapping is recorded and **II** matches no domain name. Do not assume. |
| **P-numbers** | Parameter and clause identifiers. The numbering scheme is not documented outside the registry. |
| **S0–S6** | The CSP exit stages. The individual stage names are not declared. |

---

## 8. Out of scope

These systems are dormant, with no development inside the current window. Their vocabulary is listed so nobody plans new work against it. The words still appear in older documents.

| System | Vocabulary that left with it |
|---|---|
| **Warehouse inventory** | warehouse stock, inventory request, RTO, partner inventory limit. Not the same as **warehouse return**, which is live and belongs to Asset Custody OS. |
| **Partner slot** | slot availability configuration, router pickup, network user accounts. **Slot** itself remains live. |
| **Legacy captive portal** | secondary router plans, plan extension. The captive portal itself is live under Wiomnet core. |
| **Chat intent classifier** | chat intent classification. The message orchestrator owns chat **suggestions**, which is a different thing. |
