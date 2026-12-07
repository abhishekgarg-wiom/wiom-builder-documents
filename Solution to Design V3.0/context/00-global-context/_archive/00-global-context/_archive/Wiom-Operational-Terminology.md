# Wiom Lexicon — Canonical Terms for AI Agents

> **Status:** v0.4 — DRAFT. Terms marked UNRESOLVED require a human ruling before this file is treated as authoritative.
>
> **Scope:** Business and product vocabulary. System, service, and architecture vocabulary lives in the **Wiom Systems Lexicon**. Where a governed document defines a term, that document wins and this file must be corrected to match.

---

## 1. Operating Rules for Agents

1. Use the **Canonical Term**. Never substitute a banned or deprecated word, even if the human used one.
2. If the human uses a banned or deprecated word, answer using the canonical term. Do not correct them, and do not comment on it.
3. Anything in the **Also Called** column is safe to use. Anything marked *Banned* or *Deprecated* in the Usage Rule is not.
4. If a term is not in this file or the Systems Lexicon, do not expand it, define it, or infer its meaning. Say it is undefined and ask.
5. Never expand an acronym marked UNRESOLVED. Write the acronym as-is.
6. Before using any term in the Collision Register (§9), apply its rule. Never resolve a collision by picking the more likely reading.
7. Hindi terms in the product are proper nouns. Do not translate them into any artefact in English.
8. This file describes Wiom. It does not describe the world. Standard industry terms keep their standard meaning unless listed below.

**Table format.** Every table uses four columns: Canonical Term, Definition, Also Called, Usage Rule. *Deprecated* marks a word Wiom used and retired. *Banned* marks a word Wiom never used, usually drifted in from the industry.

---

## 2. Governance Vocabulary

Applies to every Wiom document — strategy, PRD, spec, service definition, doctrine, and this lexicon.

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Canonical Truth** | Each domain owns exactly one truth. Invoked when a component is about to own two. | C1 | C1 is the clause number in governance documents, not an abbreviation — do not treat it as one. |
| **LOCKED** | A document approved and frozen. | — | Never generate downstream work from an unlocked document. State lock status when citing one. |
| **Invariant** | A rule that must always hold. | — | Identifier form is fixed per document family. Never renumber an invariant. |
| **Parameter** | A governed value that can be tuned without changing behaviour. | — | Every parameter has a **default**. Write "default" for the current value — never "symbolic" or other document-family jargon. |
| **Boundary value** | A numbered constraint inside a doctrine. | BV | Cite as `BV<n>`. Scoped to its own doctrine — never cross-reference BV numbers between doctrines. |
| **Doctrine** | A governing document for a programme's behaviour. | — | Name it, e.g. the Reignite doctrine. Never write "the doctrine" unqualified. |

---

## 3. Actors

**Structural rule.** Wiom is a two-sided platform. Demand side = customers. Supply side = CSPs, their Admins, and their Technicians. Wiom is the platform, not a participant on either side. Never describe a CSP, an Admin, a Technician, or any CSP employee as working for Wiom.

### 3.1 Supply side

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **CSP** | Connection Service Provider. The last-mile supply business. Refers both to the entity and to its primary user — the owner or admin — used interchangeably by design. | — | Never expand in prose; write "CSP". **Deprecated: Partner, Annu Bhaiya** — both were Wiom terms, retired v0.2. Banned: ISP partner, LCO, retailer, dealer, vendor, franchisee, channel partner. |
| **Admin** | An employee of the CSP owner who manages the team and tasks on the owner's behalf. Holds **manager** or **manager plus** role against the CSP entity. | CSP Admin, Manager | **Deprecated: partner admin** (retired v0.2, follows the Partner deprecation). Banned: owner (when the manager is meant). |
| **Technician** | Works for the CSP. Performs tasks at the last mile. | — | **Deprecated: Rohit** — a Wiom term, retired v0.2. Banned: engineer, expert, installer, field agent, field tech, service engineer. |

### 3.2 Demand side

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Customer** | The household buying internet. Archetyped as first-time Wi-Fi households in non-metro India. | Cx, Verma Parivar | Use **Cx** in tables and internal notes, **customer** in prose, **Verma Parivar** where the archetype is the point. Verma Parivar is a proper noun — never translate or pluralise. Banned: user, subscriber, end user, consumer. |

### 3.3 Wiom internal

