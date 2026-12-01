# 03 — Wiom Platform Overview

**What this is.** The lay of the land: what the Wiom platform is, who touches it and through which surface, and what it takes responsibility for. Enough to orient yourself before reasoning about any one part of it.

**Use it when.** Getting the shape of the system before working on a piece of it. Working out which actor and which surface a change would touch. **Not for** exact flows, states, rules or system design — those live in the OS specifications and in the code.

**This file is not the authority on what exists.** What it lists is illustrative rather than complete, and it will fall behind the system it describes. Never cite it as the source of truth for which surfaces there are, what a surface carries, which workflows a CSP runs, or what any part of the platform does. Where this file and a specification or the code disagree, they are right and this is stale. Come here for how the pieces relate; go there for what is true.

**Status.** Working draft, 16 September 2026.

---

## 1. The shape of it

Wiom sits between people who want internet at home and the local businesses that can physically deliver it. It is closer to a marketplace than to an internet provider. `00-Wiom-Company-Context` section 7 sets out who holds what; the short version is that Wiom holds the customer relationship, the pricing, the payment, the Netbox and the front line of support, while the CSP holds the wiring, the upstream bandwidth and the labour.

That split is the reason the platform exists. A connection only works if a handoff survives between parties who never meet centrally — a booking reaching the right CSP, a technician arriving, a fault getting fixed, money arriving where it was earned. Almost everything in the platform is there to make one of those handoffs reliable without a person standing over it.

## 2. Who uses what

Three native Android apps. This table says who each surface is for and roughly what happens there; it is not an inventory of what each one contains.

| Surface | Who | Roughly what happens there |
|---|---|---|
| **Customer app** | Home customers | Book a connection, recharge, raise a service task, return a Netbox |
| **CSP app** | The CSP owner and their Admin, with different rights | Run the work, see earnings and quality, order Netboxes; the owner also withdraws money |
| **The technician's app** | The technician doing the field work | Receive and complete assigned tasks. No money access |

The technician's app has no canonical name — `Wiom-Operational-Terminology` section 10 records that as unresolved and says not to invent one. Refer to it descriptively.

**The technician is the CSP's, not Wiom's.** The CSP hires and pays them; Wiom supplies the app so that work can be assigned and tracked rather than arranged by phone. In smaller operations the owner does the field work himself, so this is as much a role as a separate person — the same human may hold both.

**Behind the apps sit Wiom's own people.** The Wiom CX team supports customers, the Wiom PTL team supports CSPs, the Wiom Ops team manages supply on the ground, and BDOs capture bookings in the field. They are not a surface in the table above, but they are actors in almost every flow in this file — and `00-Wiom-Company-Context` reserves human involvement for exceptions, which is what most of their work is.

**Wiom Net is the other way someone reaches Wiom.** Every Netbox also emits a public signal that anyone nearby can buy for a small payment, reached through the captive portal. The people who buy it are Wiom Net customers, distinct from home customers — but the two are not separate worlds: home customers connect across any Wiom Netbox as part of their plan. So every home connection installed also widens the public coverage, which is what makes each additional one worth more to everyone already on it.

**One boundary worth closing:** `wiom.in` is discovery and marketing. Nothing is fulfilled there — booking, recharge, service and returns all happen in the apps.

## 3. What a customer can do

Illustrative rather than a complete list.

**Book a connection.** A new or returning customer requests one, or a BDO captures it in the field. Wiom accepts the booking and takes the booking fee; a CSP and a technician fulfil it as an install task.

**Recharge.** A customer pays for the days they want. This is between the customer and Wiom alone — no CSP or technician is involved in the transaction.

**Raise a service task.** Something is wrong and the customer says so. This can start in the app or by calling Wiom, and it is resolved by the CSP or their technician in the field.

**Return the Netbox.** The device belongs to Wiom, so when a customer is finished with the service it comes back.

**And one the system can start by itself.** Once a customer's entitlement has lapsed and the grace period has passed, a pickup task for the Netbox can begin without anyone asking for it — an example of the platform acting on its own reading rather than on a request. Note that non-recharge on its own licenses nothing: `11-Wiom-Customer-OS-Principles-WIP` governs what may and may not follow from a customer's silence, and the specifications hold the actual trigger.

## 4. What a CSP does

