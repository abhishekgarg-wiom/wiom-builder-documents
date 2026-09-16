# 03 — Wiom Platform Overview

**What this is.** The lay of the land: what the Wiom platform is, who touches it and through which surface, and what it takes responsibility for. Enough to orient yourself before reasoning about any one part of it.

**Use it when.** Getting the shape of the system before working on a piece of it. Working out which actor and which surface a change would touch. Checking whether something is even the platform's job. **Not for** exact flows, states, rules or system design — those live in the OS specifications and in the code.

**This file is not the authority on what exists.** What it lists is illustrative rather than complete, and it will fall behind the system it describes. Never cite it as the source of truth for which surfaces there are, what a surface carries, which workflows a CSP runs, or what any part of the platform does. Where this file and a specification or the code disagree, they are right and this is stale. Come here for how the pieces relate; go there for what is true.

**Status.** Working draft, 16 September 2026. "Outage" is used below in its plain-English sense — an area losing service — and is not yet canonical vocabulary in either terminology file.

---

## 1. The shape of it

Wiom sits between people who want internet at home and the local businesses that can physically deliver it. It is closer to a marketplace than to an internet provider: Wiom holds the customer relationship, the pricing, the payment and the Netbox, while the CSP holds the wiring, the upstream bandwidth and the labour.

That split is the reason the platform exists. Nobody in the arrangement shares a manager, a building, or an obvious reason to trust each other, and yet a connection only works if a handoff survives between them — a booking reaching the right CSP, a technician arriving, a fault getting fixed, money arriving where it was earned. Almost everything in the platform is there to make one of those handoffs reliable without a person standing over it.

## 2. Who uses what

Three native Android apps. This table says who each surface is for and roughly what happens there; it is not an inventory of what each one contains.

| Surface | Who | Roughly what happens there |
|---|---|---|
| **Customer app** | Home customers | Book a connection, recharge, raise a service task, return a Netbox |
| **CSP app** | The CSP owner and their Admin, with different rights | Run the work, see earnings and quality, order Netboxes, withdraw money |
| **The technician's app** | The technician doing the field work | Receive and complete assigned tasks. No money access |

**The technician is the CSP's, not Wiom's.** The CSP hires and pays them; Wiom supplies the app so that work can be assigned and tracked rather than arranged by phone. In smaller operations the owner does the field work himself, so this is as much a role as a separate person — the same human may hold both.

**Wiom Net is the second way a customer reaches Wiom.** Every Netbox also emits a public signal that anyone nearby can buy for a small payment, reached through the captive portal rather than the customer app. The people who buy it are Wiom Net customers, and they are a different kind of customer from a home customer with their own connection.

**One boundary worth closing:** `wiom.in` is discovery and marketing. Nothing is fulfilled there — booking, recharge, service and returns all happen in the apps.

## 3. What a customer can do

**Book a connection.** A new or returning customer requests one. Wiom accepts the booking and takes the booking fee; a CSP and a technician fulfil it as an install task.

**Recharge.** A customer pays for the days they want. This is between the customer and Wiom alone — no CSP or technician is involved in the transaction.

**Raise a service task.** Something is wrong and the customer says so. This can start in the app or by calling Wiom, and it is resolved by the CSP or their technician in the field.

**Return the Netbox.** The device belongs to Wiom, so when a customer is finished with the service it comes back.

**And one the system starts by itself.** When a customer has not recharged and the grace period has passed, the platform begins recovering the Netbox rather than waiting to be asked. This is the clearest example of the platform acting on its own reading of a situation rather than on somebody's request.

## 4. What a CSP does

The work itself is a handful of recurring workflows: installing a connection against a booking, resolving a service task, **ISP renewal** — buying the upstream bandwidth that keeps a customer's connection alive — recovering a Netbox, and handling an area that has lost service.

That last one is the odd one out, because it is not about a single connection. It can begin from either end: the platform notices that an area has gone dark and tells the CSP and the affected customers, or the CSP reports it and customers are informed accordingly. Either way the point is that many customers are affected at once and none of them should have to discover it separately.

Around the work sit the standing capabilities the CSP app carries: what they have earned, how their quality and customer metrics are reading, ordering and tracking Netboxes, and withdrawing money from their wallet to their bank.

**Owner and Admin are one surface with two sets of rights**, not two products. The Admin runs day-to-day operations on the owner's behalf; money out of the business stays with the owner.

## 5. What the platform is responsible for

Described as responsibilities rather than as systems — which system owns which concept is held in the system terminology, not here.

- **Matching demand to supply.** Deciding which CSP a connection goes to, and how much work flows to whom.
- **Holding what is true.** Being the authoritative record of a connection, a customer, a CSP — so that when two parts of the business disagree, there is an answer.
- **Deciding who may do what.** Granting capability, and withholding it when standards are not being met.
- **Getting the right information to the right party at the right moment.** Most of the coordination problem is this one.
- **Knowing who physically holds each Netbox**, from dispatch through to return.
- **Recording what is owed, by whom, to whom** — and making sure it is discharged rather than quietly forgotten.
- **Reading quality directly** rather than taking anyone's word for how a connection is performing.

## 6. How money moves

Customers pay Wiom: a booking fee to secure a booking, then recharges for the days they use. Wiom pays the CSP for work delivered, into a wallet the CSP withdraws from into their own bank account. Separately and outside that flow, the CSP buys bandwidth from their own upstream ISP — Wiom is not party to that relationship and does not pay for it.

Deposits exist on both sides and are not the same instrument: a customer may hold one with Wiom, and a CSP holds a Security Deposit against the Netboxes in their custody.

No amounts, rates or timings appear here; `00-Wiom-Company-Context` section 8 holds the figures that may be stated.

## 7. What the system cannot see

The platform sees what passes through it, which is not the same as what happens.

A CSP and their technician can settle something standing in the same room, and the system never learns of it. A customer can hand over cash. A fault can be noticed and fixed without a service task ever existing. A CSP can serve customers who have nothing to do with Wiom at all.

Where this substitutes for something the system was meant to carry, it is a gap rather than a feature — coordination that happens outside the platform cannot be measured, governed or improved. But the honest version for anyone reasoning from the data is simpler: the record is of what the system was told, not of what occurred.

---

## The one that governs the rest

**Every surface here exists because a handoff has to survive between parties who do not share a manager, a building, or a reason to trust each other.**

A customer who has paid, a CSP who has installed, a technician holding a work order — each is relying on something they cannot see happening somewhere else. The platform's job is to make that reliance safe enough that nobody has to chase it.
