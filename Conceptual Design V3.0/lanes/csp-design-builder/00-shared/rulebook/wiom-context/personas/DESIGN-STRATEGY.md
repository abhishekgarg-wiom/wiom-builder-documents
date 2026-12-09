# Wiom booking flow · design strategy

A standing reference. What we are solving, for whom, and how we will know a change worked.
Not a changelog — the version-by-version record lives in `PERSONA-FINDINGS.md` and `index.html`.

**The product.** Home broadband sold on a mobile-recharge model. No contract. Recharge for any
number of days: ₹23 / 1 day, ₹45 / 2, ₹155 / 7, ₹305 / 14, ₹565 / 28. One bounded offer —
14 days paid gives 14 extra days free, first full recharge only, new connections, dated.
Booking costs a ₹10 token. ₹23 stays the flagship *message*: what a recharge costs.
The brand is new and unknown in this market.

**The single conversion metric.** Completed paid booking. Everything below ladders to it.

---

## 1 · Who we are designing for

Two personas, derived from several rounds of walkthrough review. They are not market segments;
they are the two shapes of the buying decision we keep hitting.

### Ramesh, 34 — the new user

Rents two rooms in Rajiv Colony. Has never had home broadband. Mobile recharge is his only
mental model for buying connectivity, and he has been doing it for fifteen years — *"मैं पंद्रह
साल से रिचार्ज कर रहा हूँ"*. He currently burns ₹300+/month of mobile data that runs out by the
20th, and shares a hotspot with the house.

- **What he already knows.** The recharge model. Completely. Explaining it to him reads as
  condescension, not education. He does not need to be taught that days can be bought.
- **What he wants.** YouTube on the TV, for the children, at the end of the month too. Five
  people online at once without the hotspot dying. Not "80–100 Mbps".
- **What he fears.** Not the price — ₹23 is small enough that he will not interrogate it:
  *"₹23 मेरी जेब में बड़ी रकम नहीं है… मैं ₹23 पर बीस सवाल नहीं पूछता। मैं ₹239 पर बीस सवाल पूछता हूँ।"*
  He fears the *unanswered specific*: does the net reach my gali, and if it doesn't, what
  happens to my money. And, because he rents: the wire, the drilling, the landlord.
- **How he transmits.** One neighbour from his gali beats ten screens of ₹0. The thing he would
  repeat is *"₹23 में आज ही घर पर नेट"* — a price and an outcome, not a spec.

### Sunil, 41 — the comparer

Owns his house, salaried, has Jio and Airtel quotes in hand. Value-sensitive, not
price-sensitive — cheap triggers suspicion, and a 100% bonus reads as either a fake list price
or a company buying customers below cost.

- **What he already knows.** Broadband. Better than we assume. He knows ₹599 means ₹707 after
  GST; he knows PM-WANI is a public-hotspot scheme; he knows Jio's ₹1,000 is a refundable
  deposit, not a sunk install fee. He will check our numbers against the source.
- **What he wants.** A guarantee that the evening will work. A year-one total he can budget
  with. A reason to believe the technology is not a shared hotspot.
- **What he fears.** Being sold to. *"Enthusiasm is what a seller substitutes for specifics."*
  Any figure that would collapse on first check kills every other figure on the same table.
- **What earns him.** Mechanisms. Named sources that invite checking. Being willing to lose him
  rather than bank his money: on address-before-payment he read it as confidence —
  *"you're willing to lose me at step 13 rather than bank ₹23 off someone who'd have quit at 14."*

### Mental question order

This is the single most useful artefact in the findings, because a flow that answers questions
out of order forces backtracking — and every backtrack is a drop-off.

| # | Ramesh asks | Sunil asks |
|---|---|---|
| 1 | Does the net come to my gali? | What is the technology? Is this a hotspot? |
| 2 | If it doesn't come, what happens to my ₹23? | Will the evening work — 8–11pm, contention, FUP? |
| 3 | The wire — where does it go? Do you drill? Will my landlord allow it? | Who is Wiom? Years, homes connected, why have I never heard the name? |
| 4 | Who comes to install, when, will he ask for money at the door? | What does it actually cost me over a year, against Jio and Airtel? |
| 5 | What does it cost me in a normal month, and in a tight month? | What happens when it goes down — is there a credit? |
| 6 | If I stop recharging, does the box get taken? Reconnection fee? | Is there lock-in, and what does exit cost? |
| 7 | If the box breaks — including if my own family breaks it — who pays? | Is the trial real: can I run 7 days and simply not recharge? |

Two things follow immediately.

