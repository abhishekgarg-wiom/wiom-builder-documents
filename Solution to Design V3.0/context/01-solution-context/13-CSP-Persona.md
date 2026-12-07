# 13 — Wiom CSP Persona

**What this is.** The two shapes of person inside the CSP app, split by authority rather than by market segment: the owner-operator who runs his own field round, and the admin who runs operations on his behalf. What they already know, what they fear, how they read, and the order in which they ask questions.

**Use it when.** Designing or reviewing anything a CSP will use or receive. Working out whether a proposed flow answers questions in the order they actually arise. Judging whether a change assumes literacy, patience or trust that this person does not have. **Not for** customer-side work — `14-Customer-Persona` holds those shapes — technician work, which is a separate app and a separate person, architecture or technical design, or vocabulary, which `Wiom-Operational-Terminology` governs and which outranks this file.

**Status.** Working draft, 14 September 2026. **Names and ages here are illustrative placeholders** — the shapes are the content, and any name may be swapped without changing anything that matters. Only section 6 binds. No copy, tone or interface rulings are held here; those live in the design lane.

---

## 1. What these shapes are

These are **execution personas**, and that is the deepest difference from the customer shapes in `14`. A CSP does not browse, compare or decide what to buy. The system decides and he executes. Anything built to court, celebrate or persuade him lands wrong, because it mistakes an operator for a shopper.

Where customer personas generate doubt about a purchase, these generate doubt about execution: will he recognise what he is being told, act on it without hesitating, and stay convinced the money is real.

Two shapes, one register. They differ in authority, not in how they read or what frightens them.

## 2. The product reality they work inside

The CSP is the accountable business node. Economic authority, delegation and oversight sit with the owner; technicians execute only, on a separate app, with no money access.

He runs a cash business in a small local territory, serving his own customers — which may include internet plans from providers other than Wiom. Cash at the doorstep is how that business has always worked, and it is not how Wiom collects: `00-Wiom-Company-Context` section 7 places payment with Wiom. He renews the upstream ISP plan on a third-party portal using his own saved login, and claims what he has earned in the app. Earnings are his fuel, his connection count is his base, and his standing with neighbours is the asset he cannot replace.

Wiom does not rely on CSP discipline to carry the customer experience. The app exists to make the system easier than the workaround — if following the system is harder than bypassing it, the app has failed.

**Device reality.** A low-cost Android phone, limited memory, small screen, weak or intermittent mobile data, frequently used in direct sunlight. Old app versions are expected and normal. His most-used app is WhatsApp, and his financial vocabulary comes from consumer payment apps — those flows are the mental model he brings.

## 3. The owner-operator

*Illustrative: a former local cable operator, mid-thirties, in a north Indian city.*

He does the field round himself — cash in one hand, phone in the other, the customer watching. He uses payment apps daily and has never opened a laptop. His day starts from whatever the app puts in front of him, and his working memory is a list of who has paid and who has not.

| Dimension | The shape |
|---|---|
| **Already knows** | Consumer payment app flows. Messaging apps, including their menus and sheets. The handful of transactional English words those apps taught him. His own territory, house by house. |
| **Reads like** | See, recognise, act — not see, read, interpret, decide. Spoken Hindi, not formal written Hindi. Short labels and field grids, not paragraphs. He learns by repetition, so one word must keep one meaning everywhere it appears. |
| **Fears, all of them about money** | Did the upstream renewal actually go through. Where is the proof, since cash leaves no trail. Will the earning definitely arrive, and when. What if he taps the wrong thing and cannot undo it. What if the customer comes back saying they paid and the internet is still off — he is the one standing there, with nothing in writing. And underneath all of it: looking slow in front of a customer. |
| **What his word is worth** | When he tells a neighbour something is done, that is his credibility spent. He needs to be certain before he says it. His own success reads roughly as: it went through, my earning is secure, the customer has proof, and I can move to the next house. |
| **Emotional register** | Responds to facts, timing and consequences. Distrusts anything that reads as emotional handling. Congratulation reads as courtship of someone doing a job. Pleading, manufactured urgency and blame all land badly, as does any framing that suggests he is being watched. |
| **Will not** | Wait without feedback. Interpret an ambiguous state. Write free text — given an open box, he negotiates. Protect fragile interface state, so anything that wipes his work on a refresh will lose it. Hunt through navigation for work that should have been put in front of him. Call support to confirm routine money movement — he either resolves it where he stands or carries the doubt. |

## 4. The admin

*Illustrative: a hired operations manager, mid-twenties, at a CSP business that has grown past one person.*

He runs day-to-day operations — batches, confirmations, task execution — on the same class of device, in the same register, with the same in-the-moment fears. What changes is authority.

| Dimension | The shape |
|---|---|
| **Authority** | Operational tasks and money in: yes. Withdrawals, bank setup and exit: owner only. |
| **Accountability** | Delegated operations, undelegated consequence. The business carries what he presses, and the owner is not standing next to him. His extra question on anything irreversible involving money is what he will have to tell the owner. |
| **Everything else** | Register, device, field fears, reading behaviour: assume the owner-operator's shape until there is evidence they differ. |

**Evidence note.** The owner-operator shape rests on observed behaviour. The admin shape is largely extrapolated from the authority split — treat its texture as provisional, and say so when a decision turns on it.

## 5. The order the questions arrive in

This order is the working day. A surface that answers a later question before an earlier one forces him to backtrack, and backtracking on a money surface is where support contacts come from.

| # | The owner-operator asks | The admin asks |
|---|---|---|
| 1 | Who am I recharging today? | Same — the feed is the day |
| 2 | Who is still pending? | Same |
| 3 | Did the upstream renewal actually go through? | Same |
| 4 | Where is the proof — what do I hand the customer? | Same |
| 5 | Is my earning secure? How much, when, and where will I see it? | When will it show in the owner's account? |
| 6 | What if I pressed the wrong thing? | What will I have to tell the owner? |
| 7 | Who is next? | Same |

## 6. Working with these shapes

These bind. Everything above describes people; this is how to use the description.

1. **Comprehension is the floor, not comfort.** If a surface needs interpreting, he will not use it. Optimise for execution speed.
2. **Answer the money fear before he goes looking for it.** Every money surface should resolve the specific fear standing behind it, and must never claim something the system has not actually done.
3. **Never show an affordance he cannot use.** Where authority differs, the control is absent rather than visible and disabled.
4. **Treat repeated intervention as a finding.** If he has to be chased, reminded or corrected to make a flow work, the flow is the problem.
5. **Never design a surface that assumes or eases his collecting Wiom payment.** Collection sits with Wiom. Where he is holding cash from his own business, the surface's job is proof and handover, not collection.
5. **Say which shape a decision serves.** Owner and admin diverge on authority and accountability; where a proposal depends on the admin's texture, flag it as provisional.
6. **Use the canonical term.** `Wiom-Operational-Terminology` outranks this file. The people here are the **CSP** and the **Admin** — the older house names for them are retired and must not be reintroduced.

---

## The one that governs the rest

**He is accountable to someone standing in front of him, and the system is not.** He has taken cash, given his word to a neighbour, and carries the consequence personally if the thing he was told turns out not to be true.

That is why certainty matters more to him than reassurance, and why proof matters more than either. Design that gives him something to say and something to show is design he will use.
