# Wiom CSP & Customer Systems Lexicon

> **Status:** v2. Supersedes v0.1. Terms in §8 are undefined and must not be expanded.
>
> **Scope:** The words used to describe the CSP platform and the customer-facing systems — what each
> term means, and which system owns it. Business and product vocabulary lives in the **Wiom Lexicon**;
> conceptual OS-layer vocabulary lives in the **Wiom Systems Lexicon**.
>
> **Precedence:** a human ruling beats code; code beats the platform map; the map beats any document.
> Covers systems in active development. Vocabulary belonging only to dormant systems is listed in §9.

---

## 1. How to Use This File

1. Use the **canonical term**. If someone uses a retired alias, answer using the canonical term — do
   not correct them, and do not comment on it.
2. If a term is not in this file, **say it is undefined and ask.** Never infer or expand it.
3. Never expand an acronym marked *never expand* (§6) or listed in §8.
4. Where a term must be qualified (§5), do not silently pick a reading. Qualify it, or ask which is meant.
5. A term names the system that **owns** it. Owning means the concept lives there — not that it is the
   only system to mention the word.

---

## 2. Actors

Wiom is a two-sided platform: customers on the demand side, CSPs and their technicians on the supply
side. Wiom is the platform, not a third participant on either side.

| Canonical Term | Definition | Usage Rule |
|---|---|---|
| **CSP** | The local partner who runs the network. The platform's main actor. | Never expand (§6). A CSP is a **business**, not a person. |
| **Partner admin** | The individual with account authority inside a CSP. | Use when the person, not the business, is meant. Never bare "admin". |
| **Technician** | The field installer who performs installs, restores and Netbox pickups. Employed by the **CSP**, not by Wiom. | Never describe a technician as a Wiom employee. Distinct from the CSP itself. |
| **Customer** | The household buying internet. | "Cx" is acceptable in tables; write "customer" in prose. |
| **BDO** | Business development officer. Wiom-side field acquisition role. | Owns lead capture and attendance. |
| **Wiom ops** | Wiom-side operational and strategy staff. | Staff-facing surfaces serve this actor, partner-facing surfaces serve the CSP. |
| **Call centre agent** | Wiom-side human support handling customer calls. | — |

**Two apps, two actors.** The CSP app serves the partner running the business. The Technician app
serves the person doing the field work. They are not the same surface and not the same user.

---

## 3. Domain Vocabulary

Ordered by domain. Search by the word a person would say, not the class name you have in mind.

### 3.1 Supply side — the CSP relationship

| Term | What it means | Owned by |
|---|---|---|
| **Allocation** | Assigning a customer connection to a CSP. | Demand Allocation OS |
| **Zone exposure** | How much demand a CSP is exposed to within a zone. | Demand Allocation OS |
| **Taper** | Throttling the demand routed to a CSP. | Demand Allocation OS (allocation taper) · Capability Intervention OS (routing taper) |
| **Zone** | The geographic serviceability unit. | Capacity Coverage OS |
| **Capacity cap** | The maximum active connections a CSP may hold. | Capacity Coverage OS |
| **Coverage** | Whether a zone is served, and to what depth. | Capacity Coverage OS |
| **Quality state** | A CSP's standing against its service obligations. | Quality OS |
| **Evaluation cycle** | The period over which quality is assessed. | Quality OS |
| **Tier band** | The quality tier a CSP sits in, driving bonus and eligibility. | Quality OS |
| **Enforcement posture** | The restriction stance the platform holds against a CSP. | Enforcement OS |
| **Restriction** | A capability withheld from a CSP pending resolution. | Enforcement OS |
| **Pre-exit** | The posture immediately preceding forced exit. | Enforcement OS |
| **FPV** | A violation of the fundamental principles a CSP must follow, with investigation and contest. | Enforcement OS |
| **Contest** | A CSP's bounded appeal against an enforcement finding. | Enforcement OS |
| **Intervention plan** | A structured remediation assigned to an underperforming CSP. | Capability Intervention OS |
| **Relapse** | A CSP falling back after a recorded recovery. | Capability Intervention OS |
| **Exit** | A CSP leaving the platform, voluntarily or by termination. | Exit OS |
| **Exit risk** | The scored likelihood that a CSP exits. | Exit OS |
| **Reentry** | A departed CSP's evaluated return. | Exit OS |
| **Compensation** | What the platform owes a CSP for work delivered. | Compensation OS |
| **CSP payout** | The computed amount payable to a CSP. | Compensation OS |
| **Bonus tier** | The quality-linked uplift applied to CSP earnings. | Compensation OS |
| **Entitlement ledger** | The running record of what a CSP has earned. | Compensation OS |
| **Carry fee** | The charge accrued against a CSP holding idle Netboxes. | Compensation OS |
| **Wallet** | The CSP's balance held on the platform. | Payment Settlement OS |
| **CSP security deposit** | The deposit a CSP places with Wiom. | Payment Settlement OS |
| **Withdrawal** | A CSP moving money out of the wallet. | Payment Settlement OS |
| **Reconciliation** | Confirming that platform balances and money movement agree. | Payment Settlement OS |
| **Netbox** | The device installed at the customer premises. | Asset Custody OS |
| **Device custody** | Which CSP holds which device, and in what condition. | Asset Custody OS |
| **Device order** | A CSP's request for devices to be dispatched. | Asset Custody OS |
| **Device return** | A device coming back from a CSP. | Asset Custody OS |
| **Warehouse return** | A device returned into Wiom's possession. | Asset Custody OS |
| **Device swap** | Replacing a device at a customer premises. | Asset Custody OS |
| **Custody loss** | A device unaccounted for while in CSP custody. | Asset Custody OS |
| **Asset liability** | What a CSP owes for devices lost or damaged. | Asset Custody OS |
| **Complaint** | A customer-raised problem requiring CSP resolution. | Support Resolution OS |
| **Escalation** | A complaint raised beyond its first responder. | Support Resolution OS |
| **TAT breach** | Missing the committed turnaround time. | Support Resolution OS |
| **Attention event** | Something the CSP must notice and act on. | Attention framework |
| **Bell inbox** | The CSP's notification list. | Attention framework |
| **Home feed** | The CSP app's primary surface of cards and banners. | Attention framework |
| **Banner** | A persistent in-app message stating something structurally true. | Banner service |