Always write the team or user in full. Use **team** when the acting party is the function; **user** when it is an individual in a system flow.

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Wiom Ops team** / **Wiom Ops user** | Manages CSPs and on-ground operations execution. | — | Banned: Wiom (bare), Ops (bare). |
| **Wiom Growth team** / **Wiom Growth user** | Growth function. | — | Banned: Wiom (bare), Growth (bare). |
| **Wiom Finance team** / **Wiom Finance user** | Finance function. | — | Banned: Wiom (bare), Finance (bare). |
| **Wiom Product team** / **Wiom Product user** | Product function. | — | Banned: Wiom (bare), Product (bare). |
| **Wiom CX team** / **Wiom CX user** | Customer-facing support. | — | Banned: call centre agent, care, customer care, support agent, customer service team. |
| **Wiom PTL team** / **Wiom PTL user** | CSP-facing support. | Trust Line | PTL expansion UNRESOLVED — never expand. Banned: partner support, CSP care. |

---

## 4. Work Items

**Task is the primary noun. "Ticket" is banned in all product contexts.**

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Task** | A unit of work for a CSP, Admin, or Technician. | — | Never write bare "task" where the type matters — qualify it per the rows below. **Deprecated: ticket** (retired v0.2). Banned: job, work item. |
| **Booking** | A customer booking a new connection to be installed. | — | Canonical on both sides of the marketplace. **Deprecated: lead** (retired v0.2). Banned: order, signup, enquiry. |
| **Install task** | What the CSP does after a booking to fulfil it and complete the installation. | installation, install | **Deprecated: install ticket**. |
| **Service task** | Customer-raised service request. | restore task | Both names are live — **restore task** appears in some apps. **Deprecated: service ticket, complaint ticket**. Banned: complaint. |
| **Pickup task** | Netbox retrieval work. | PUT | **Deprecated: pickup ticket, return ticket, retrieval ticket**. |
| **ISP renewal task** | The task form of an ISP renewal (§5). | — | **Deprecated: ISP ticket, recharge ticket, ISP recharge task**. |

**Exception.** `TPS-<n>` engineering items in the issue tracker remain "tickets". That is a tooling artefact outside the product vocabulary. Never let it leak back into product writing.

---

## 5. Commercial Model

Covers the CSP's economic unit, customer plans and payments, the CSP-side ISP relationship, and CSP economics.

**Highest-cost error in this file:** a customer **recharge** and an **ISP renewal** are different events by design — different payer, different payee, different duration. Never treat them as the same.

### 5.1 The economic unit

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Connection** | The CSP's economic unit and the key identifier every task is conducted against. Earnings are based on connections. | active base, customer base | **CSPs have connections, never customers.** Never write "a CSP's customers". The physical device serving a connection is the Netbox (§7). Banned: subscriber, line, account. |

### 5.2 Customer plans and payments

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **RWGKN** | Recharge wala ghar ka net. The overall Wiom offering to the customer. | — | Use for the **offering as a whole**. Never use where the plan structure specifically is meant — that is PayG. Never expand in artefacts. |
| **PayG** | The pay-as-you-go plan structure: short-tenure recharges, 1/7/14/28-day. | — | Casing is **PayG**, always. Refers to **the plans**, not the offering. Use "Pay-as-you-Go Home Internet" only when naming the market category externally. Banned: PAYG, payg, prepaid, flexible plan. |
| **Recharge** | A customer paying for a new plan of variable duration. | — | Banned: renewal, top-up, payment, subscription payment. |
| **Plan** | The named product the customer buys. | — | Banned: package, pack. |
| **Legacy plan** | Pre-PayG pricing. | M+ (data layer only) | Write "legacy" in prose; **M+** only when quoting a column or query. Banned: old plan, monthly plan. |
| **Entitlement** | The promise of N days of usable internet, created by a recharge. | — | Distinct from the plan that produced it. Banned: plan, validity, subscription. |
| **Grace period** | Post-expiry window before access ends. | — | Distinct from **entitlement extension**, which is compensatory. Banned: buffer, extension. |
| **Humara Wala Wiom** | The Jan 26 2026 brand and system reset. | — | Proper noun. Never translate. |
| **Sachet** | Strategic framing for small-denomination access. | — | Strategy contexts only. Never in customer-facing copy. Banned: micro-plan, small pack. |

### 5.3 The ISP relationship

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **ISP renewal** | A CSP renewing the ISP plan provisioned for a single customer. Durations differ from customer recharge durations by design. | ISP renewal task | **Deprecated: ISP recharge, ISP ticket, recharge ticket**. Banned: recharge (for this event). |
| **ISP plan** | The plan the CSP buys from their upstream provider. | — | Never conflate with the customer's Wiom plan. Banned: upstream plan, partner plan. |

