# Wiom Operational Terminology

**What this is.** The canonical business and product vocabulary for Wiom: the word to use for every actor, work item, commercial concept and workflow step, plus the words that are banned or retired. It is the highest authority on terminology. Where it and any other document disagree, this file wins and the other document is corrected.

**Use it when.** Before writing anything about Wiom, and whenever a term's meaning or spelling is in doubt. Check it before using an acronym, before expanding one, and before resolving a word that could mean two things.

**Status.** v0.7, 14 October 2026 (owner's terminology review of 13 October, `context/_maintainer/TERMINOLOGY-REVIEW.md`, and rulings on the terminology pass's questions, `context/_maintainer/runs/2026-10-13-terminology-pass/conflicts.md`), versioned in step with the **Wiom System Terminology**, which holds the platform vocabulary. Terms in section 10 are UNRESOLVED and need a human ruling; every open unknown is tracked in `context/_maintainer/UNKNOWNS.md`. Metric definitions are not governed here — see section 11.

---

## 1. Operating rules

1. Use the **canonical term**. Never substitute a banned or deprecated word, even if the person you are answering used one.
2. If someone uses a banned or deprecated word, answer using the canonical term. Do not correct them, and do not comment on it.
3. Anything in the **Also called** column is safe to use. Anything marked *Banned* or *Deprecated* is not.
4. If a term is in neither this file nor the **Wiom System Terminology**, do not expand it, define it, or infer its meaning. Say it is undefined and ask.
5. Never expand an acronym marked UNRESOLVED. Write it as it is.
6. Before using any term in the collision register (section 9), apply its rule. Never resolve a collision by picking the more likely reading.
7. Hindi terms in the product are proper nouns. Never translate them.
8. This file describes Wiom, not the world. Standard industry terms keep their standard meaning unless listed here.
9. **Identifiers are exempt.** This file governs prose — what you write and say. It does not govern the names of things in systems. Metric names, column names, table names, event names, API fields and repository paths are quoted **verbatim**, including banned and deprecated words: `partner_reported_active_customers` and `psf_per_active_customer` stay exactly as they are. Never rename an identifier to comply with this file, and never invent a compliant alias for one — a renamed identifier does not exist, and a query built on it will not run. Where an identifier's name conflicts with a canonical term, quote the identifier and use the canonical term in the sentence around it.

**Table format.** Four columns throughout: Canonical term, Definition, Also called, Usage rule. *Deprecated* marks a word Wiom used and retired. *Banned* marks a word Wiom never used, usually drifted in from the industry.

---

## 2. Governance vocabulary

Applies to every Wiom document — strategy, PRD, spec, service definition, doctrine, and this file.

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Canonical Truth** | Each domain owns exactly one truth. Invoked when a component is about to own two. | C1 | C1 is a clause number in governance documents, not an abbreviation — do not treat it as one. |
| **LOCKED** | A document approved and frozen. | — | Never generate downstream work from an unlocked document. State lock status when citing one. |
| **Invariant** | A rule that must always hold. | — | Identifier form is fixed per document family. Never renumber an invariant. |
| **Parameter** | A governed value that can be tuned without changing behaviour. | — | Every parameter has a **default**. Write "default" for the current value — never "symbolic". |
| **Boundary value** | A numbered constraint inside a doctrine. | BV | Cite as `BV<n>`. Scoped to its own doctrine — never cross-reference BV numbers between doctrines. |
| **Doctrine** | A governing document for a programme's behaviour. | — | Name it, for example the Reignite doctrine. Never write "the doctrine" unqualified. |

---

## 3. Actors

**Structural rule.** Wiom is a two-sided platform. Demand side is customers. Supply side is CSPs, their Admins and their Technicians. Wiom is the platform, not a participant on either side. Never describe a CSP, an Admin, a Technician or any CSP employee as working for Wiom.

