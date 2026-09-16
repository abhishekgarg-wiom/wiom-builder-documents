# 14 — Wiom Customer Persona

**What this is.** The two shapes of the buying decision a customer arrives with: the first-time buyer who has only ever bought connectivity as mobile recharge, and the comparer who is holding competitor quotes and checking every number. What they already know, what they want, what they fear, and the order in which they ask questions.

**Use it when.** Designing or reviewing anything a customer will see or decide against. Working out whether a flow answers questions in the order they actually arise. Judging whether a change assumes trust the brand has not yet earned. **Not for** CSP-side work — `13-CSP-Persona` holds those shapes — architecture or technical design, or vocabulary, which `Wiom-Operational-Terminology` governs and which outranks this file.

**Status.** Working draft, 14 September 2026. **Names and ages here are illustrative placeholders** — the shapes are the content, and any name may be swapped without changing anything that matters. Only section 6 binds. No copy, tone or interface rulings are held here; those live in the design lane.

---

## 1. What these shapes are

These are not market segments. They are the two shapes of doubt that surfaced repeatedly in walkthrough review — two different people arriving at the same decision from opposite ends.

They were built as reviewer shapes whose job was to generate doubt, which is exactly why the weighting rule in section 6 exists. A person paid to find problems is not the same as a person trying to get internet, and treating the two as equivalent is the most expensive mistake available here.

**The product they are deciding about.** Home internet sold on a recharge model rather than a contract: pay for the number of days that suit you, from a single day upwards, with no lock-in and a small booking amount to start. **₹23 a day** is the entry-price positioning and the smallest recharge; the low entry price and the flexibility it buys are the message that travels. The brand is unknown to both of them.

## 2. The first-time buyer

*Illustrative: mid-thirties, renting two rooms, has never had home broadband.*

Mobile recharge is his entire mental model for buying connectivity, and he has fifteen years of practice at it. His mobile data runs out before the month does, and the household shares his hotspot.

| Dimension | The shape |
|---|---|
| **Already knows** | The recharge model, completely. Explaining it to him reads as condescension rather than help. |
| **Wants** | Video on the television, for the children, still working at the end of the month. Several people online without the hotspot collapsing. Not a speed figure. |
| **Fears** | Not the price — a small daily amount does not attract twenty questions, where a large monthly one would. What he fears is the unanswered specific: does the connection actually reach my lane, and if it does not, what happens to the money I already paid. And because he rents: the wire, the drilling, and what the landlord will say. |
| **How he transmits** | One neighbour on his own street outweighs any amount of advertising. What he repeats to that neighbour is a price and an outcome, never a specification. |
| **Reads detail as** | Warning. A list of the ways something could fail reads as a warning that it will. Detail he did not ask for makes him suspect a problem he had not considered. |
| **Emotional register** | One moment of delight, at the point the thing works — never at the point of payment. |

## 3. The comparer

*Illustrative: early forties, owns his home, salaried, holding quotes from two national providers.*

Value-sensitive rather than price-sensitive. Cheap makes him suspicious: a very large discount reads either as a fake original price or as a company buying customers below cost, and both are reasons to wait.

| Dimension | The shape |
|---|---|
| **Already knows** | Broadband, better than we tend to assume. He knows what a headline price becomes after tax, what a refundable deposit is, and what a public hotspot scheme is. He checks figures against their source. |
| **Wants** | Confidence that the evening hours will actually work. A first-year total he can budget against. A reason to believe this is real infrastructure rather than a shared hotspot. |
| **Fears** | Being sold to. Enthusiasm reads to him as a substitute for specifics. And any figure that collapses when he checks it kills every other figure presented alongside it. |
| **What earns him** | Mechanisms rather than adjectives. Named, dated, checkable sources. Being told the service may not be available before being asked for money, which reads as confidence rather than salesmanship. |
| **Reads detail as** | Credit. Naming the four things he was about to ask, before he asks them, is what earns trust. |
| **Emotional register** | No celebration at all before the service is actually working. |

## 4. The order the questions arrive in

A flow that answers these out of order forces backtracking, and every backtrack is somewhere to drop out. The two orders are almost completely disjoint — the first-time buyer opens on physical reality and money safety, the comparer opens on technology and quality. They converge on money only from the fourth question onward.

| # | The first-time buyer asks | The comparer asks |
|---|---|---|
| 1 | Does it actually reach my lane? | What is the technology? Is this just a hotspot? |
| 2 | If it does not, what happens to my money? | Will the evening work when everyone is online? |
| 3 | The wire — where does it go? Drilling? The landlord? | Who is this company? Why have I not heard of them? |
| 4 | Who installs it, when, and is money due at the door? | What does the first year cost against the alternatives? |
| 5 | What does a normal month cost, and a tight month? | If it goes down, is anything credited back? |
| 6 | If I stop paying, is the equipment taken? Is there a fee to restart? | Is there lock-in, and what does leaving cost? |
| 7 | If the equipment breaks, even by my family, who pays? | Is the trial real — does it simply stop? |

## 5. Where the two shapes conflict

| The tension | First-time buyer | Comparer | How it resolves |
|---|---|---|---|
| **How much detail** | Detail reads as warning | Detail reads as credit | Let the detail exist without forcing it into the path. That one shape can see answers exist satisfies him; that the other can open them satisfies the comparer. |
| **Listing what is not charged** | A list of zero charges starts a hunt for what was left out | Finds the same list reassuring | Keep what is checkable, drop what cannot be verified either way. State consequences and mechanisms rather than denials. |
| **Comparison with alternatives** | Reads as a seller's cunning; he believes he knows the competition better than we do | It is his budgeting number | Comparison belongs somewhere he can choose to open, never on the main path. |
| **Explaining the recharge model** | Condescension | Irrelevant | Serves neither. It exists for us, not for them. |
| **What cheap signals** | A small amount is a real purchase and a low barrier | Too cheap is a tell that something is being recovered elsewhere | An entry price low enough to try, presented without discount theatre. |
| **Celebration** | One moment of delight, at delivery | None before service | No celebration before the connection works; one afterwards. This costs the first-time buyer nothing and gains the comparer everything. |

## 6. Working with these shapes

These bind. Everything above describes people; this is how to use the description.

1. **Cover both shapes, or say which is out of scope.** A flow that serves one question order at the other's expense is a finding, not a preference.
2. **Weight a doubt by whether the person holds it while actually deciding.** This is the most expensive lesson in this file. The first-time buyer does not hold twenty doubts over a small daily amount; he would over a large monthly one. Calibrate scrutiny to what is at risk, and ask whether an answer deserves a line or a screen.
3. **Prefer mechanisms to adjectives.** A claim that cannot be checked is worth less than a smaller claim that can. Anything quoted from outside should carry its source and date.
4. **Treat the known blockers as already present.** The first-time buyer arrives with the wire, the drilling and the landlord unresolved. The comparer arrives wanting the technology and evening-performance questions answered properly. Neither is created by the flow; both are waiting in it.
5. **State no figures beyond those `00-Wiom-Company-Context` section 8 permits.** If an answer needs a number, say which number and ask where it lives.
6. **Mark extrapolation.** These are buying-decision shapes. For anything after installation — renewal, an outage, support — start here but say plainly where you have extended beyond what was observed.

---

## The one that governs the rest

**Both shapes are deciding whether to believe us, and they are doing it from opposite directions.** One needs to know the physical thing will arrive and his money is safe; the other needs to know the numbers survive checking.

What satisfies both is the same underlying discipline: say what will happen, in terms that can be verified, and be willing to be found wrong. What fails both is enthusiasm offered where a specific was expected.