### 5.4 CSP economics

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Security Deposit** | The deposit a CSP holds against Netboxes in the field. | SD | Successor to PSF, but commercially different — never describe the two as the same mechanism. **Deprecated: PSF, Partner Security Fund** — the PSF construct is retired and no longer in use. **SD** also means a person's initials; qualify on first use. |
| **Wallet** | The CSP's in-app wallet holding Wiom earnings and deductions. | — | Wiom earnings only — not the CSP's wider finances. Banned: balance, account. |
| **Ledger** | The record of credits and debits into the wallet. | wallet ledger | Always the wallet's ledger. Banned: statement, account. |
| **Bonus** | CSP earnings tied to quality compliance and tier band. | — | **CSPs only. Technicians do not receive a bonus.** Not tied to task completion — never describe it as per-task. **Deprecated: Lottery** — the retired Technician bonus. Banned: incentive, commission, payout. |
| **Carry fee** | Accrual against a CSP holding idle Netboxes. | — | Banned: idle fee, holding charge. |
| **Netbox Risk Exposure** | Financial exposure from Netboxes outstanding with a CSP, net of the Security Deposit held against them. More deposit means less exposure. | exposure | Never confuse with **Demand Exposure Band** — different concept, shared word. When writing "exposure" alone, the reader must already know which is meant; prefer the full term. Sign convention UNRESOLVED — state which you mean. Banned: risk, liability. |
| **Demand Exposure Band** | The ranked tier a CSP sits in, determining how many new connections and install tasks they receive. | — | Never shorten to "exposure". Never merge with Netbox Risk Exposure. Banned: tier, bucket. |
| **Capacity cap** | Maximum active connections per CSP. | — | Banned: quota, limit. |

---

## 6. Internet Experience (IX)

The terminology and metrics of what the customer actually receives.

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **IX** | Internet Experience. The umbrella for connection quality terminology and metrics. | Internet Experience | Either form is fine. Banned: QoE, network health. |
| **Netbox** | The physical unit installed at the customer's home. | — | Written `Netbox` — never `NetBox` or `net box`. The commercial unit it serves is the **Connection** (§5.1); do not use the two interchangeably. Banned: router, device, CPE, modem, box, hardware. |
| **Ping** | Device liveness signal. **First ping** is the canonical activation event — plan validity starts on first ping. | — | Banned: heartbeat, telemetry signal. |
| **Uptime** | Share of hours with ping present. | — | Banned: availability (in device context). |
| **Speed** | Internet speed delivered to the customer. | — | Always state the tier or the measured figure — never "fast" or "slow" alone. Banned: bandwidth, throughput (in customer contexts). |
| **Optical power** | Field diagnostic reading of signal strength at the Netbox. | — | Banned: signal strength, light levels. |
| **PPPoE ID** | Connection identifier on the ISP side. | — | Banned: pppoe, ppoe, user id. |
| **NAS ID** | Network identifier; the join key in most analysis. | — | Write `nas_id` only when quoting a column or query. |

---

## 7. Workflow and Operations

### 7.1 Cross-cutting

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Zone** | Geographic serviceability unit. | — | Banned: area, catchment, cluster. |
| **Turnaround time** | Elapsed time across a defined leg. | TAT | Always name both ends of the leg. Banned: latency, cycle time. |
| **Handshake** | A verified handover between two parties. | — | Name the parties and the direction. Banned: verification, OTP check. |

### 7.2 Install task

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **G1 check** | The serviceability and location check. | G1 | There are **two** G1 checks in the flow and they are not the same check — always say which. Banned: serviceability check, feasibility check, location check. |
| **Confirm** | Customer confirmation of the install. A distinct funnel stage between task and install. | — | Banned: acceptance, agreement. |
| **Slot** | The committed install window. The SLA attaches to the slot. | — | Banned: appointment, time, samay. |

### 7.3 Service task

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Seva Sthithi** | In-app CSP surface showing service status. | — | Proper noun. Never translate. Banned: service status. |

### 7.4 Pickup task

| Canonical Term | Definition | Also Called | Usage Rule |
|---|---|---|---|
| **Self-drop** | The customer returns the Netbox themselves rather than the CSP collecting it. | — | Banned: customer return. |

### 7.5 ISP renewal task

No terms beyond those in §5.3.

---

## 8. Deprecated Terms

Every retired term has a replacement. Never reintroduce the left column.