### 3.1 Supply side

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **CSP** | Connection Service Provider. The last-mile supply business that installs and maintains customer connections. Refers both to the entity and to its primary user, the owner or admin — interchangeable by design. | — | Never expand in prose; write "CSP". **Deprecated: Partner, Annu Bhaiya** (v0.2). Banned: ISP partner, LCO, retailer, dealer, vendor, franchisee, channel partner. |
| **Admin** | An employee of the CSP owner who manages the team and tasks on the owner's behalf. Holds **manager** or **manager plus** role against the CSP entity. | CSP Admin, Manager | **Deprecated: partner admin** (v0.2, follows the Partner deprecation). Banned: owner, when the manager is meant. |
| **Technician** | Works for the CSP. Performs tasks at the last mile, using the **Technician App**. | — | **Deprecated: Rohit** (v0.2). Banned: engineer, expert, installer, field agent, field tech, service engineer. |
| **Technician App** | The Technician's mobile app, distinct from the CSP app the CSP and Admins use. | — | Canonical name (v0.6). Never "Rohit app" or "the Technician's app"; `Expert-App` and `Technician-App` are repository names (rule 9). |

### 3.2 Demand side

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Customer** | The person buying internet from Wiom. Archetyped as first-time Wi-Fi users in non-metro India. Count people, not households. | Cx, Verma Parivar | **Cx** in tables and internal notes, **customer** in prose, **Verma Parivar** where the archetype is the point. Verma Parivar is a proper noun — never translate or pluralise. Banned: user, subscriber, end user, consumer. |

### 3.3 Wiom internal

Write the team or user in full. Use **team** when the acting party is the function, **user** when it is an individual in a system flow.

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Wiom Ops team** / **Wiom Ops user** | Manages CSPs and on-ground operations execution, including reviewing CSPs' ISP renewal proofs. | — | Banned: Wiom (bare), Ops (bare). |
| **Wiom Growth team** / **Wiom Growth user** | Growth function. | — | Banned: Wiom (bare), Growth (bare). |
| **Wiom Finance team** / **Wiom Finance user** | Finance function. | — | Banned: Wiom (bare), Finance (bare). |
| **Wiom Product team** / **Wiom Product user** | Product function. | — | Banned: Wiom (bare), Product (bare). |
| **Wiom CX team** / **Wiom CX user** | Customer-facing support, including customer refunds. | — | Banned: call centre agent, care, customer care, support agent, customer service team. |
| **Wiom PTL team** / **Wiom PTL user** | CSP-facing support. | Trust Line | PTL expansion UNRESOLVED — never expand. Banned: partner support, CSP care. |
| **BDO** | Business development officer. Wiom-side field acquisition role, owning booking capture and attendance. | — | Expansion is recorded, so it may be expanded on first use. |

### 3.4 Outside Wiom

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Operator** | A local last-mile operator in the wider market who is **not** a Wiom CSP. | local cable operator | Use only for the wider market. Never for a Wiom CSP. |
| **ISP** | The upstream internet service provider a CSP buys bandwidth from. Wiom holds no ISP relationship. | — | Never describe Wiom as an ISP or as holding an ISP relationship. |

---

## 4. Work items

**Task is the primary noun. "Ticket" is banned in all product contexts.**

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Task** | A unit of work for a CSP, Admin or Technician. | — | Never write bare "task" where the type matters — qualify it per the rows below. **Deprecated: ticket** (v0.2). Banned: job, work item. |
| **Booking** | A customer booking a new connection to be installed. | — | Canonical on both sides of the marketplace. **Deprecated: lead** (v0.2). Banned: order, signup, enquiry. |
| **Install task** | What the CSP does after a booking to fulfil it and complete the installation. | installation, install | **Deprecated: install ticket**. |
| **Service task** | Customer-raised service request, owned by Support Resolution OS. | restore task | **Restore task** names only TAS's copy of a service task, which the CSP app and the Technician App show (v0.6). **Deprecated: service ticket, complaint ticket**. Banned: complaint. |
| **Overdue Time Buffer** | The time past a service task's deadline before TAS marks it overdue and the CSP app escalates it. A configurable parameter (0 in code, so overdue at the deadline). | — | v0.7. Code: `OVERDUE_GRACE_HOURS`. Pairs with the urgent buffer before the deadline. Never "grace". |
| **Pickup task** | Netbox retrieval work. | PUT | **Deprecated: pickup ticket, return ticket, retrieval ticket**. |
| **ISP renewal task** | The task form of an ISP renewal (section 5.3). | — | **Deprecated: ISP ticket, recharge ticket, ISP recharge task, ISP plan renewal**. |

