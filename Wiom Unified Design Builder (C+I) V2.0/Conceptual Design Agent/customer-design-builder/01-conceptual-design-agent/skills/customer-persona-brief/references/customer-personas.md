# Wiom Customer Personas — Ramesh & Sunil

**Audience: CUSTOMER** (one of the three user types: CSP · Technician · Customer). Source of truth for the customer-audience persona lane, added Aug 31 2026 on Ashish Agrawal's instruction.

**Provenance:** extracted from `DESIGN-STRATEGY.md` (Wiom booking-flow design strategy, v3.2-era), which derives them from several rounds of walkthrough review; the version-by-version record lives in `PERSONA-FINDINGS.md` (referenced there; not present in this workspace — request from Ashish if section-level citations are needed). Names are placeholders and may be changed; the shapes are the canon.

**What these are — and are not.** They are NOT market segments. They are *the two shapes of the buying decision* the walkthroughs kept hitting. They were built as reviewer personas whose job was to generate doubt — which drives Usage Rule U2 below.

**Product context they live in:** home broadband sold on a mobile-recharge model — no contract, recharge any number of days (₹23/1 day … ₹565/28), one bounded offer (14+14, first full recharge only), ₹10 booking token, unknown new brand. ₹23 is the flagship *message*.

---

## Ramesh, 34 — the new user

Rents two rooms in Rajiv Colony. Has never had home broadband. Mobile recharge is his only mental model for buying connectivity — fifteen years of it: *"मैं पंद्रह साल से रिचार्ज कर रहा हूँ"*. Burns ₹300+/month of mobile data that runs out by the 20th; the house shares his hotspot.

| Dimension | The shape |
|---|---|
| **Already knows** | The recharge model — completely. Explaining it reads as condescension, not education. |
| **Wants** | YouTube on the TV, for the children, at the end of the month too. Five people online without the hotspot dying. NOT "80–100 Mbps". |
| **Fears** | Not the price — *"₹23 मेरी जेब में बड़ी रकम नहीं है… मैं ₹23 पर बीस सवाल नहीं पूछता। मैं ₹239 पर बीस सवाल पूछता हूँ।"* He fears the *unanswered specific*: does the net reach my gali; if not, what happens to my money. And because he rents: the wire, the drilling, the landlord. |
| **How he transmits** | One neighbour from his gali beats ten screens of ₹0. What he'd repeat: *"₹23 में आज ही घर पर नेट"* — a price and an outcome, never a spec. |
| **Reads detail as** | Warning. *"बंद में वो सवाल है। खुले में वो चेतावनी है।"* Five listed failure modes made him assume the fan breaks. |
| **Emotional register** | One moment of delight — at value delivery, never at payment: *"खुशी चीज़ मिलने पर होती है, पैसा देने पर नहीं।"* |

## Sunil, 41 — the comparer

Owns his house, salaried, Jio and Airtel quotes in hand. Value-sensitive, not price-sensitive — cheap triggers suspicion; a 100% bonus reads as a fake list price or a company buying customers below cost.

| Dimension | The shape |
|---|---|
| **Already knows** | Broadband, better than we assume: ₹599 means ₹707 after GST; PM-WANI is a public-hotspot scheme; Jio's ₹1,000 is a refundable deposit. He checks numbers against the source. |
| **Wants** | A guarantee the evening (8–11pm) will work; a year-one total he can budget with; a reason to believe the tech is not a shared hotspot. |
| **Fears** | Being sold to. *"Enthusiasm is what a seller substitutes for specifics."* Any figure that collapses on first check kills every other figure on the same table. |
| **What earns him** | Mechanisms. Named, dated sources that invite checking. Being willing to lose him rather than bank his money (address-before-payment read as confidence). |
| **Reads detail as** | Credit. Naming the four things he was about to ask, before he asks, earns trust. |
| **Emotional register** | No celebration at all before service. |

---

## The mental question order (the load-bearing artefact)

A flow that answers questions out of order forces backtracking, and every backtrack is a drop-off. The two orders are **almost disjoint** — Ramesh opens physical + money-safety, Sunil opens technical + quality; they converge on money only from position 4:

| # | Ramesh asks | Sunil asks |
|---|---|---|
| 1 | Does the net come to my gali? | What is the technology? Is this a hotspot? |
| 2 | If it doesn't come, what happens to my ₹23? | Will the evening work — 8–11pm, contention, FUP? |
| 3 | The wire — where does it go? Drilling? Landlord? | Who is Wiom? Years, homes, why unknown? |
| 4 | Who installs, when, money at the door? | Year-one cost vs Jio/Airtel? |
| 5 | Cost in a normal month, and a tight month? | Downtime — is there a credit? |
| 6 | Stop recharging → box taken? Reconnection fee? | Lock-in, and exit cost? |
| 7 | Box breaks (even by my family) — who pays? | Is the trial real — 7 days then simply stop? |

## Where the two conflict (and the standing resolutions)

| Conflict | Ramesh | Sunil | Resolution |
|---|---|---|---|
| Detail volume | Detail = warning | Detail = credit | **Collapsed questions** — closed proves answers exist (Ramesh), open delivers them (Sunil). Default pattern for anything Sunil needs that Ramesh doesn't. |
| Itemised ₹0 tables | "छुपा चार्ज ₹0" started a hunt for what was omitted | "Best screen in the app" (GST row) | Keep falsifiable zeros; delete unfalsifiable category rows; consequences + mechanisms instead of negations. |
| Competitor comparison | Shopkeeper's cunning — *"मैं Airtel को आपसे ज़्यादा जानता हूँ"* | His budgeting number | Comparison lives inside a collapsed question, never the main path. |
| Recharge-model education | Condescension | Irrelevant | Cut — built for ourselves, not for either. |
| What "cheap" signals | ₹23 = a real purchase | Too cheap is a tell (₹1 = "a UPI mandate handshake") | ₹10 token; ₹10-vs-₹23 tension unresolved (experiment I1). |
| Celebration | One delight moment at value delivery | None before service | Zero celebration before the net works; one sparkle after. Costs Ramesh nothing, gains Sunil everything. |

---

## Usage rules for the persona lane

- **U1 — Both shapes, always.** Any customer-audience Persona Brief covers both decision shapes (or states why one is out of scope). A flow serving one shape's question order at the other's expense is a §5-fears finding, not a preference.
- **U2 — Weight findings by whether the persona holds them *while deciding*** (the doc's most expensive lesson — it invalidated eighteen screens): a persona paid to find problems is not a customer trying to get internet. Ramesh does not hold his listed doubts at ₹23; he would at ₹239. Calibrate scrutiny to the amount at risk. Ask "one line or one screen?" before designing.
- **U3 — Voice of promises:** condition → actor → amount → deadline (*"आपका रिचार्ज नेट लगने के बाद ही शुरू होगा — पहले नहीं"*). An adjective where a mechanism could go is unfinished. Falsifiable claims only; every external figure dated and attributed.
- **U4 — Known open blockers** (carry into any relevant brief as pre-existing fears): Ramesh — wire/drilling/landlord (his only remaining blocker; he rents); Sunil — the PM-WANI/technology line and evening-speed/FUP facts (engineering-gated). Availability-after-phone-number remains his noticed inversion: *"पहले number ले लो, फिर बताओ."*
- **U4b — The operative product frame** (added Aug 31): the Customer Adoption Doctrine (`wiom-design-ux/customer-adoption-doctrine.md`) supersedes the category-teacher framing — the customer already values home internet; the app removes four Access barriers. The personas map onto them: Ramesh's blockers are **Risk** ("अगर नहीं आया तो मेरे ₹23 का क्या") and **Effort** (the wire, the landlord); Sunil's are **Risk** (falsifiable numbers) and **Commitment** (lock-in, exit cost). **Outflow** is why ₹23/day exists at all.
- **U5 — Scope.** These are BUYING-decision shapes from the booking flow. For post-install customer moments (recharge renewal, outage, support), start from these shapes but mark extrapolations [ASSUMPTION] — the walkthroughs did not cover those moments.
