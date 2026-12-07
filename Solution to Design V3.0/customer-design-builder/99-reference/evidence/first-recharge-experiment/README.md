# first-recharge-experiment — precedent pointer

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).
**Evidence class: HYPOTHESIS / DESIGN-EXPLORATION** — two experiment designs (PRD + copy specs + an offline demo APK), no launch or results in the source records. The founding diagnosis — the ₹100 booking fee reads as arbitrary friction because its *why* is unexplained — is maintainer-attested, not measured.

## What was explored

Reframe the booking commitment as the customer's **first recharge**: the customer pays for something they already understand (their net plan) and that same payment confirms the booking. Two sibling experiments, split by segment to isolate variables:

- **Experiment 1 — L1 "Ready Users"** (high intent, price-insensitive; isolates the *clarity* variable). Copy-level only, no new screens: refund tag "अगर नेट नहीं लगा, तो पूरे पैसे वापस" on the start screen; recharge-selection header "अपना पहला रिचार्ज चुनें — यही आपकी बुकिंग है"; chat confirmation of the recharge; post-booking comms via Wiom Hub. Refund frame: Wiom-fault → full refund; customer cancels >₹100 → refundable (full vs amount−100 **TO CONFIRM**); ≤₹100 → non-refundable (₹100 = booking floor).
- **PRD refinement (16 Jun 2026), two arms, BOTH zero upfront fee:** Exp 1 "See the plan, pay at setup" (plan+price at location-confirm; booking to CSP on slot confirm; full amount at setup) vs Exp 2 "Recharge to confirm" (no plans shown; booking confirmed only by first recharge after slot confirm; deposit at setup). The "confirmed booking" event **differs per arm** (slot-confirm vs first-recharge) and must be labelled per-arm in dashboards.
- **Experiment 2 — L2 "Locked Users"** (money-conscious; clarity alone may not unlock them). Same reframe PLUS a transparent special offer: new CTA on "net lag sakta hai" → offer modal → plan-selection replaced by an offer screen (pay to confirm). Exact offer contents were still open.

## Where the artifacts live (as recorded; not re-verified)

- L1 doc: docs.google.com/document/d/1mYJYmVQH9sfg-JPvlAWjS5WKTua0F9qSDGs8HcGhDkk
- PRD: `PRD_First_Recharge_as_Booking_Commitment.md` + `.docx` — NOT in the repo and no longer found on the maintainer's machine (local only, unavailable); the experiment's content survives in this README and the inventory entry. Recovering the PRD is an open TODO.
- Demo: frontend-only `app-demo-debug.apk` (`demo` flavor, Variant F) — walks the flow offline
- Source records: maintainer project memory — `project_first_recharge_as_booking_fee`, `project_first_recharge_l2_offer_variant`

## What it established (hypotheses)

- An unexplained fee reads as arbitrary friction; attaching the payment to a thing the customer already wants (the plan) is the candidate fix — the PFD-08 transparency finding in experimental form.
- Segment split as method: L1 isolates clarity, L2 adds visible value — a lever-isolation precedent for future money-ask experiments.
- The acquisition event is contestable: booking-fee-paid vs slot-confirmed vs first-recharge-done. The PRD's per-arm event labelling is the precedent the measurement lane should hold onto.
- Shipped-flow facts stated around this experiment come only from [per CSP inventory @ bbca195] (`customer-acquisition-booking` ↻: refundable ₹100 `booking_deposit`; true terminal = server-side `lead_allocated`, not payment). Everything else about today's flow: `[ASSUMPTION — verify via customer-code-truth-agent]`.

## What cites it

- `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` — §3 Booking-token class ("the first-recharge-as-booking experiments … reframe the token as the first recharge precisely because an unexplained fee reads as arbitrary friction — a PFD-08 finding, DESIGN-STAGE"); §4 Q3 (refund-timeline communication — the "TO CONFIRM" refund math lives here); §header sources line.

## Verification TODO

- [ ] Did either arm launch? Source run status + results (customer-insight-agent). Until then the reframe is untested.
- [ ] Refund math >₹100 (full vs amount−100) — product confirmation; PFD §4 Q3 is blocked on it.
- [ ] Does the ₹300 netbox security still apply under the reframe, or fold out? (open in both records; intersects `evidence/payment-psychology/` TODO on ₹300-vs-₹250.)
- [ ] Minimum recharge as effective booking floor — product.
- [ ] L2 offer contents/eligibility/expiry — product; then the offer surface routes through payment-flows + recharge-understanding checkpoints.

## Sitting record

*(empty — no sitting has reviewed this file)*