**Exception.** `TPS-<n>` engineering items in the issue tracker remain "tickets". That is a tooling artefact outside the product vocabulary. Never let it leak back into product writing.

---

## 5. Commercial model

**Highest-cost error in this file:** a customer **recharge** and an **ISP renewal** are different events by design — different payer, different payee, different duration. Never treat them as the same.

### 5.1 The economic unit

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Connection** | The CSP's economic unit, and the key identifier every task is conducted against. CSP earnings are based on connections. | active base | **CSPs have connections, never customers.** Never write "a CSP's customers". The physical unit serving a connection is the Netbox (section 6). Banned: subscriber, line, account. |

### 5.2 Customer plans, payments and offers

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **RWGKN** | Recharge wala ghar ka net. The overall Wiom offering to the customer. | — | Use for the **offering as a whole**. Never where the plan structure specifically is meant — that is PayG. Never expand in artefacts. |
| **PayG** | The pay-as-you-go plan structure: short-tenure recharges, 1/7/14/28-day. | — | Casing is **PayG**, always. Refers to **the plans**, not the offering. Use "Pay-as-you-Go Home Internet" only when naming the market category externally. Banned: PAYG, payg, prepaid, flexible plan, pay-as-you-go (as a Wiom product name). |
| **Recharge** | A customer paying for a new plan of variable duration. | — | Banned: renewal, top-up, payment, subscription payment. |
| **Plan** | The named product the customer buys. Distinct from the **ISP plan** the CSP buys upstream. | — | Never conflate the two — name whose plan it is. Banned: package, pack. |
| **Legacy plan** | Pre-PayG pricing. | M+ (data layer only) | Write "legacy" in prose; **M+** only when quoting a column or query — the general case is rule 9 in section 1. Banned: old plan, monthly plan. |
| **Customer entitlement** | The promise of N days of usable internet, created by a recharge. Distinct from the plan that produced it. | — | Never write bare "entitlement" — **CSP entitlement** (section 5.4) is a different thing. Distinct also from an **entitlement extension**, a grant of extra days on top of it. Banned: plan, validity, subscription. |
| **Grace period** | The days from plan expiry until the Netbox recovery (pickup) is triggered: 15 as set today. The number is a configurable parameter and may differ by zone. A recharge inside it keeps the connection. | — | v0.6 meaning; configurable, v0.7. Not the **access cut-off delay**, and not an **entitlement extension**. Never write bare "grace". Banned: buffer, extension. |
| **Access cut-off delay** | The short wait after a customer entitlement ends before Customer Access Entitlement OS blocks access. Meant as a day. The code reads a bare number as milliseconds, so a value given as a count of seconds becomes about a thousandth of the intended wait (ISS-RECHARGE-11). | — | v0.6. Never call it grace or a grace period. |
| **Entitlement extension** | Extra days added to a customer entitlement, for any reason: the **Acquisition Offer** at booking, a **reward**, or compensation for a service failure. | — | v0.6: the action, whatever the reason; name the reason. Not a grace period. Banned: extension (bare), credit. |
| **Extra internet days** | The days of internet by which an entitlement extension is given. Other means may exist. | — | Use for the days themselves; for the grant write **entitlement extension**. Banned: free days. |
| **Booking fee** | What a customer pays to secure a booking. Varies by location. | — | Banned: deposit, joining fee. |
| **Customer security deposit** | A deposit placed by the customer, with late-fee and refund handling. | customer SD | Always name the payer — the CSP's deposit is a different thing (section 5.4). |
| **Acquisition Offer** | The entitlement extension committed to a customer at booking to drive conversion, given as extra internet days on the first plan or first recharges. Any extra internet days committed to the customer at booking are an Acquisition Offer, whatever the booking group, including the free first-plan days of groups I, I1 and I3 (v0.7). | — | **Deprecated: Welcome offer, Welcome internet** (v0.6). Code identifiers keep their "welcome" names (rule 9). Banned: joining bonus, intro offer. |
| **Migration coupon** | The coupon a customer eligible for the move to PayG pricing receives when the free-trial carousel opens. | — | v0.7. Code: `assignMigrationCoupon`. **Deprecated: welcome coupon.** |
| **Reward** | Bonus days or credit granted to a customer. Bonus days are an entitlement extension. | — | Customer side only. The CSP equivalent is **Bonus** (section 5.4). |
| **Install-day payment** | What a customer pays on install day: the customer security deposit or, for some booking groups, the first plan. | — | v0.6. Name which it is. |
| **Segment** | A customer grouping used to target plans and offers. | — | Banned: cohort (when segment is meant), bucket. |
| **Plan recommendation** | The plan targeted at a customer by segment. | — | — |
| **Humara Wala Wiom** | The Jan 26 2026 brand and system reset. | — | Proper noun. Never translate. |
| **Sachet** | Strategic framing for small-denomination access. | — | Strategy contexts only. Never in customer-facing copy. Banned: micro-plan, small pack. |