**We have historically answered in the wrong order.** All of v1→v3's work went into screens
8–12. Neither persona's blocking questions lived there. Sunil, on v3: *"Wiom is now telling the
truth more carefully about the questions I asked second, third and fourth, while still not
answering the first."* The current build (v3.2) still puts availability after the phone number,
which Ramesh noticed: *"पहले number ले लो, फिर बताओ."*

**Their orders are almost disjoint.** Ramesh's #1 and #2 are physical and financial-safety.
Sunil's #1 and #2 are technical and quality. Only from position 4 onward do they converge on
money. A single linear flow cannot serve both first questions on the same screen at the same
weight — which is the core structural tension below.

### Where the two personas conflict

| Conflict | Serving Ramesh | Serving Sunil | Current resolution |
|---|---|---|---|
| **Detail volume** | Detail reads as warning. *"बंद में वो सवाल है। खुले में वो चेतावनी है।"* Five listed failure modes made him assume the fan breaks. | Detail is credit. Naming the four things he was about to ask about, before he asks, earns trust. | **Collapsed questions.** Same words, opposite effect. Closed, they prove answers exist; open, they deliver them. Ramesh won't tap them on a bus; Sunil will. This is our best structural answer to the conflict and should be the default pattern for anything Sunil needs that Ramesh doesn't. |
| **Itemised ₹0 tables** | Backfired. "छुपा चार्ज ₹0" made him hunt for what was *not* listed. *"The table promises completeness while being incomplete."* | *"The best screen in the app for me"* — especially the GST row. | Keep itemised zeros; **delete unfalsifiable category rows**. Replace negation with consequence-plus-mechanism. |
| **Competitor comparison** | Reads as shopkeeper's cunning. *"आप मुझे यह मत बताओ कि Airtel खराब क्यों है। मैं Airtel को आपसे ज़्यादा जानता हूँ।"* | The year-one total is the number he budgets with; its absence was a real gap. | Comparison survives **inside a collapsed question**, never on the main path. Sunil finds it; Ramesh never sees it. |
| **Education about the recharge model** | Condescension. He has recharged for fifteen years. | Irrelevant — he understands it instantly too. | Cut. Neither persona needed it; we built it for ourselves. |
| **What "cheap" signals** | ₹23 is a real price for a real thing. *"Purchase."* | Too cheap is a tell. ₹1 was *"not a payment, a UPI mandate handshake."* | ₹10 token — small enough to be low-risk, large enough to be a transaction. Still unresolved against ₹23; see §5. |
| **Emotional register** | Wants one moment of delight — but at value delivery, not at payment. *"खुशी चीज़ मिलने पर होती है, पैसा देने पर नहीं।"* | Wants no celebration at all before service. | Zero celebration before the net works. One `sparkle` after. This resolution costs Ramesh nothing and gains Sunil everything, so it is not really a trade. |

---

## 2 · The three pillars, as problem statements

Each pillar is a problem we keep re-solving, not a feature we shipped once.

---

### Pillar 1 · Offering — flexibility and whole-home internet

**The problem.** The user does not yet believe home internet can work like a mobile recharge, or
that it replaces the hotspot for the whole household. These are two separate disbeliefs and we
keep conflating them.

**Why it is hard.** The first disbelief turned out to be mostly imaginary — both personas
understood "like a mobile recharge" instantly, and our attempts to explain it read as
condescension. The second disbelief is the real one and we barely address it. Ramesh opened the
app to get YouTube on the TV; `edu1` draws a TV and says nothing about it, and "डेटा की कोई लिमिट
नहीं" — his most attractive line — sits in the smallest text inside a hidden sheet.

The deeper hardness: **flexibility is invisible until it is consequential.** "कोई बंधन नहीं" is
an abstraction. "जिस दिन नहीं चलाना, उस दिन पैसा नहीं" is his life — in a tight month he
recharges 12 days, not 30. We keep stating the feature and not the month.

And flexibility is meaningless without its downside answered. Ramesh's question 6 — *if I stop
recharging, does the box get taken?* — is the load-bearing one. The single line he most wanted
across all rounds was *"रिचार्ज नहीं किया → कनेक्शन रहेगा, बस नेट बंद रहेगा"*. Without it, no-lock-in
is not a benefit; it is an unspecified risk.

**What we currently believe.**
- Do not teach the recharge model. Demonstrate it and move on.
- Sell the *household*, not the connection: five people at once, TV YouTube included. That is
  the hotspot-replacement claim and it is the differentiator Ramesh actually buys.
- Flexibility must be expressed as a bad month, not as a bullet.
- The per-day model gives us one owned advantage no monthly competitor can copy: a **per-day
  remedy**. Downtime credits the day back; a bad evening could refund the day. Sunil identified
  this himself and noted we had not noticed we had it.

