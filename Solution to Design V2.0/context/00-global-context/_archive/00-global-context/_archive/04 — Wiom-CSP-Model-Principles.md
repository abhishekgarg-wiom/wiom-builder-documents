# 04 — Wiom CSP Model & Principles

**What this is.** How Wiom works with CSPs — Connection Service Providers, the local businesses that install and maintain customer connections. What each side does, the shape of the economics, who carries which risk, and what a CSP is trying to achieve.

**Use it when.** Anything touching supply, installation, service delivery, CSP economics, or the design of anything CSP-facing.

**Terminology.** A **netbox** is the device Wiom owns, installed by the CSP in a customer's home; it delivers the connection and makes daily recharge possible. **Pay-as-you-go** means a customer recharges for the duration that suits them, down to a single day, rather than committing to a plan. Say customer, CSP, netbox; not user, subscriber, partner, LCO or router. "Local cable operator" is how the wider market describes a CSP, and "operator" is correct only for operators in that wider market who are not Wiom CSPs.

**Figures.** This file states no rates, prices or costs — they change, and a file that carries them goes stale silently. What is here is the shape of the economics: what moves with what, and who bears what. Structural constants may be stated: a 30-day ISP cycle, at least two CSPs per locality. Of the wider set of figures, only these may be stated as fact anywhere: 50 crore Indians by 2030; 150 million first-time home internet customers as the target segment; ₹23 a day as Wiom's entry-price positioning; roughly one Indian household in ten having home Wi-Fi; roughly 350,000 last-mile operators in India. For live commercial numbers, ask where the current terms are held rather than reconstructing them.

**Status.** Working draft, 23 August 2026. Section 3 marks one thing the sources leave unresolved.

---

## 1. What a CSP is

A CSP is the local business that installs and maintains the physical internet connection at a customer's home.

Wiom works with businesses already running — they have an ISP relationship, last-mile infrastructure and technical manpower. Wiom connections sit on top of that existing business. A CSP keeps their own business and takes Wiom customers alongside it; the two are additive.

## 2. What each side does

**The CSP provides**

- **The backend ISP connection.** The CSP arranges its own ISP relationship and pays that ISP directly for 30-day bandwidth. Wiom neither provides nor recommends an ISP, so the CSP chooses on rate.
- **Last-mile infrastructure.** Wires, cables, switches, installation material, and the manpower to deploy and service it.
- **Service fulfilment.** Installation, network uptime, issue resolution and repair, and retrieval of the netbox when a customer leaves. A netbox that cannot be recovered is Wiom's loss, not the CSP's.

**The CSP does not** find customers, sell or persuade, collect money from customers, set pricing or plans, or own the customer relationship.

**Wiom provides**

| | |
|---|---|
| **Brand and customer** | The customer buys Wiom, and deals with Wiom for signup, payment, support and recharge. |
| **Demand** | CSPs receive installation requests, not cold leads. They spend nothing on winning customers. |
| **Payment infrastructure** | Customers pay Wiom, which handles collection, disputes and authentication. The CSP never touches customer money and never chases payment. |
| **The netbox** | Wiom provides and owns it. The CSP retrieves it on exit. |
| **The pay-as-you-go platform** | The technology that lets a customer recharge daily against the CSP's 30-day ISP cycle. |
| **Tools** | Software that helps the CSP manage their network and service quality. |

## 3. The shape of CSP economics

**Entry cost.** In the traditional model a CSP carries marketing, hardware and installation cost for every customer they win, and waits years to recover it. Under Wiom they carry installation only — Wiom absorbs marketing and the netbox — and recover it in cycles rather than years. That difference of scale, not degree, is what makes the rest of the model acceptable to a CSP.

**How the CSP earns.** Earnings are per customer, per 30-day cycle. A CSP earns against as many cycles as they are servicing. Payment for a customer's cycle follows the CSP recharging their ISP backend for that customer, which is also what keeps that customer connected for the next 30 days.

The payout has two parts:

- A **fixed component**, which does not move with what the customer pays.
- A **variable component**, tied to utilisation and to the CSP's service performance — customer ratings, service-level compliance and infrastructure upkeep.

**The property that matters.** The fixed component is the same whether a customer recharges for one day or a full month. Wiom absorbs that variation, not the CSP.

**One thing the sources leave unresolved.** They describe the variable component as tied to "utilisation and performance" without saying what utilisation measures. If it tracks whether customers recharge, then customer behaviour is reaching CSP income through the back door, which cuts against the principle that Wiom carries demand risk. If it tracks how fully a CSP uses their own capacity, there is no conflict. Do not assert either reading. Flag it.