### 5.3 The ISP relationship

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **ISP renewal** | A CSP renewing the ISP plan provisioned for a single customer. Durations differ from customer recharge durations by design. | ISP renewal task | **Deprecated: ISP recharge, ISP ticket, recharge ticket, ISP plan renewal, CSP recharge, partner recharge**. Banned: recharge, for this event. |
| **ISP plan** | The plan the CSP buys from their upstream ISP. | — | Never conflate with the customer's Wiom plan. Banned: upstream plan, partner plan. |
| **ISP renewal window** | The period one ISP renewal covers for one connection, as the Renewal Validator records it. | — | v0.6. |
| **Installation ISP renewal proof** | The photo of the CSP's first ISP renewal for a new connection, reviewed by the Wiom Ops team (for CSPs on the verification list) before the Installation ISP Renewal Payout is released. | — | v0.6. **Deprecated: install proof.** |
| **Dominance pilot** | The install pilot that gives opted-in CSPs a 90- or 120-day first ISP plan and a higher Installation ISP Renewal Payout. | — | v0.6. |

### 5.4 CSP economics

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Security Deposit** | The deposit a CSP holds against Netboxes in the field. | SD, CSP SD | Successor to PSF but commercially different — never describe the two as the same mechanism. **Deprecated: PSF, Partner Security Fund**. **SD** also names a customer deposit and a person's initials — qualify on first use. |
| **Wallet** | The CSP's in-app wallet holding Wiom earnings and deductions. | — | Wiom earnings only, not the CSP's wider finances. Banned: balance, account. |
| **Ledger** | The record of credits and debits into the wallet. | wallet ledger | Always the wallet's ledger. Never "entitlement ledger" — that reads as the customer's. Banned: statement, account. |
| **CSP entitlement** | The running record of what a CSP has earned. | — | Never bare "entitlement" — that is the customer's (section 5.2). |
| **CSP payout** | The computed amount payable to a CSP. | — | Banned: settlement, when the payout is meant. |
| **ISP renewal payout** | The CSP's earning for each ISP renewal it completes for a connection. | — | v0.6 (owner, 2026-10-08). Banned: commission, incentive, for this. |
| **Installation ISP Renewal Payout** | The ISP renewal payout on a new connection's first ISP renewal, at install. Paid once. For a CSP enrolled in the dominance programme, the install's ISP renewal covers the plan's 90 or 120 days and pays that plan's rate. | — | v0.6; dominance plans v0.7. Always the full term. **Deprecated: install payout.** |
| **Advance-month ISP renewal** | An ISP renewal recorded for each further month of a multi-month ISP renewal paid in advance at install (months 2 onwards of a dominance plan). Each counts as one ISP renewal in the Bonus of the cycle its month falls in; it pays nothing on its own. | — | v0.7 (owner, 2026-10-14). Code: `dominance_recharge`. **Deprecated: dominance month credit, dominance recharge.** |
| **Bonus** | CSP earnings tied to quality compliance and to the CSP's quality tier band. | — | **CSPs only. Technicians do not receive a bonus.** Not tied to task completion — never describe it as per-task. **Deprecated: Lottery**, the retired Technician bonus. Banned: incentive, commission, payout. |
| **Carry fee** | Accrual against a CSP holding idle Netboxes. | — | Banned: idle fee, holding charge. |
| **Carry Fee Idle Days Threshold** | The days a Netbox can sit idle with a CSP before the carry fee starts on it. A configurable parameter. | — | v0.7. Code: `IDLE_THRESHOLD_DAYS` (Asset Custody OS). Never "grace". |
| **Top Up Deadline** | The date by which a CSP whose Security Deposit has fallen below the minimum must top it up; once it passes, Payment Settlement OS executes the minimum breach. | — | v0.7. Code: `topup_grace_deadline`. Never "grace". |
| **Outstanding Netbox Count** | The number of Netboxes outstanding with a CSP, across the six custody states that count. | — | v0.6 (owner, 2026-10-06). The count, never the rupee value — that is Netbox Risk Exposure. |
| **Netbox Risk Exposure** | Financial exposure from Netboxes outstanding with a CSP, net of the Security Deposit held against them. More deposit means less exposure. | — | Never confuse with **Demand Exposure Band**. Never write "exposure" alone. Sign convention UNRESOLVED — state which you mean. Banned: risk, liability. |
| **Demand Exposure Band** | The band a CSP sits in, determining how many new connections and install tasks they receive. | — | Never shorten to "exposure", and never merge with Netbox Risk Exposure. Never write bare "tier" for it — that names the quality tier band. Banned: bucket, zone exposure. |
| **Capacity cap** | Maximum active connections per CSP. | — | Banned: quota, limit. |