| Retired term | Use instead | Section | Retired |
|---|---|---|---|
| Partner, Annu Bhaiya | **CSP** | §3.1 | v0.2 |
| Partner admin | **Admin** (or CSP Admin, Manager) | §3.1 | v0.2 |
| Rohit | **Technician** | §3.1 | v0.2 |
| Wiom (bare), Ops (bare) | **Wiom Ops team** / **Wiom Ops user**, and equivalents | §3.3 | v0.2 |
| Call centre agent | **Wiom CX team** / **Wiom CX user** | §3.3 | v0.4 |
| Ticket (product contexts) | **Task**, qualified by type | §4 | v0.2 |
| Lead | **Booking** | §4 | v0.2 |
| Renewal (bare) | **Recharge** (customer) or **ISP renewal** (CSP) | §5 | v0.2 |
| ISP recharge, ISP ticket, recharge ticket | **ISP renewal** / **ISP renewal task** | §5.3 | v0.2 |
| PSF, Partner Security Fund | **Security Deposit** — successor, but a different commercial mechanism | §5.4 | v0.4 |
| Lottery | No replacement — the Technician bonus is retired outright. Bonus is CSP-only. | §5.4 | v0.4 |
| P1–P5 prioritisation | The four release lenses: **Completeness**, **Trust-builders**, **Serviceability**, **Safeguards** | — | Jun 2026 |
| 30 June success marker | No replacement — retired outright, not superseded | — | Jun 2026 |

---

## 9. Collision Register

Terms with more than one live reading. Never resolve by picking the more likely one.

| Term | Hazard | Rule |
|---|---|---|
| **Renewal** | Banned as an alias for customer **recharge**, but canonical inside **ISP renewal**. One word, opposite verdicts. | Never write "renewal" alone. Write **recharge** (customer side) or **ISP renewal** (CSP side). |
| **Exposure** | **Netbox Risk Exposure** (financial, deposit-backed) vs **Demand Exposure Band** (allocation tier). Unrelated concepts. | Never write "exposure" alone. Use the full canonical term. |
| **Task** | Covers install, service, pickup, and ISP renewal work — and, in funnel analysis, demand issued to a CSP, which is not a work item at all. | Never write bare "task" where type matters. Qualify per §4. In funnel work write **demand (task)** on first use. |
| **CSP** | Means both the business entity and its primary user, the owner or admin. Interchangeable by design. | Do not force a distinction the business does not make. Where the acting individual matters and is not the owner, name the role — **Admin**, **Technician**. |
| **Connection vs Customer** | A CSP's base is measured in connections; a customer is a household. | CSPs have connections, never customers. Never convert between the two silently. |
| **Netbox vs Connection** | The device vs the economic unit it serves. | A Netbox is retrieved; a connection is churned. Never substitute one for the other. |
| **Admin** | The CSP-side manager role vs generic system administrator. | CSP-side role only. For system administration write "system administrator" in full. |
| **RWGKN vs PayG** | The offering as a whole vs the plan structure within it. | RWGKN for the offering, PayG for the plans. Never interchange. |
| **Migration** | Customer legacy-to-PayG plan migration vs codebase or service migration. | Always qualify: **plan migration** or **service migration**. |
| **Rating** | CSP rating (Wiom scores the CSP) vs Cx rating (customer scores the visit). | Always qualify. |
| **SD** | Security Deposit vs a person's initials. | Qualify on first use. |
| **Conversion** | Names no funnel leg on its own — booking-to-connection and task-to-install are different numbers. | Never write bare "conversion". Name both ends of the leg. |
| **Cluster** | Architectural grouping vs geographic catchment. | For geography write **zone**. The architectural sense is defined in the Systems Lexicon. |

---

## 10. UNRESOLVED — Needs a Ruling

Do not expand or define any of these until resolved.

1. **PTL** — expansion not recorded. Trust Line is the known synonym, not the expansion.
2. **NUT** — expansion not recorded.
3. **SE** — appears in pilot segmentation ("good SE / bad SE"). Referent unknown.
4. **Netbox Risk Exposure** — sign convention undecided: refund liability or unfunded device risk.
5. **Technician app** — needs a canonical name. `Expert-App` is the repo; "Rohit app" appears in decks. Both source words are now deprecated by §3.1.
6. **App-facing Hindi labels** beyond Seva Sthithi — need collecting and freezing.
7. **Bonus tier bands** — the band names themselves are not recorded here. If they are fixed vocabulary, they belong in §5.4.
8. **IX metrics** — whether IX metric names are governed here or by the Wiom Analytics MCP semantic layer (§11).

---

## 11. Note on Metrics

Metric definitions are **not** governed by this file. The **Wiom Analytics MCP** semantic layer is the authority: query it for the definition, dimensions, and SQL of any metric rather than defining one here.

Three vocabulary rules still apply, because they are naming hazards rather than definitions:

- **NUT** — never expand (§10.2).
- **Conversion** — never write it bare; name both ends of the leg (§9).
- **Fresh cohort** and **migration cohort** — always report separately. Their behaviour diverges sharply, and merging them hides the divergence.