**What is still unresolved.**
- The technology question. The landing screen has said "PM-WANI योजना के तहत" through multiple
  versions. Sunil knows PM-WANI is a public-hotspot scheme — his #1 blocker is stated in our own
  copy and never addressed. This is the highest-value unfixed thing in the flow.
- Evening/peak speed and FUP. We do not have the facts. Until we do, "डेटा की कोई लिमिट नहीं" with
  no number reads as hiding one.
- Whether whole-home is a claim we can make concretely (devices, rooms, simultaneous streams) or
  only an adjective.

---

### Pillar 2 · Value proposition — ₹23 as the flagship

**The problem.** ₹23 is the most repeatable, socially transmissible thing we have, and the
design keeps diluting it into one option among many.

**Why it is hard.** Every honest instinct pulls against it. Showing all five prices is honest.
Showing the ₹/day curve is useful for Sunil. Showing a plan sheet is transparent. All three
turn ₹23 from *the price of Wiom* into *the cheapest row in a table* — and a row in a table is
not a thing anyone repeats in a gali.

There is a second pull: ₹305 (14+14) buys the same 28 days as ₹565, so the moment the list is
visible with the offer applied, ₹23 stops being the interesting number. In v3.1 this was a real
defect — ₹565 was **strictly dominated**, and it was the price our comparison table rested on.
Sunil: *"Wiom's honest comparison uses a price 85% higher than its own best offer."*

**Bounding the offer resolved most of this and it is worth being precise about why.** From v3.2
the offer applies to the *first full recharge only*, on a new connection, with a stated date. So
₹305 → 28 days happens **once**; the steady state for 28 days is ₹565. The comparison therefore
rests on the price a customer actually pays in month two and every month after, which is the
honest basis. What remains open is narrower: whether a once-only 2× bonus is itself a credible
price signal, and whether ₹565 earns its place in a list where nobody will pay it in month one.

**What we currently believe.**
- ₹23 must be structurally, not typographically, separate. In v3.2 it is lifted **out of the
  list into a hero**, because inside `.prc` the list's own job is to make its children equal.
  This is the right pattern: the flagship cannot be a large row.
- The rest of the price list is **information, not a menu**. Only one thing on that screen is
  tappable — the offer — because that is the only place something changes.
- ₹23 must carry its mechanism in the same breath, not three screens later:
  *"नेट लगने के बाद ही यह दिन शुरू होगा — पहले नहीं"* and *"नहीं पहुँचा तो ₹23 वापस — 24 घंटे में, उसी UPI में।"*
- Never a price change, never a strikethrough. Zero discount language in the build, deliberately.

**What is still unresolved.**
- The two-number problem: ₹23 is the message, ₹10 is the transaction. See §5.
- Whether ₹565 should exist as a listed price at all, given it is dominated.
- Whether the year-one total (₹7,366 vs ₹9,900 vs ₹11,316) belongs anywhere Ramesh can see it.
  It is Sunil's budgeting number and Ramesh's turn-off.

---

### Pillar 3 · Intent drivers — offers, clarifying questions, the booking amount

**The problem.** We need genuine intent without manufacturing doubt. Every element added to
reduce risk can instead create a question the user did not have.

**Why it is hard.** This is the pillar where good intentions do the most damage, and we have
three documented instances:

1. **"छुपा चार्ज ₹0"** — added to reassure, it proved hidden charges exist elsewhere and started
   Ramesh hunting for what was omitted.
2. **The five-failure "terms" screen** — added to be honest, it made him assume the failures were
   likely. *"वो पंखा खराब होगा तभी तो वो इतना बोल रहा है।"* And the real indictment:
   *"वो स्क्रीन मुझे नहीं, आपको सुरक्षित कर रही थी।"*
3. **The 2+2 / 7+7 / 14+14 offer stack** — a 100% bonus across three tiers made Sunil compute
   ₹11/day against a ₹20/day list and conclude the list price was fake. Generosity read as
   dishonesty. Reduced to one bounded offer.

The hardest sub-problem is the **booking amount**. It has three jobs that pull apart: filter out
junk leads, be small enough not to be a decision, and be large enough to be a transaction. ₹1
failed the third test for both personas — *"too cheap to be a transaction; the smallness is the
tell."* ₹10 is our current answer.

**What we currently believe.**
- **Address, landmark and slot before payment.** This is the anti-junk-lead filter and it doubles
  as a trust signal. It also fixes the "बुकिंग अधूरी है" stomach-drop at the root — the old flow
  took money, said "रिचार्ज सफल", then said the booking was incomplete.
- **Collapsed questions** are the mechanism for anything that could read as a warning. Their job
  closed is to prove answers exist; open is a bonus.