### 3.2 Demand side — the customer relationship

| Term | What it means | Owned by |
|---|---|---|
| **Lead** | An install opportunity, before it becomes a booking. | Lead service |
| **Booking** | A customer's request for a connection. | Booking service |
| **Slot** | The committed install window. The SLA attaches to the slot. | Booking service · TAS |
| **Install** | The physical act of setting up the connection. | TAS |
| **Connection** | The resulting live service. Not a synonym for install. | Connection Lifecycle OS |
| **CSP reassignment** | Moving a live connection from one CSP to another. | Connection Lifecycle OS |
| **Serviceability** | Whether a location can be served. | See §5 — three senses. |
| **Promise** | The predicted date by which a location can be served. | Genie serviceability |
| **Polygon** | The geographic unit for pricing and serviceability configuration. | Polygon service |
| **Booking fee** | What a customer pays to secure a booking, varying by location. | Polygon service |
| **Plan** | The product a customer buys. Distinct from the CSP's upstream **ISP plan**. | Customer backend |
| **Recharge** | A customer buying additional days of internet. | Customer backend · CRV |
| **ISP plan renewal** | A CSP renewing their plan with their upstream ISP. | Recharge automation · RV |
| **Customer entitlement** | The customer's promise of usable service. | Customer Access Entitlement OS |
| **Welcome offer** | The introductory reward on a customer's first recharges. | Customer offer service |
| **Reward** | Bonus days or credit granted to a customer. | Customer offer service |
| **Customer security deposit** | The deposit a customer places, with late-fee and refund handling. | Customer profile service |
| **Plan recommendation** | The plan targeted at a customer by segment. | Customer profile service |
| **Segment** | A customer grouping used to target plans and offers. | Customer profile service |
| **Captive portal** | The WiFi sign-in surface, including PM WANI compliance. | Wiomnet core |
| **IVR call** | An automated inbound or outbound customer call. | IVR service |
| **Masked calling** | Connecting two parties without exposing either number. | IVR service |
| **Call disposition** | The recorded outcome of a call. | IVR service |
| **Message template** | The reusable content of a customer message. | Message orchestrator |

---

## 4. Lifecycles in Plain Words

State vocabulary as people discuss it. These are the words, not the implementation.

- **Connection** — requested → activated → paused → deactivated. A connection may be reassigned to a
  different CSP at any live point.
- **Install task** — created → accepted → slot selected → technician assigned → completed or failed.
- **CSP exit** — staged S0 through S6: exit risk is scored, exit is initiated, settlement is
  triggered, and reentry may later be evaluated. An exit in progress can be aborted.
- **Quality** — compliant, at risk, non-compliant, in recovery, or insufficient data. Assessed each
  evaluation cycle across four domains: Install Quality, Service Reliability, Service Stability and
  Customer Experience.
- **Enforcement posture** — restricted, then pre-exit if unresolved. A CSP may contest a finding once.
- **Intervention** — plan assigned → routing taper applied → support disbursed → recovery confirmed,
  or exit recommended.
- **Complaint** — intake → classification → escalation → resolution, tracked against TAT.
- **Device custody** — ordered → dispatched → held by CSP → returned, swapped, or written off as
  custody loss.
- **Customer security deposit** — created → late fee if unpaid → waived, refunded, or closed.

---

## 5. Terms That Must Be Qualified

Each has more than one live meaning. Do not pick one silently.