The work itself is a handful of recurring workflows: the install task that fulfils a booking, the service task that resolves a fault, the **ISP renewal** that buys the upstream bandwidth keeping a customer's connection alive, the pickup task that brings a Netbox back, and handling an outage.

That last one is the odd one out, because it is not about a single connection — an outage is a loss of service affecting many connections in an area at once. It can begin from either end: the platform notices that an area has gone dark and tells the CSP and the affected customers, or the CSP reports it and customers are informed accordingly. Either way many customers are affected simultaneously and none of them should have to discover it separately.

Around the work sit the standing capabilities the CSP app carries: what they have earned, how their quality and customer metrics are reading, ordering and tracking Netboxes, and withdrawing money from their wallet to their bank.

**Owner and Admin are one surface with two sets of rights**, not two products. The Admin runs day-to-day operations on the owner's behalf; money out of the business stays with the owner.

## 5. What the platform is responsible for

Responsibilities rather than systems, and illustrative rather than the complete set. Each of these is a whole domain in its own right; the detail of how any of them works needs far more than this file carries.

- **Matching demand to supply.** Deciding which CSP a connection goes to, how much work flows to whom, and where the network should grow next.
- **Holding what is true.** Being the authoritative record of a connection, a customer, a CSP — so that when two parts of the business disagree, there is an answer rather than an argument.
- **Deciding who may do what.** Granting capability, withholding it when standards are not met, and restoring it when they are again.
- **Moving information to whoever must act.** Getting the right thing in front of the right party at the moment it can still be acted on. Most of the coordination problem is this one.
- **Tracking the physical estate.** Which Netbox is where, who holds it, what condition it is in, and what happens when it does not come back.
- **Keeping the ledger.** Recording what is owed, by whom, to whom — and making sure it is discharged rather than quietly forgotten.
- **Reading quality directly.** Measuring how connections actually perform rather than taking anyone's word for it, and acting on what that reading says.
- **Carrying the customer relationship.** Wiom, not the CSP, answers to the customer — so the platform holds the history, the entitlement and the obligations that follow a person rather than a connection.
- **Enforcing the boundaries.** The structural limits exist whether or not anyone is watching; the platform is what makes them hold at scale.

## 6. How money moves

The flows, not the mechanics. Customers pay Wiom: a booking fee to secure a booking, then recharges for the days they use. Wiom pays the CSP for work delivered, into a wallet the CSP withdraws from into their own bank account.

**What counts as work delivered is worth spelling out**, because one part of it is easy to miss. It covers installing the connection and resolving service tasks — and it also covers the **ISP renewal**: the CSP buys the upstream bandwidth for a customer, from their own ISP, as and when that customer's connection needs it. That purchase is the CSP's to make and Wiom holds no relationship with that ISP, but it is not a cost the CSP carries unremunerated. It is part of the work Wiom is paying for.

Deposits exist on both sides and are not the same instrument: a customer may hold a customer security deposit with Wiom, and a CSP holds a Security Deposit against the Netboxes in their custody.

No amounts, rates or timings appear here; `00-Wiom-Company-Context` section 8 holds the figures that may be stated.

## 7. What the system cannot see

The platform sees what passes through it, which is not the same as what happens.

A CSP and their technician can settle something standing in the same room, and the system never learns of it. A fault can be noticed and fixed without a service task ever existing. A CSP runs his own cash business alongside this one, serving customers who have nothing to do with Wiom.

Not all of this is the same kind of thing. Some is benign invisibility — work that got done without leaving a record. Some is a gap: coordination the platform was meant to carry, happening outside it, where it cannot be measured or improved. And some would be a breach rather than a gap — a CSP collecting Wiom payment is a crossing of the structural boundary in `00-Wiom-Company-Context` section 7, not an observability problem.

For anyone reasoning from the data, the consequence is the same in every case: the record is of what the system was told, not of what occurred. `15-Wiom-Evidence-Principles-WIP` governs how to reason with those blind spots in view.

---

## The one that governs the rest

**Every surface here exists because a handoff has to survive between parties who do not share a manager, a building, or a reason to trust each other.**

A customer who has paid, a CSP who has installed, a technician holding a work order — each is relying on something they cannot see happening somewhere else. The platform's job is to make that reliance safe enough that nobody has to chase it.