- **The offer is a gift, not bait.** It lands on `done`, during the wait, after the money is
  taken — Ramesh confirmed a two-second twinge of "why not earlier" followed by
  *"offer से मेरा ₹23 नहीं बदलता"*. Bounded to the first full recharge, stated consistently
  everywhere it appears, so it cannot become an argument at the counter.
- **A forced default is not a choice.** No pre-opened row, no pre-selected plan.

**What is still unresolved.**
- Whether ₹10 filters junk leads at all, or merely adds friction to real intent. Untested.
- Whether the collapsed-question pattern degrades — do question labels themselves seed doubt at
  some count? We have never tested more than a handful.
- Offer expiry is a hardcoded string with no logic. On the day after the date, it advertises a
  dead offer.
- The support number is still `1800-XXX-XXXX`, sitting in the one block whose entire job is
  being believable.

---

## 3 · Measurement

We have full A/B infrastructure. Everything below ladders to **completed paid booking**.

### A standing rule about booking volume

**A booking that is not real intent is a loss, not a win.** A variant that raises completed
bookings while raising the junk-lead rate has made the business worse: it consumes a technician
visit, produces a failed install, and burns the one thing we do not have — brand credibility in
a new market. Junk-lead rate is therefore a **first-class guardrail on every experiment in this
document**, not an afterthought, and no result ships on booking volume alone.

**Definition.** Junk lead = a booking that does not convert to a completed installation for
reasons attributable to the lead itself: unreachable on the phone, address does not exist or is
outside the serviceable area, customer denies booking, no-show at the chosen slot, or refuses at
the door. Measured at day 7 post-booking. Exclude Wiom-side failures (technician no-show, no
stock) — those belong on an ops dashboard, not on a design experiment.

### Honesty about what we can and cannot measure

We cannot measure comprehension. We can measure its shadows. Every "comprehension proxy" below
is a behavioural signal that correlates with understanding, and each is confounded:

- **Time on screen** rises with both engagement and confusion. Only usable paired with what
  happens next.
- **Back-navigation** is our best single comprehension proxy — a user who goes back is a user
  whose question was answered in the wrong order. It is high-volume and unambiguous in direction.
- **Collapsed-question opens** measure *presence of a question*, not its resolution. An open
  followed by an advance is a resolved question; an open followed by an exit is a discovered
  problem. Always segment by what follows.
- **Post-install recall survey** (one question, on the "net is live" screen, one week later:
  "अगला रिचार्ज कितने का होगा?") is the only true comprehension measurement available. Low volume,
  slow, but it is ground truth and worth running continuously at low sample.

Where a metric below is a proxy, it is labelled as one.

---

### 3.1 · Offering — measurement