**Early exit.** If a customer leaves almost immediately after installation, Wiom compensates the CSP once, so the CSP is not left carrying the installation outlay for a customer who never generated a cycle.

**Active** means a customer who has recharged and is using the connection.

**A recharge gap is not churn.** A customer with a gap between recharges is behaving exactly as pay-as-you-go intends, and their cycle is unaffected once the CSP has recharged the backend. Churn is a customer choosing to stop using their Wiom connection altogether. The precise metric definition is held elsewhere; ask for it rather than assuming one.

## 4. Who carries which risk

| Risk | Carried by |
|---|---|
| Customer pays less than expected within a cycle | Wiom — the CSP's fixed component is unaffected |
| Customer acquisition cost | Wiom |
| Difficulty collecting payment | Wiom |
| Netbox failure or loss | Wiom |
| A customer leaving almost immediately | Wiom, through one-off early-exit compensation |
| A customer leaving after a cycle has run | Shared — Wiom loses future revenue, the CSP earns no further cycles for them |
| Network outage | CSP |
| Cash-flow timing, since the CSP pays its ISP for a full cycle while the customer recharges daily | CSP |

Risk broadly follows control.

## 5. How Wiom structures the CSP network

**Density in a locality is the design principle.** A locality — a zone, in the terms Wiom's systems use — needs enough CSPs that customers are served promptly and no single CSP becomes a point of failure. Wiom therefore works with several smaller CSPs in a locality, always at least two, rather than one large exclusive one. That gives operational flexibility, spreads last-mile build across more balance sheets than any one could carry, and reduces concentration risk.

**Quality is CSP-neutral, and so are the rules.** The system enforces the standard rather than the individual CSP. Every CSP faces the same criteria: same rules, same standards, no special terms. Neutrality is about the rules, not the work — assignment still follows quality and coverage.

This contrasts with traditional ISPs, who treat local operators as wire-pullers on fixed commission, work through a limited number of exclusive operators per territory, and provide no tools.

## 6. Governance and voice

Wiom sets the rules and CSPs operate within them. But CSPs are heard.

- A listening channel is not optional. CSPs run their patch and know things the centre does not.
- What they raise reaches the people who set the rules, and Wiom decides.
- Listening is not a veto. There is no vote, no bargaining and no seat at the table.
- Rule changes are infrequent.

## 7. What a CSP actually wants

**The CSP's job is to serve customers, not to build a customer base.** A CSP does not need to own customers; they need enough connections that stay. Any design assuming a CSP is building their own book is designing for the wrong job.

| Layer | What it is | The belief behind it |
|---|---|---|
| Background consequence | Money, security, low risk | "Paisa aata rahe, risk kam rahe" — let the money keep coming, let the risk stay low |
| **Functional job** | What must happen in the world | "Enough customers, and they must stay" |
| **Emotional job** | How it should feel | "Predictable. No daily firefighting" |
| **Social job** | How others must read it | "Respect and legitimacy — locally and with the company" |

Money is not the job; it is why the job exists. A useful drift check: if the conversation is about money it has dropped too low, if it is about feelings it is too vague, and if it is about customers it is at the right level.

Three design implications:

- Improve margin without improving customer volume, and the CSP will say it looks good on paper but not on the ground.
- Improve volume without improving predictability, and the CSP burns out.
- Improve both while damaging dignity, and the CSP resists, games the system, or leaves.

**Their needs are limits, not goals.** Customers are who the system serves; CSPs are who it works through. A CSP's needs bound what the design may do — they do not set what it optimises for.

## 8. Comparable platforms, and how to use them

A research aid, not an authority. Where an analogy and this file disagree, this file governs.

**Like a ride-hailing platform** on: the platform generating demand, owning the customer, setting the price and handling payment; the provider as contractor rather than employee; no disintermediation.

**Like a short-let accommodation platform** on: the provider's asset being fixed in one locality; an ongoing relationship rather than a single transaction; a visible, known provider; provider quality varying and mattering.

**Unlike both** on: the CSP cannot market or differentiate themselves, and the customer does not choose their CSP.

**Where the analogies mislead.** A CSP is hard to replace individually, because the local infrastructure is theirs — which is why density exists as a design principle, so that a locality does not depend on any one of them. Both facts hold at once: hard to swap, and deliberately never the only option.