---

## 6. Internet Experience (IX)

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **IX** | Internet Experience. The umbrella for connection quality vocabulary. | Internet Experience | Either form is fine. Whether IX metric *names* are governed here or by the analytics semantic layer is unresolved (section 10). Banned: QoE, network health. |
| **Netbox** | The physical unit Wiom owns, installed by the CSP at the customer's home. | — | Written `Netbox` — never `NetBox`, `net box` or `netbox`. The commercial unit it serves is the **Connection** (section 5.1); never interchange the two. Banned as a substitute for Netbox: router, device, CPE, modem, box, hardware. Platform terms built on the word — device custody, device order, device return, device swap — keep their names. |
| **Wiom Net** | Public internet access carried by Netboxes. Every Netbox also emits a public signal, which anyone can buy for a small payment. | — | People who buy it are **Wiom Net customers**, distinct from home customers. Banned: public wifi, hotspot, free wifi. |
| **Ping** | Device liveness signal. **First ping** is the canonical activation event — plan validity starts on first ping. | — | **Intent, not yet built** (v0.6): code starts plan validity when the activation call runs. Write the intent and say the code differs where it matters. Banned: heartbeat, telemetry signal. |
| **Uptime** | Share of hours with ping present. | — | Banned: availability, in device context. |
| **Outage** | Loss of service affecting many connections in an area at once, rather than a fault on a single connection. | — | Use only for the multi-connection case; a single connection losing service is a **service task**. Either the platform detects it or the CSP reports it. The work of handling one has no canonical task name yet — do not invent one. Banned: downtime, mass outage, service interruption. |
| **Speed** | Internet speed delivered to the customer. | — | Always state the tier or the measured figure — never "fast" or "slow" alone. Banned: bandwidth, throughput, in customer contexts. |
| **Optical power** | Field diagnostic reading of signal strength at the Netbox. | — | Banned: signal strength, light levels. |
| **PPPoE ID** | Connection identifier on the ISP side. | — | Banned: pppoe, ppoe, user id. |
| **NAS ID** | Network identifier; the join key in most analysis. | — | Write `nas_id` only when quoting a column or query. |
| **UPI ID** | The customer's Unified Payments Interface address. | — | v0.6 (owner, 2026-10-06). Canonical as written; never "UPI" alone. |