| | |
|---|---|
| **Primary metric** | Booking completion rate among users who reach the availability-confirmed screen. This isolates "do they believe the product works" from "can we reach their gali". |
| **Leading indicators** | Drop-off at `serviceable` / availability screen (the highest-value single number in the funnel — Ramesh's question #1). Open rate on the technology / hotspot collapsed question. Open rate on the "what if I stop recharging" question. Scroll depth past the whole-home claim. |
| **Comprehension proxy** | Back-navigation rate from any screen after `serviceable` to a screen before it — a user going back to re-check availability has not been convinced by what followed. |
| **Guardrail** | Junk-lead rate. Specifically: a variant that oversells whole-home coverage will book households whose expectations the install cannot meet, and those show up as day-7 refusals and week-4 non-recharge. Secondary guardrail: **first-recharge rate** (did they recharge again after the ₹23 day) — the honest measure of whether we promised the right product. |

**Hypotheses**

**O1 — Answer the technology question before it is asked.**
> If we replace "भारत सरकार की PM-WANI योजना के तहत" on the landing screen with a plain statement
> of what physically arrives at the house (a wire to a box in your home, your own connection, not
> a shared hotspot), then booking completion among comparer-shaped users will rise, because
> Sunil's #1 blocker is currently stated in our own copy and never answered.

*Variant:* control keeps current landing copy; variant B states the physical mechanism in one
line with no scheme name; variant C keeps the scheme name but adds the mechanism line beneath it
(tests whether the name itself is the damage, or only its bareness).
*Call it:* ship B or C on a ≥1.5pp absolute lift in booking completion at 95%, junk-lead rate not
worse by more than 0.5pp. Run C as the tiebreak — if C ≈ B, the name is not the problem and we
keep the credibility of a government scheme.

**O2 — Flexibility stated as a month, not as a bullet.**
> If we replace "कोई बंधन नहीं" with the tight-month framing ("जिस दिन नहीं चलाना, उस दिन पैसा नहीं" —
> and concretely, 12 days in a hard month), then booking completion will rise among new-to-broadband
> users, because the abstraction does not connect to a decision and the month does.

*Variant:* B swaps the line; C additionally shows a two-line worked example (a month with 12
recharged days and its total).
*Call it:* ≥1pp lift in booking completion at 95%. Guardrail: no rise in first-recharge-value
below ₹155 — if the framing teaches people to buy only 1-day recharges forever, we have won a
booking and lost the customer. Watch 28-day revenue per booked household as the tiebreak.

**O3 — Name the household outcome, not the speed.**
> If the whole-home claim leads with the outcome (five people at once, YouTube on the TV,
> end of month included) instead of "80–100 Mbps", then drop-off at the availability screen will
> fall, because the outcome is the reason he opened the app and the speed is a number he cannot
> evaluate.

*Variant:* B leads with outcome, keeps speed as a secondary line; C outcome only.
*Call it:* ≥2pp reduction in drop-off at 95%. Guardrail: comparer segment must not degrade —
segment by whether the user opened the comparison question; if the comparer segment's completion
drops by more than 1pp, ship B, not C.

---

### 3.2 · Value proposition — measurement

| | |
|---|---|
| **Primary metric** | Completed paid booking rate, whole funnel. ₹23 is the top-of-funnel promise; its job is to get people in and through. |
| **Leading indicators** | Advance rate from the price screen. Time-to-advance on the price screen (a screen doing its job is fast; deliberation here means we made it a menu). Tap rate on anything other than the primary CTA. |
| **Comprehension proxy** | Post-install recall of the next-recharge price at one week. Secondary: rate of returning to the price screen later in the flow — re-checking the price means the price did not land. |
| **Guardrail** | Junk-lead rate — ₹23 is the number most capable of attracting people with no intention of installing. Plus **average first full recharge value**: if ₹23 lands so hard that everyone recharges 1 day forever, the message won and the business lost. |

**Hypotheses**

**V1 — The flagship must not be a row.**
> If ₹23 sits in a hero outside the price list rather than as the top row inside it, then advance
> rate from the price screen will rise and time-to-advance will fall, because a list's structure
> forces its children to be read as equivalent options and a hero reads as the answer.

*Variant:* control = ₹23 as the first row of a five-row list; B = current v3.2 hero-plus-list;
C = hero only, with the remaining prices behind a collapsed "आगे के रिचार्ज कितने के?".
*Call it:* ≥2pp lift in advance rate at 95% with no rise in later returns to the price screen.
C is the interesting arm: if C wins, the price list is costing us more than it earns and should
follow the comparison table into a collapsed question.

**V2 — The mechanism travels with the number.**
> If the ₹23 hero carries its two mechanisms in the same breath — the day starts only after the
> net is installed, and the money returns to the same UPI in 24 hours if we cannot reach you —
> then drop-off between the price screen and payment will fall, because Ramesh's blocking question
> is the ₹23-at-risk question and it is currently answered on a different screen.

*Variant:* B adds the refund mechanism beside ₹23; C adds it only on the payment screen (current
behaviour split); control has it three screens away.
*Call it:* ≥1.5pp reduction in price→payment drop-off at 95%. This one is cheap and we expect it
to win; if it does not, our model of Ramesh's blocker is wrong and that is a more valuable finding.

**V3 — Does ₹565 earn its place in the list?**
> If ₹565 is removed from the visible list (leaving 1 / 2 / 7 / 14 with the 14+14 offer), then
> nothing measurable degrades, because ₹305 already buys the same 28 days in month one.

Note this is now a *presentation* question, not an honesty one: bounding the offer to the first
recharge (v3.2) makes ₹565 the true steady-state price, so the comparison table is sound either
way. The question is only whether showing a price nobody pays in month one helps or confuses.

*Variant:* B removes ₹565 from the list; C keeps it and labels the 14+14 row as the 28-day
equivalent.
*Call it:* this is a **do-no-harm** test. Ship B if booking completion is non-inferior within
1pp at 95% and the comparer segment does not degrade. Note the dependency: if ₹565 leaves the
price list it must also leave the comparison table, or we are comparing against a price we no
longer publish.

---

### 3.3 · Intent drivers — measurement

| | |
|---|---|
| **Primary metric** | Completed paid booking rate — **and equally**, installed-connection rate at day 7. For this pillar the two must be reported together; a lift in one without the other is not a result. |
| **Leading indicators** | Collapsed-question open rate, segmented by what follows (advance vs exit). Drop-off at the address / landmark / slot screens. Payment-screen abandonment. Offer-chip tap rate on the price screen. |
| **Comprehension proxy** | Rate of opening a question and *then* exiting — this is the cleanest signal we have that an element created a doubt rather than resolved one. It should be measured per question label, and any label above a threshold is a candidate for deletion, not rewording. |
| **Guardrail** | **Junk-lead rate, primary.** This pillar can move booking volume most easily and most deceptively. Secondary: post-payment support-contact rate within 48 hours — a spike means we created questions we did not answer. |

**Hypotheses**

**I1 — The token amount is a filter, and we do not know its shape.**
> If we vary the booking token across ₹10 / ₹23 / ₹0, then booking volume will fall and junk-lead
> rate will fall as the amount rises, and there exists a point where completed *installations* per
> thousand visitors is maximised — which is not the point where bookings are maximised.

*Variant:* three arms. ₹0 (book free) / ₹10 (current) / ₹23 (token equals flagship, one number
in the whole flow).
*Call it:* on **completed installations per thousand landing-screen visitors**, not on bookings.
Require 95% and a full 7-day install window before reading. Report junk-lead rate per arm as the
headline number alongside. This is the single most valuable experiment in this document because
it settles the ₹10-vs-₹23 tension in §5 with data rather than argument.

**I2 — Closed questions prove answers exist; opening them is optional.**
> If we show three collapsed questions instead of an expanded information screen containing the
> same words, then booking completion will rise and payment abandonment will fall, because
> "बंद में वो सवाल है। खुले में वो चेतावनी है।" — the same content read as a warning when visible.

*Variant:* control = expanded content; B = collapsed questions, same words; C = collapsed
questions with one fewer question (removing the lowest-open, highest-exit label).
*Call it:* ≥2pp lift in booking completion at 95%. Guardrail is the important half: junk-lead
rate must not rise, because hiding information could book people who would have self-selected
out. If B lifts bookings *and* junk leads, we have hidden something material and should restore it.

**I3 — The offer as gift, not bait.**
> If the 14+14 offer is revealed after payment (on the waiting screen) rather than before, then
> booking completion will not fall and junk-lead rate will fall, because an offer visible before
> payment recruits offer-hunters and an offer revealed after payment rewards buyers.

*Variant:* control = offer discoverable on the price screen as a tappable chip (current);
B = offer revealed only on `done`; C = both (quiet chip before, full reveal after — current
intent in v4/v5).
*Call it:* ship the arm that maximises completed installations. A booking lift in control with a
junk-lead lift is the expected failure mode and must be called a loss. Note Ramesh's confirmed
read of the post-payment reveal: a two-second twinge, then *"offer से मेरा ₹23 नहीं बदलता"* — the
twinge is real but cheap, and worth watching in the support-contact guardrail.

---

## 4 · What we have already learned

Durable and transferable. These should not be re-litigated each cycle. Each: the learning, the
evidence, the rule.

### 4.1 · Mechanisms beat adjectives

The one line that earned real trust from both personas, cited unprompted:

> **"आपका रिचार्ज नेट लगने के बाद ही शुरू होगा — पहले नहीं"**

Its structure is: **condition → actor → amount → deadline.** The refund line that finally worked
has the same shape: *"₹X वापस, 24 घंटे में उसी UPI में जिससे दिया"*. The line that failed —
*"नेट नहीं लगा तो पूरा पैसा वापस"* — has none of it: who decides "नहीं लगा", how long, to which
account. Both personas blocked on it.

**Rule.** Every promise must name a condition, an actor, an amount and a deadline. If a sentence
contains an adjective where a mechanism could go, it is not finished. This is the voice for
everything in the flow.

### 4.2 · Celebration before value delivery destroys trust

Three confetti bursts before a single day of service had been delivered.

> Ramesh: *"I paid ₹23 for one day of internet. You threw a wedding."*
> Sunil: *"Enthusiasm is what a seller substitutes for specifics."*
> Ramesh, on the ₹10 token: *"If I pay ₹10 and get a 300-piece confetti explosion, the ₹10 was
> not the point of the transaction; the celebration was."*

And the positive form: *"खुशी चीज़ मिलने पर होती है, पैसा देने पर नहीं।"*

**Rule.** Nothing celebrates a payment. The single celebratory moment is when the net switches
on, and it speaks the customer's life, not our metrics: *"अब बच्चे TV पर YouTube देखें — महीने के
आखिर में भी।"* Ordering within a moment matters too: on the offer reveal, the price lands and
settles first, days grow after a beat, sparkle last — *"I tapped to see ₹305 and the app moved my
eye off ₹305."* Answer first, point second.

### 4.3 · Naming an unfalsifiable category creates the doubt it denies

**"छुपा चार्ज ₹0"** was the row that broke the ₹0 table for Ramesh. A hidden charge is by
definition one you do not list; claiming zero of them proves the category exists and starts a
hunt for what was omitted — box damage, return, reconnection, shifting, late fees.

> *"The table promises completeness while being incomplete."*

**Rule.** Only make claims that could be falsified by a specific, listable event. "GST — ₹565 में
ही शामिल" is checkable and works. "छुपा चार्ज ₹0" is not and does not. Replace category denials
with consequences: *अगर ऐसा हुआ तो* — each with a mechanism.

### 4.4 · Offers must be extra days, never a price change

Zero strikethrough rules and zero discount language in the build, deliberately. The price element
is sacrosanct: ₹23 does not move, is not struck through, does not become ₹19.

Evidence for why: when three stacked offers created an effective ₹11/day against a ₹20/day list,
Sunil concluded the list price was fake. Ramesh read it as *"₹500 कैशबैक that turns out to be ten
₹50 coupons"*. And the aggregated "कुल 23 दिन फ्री" was a maximum reachable only via three specific
separate recharges: *"One inflated number costs more trust than four honest ones earn."*

**Rule.** Offers add days. One offer, bounded, dated, with its eligibility stated identically on
every screen it appears — inconsistency here *"predicts an argument at the counter later."*
Never aggregate offer value into a headline total.

### 4.5 · A forced default is not a choice; recommendation belongs in a badge

The old flow forced a ₹23 one-day plan the user never chose, and the price screen pre-opened one
row so only one was visible at a time. Sunil could not scan the ₹/day curve; Ramesh *"felt
handled"*. Later: the expanded offer row said "28 दिन" while its sub-label still read "2 हफ्ते".

**Rule.** All prices always visible. Nothing pre-selected. Where we have a recommendation, it is
a quiet badge on a row the user could equally ignore — and the badge's label must match the state
the row is actually in. The only tappable thing on an information screen should be the one place
something genuinely changes.

### 4.6 · Explaining a model the user already knows reads as condescension

> *"मैं पंद्रह साल से रिचार्ज कर रहा हूँ"*

He understood "like a mobile recharge" on day one. We built a slider to teach it — *"it taught
him nothing, and on a bus his thumb slips"* — and separate education screens to explain it.
Both were cut. The comparison table earned the same verdict from the other direction:
*"आप मुझे यह मत बताओ कि Airtel खराब क्यों है। मैं Airtel को आपसे ज़्यादा जानता हूँ।"*

**Rule.** Before building an explanation, establish that the gap is real. Assume competence in
the domain the user already lives in — recharging, and knowing the competition. Reserve
explanation for what is genuinely new: what physically arrives at the house, and what happens
when things go wrong.

### 4.7 · The blocker was rarely comprehension — it was one specific unanswered question

This is the most expensive lesson in the file, and it invalidated eighteen screens.

> *"मुझे रोकने वाली चीज़ समझ नहीं थी… मुझे रोकने वाली चीज़ यह थी: क्या यह मेरी गली तक आएगा, और अगर
> नहीं आया तो मेरे ₹23 का क्या। वो एक लाइन है। आपने उसकी जगह अठारह स्क्रीन बना दीं।"*

And the meta-lesson underneath it, from the v5 rebuild: **we optimised for the reviewers, not the
customer.** Two personas whose job was to generate doubt generated roughly twenty doubts, and each
was treated as a defect to fix. A persona paid to find problems is not a customer trying to get
internet. Asked directly whether he holds those doubts while deciding, Ramesh said he does not —
at ₹23. He would at ₹239.

**Rule.** Weight every finding by whether the persona holds it *while deciding* or only when
asked. Ask "is this one line or one screen?" before designing. And calibrate scrutiny to the
amount at risk: a ₹23 decision does not deserve a ₹239 defence. The measured result of applying
this: 16 screens to payment became 5; ~680 Devanagari words before pay became ~140; 11 pushed
failure modes became 0.

### 4.8 · A corollary worth stating separately: never ship a falsifiable number

The competitor table once showed ₹1,825 in both the upfront row and the recurring-monthly row —
a first-month total placed in a monthly slot, overstating by ~₹1,000.

> *"The moment I check Jio's site the ₹1,825 collapses and every other number on your table dies
> with it."*

Corrected twice: first to the real monthly figures with the arithmetic checkable (699×1.18=825),
then again when Jio/Airtel's ₹1,000 turned out to be a *refundable deposit*, not a sunk fee.
Sunil: *"You win by ₹2,534 without it."*

**Rule.** Every external figure is dated, attributed, and invites checking. We win on the honest
numbers; there is no version of this where inflating them is worth it.

---

## 5 · Open questions

Genuinely unresolved. Each with what it would take to settle it.

### 5.1 · The physical questions — wire, drilling, landlord permission

Deferred to post-booking by client decision. This is now Ramesh's **only** remaining blocker, and
he rents, so it gates his booking entirely.

> *"When a company explains four unlikely problems in detail and skips the likely one, my mind
> concludes somebody decided not to mention it."*

**To settle it:** an ops answer first — what does the technician actually do at a rented property,
and how often does landlord refusal kill an install? Then an A/B: a single pre-booking line
("तार बाहर से आएगा, दीवार में एक छोटा सुराख — मकान मालिक से पूछना पड़ सकता है") against the current
silence, read on **completed installations**, not bookings. The hypothesis cuts both ways: it may
reduce bookings and raise installs, which under our standing rule is a win.

Related unresolved rows in the same family: box broken *by the customer's own family* (the copy
says *खराब*, not *टूट गया* or *चोरी* — Ramesh flagged the distinction precisely), and how long
"कनेक्शन रहेगा" actually lasts if you stop recharging.

