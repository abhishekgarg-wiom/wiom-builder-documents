# Doctrine decisions DQ-1 to DQ-9

These questions came out of the 29 Oct 2026 dry runs of comms-solution-design: two rounds each of a CSP Diwali install bonus and a customer Welcome Internet first-recharge reminder. The Unified Attention Framework had no answer for any of them.

**Status: decided by the Design team on 29 Oct 2026, pending ratification by Ashish (UAF owner).** The skills apply these as rules now, and specs cite them as `DQ-n`.
- **New gaps found during a design run:** these go in that spec's §8 Doctrine flags, and the designer reports them to the skill owner. The run itself never edits this file. The skill owner adds them here as new open DQs between runs.
- **If Ashish confirms one:** mark it Ratified here.
- **If he changes one:** update this file and `uaf-rules.md`, then re-check every spec that cites that id.

| ID | Question | Decision | Status |
|---|---|---|---|
| **DQ-1** | Which lifetime class fits a one-shot, time-boxed reminder about a real state ("your Welcome Internet ends in 2 days", a 10-day incentive window)? | **New lifetime class D · Time-boxed notice.** It is sent per eligibility episode and ends when the state ends, the user completes a one-shot action, or the end date passes, whichever comes first. No teaching tone and no quiz. Touches are capped by DQ-9. One-off campaigns with no state behind them also use D, ending on their end date. | Decided, pending ratification |
| **DQ-2** | Does the UAF govern the customer app, and with what mapping? | **Yes.** UAF structure applies to the customer app: one owning surface, lifetime classes, priority bands and the loudness ladder. **The Customer Adoption Doctrine wins on any conflict.** Customer band mapping: **1** active service failure (outage, fault) · **2** imminent loss of service or money · **3** account or payment state (refund, deposit, AutoPay) · **4** promotions and education · **5** low-stakes updates. Customer pushes always make a sound (single default channel), so a push is allowed only for bands 1–3, or when the brief's miss cost is "loses service" or "loses money they have". Rulings cite `DQ-2`; they are no longer labelled DERIVED. | Decided, pending ratification |
| **DQ-3** | Where does a CleverTap in-app modal sit on the loudness ladder? | **Its own level, "in-app interrupt", between 1 and 2a.** Once per user per campaign. Bands 4–5 only, yielding to bands 1–3. Never for tasks or permanent guidance. | Decided, pending ratification |
| **DQ-4** | (a) With no silent channel on CSP, what happens to 2a notices? (b) Should §8a get a campaign / incentive row? | **(a)** No push for 2a items until a silent channel ships. **The silent channel goes on the roadmap** as a build item for the CSP app. A designer can't approve 2b for a 2a item. **(b)** Add a §8a row: *Campaign / incentive*, Level 1, carried by the owning surface plus a bell item and an optional one-time in-app. Once the silent channel exists, one 2a push per campaign is allowed, but only if the brief's miss cost is "misses a gain" or worse. Never 2b. | Decided, pending ratification |
| **DQ-5** | Which surface owns a time-boxed campaign or incentive? | **The module surface that already shows that money or rule.** For CSP install incentives, that's the Earnings drilldown's Installation block. For the customer app, it's the chat message. Add a *Campaign / incentive* row to the UAF §2 table. If no module can carry it, that's a build item, never the bell. | Decided, pending ratification |
| **DQ-6** | When two surfaces live in systems that don't share state (a backend bell item and a CleverTap in-app), is it acceptable that acting on one doesn't clear the other? | **Acceptable only when the bell item is a passive, read-only record and neither surface explains** (the owner does). Otherwise the backend owns eligibility and writes it to the CleverTap profile, so acting removes the user from the segment. | Decided, pending ratification |
| **DQ-7** | Is the v1.5 amendment locked? | **Treat v1.5 as locked.** A1 (carry fee) fires on the first carry-fee debit, and A4 (pickup) fires on the first successful pickup. The B1 and B3 proof moments are removed. **The live dashboard should be updated to v1.5.** | Decided, pending ratification |
| **DQ-8** | Are WhatsApp and SMS part of the one attention system? | **Yes, as delivery bridges like push** (§5c): at most 2a, landing on or pointing to the owning surface, and counted in the DQ-9 touch cap. **They're not used until users give a real opt-in.** Fixing the forced opt-in at login (both apps set `MSG-whatsapp` / `MSG-sms` to true) goes to product and legal. | Decided, pending ratification |
| **DQ-9** | How many times may one communication reach the same user? | **One touch per surface per user per eligibility episode.** A second touch is allowed only if the brief's miss cost is "loses service" or "loses money they have", at least 24 hours after the first, re-checked for eligibility at send time, and justified in the spec. Never more than two. WhatsApp and SMS count as surfaces. | Decided, pending ratification |

## For Ashish

Nine decisions were taken so the skills can run. Each is above with its reasoning. Asks:
1. Ratify or reverse each one.
2. If ratified, fold them into the framework:
   - lifetime class D (§4)
   - the customer mapping (new section)
   - "in-app interrupt" on the ladder (§7)
   - the campaign row in §8a and §2
   - WhatsApp/SMS in §5c
   - the touch cap
3. Update the live dashboard to v1.5.

## Doc drift for the spec owners (FYI, not doctrine)

These are mismatches between the locked docs and `master` code.
- **`BACKEND_SUPPORT_NOTIFICATIONS.md`:**
  - It shows bell deep links as `wallet_graph` and `task_drilldown/...`, but the router only resolves paths like `/wallet` and `/task/install/{id}`.
  - It names `/bell/items` and `bell_unread_count`; the code uses `GET /bell`.
  - Its push contract (`attention_level`, `belief_break`, `POST /push/register`) isn't implemented.
- **Banner Spec:**
  - The code payload is server-composed (`title_display`, `priority_tier`), not `text_key` / `tap_action`.
  - There's no chevron, and dismiss is allowed from the "+N more" sheet.
  - The Home-Banner-States portal says "no stacking, no +N more", contradicting both the spec and the code.
- **`CT_INAPP_PLAN.md` §7** lists reserved `page_name` values that aren't in `CtPageName` and are ignored silently.
- **`docs/features/bell/FEATURE_STATUS.md`** says the bell icon is gated off in prod and staging release builds. The code doesn't gate it, so production users see the bell. Whether the backend serves `GET /bell` in production is unconfirmed.
- **UAF §7 vs §8a:** §7 lists belief-break delivery under Level 2. The v1.4 §8a table sets belief-break inform at 2b (sound and vibration). The skill follows §8a, but §7's example list should be updated.