---

## 7. Workflow and operations

### 7.1 Cross-cutting

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Zone** | Geographic serviceability unit. | — | Banned: area, catchment, cluster. |
| **Polygon** | The geographic unit for pricing and serviceability configuration. | — | Finer than a zone and used for configuration, not service planning. Never use interchangeably with zone. |
| **Serviceability** | Whether a location can be served. | — | Three live senses: the **booking gate**, the **promise prediction**, and the **geographic configuration**. Always say which — they answer different questions. |
| **Serviceability check** | The booking-gate check of whether a location can be served, run at different stages: before the booking payment (G1) and after the address (G2). | G1, G2 (the stages) | v0.6. Name the stage. **Deprecated: G1 check** as the name of both. Banned: feasibility check, location check. |
| **Promise** | The predicted date by which a location can be served. | — | Banned: ETA, estimate. |
| **Turnaround time** | Elapsed time across a defined leg. | TAT | Always name both ends of the leg. Banned: latency, cycle time. |
| **Handshake** | A verified handover between two parties. | — | Name the parties and the direction. Banned: verification, OTP check. |
| **Task completion handshake** | The handshake between the Technician and the customer that confirms a task is complete. Its method is named: the **happy code**, an OTP provided, and so on. | — | v0.6. Name the method. |
| **Happy code** | The OTP the customer gives the Technician to complete the task completion handshake. | — | v0.6. **Deprecated: Handshake code.** |
| **CSP reassignment** | Moving a live connection from one CSP to another. | — | The connection persists; only the servicing CSP changes. |

### 7.2 Install task

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Booking Confirmed** | A booking whose payment is complete, whose install date the customer has selected and whose address is entered. It is then sent as the connection request. | — | v0.6; the install date counts (v0.7). The customer's "booking confirmed" message is meant to mark this moment. The order of payment, date and address, and whether the date comes before the connection request, differ by booking flow: a design choice of each flow, subject to change, not a defect (owner, 2026-10-14). Write **Booking Confirmed**, never bare "confirmed". **Deprecated: Confirm** (v0.6). Banned: acceptance, agreement. |
| **Connection request** | The booking sent to the CSP platform to create a connection, once it is Booking Confirmed. | — | v0.6. |
| **Booking group** | The variant a booking runs: who picks the install date, what the customer pays when, and the first plan. | — | v0.6. Groups are written by their codes (J2, J3, I3…); each folder's terminology file says what each code does. |
| **Slot** | The committed install window. The SLA attaches to the slot. | — | Banned: appointment, time, samay. |

### 7.3 Service task

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Seva Sthithi** | In-app CSP surface showing service status. | — | Proper noun. Never translate. Banned: service status. |
| **Escalation** | A service task raised beyond its first responder. | — | Banned: complaint escalation. |
| **TAT breach** | Missing the committed turnaround time. | — | — |

### 7.4 Pickup task

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Self-drop** | The customer returns the Netbox themselves rather than the CSP collecting it. | — | Banned: customer return. |

### 7.5 Customer contact

| Canonical term | Definition | Also called | Usage rule |
|---|---|---|---|
| **Captive portal** | The Wi-Fi sign-in surface, including PM WANI compliance. | — | Banned: login page, splash page. |
| **IVR call** | An automated inbound or outbound customer call. | — | Banned: robocall, auto-dial. |
| **IVR PIN** | The PIN entered on an IVR call to reach the other party on a task. A restore task has two: the customer's and the CSP side's; both are IVR PINs. | — | v0.6; both sides, v0.7. **Deprecated: calling code.** |
| **Masked calling** | Connecting two parties without exposing either number. | — | Banned: proxy call. |
| **Call disposition** | The recorded outcome of a call. | — | Banned: call status, outcome code. |
| **Message template** | The reusable content of a customer message. | — | Banned: canned message. |