### 5.2 · Evening/peak speed and FUP

Sunil's #2. He buys *"a guarantee that the evening will work"*, and the flow never mentions the
evening. "डेटा की कोई लिमिट नहीं" with no number reads as hiding one.

His own proposal is the strongest idea in the findings and we should decide on it rather than
leave it: **"शाम 8–11 बजे 40 Mbps नहीं मिला तो उस दिन का पैसा वापस."** It is natural to a daily
model and **no monthly competitor can copy it.**

**To settle it:** a network answer, not a design one. What is the actual p50 and p10 throughput
at 8–11pm on a loaded node? Is there a FUP number, and what is it? Until engineering supplies
these we cannot write the line, and writing it without them would violate 4.8. If the p10 supports
a floor, the per-day refund becomes a headline differentiator and a Pillar-1 experiment.

### 5.3 · Company identity for an unknown brand

Sunil has never heard the name. No years, no homes connected, no identity anywhere in the flow.
For a comparer choosing between two national brands and one unknown, this is not a nice-to-have.

**To settle it:** decide what we can truthfully claim (years operating, households connected, city
count, an investor or partner name if it means anything to this audience), then test placement —
landing screen vs a collapsed question. Prediction from 1 §conflicts: Ramesh does not need it and
a collapsed question serves Sunil, so the collapsed-question arm is the safe default and the
landing-screen arm is the one worth learning from.

