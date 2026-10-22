# payment-psychology — precedent pointer

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).
**Evidence class: DESIGN-EXPLORATION** — screen explorations with decisions locked with the maintainer only; nothing here was A/B tested or verified against shipped code.

## What was explored

Four linked projects on how money is shown to a customer before and at the ask (Jul 2026, maintainer project records):

1. **"रिचार्ज समझें" page** — teach the day/week/month paradigm BEFORE any price renders; price reveals only on interaction (tap-card / 1→30 days slider / reveal-all button — 3 designs on one page). Price framing decided as **total for the chosen duration**, chosen over per-day and over both. Driver: any number visible on load is instantly compared to the old ₹500/month anchor (PAYG-migration context). Prices in the prototype (₹29/₹179/₹349/₹649) were explicit placeholders.
2. **"14 दिन नेट मुफ़्त" welcome-offer screen** — the ₹250-deposit Figma screen (CM Story 1, node 2256:25832) reframed as a gift; 6 variations (Gift / Pass / Fourteen Days / Zero Bill / Gift-Itemised / Promise), maintainer picked A then A×D. Established the show-don't-claim move: a ledger that **rolls to ₹0** proves free instead of asserting it.
3. **Two-price booking screen** (₹250 full vs ₹25 advance, Figma node 2524-28722) — bottom sheet rebuilt as a full screen; 6 variations → timeline V4 → 4A → treatment B final. Decisions recorded: a highlighted option earns its highlight through a stated benefit ("without it, highlighting the bigger number is a naked upsell"); the recommendation tag is pinned to the option, not the selection state; **one filled element per screen — the CTA**; a persistent binder line ("दोनों तरीकों में सिक्योरिटी कुल ₹250") so a split never reads as a second charge; pink = action, green = benefit; keep text density low.
4. **₹300 नेट-बॉक्स ज़मानत screen** (Figma node 493:17547) — 10 versions; the load-bearing diagnosis: the refundability of the deposit was the smallest, palest element on the original screen. Deposit framed as **custody, not expenditure** (round-trip ledger, vault, boomerang). The ₹300-vs-₹250 conflict across these projects was left OPEN by the maintainer.

## Where the artifacts live (maintainer's-machine paths, as recorded; not re-verified)

- `./recharge-understanding-page.html` (in this folder) (3 designs, one page)
- `./free-14-days-offer.html` (in this folder) (recorded on a prior Windows machine as `C:\Users\Rukmam Vataslya\Downloads\...`)
- `./booking-two-price-options.html` (in this folder), `booking-timeline-v4.html`, `booking-timeline-4a.html` (canonical B build), `booking-timeline-4a-offer.html`
- `./booking-300-deposit-all-10.html` (in this folder) (canonical merge; supersedes `booking-300-deposit-screen.html` + `-v5-v10.html`)
- Source records: maintainer project memory — `project_recharge_understanding_page`, `project_14_day_free_offer_screen`, `project_two_price_booking_screen`, `project_300_deposit_booking_screen`

## What it established (all hypotheses, locked with the maintainer at design stage)

- Hide price until interaction on paradigm-teaching surfaces; paradigm hero first.
- Total-for-duration price framing, never per-day-led.
- The ₹500/month anchor is live; no rupee figure near plan education before the day-paradigm lands.
- Two-price discipline: benefit-earned highlight, option-pinned tag, one filled element, binder line.
- Deposit = custody: refund truth travels with the amount, shown (roll-to-zero) not claimed.
- None of this is a measured result. No comprehension, conversion, or call-volume data exists in these records.

## What cites it

- `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` — PFD-09 (price hidden till interaction), PFD-12 (₹500 anchor rule), PFD-14 (two-price discipline), §3 Deposit class, §header sources line.
- `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md` — RBD-08 (days are the unit), RBD-09 (anchor avoidance), RBD-10 (total-for-duration).
- `skills/wiom-customer-ux/recharge-belief-model.md` — RB-04 and the §design-consequence rows ("distilled from the maintainer's payment-psychology explorations").

## Verification TODO

- [ ] Resolve ₹300 vs ₹250 vs ₹25+₹225: same money or different screens telling one customer two stories? (maintainer's open Q1, 2026-07-17) — product owner, then customer-code-truth-agent.
- [ ] Is the ₹300 refund unconditional? A clause would make the roll-to-zero ledger a lie. `[ASSUMPTION — verify via customer-code-truth-agent]` + product.
- [ ] What the shipped plan/deposit screens render today: `[ASSUMPTION — verify via customer-code-truth-agent]`; only `install-security-fee-payment` ↻ facts are code-backed [per CSP inventory @ bbca195].
- [ ] CTA token conflict recorded in the 14-day project (Figma `#FF66C9` dark-label vs DS `#D9008D` white) — customer-ds-steward-agent → DS owner.
- [ ] Any citing row that wants to lock needs behavioural comprehension data (customer-measurement-agent), not just these explorations.

## Sitting record

*(empty — no sitting has reviewed this file)*
