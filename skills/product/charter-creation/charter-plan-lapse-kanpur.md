# Charter — Plan lapse in Kanpur

| | |
|---|---|
| **Charter** | Plan lapse in Kanpur |
| **Builder** | R. Nayar |
| **Zone** | 1→10 Grow |
| **Status** | Draft |
| **Opened · Last changed** | 4 Aug 2026 · 22 Aug 2026 |


## Contents

[§1 Objective](#1--objective) · [§2 Measurement](#2--measurement) · [§3 Definition of done](#3--definition-of-done) · [§4 Bets](#4--bets) · [§4b What we need to find out](#4b--what-we-need-to-find-out) · [§5 Boundaries](#5--boundaries) · [Appendix A Log](#appendix-a--log)

---

## §1 · Objective

**1.1 Problem statement.** A change charter. Between March and July 2026, 22% of Kanpur households let their plan expire and stayed off for more than seven days before recharging, against 13% over the same months in 2025 — a gap of 9 points, or about 560 of the 6,200 households a month. The metric moves 11–15% in a normal month. The count excludes households in their first 30 days, who lapse for different reasons. Evidence: the lapse series from the billing warehouse, 18 months, class B; nine household conversations run by the builder in Kanpur in July, class A.

**1.2 Who has it.** Households on the 30-day plan in Kanpur city, 6,200 of them, 41% of the Kanpur base (billing warehouse, July 2026, class B). Not the 90-day plan, which lapses at 6% (same source). Households on 30-day plans in Lucknow have the same problem and are not in this charter. It bites every cycle, not once.

**1.3 How they cope today.** They wait until the connection cuts, then recharge — usually within two days, sometimes not for a fortnight. What is wrong with it is that the household is off for those days and often blames the connection rather than the expiry. What starts someone looking is a child's schoolwork or a work call failing, not the expiry itself.

> *"It stopped in the middle of my daughter's class. I thought the line was broken."*
> *"Nobody told me. My brother's phone gets the message and he is in Delhi."*

**1.4 The job.** A household is trying to keep the house connected without having to think about it. Expiry makes them think about it, on a date they did not choose.

**1.5 What changes if we solve it.** About 350 households a month recharge before the cut rather than after it — the 5 to 6 points of the 9 that 1.7 explains.

**1.6 Why this, why now.** Moves retained households, this quarter's stated objective. The insight is that the 90-day plan lapses at 6% against the 30-day plan's 22% — the same households, the same app, a different renewal rhythm (billing warehouse, class B). Left alone, the gap costs about 67,000 household-days of connection a year against the 2025 rate: 560 households a month, off for a median of ten days each (billing warehouse, class B).

**1.7 Why it happens.** The cause this charter is aimed at is that **the household does not know the plan is about to expire until the connection cuts.** The renewal message goes to the number on the account, and in 63% of Kanpur accounts that is not the handset the household uses (200 accounts checked against support call records, class B). Two alternatives were set aside. *Cannot pay on the day* — the mechanism would be that money is short on the expiry date and arrives days later; set aside because recharge value does not dip before a lapse and lapsed households recharge the same amount two days later (class B); it explains at most 1 point. *Does not think it is worth renewing* — the mechanism would be a household weighing the plan and deciding against it; set aside because 81% return within a fortnight (class B), which is not what a considered decision looks like; it explains at most 1 point. The chosen cause explains an estimated 5 to 6 of the 9 points; 1 to 2 points sit in everything else, above the fifteen per cent bar, so the split is not yet firm. **The separating test was to ask lapsed households which handset the message reached** — R1 in §4b, closed 22 Aug at 52%, so the cause holds and is no longer a hypothesis. The point split remains `[S]` until a second read after bet 2. Confidence: nine class-A conversations plus the wrong-number rate.

**1.8 The metric and the causal claim.** M1, the share of households recharging before expiry. **1.1's gap is stated in the seven-day lapse rate, and the two are two sides of one cycle:** a household that recharges before expiry cannot lapse, so a point on M1 is a point off the lapse rate, give or take the few who recharge late but inside seven days. We believe moving pre-expiry recharge moves connected household-days, because households that know the date recharge before it, and the households that do not know are the ones that lapse.

**1.9 What would disconfirm this.** In the first fortnight of bet 2: households that confirmed a handset and are recorded as having received the message on time letting the plan expire anyway, at the same rate as everyone else. That says the mechanism reached them and did nothing, and it can be read long before M1 could move.

---

## §2 · Measurement

| ID | Metric | Role | Definition | Baseline | Target or limit | Read on |
|---|---|---|---|---|---|---|
| M1 | Pre-expiry recharge rate | Output metric | In full below | 61%, Jun–Jul 2026 | 67%, promise — the 5 to 6 points 1.7 explains, against a normal wander of 58–64%, so well outside it. The remaining 3 points would need a second charter | 30 Oct 2026 |
| M2 | Recharge value per household | Guardrail | Total recharge value ÷ households recharging that week, from the billing warehouse; same population as M1. Pulled by S. Iyer, analytics | ₹412, Jun–Jul 2026 | Not below ₹395, which is the bottom of its usual ₹395–425 | 30 Oct 2026 |

**M1 in full.** **What it counts:** a completed recharge transaction, timestamped in the billing warehouse, against a household whose plan expires in that ISO week. **Numerator over denominator:** households recharging on or before their expiry, over households on the 30-day plan in Kanpur city with an expiry that week — the population in 1.2, with the same filters. A household enters on first activation and leaves after 60 days with no recharge; nothing in this charter changes who is in it. Read weekly by expiry cohort, excluding the first 30 days after activation. **Source:** billing warehouse. **Pulled by:** S. Iyer, analytics — not the builder.

**What the numbers cannot see.** Whether a household feels chased or looked after. A message that works and irritates is not a win, and nothing in the table would show the difference.

---

## §3 · Definition of done

**3.1 Solved.** M1 at or above 67% on 30 October 2026, with M2 not below ₹395.

**3.2 Reframed.** Bet 1 returns fewer than one household in five willing to confirm a second handset, by 26 September 2026 — or bet 2 returns under 2 points of movement in its circle by 24 October 2026. Either says the problem is not knowing, and this charter is replaced by one about willingness or affordability.

**3.3 Dropped, cannot work.** M1 below 58% on 30 October 2026 — under its usual wander, so a fall rather than noise — with bets 1 and 2 both run.

**3.4 Dropped, cannot learn.** Fewer than 400 households with a confirmed handset by 10 October 2026, two weeks after bet 1 closes. Below that the weekly read cannot separate the effect from the normal wander.

**3.5 Exit cost.** Two weeks of platform time already spent, and the handset field stays in the schema whatever happens.

**3.6 What survives.** The confirmed-handset field, whichever way this ends. K. Bose holds it. The next charter on Kanpur retention would want the delivery series, which does not exist today.

---

## §4 · Bets

| # | Bet | Assumption | Cheapest test | By | Right if / wrong if | Owner |
|---|---|---|---|---|---|---|
| 1 | Ask for the household's own number at the recharge counter and send there | Households will give a second number at the counter | 60 recharges by hand, one week | 26 Sep 2026 | Right if over 50% give one; wrong if under 20% | R. Nayar |
| 2 | Send the renewal message three days before expiry, to the confirmed handset | Three days is enough warning to act on | One circle, four weeks | 24 Oct 2026 | Right if M1 in that circle rises 6 points; wrong if under 2 | R. Nayar |

**The six risks, on bet 1.** Value — a household that wants the connection will give a number. Usability — the counter agent has to ask, and the screen has no field for it. Feasibility — the field exists in the schema already. **Operational is the weakest: the agent is paid on recharges taken, not numbers captured, so the ask costs them time and earns them nothing.** Viability — no cost beyond the counter time. Measurement — we can count numbers captured directly. Bet 1 opened on operational.

**Whose behaviour changes.** *The household* sees nothing today until the connection cuts, is rewarded by nobody, and finds out when the connection stops. Bets 1 and 2 change what it sees and when. *The counter agent* sees a recharge screen with no field for a second number, is rewarded on recharges taken rather than numbers captured, and never finds out whether the household later lapsed. Bet 1 changes only the first of the three, which is why it is a bet and not a certainty.

**Not all parameters.** Bet 2 shortens a delay and bet 1 changes what someone sees. Neither is a price or a commission change.

---

## §4b · What we need to find out

| # | Question | How | By | Owner |
|---|---|---|---|---|
| R1 | Which handset did the renewal message actually reach, for households that lapsed? | Call 40 lapsed households, two days | 12 Sep 2026 | R. Nayar |
| R2 | Are the expiry and recharge timestamps complete enough to read M1 weekly? | Read 200 warehouse rows by hand, one day | 12 Sep 2026 | S. Iyer |

*R1 is the separating test from 1.7 — closed 22 Aug at 52%, above the 45% bar, so the cause holds. R2 exists because M1's own read depended on a timestamp nobody had checked.*

---

## §5 · Boundaries

**5.1 What is out, and why.** Plan pricing — changing it would change the comparator 1.1 measures against, and the gap would stop meaning anything. The in-app recharge journey — a second team is rebuilding it this quarter, and two sets of changes would confound both reads.

**5.2 What we will not build, and the defect.** An auto-renew mandate. The mandate flow needs a bank authorisation the 30-day plan cannot carry under the current limit — a mechanism, not a preference.

**5.3 What stops this.** M2 below ₹395 for two consecutive weekly reads, below its usual ₹395–425. R. Nayar can stop the send without asking anyone. **What could break with no error message:** a wrong handset number silently stops every future message to that household, with nothing logged anywhere, and nobody would notice until a support call. K. Bose would see it first.

**5.4 The case against.** I think the strongest argument is that 22% of a 6,200 base is a small absolute number, and the same effort spent moving households onto the 90-day plan would move more of them. I believe that is wrong, because the migration has been tried twice and stalled on affordability both times, but it is the argument I would find hardest to answer. It changed 1.6 — I now state the cost of inaction as household-days a year rather than as a share, because the share is what makes this look small.

**5.5 Who this lands on.**

| Who | When they hear |
|---|---|
| Counter agents, Kanpur | Before bet 1 opens — they carry the ask |
| S. Iyer, analytics | Already involved; holds M1 and M2 |
| K. Bose, platform | Before bet 2 — owns the message path |
| CX, Kanpur | At rollout of bet 2, so they can read a spike in calls |

---

## Appendix A · Log

| Date | What changed | Why | Who |
|---|---|---|---|
| 4 Aug 2026 | Opened | | R. Nayar |
| 11 Aug 2026 | 1.1's comparator changed from the circle average to Kanpur's own 2025 figure | The circle average mixes 30 and 90-day plans, so the gap was not comparing like with like | R. Nayar |
| 14 Aug 2026 | Builder held the 5–6 point sizing under challenge | Argued it from the wrong-handset rate rather than from the nine conversations, which is the stronger ground | R. Nayar |
| 20 Aug 2026 | R2 opened | M1's own read depends on a timestamp nobody had checked | S. Iyer |
| 22 Aug 2026 | R1 closed at 52% | Above the 45% bar, so the cause held | R. Nayar |
| 22 Aug 2026 | Least confident number recorded: the 5–6 point split in 1.7 | So the next reader knows where to push | R. Nayar |

**To confirm**

| Item | What it needs | Who |
|---|---|---|
| `[S]` the 5–6 point split in 1.7 | R1 supports it at 52%; a second read after bet 2 would settle it | R. Nayar |