### 5.4 · The ₹10 token vs the ₹23 flagship — the two-number tension

The flow currently asks for two different amounts and means different things by each. ₹23 is the
message ("what a recharge costs"); ₹10 is the transaction ("what booking costs"). This is a real
tension and both readings have evidence:

**For keeping them separate.** ₹23 is a *recharge* and the offer attaches to the first *full
recharge*; conflating booking with recharge produced exactly the contradiction Sunil caught —
*"the app says both… definitional slippage now predicts an argument at the counter later."*
₹10 also keeps the booking commitment below the threshold where Ramesh starts asking twenty
questions.

**For collapsing them to one number.** Two numbers is two things to remember and two things to
explain, and the flagship's whole value is being repeatable in a gali. When ₹23 was fixed as the
booking amount in v4, both personas responded to it as a *purchase* rather than a manoeuvre —
Ramesh: *"₹23 is a real price for a real thing… Purchase."* Sunil: *"the first thing Wiom has
offered me that is a transaction rather than a manoeuvre."* Neither said that about ₹10.

**To settle it:** experiment **I1**, run on completed installations per thousand visitors with
junk-lead rate reported alongside. This is the highest-priority test in the document. Note the
copy dependency in either direction: if ₹23 becomes the booking amount, the offer's "पहला पूरा
रिचार्ज" wording must be airtight everywhere, or we recreate the contradiction.

### 5.5 · Smaller, but blocking a real launch

- **`1800-XXX-XXXX`** is still a placeholder, sitting in the one block whose job is being
  believable. Must be a real number before any user sees this.
- **Offer expiry has no logic** — `OFFER_TILL` is a hardcoded string. On the day after the date it
  advertises a dead offer, which is a 4.8-class failure waiting to happen.
- **No post-purchase surface.** *"The receipt is a screen, not a record."* A booking the customer
  cannot look up later is a support call.
- **Availability is asked after the phone number.** *"पहले number ले लो, फिर बताओ."* A pincode
  check on screen 1 would answer Ramesh's #1 question before we ask him for anything.
- **The address is confirmed post-booking.** Deliberate, but he asked what happens if the address
  then turns out unserviceable. The refund line covers it on paper; worth watching in the
  junk-lead and support-contact numbers.
