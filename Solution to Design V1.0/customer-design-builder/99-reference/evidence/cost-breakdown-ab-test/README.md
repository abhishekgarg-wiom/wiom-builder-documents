# cost-breakdown-ab-test — precedent pointer

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).
**Evidence class: OBSERVED (baseline) + HYPOTHESIS (buckets and targets)** — the one folder here with a measured number in it: the 32% relative drop-off / 68% conversion baseline on the Cost Breakdown screen. The A/B/C/D variants and the Book-Later bucket splits are an experiment *design* with target ranges; whether results came back is NOT in the source record.

## What was explored

Four-variant test on the Cost Breakdown screen (₹100 booking fee + ₹300 refundable netbox security), reached from "How It Starts" (maintainer project record + PRD). Two problems attacked: (1) booking-vs-recharge confusion — users assume ₹100+₹300 includes the first recharge; it doesn't; (2) plan visibility before commitment.

- **A — control.** Baseline.
- **B — UI polish only** on Cost Breakdown. Isolates whether pure polish moves conversion.
- **C — plan bottom sheet** before the breakdown ("See Plans" CTA on How It Starts). Tests plan-visibility-before-commitment.
- **D — Book Later + reminder**: secondary CTA → date picker → confirmation → push on the chosen day deep-linking back. Tests timing, not clarity.

**The design's real asset is the bucket frame for D's drop-off** — the 32% drop splits into: A (Book Later + slot picked, ~10–13/100) → A1 (paid by slot date = TRUE recovered conversion, ~4–6) vs A2 (slot, no pay, ~5–7); B (Book Later, no slot = polite exit, ~5–6); C (no engagement = hard drop, ~13–16). Diagnostic reads were pre-registered: A1 >40% of A → timing was the blocker; C >60% → the problem is price/trust/clarity, not timing. **Slot selection alone is not conversion; only A1 is** — and Book Later must never be collapsed into "the" intervention; it is one of four arms.

## Where the artifacts live (as recorded; not re-verified)

- PRD: docs.google.com/document/d/1OuT4hxRaHhx_pM5KjfqiW01LtxEnD5DJg9VK_pzd14Y
- Figma: figma.com/design/8OMg9BTNhVDJxQ5ii10OWj node-id=11060-98659
- Source record: maintainer project memory — `project_booking_flow_baadme`
- No run exports, dashboards, or results files are recorded anywhere this builder can see.

## What it established

- **Measured:** ~32% relative drop-off from the Cost Breakdown screen (68% effective conversion) at design time — the baseline the targets (72–74%) were set against.
- **Designed, not measured:** the A/A1/A2/B/C bucket taxonomy, the per-bucket ranges, the >60% slot-selection and 40–50% A1 targets, and the clarity-vs-readiness isolation logic. All HYPOTHESIS until a results read is sourced.
- **Method precedent** the measurement lane should reuse: define the true-conversion event (A1) before launch; pre-register diagnostic reads; never let an engagement metric (slot picked) stand in for the funnel event.

## What cites it

- `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` — §header sources line (design-stage experiment pointer). No individual PFD row cites it yet; its natural citing homes are PFD-08 (transparency — the ₹100+₹300 ≠ recharge confusion) and the customer-measurement-agent's funnel contracts.

## Verification TODO

- [ ] **Did the test run, and what did the buckets actually read?** Source the results (customer-insight-agent); until then every number except the 32%/68% baseline is a target, not a finding.
- [ ] Confirm the 32% baseline's period and denominator against `wiom-funnel-denominators` before quoting it in any rule.
- [ ] Whether Cost Breakdown, Book Later, or the plan bottom sheet exists in the shipped app today: `[ASSUMPTION — verify via customer-code-truth-agent]`.
- [ ] If results exist, A1-definition and bucket taxonomy should be written into the measurement lane's funnel contract and cited from there.

## Sitting record

*(empty — no sitting has reviewed this file)*