| Term | The readings | Rule |
|---|---|---|
| **Entitlement** | What a **CSP has earned** (Compensation OS) vs what a **customer is owed** (Customer Access Entitlement OS). | Never bare. Write **CSP entitlement** or **customer entitlement**. |
| **Security deposit / SD** | Paid **by the customer** to Wiom vs paid **by the CSP** to Wiom. Opposite parties. | Always name the payer: **customer SD** or **CSP SD**. |
| **Recharge** | A **customer** buying days vs a **CSP** renewing with their upstream ISP. | "Recharge" is customer-side only. For the CSP, write **ISP plan renewal** — never "CSP recharge". |
| **Plan** | The product the **customer** buys vs the **ISP plan** the CSP buys upstream. | Never conflate. Name whose plan it is. |
| **Zone** | Lead eligibility, capacity and coverage, or location-based pricing. | Name the sense. Never write "cluster" for a zone. |
| **Serviceability** | The **booking gate** (can we take this order), the **promise prediction** (when could we serve it), and the **geographic configuration** (is this area covered). | Say which check you mean — they answer different questions. |
| **Ticket** | Customer service ticket, CSP-side complaint, or engineering ticket. | Never bare "ticket". Always qualify. |
| **Partner** | The CSP business, the individual running it, or an install partner in customer-side language. | Default to the CSP business. Write **partner admin** for the person. |
| **Recovery** | Money recovered, a device recovered, or a CSP recovering its quality standing. | Always qualify. |
| **Settlement** | Paying out a CSP, closing an exit, or settling asset liability. | Name the domain. |
| **Taper** | The intervention that **causes** throttling vs the allocation behaviour that **results**. | Write **routing taper** or **allocation taper**. |
| **Exposure** | Demand exposure within a zone vs financial exposure. | Unrelated concepts. Name which. |
| **Deactivation** | Ending a **connection** vs removing a **CSP** on exit. | Name the subject. |
| **OS** | A governed domain system. | Never the generic sense — write "operating system" in full. |

---

## 6. Acronyms

| Acronym | Expansion | Usage Rule |
|---|---|---|
| **CSP** | Connection Service Provider | **Never expand.** Always write "CSP". |
| **TAS** | Task Attention Service | **Never expand in prose.** Always write "TAS". |
| **SPR** | System Parameter Registry | The registry of platform parameters. |
| **ESR** | Event Schema Registry | The canonical event contracts. |
| **CAEO** | Customer Access & Entitlement Obligation | Owns customer access state. |
| **FPV** | Fundamental Principles Violation | The governing rules a CSP must follow. |
| **CRV** | Customer Recharge Validator | Customer side. A support service, not an OS. |
| **RV** | **Renewal** Validator | Supply side. A support service, not an OS. |
| **NBREC** | The Netbox recovery flow | Netbox = the device at the customer premises. |
| **SD** | Security Deposit | Always name the payer (§5). |
| **TAT** | Turnaround time | — |
| **BDO** | Business development officer | — |

**An OS is a governed domain system with a locked specification.** All OSs have services, but not all
services are OSs — never call a support service an OS.

---

## 7. Deprecated — Do Not Reintroduce

| Retired term | Use instead |
|---|---|
| Connectivity Service Provider · Channel Service Partner · Channel Sales Partner · Customer Service Provider | **CSP**, unexpanded |
| Tenant App Spec · Task Aggregation Service | **TAS**, unexpanded |
| Service Parameter Repository | **System Parameter Registry** |
| Fraud/Financial Policy Violation · Fraudulent Partner Verification · Final Payout Voucher · any other FPV expansion | **Fundamental Principles Violation** |
| Recharge Validator (for RV) | **Renewal Validator** |
| CSP recharge · partner recharge | **ISP plan renewal** |
| SQ Driver | **Quality OS** |
| Module · Module Spec · Module Owner | **Execution service** · ES Spec · ES Owner |
| Technician called engineer, expert, field agent or installer | **Technician** |

---

## 8. Undefined — Do Not Guess

No expansion for these is recorded anywhere. Write the acronym as-is and ask.

| Term | Where it appears |
|---|---|
| **CVS** | Verification in support resolution. |
| **CBS** | An alias of the bridge service. |
| **ACS** | Used for asset custody in cross-service references. |
| **ES** prefix | Execution-service events — but at least one such event comes from enforcement, so the prefix may carry two meanings. |
| **II / SS / SR / CE** | The four quality domain codes. The domains are named; which letter maps to which is not recorded. |
| **P-numbers** | Parameter and clause identifiers. The numbering scheme is not documented outside the registry. |
| **S0–S6** | The CSP exit stages. The individual stage names are not declared. |

---

## 9. Out of Scope

These systems are dormant — no development inside the current window. Their vocabulary is excluded so
that nobody plans new work against them. The words still appear in older documents.

| System | Vocabulary that left with it |
|---|---|
| **Warehouse inventory** | warehouse stock, inventory request, RTO, partner inventory limit. ⚠ Not the same as **warehouse return**, which is live and belongs to Asset Custody OS. |
| **Partner slot** | slot availability configuration, router pickup, network user accounts. ⚠ **Slot** itself remains live (§3.2). |
| **Legacy captive portal** | secondary router plans, plan extension. The captive portal itself is live under Wiomnet core. |
| **Chat intent classifier** | chat intent classification. Note the message orchestrator owns chat **suggestions**, which is a different thing. |