---

## 8. Deprecated terms

Every retired term has a replacement. Never reintroduce the left column.

| Retired term | Use instead | Section | Retired |
|---|---|---|---|
| Partner, Annu Bhaiya | **CSP** | 3.1 | v0.2 |
| Partner admin | **Admin**, or CSP Admin, Manager | 3.1 | v0.2 |
| Rohit | **Technician** | 3.1 | v0.2 |
| Ticket, in product contexts | **Task**, qualified by type | 4 | v0.2 |
| Lead | **Booking** | 4 | v0.2 |
| ISP recharge, ISP ticket, recharge ticket, ISP plan renewal, CSP recharge | **ISP renewal** / **ISP renewal task** | 5.3 | v0.2 |
| PSF, Partner Security Fund | **Security Deposit** — successor, but a different mechanism | 5.4 | v0.4 |
| Lottery | No replacement — the Technician bonus is retired outright. Bonus is CSP-only. | 5.4 | v0.4 |
| Install ticket | **Install task** | 4 | v0.2 |
| Service ticket, complaint ticket | **Service task** | 4 | v0.2 |
| Pickup ticket, return ticket, retrieval ticket | **Pickup task** | 4 | v0.2 |
| Welcome offer, Welcome internet | **Acquisition Offer** | 5.2 | v0.6 |
| Free days | **Extra internet days**; the grant is an **entitlement extension** | 5.2 | v0.6 |
| Install payout | **Installation ISP Renewal Payout** | 5.4 | v0.6 |
| Install proof | **Installation ISP renewal proof** | 5.3 | v0.6 |
| G1 check | **Serviceability check**, naming the stage (G1, G2) | 7.1 | v0.6 |
| Confirm (as a funnel stage; the verb is fine) | **Booking Confirmed** | 7.2 | v0.6 |
| Handshake code | **Happy code** | 7.1 | v0.6 |
| Calling code | **IVR PIN** | 7.5 | v0.6 |
| Welcome coupon | **Migration coupon** | 5.2 | v0.7 |
| Dominance month credit, dominance recharge | **Advance-month ISP renewal** | 5.4 | v0.7 |
| P1–P5 prioritisation | The four release lenses: **Completeness**, **Trust-builders**, **Serviceability**, **Safeguards**. Note "Serviceability" here names a release lens, not the serviceability check in section 7.1. | — | Jun 2026 |
| 30 June success marker | No replacement — retired outright, not superseded | — | Jun 2026 |

**Banned, never used.** These drifted in from the industry and were never Wiom words, so they have no retirement date: call centre agent, complaint, renewal used bare, zone exposure, and bare **Wiom**, **Ops**, **Growth**, **Finance** or **Product** where a team is meant. Replacements are in the sections above.

---

## 9. Collision register

Terms with more than one live reading. Never resolve by picking the more likely one.

| Term | Hazard | Rule |
|---|---|---|
| **Renewal** | Banned as an alias for customer **recharge**, but canonical inside **ISP renewal**. One word, opposite verdicts. | Never write "renewal" alone. Write **recharge** or **ISP renewal**. |
| **Recharge** | A customer buying days, versus a CSP renewing upstream. | Customer side only. For the CSP write **ISP renewal**. |
| **Exposure** | **Netbox Risk Exposure**, financial, versus **Demand Exposure Band**, allocation. Unrelated. | Never write "exposure" alone. Use the full term. |
| **Entitlement** | What a **CSP has earned** versus what a **customer is owed**. | Never bare. Write **CSP entitlement** or **customer entitlement**. |
| **Grace** | The **grace period** (15 days to the Netbox recovery) versus the **access cut-off delay** (a short wait before access is blocked). | Never bare. Use the full term. |
| **Payout** | **CSP payout** (what is payable), **ISP renewal payout** and **Installation ISP Renewal Payout** (what an ISP renewal earns), **Bonus** (quality). | Name which. |
| **Security deposit / SD** | Paid **by the customer** versus **by the CSP**. Opposite parties. It is also a person's initials. | Always name the payer, and qualify on first use. |
| **Plan** | The customer's Wiom plan versus the CSP's upstream **ISP plan**. | Name whose plan it is. |
| **Task** | Install, service, pickup and ISP renewal work — and, in funnel analysis, demand issued to a CSP, which is not a work item at all. | Never bare where type matters. In funnel work write **demand (task)** on first use. |
| **CSP** | The business entity and its primary user. Interchangeable by design. | Do not force a distinction the business does not make. Where the acting individual matters and is not the owner, name the role — **Admin**, **Technician**. |
| **Connection vs Customer** | A CSP's base is measured in connections; a customer is a household. | CSPs have connections, never customers. Never convert silently. |
| **Netbox vs Connection** | The device versus the economic unit it serves. | A Netbox is retrieved; a connection is churned. |
| **Serviceability** | Booking gate, promise prediction, or geographic configuration. | Say which check you mean. |
| **Recovery** | Money recovered, a Netbox recovered, or a CSP recovering its quality standing. | Always qualify. |
| **Settlement** | Paying out a CSP, closing an exit, or settling asset liability. | Name the domain. |
| **Deactivation** | Ending a **connection** versus removing a **CSP** on exit. | Name the subject. |
| **Taper** | The intervention that causes throttling versus the allocation behaviour that results. | Write **routing taper** or **allocation taper**. |
| **RWGKN vs PayG** | The offering as a whole versus the plan structure within it. | RWGKN for the offering, PayG for the plans. |
| **Migration** | Customer legacy-to-PayG plan migration versus codebase or service migration. | Always qualify: **plan migration** or **service migration**. |
| **Rating** | CSP rating, Wiom scoring the CSP, versus Cx rating, the customer scoring the visit. | Always qualify. |
| **Conversion** | Names no funnel leg on its own — booking-to-connection and task-to-install are different numbers. | Never bare. Name both ends of the leg. |
| **Cluster** | Architectural grouping versus geographic catchment. | For geography write **zone**. The architectural sense belongs to the systems terminology. |
| **Admin** | The CSP-side manager role versus a generic system administrator. | CSP-side only. For system administration write "system administrator" in full. |

---

## 10. UNRESOLVED — needs a ruling

Do not expand or define any of these. Each is also tracked, with where to update it once answered, in `context/_maintainer/UNKNOWNS.md`.

1. **PTL** — expansion not recorded. Trust Line is a synonym, not the expansion.
2. **NUT** — expansion not recorded.
3. **SE** — appears in pilot segmentation, "good SE / bad SE". Referent unknown.
4. **Netbox Risk Exposure** — the term is defined in section 5.4; only its sign convention is undecided, between refund liability and unfunded Netbox risk. State which you mean.
5. **App-facing Hindi labels** beyond Seva Sthithi — need collecting and freezing.
6. **Bonus tier bands** — the band names are not recorded. If they are fixed vocabulary they belong in section 5.4.
7. **IX metrics** — whether IX metric names are governed here or by the Wiom Analytics MCP semantic layer.

---

## 11. Metrics

Metric definitions are **not** governed by this file. The **Wiom Analytics MCP** semantic layer is the authority: query it for the definition, dimensions and SQL of any metric rather than defining one here.

Three vocabulary rules still apply, because they are naming hazards rather than definitions.

- **NUT** — never expand.
- **Conversion** — never write it bare; name both ends of the leg.
- **Fresh cohort** and **plan-migration cohort** — always report separately, and qualify which migration is meant. Their behaviour diverges sharply, and merging them hides the divergence.
