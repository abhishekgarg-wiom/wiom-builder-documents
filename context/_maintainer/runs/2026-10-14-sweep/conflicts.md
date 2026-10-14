# Sweep conflicts (2026-10-14)

Authors list, never decide. Owner questions are written in the SKILL.md owner-question format before sending.

## service-task-to-resolution (258659a)
- SV1. An unknown Kapture title: Support Resolution OS either redirects the service task or refuses it, by a
  shadow-mode switch with no config fallback and no written value (the Java field defaults to false, which means
  refuse). Under D6 (code default = fallback, else the source literal) and D7 (the code default's path is main),
  refusal is the main path; the folder now makes redirect the main path. Orchestrator: settled by D6/D7; apply in the
  service revise (changes step 2, 02-lifecycles, ISS-SERVICE-26). Not blocking.
- SV2. recharge-to-isp-renewal's rows for AWS_SCHEDULER_ENABLED and RECHARGE_EXPIRED should name this folder back
  (recharge author).

## recharge-to-isp-renewal (0986563)
- RC1. The CSP's per-month credit under the dominance pilot was named with the banned "prepaid"; the author renamed
  the record "Dominance month credit" (code: `dominance_recharge`). No ruling covers it. Owner question.
- RC2. "Verification list" and "ISP renewal confirmed" are defined in both recharge and address-to-install. By the
  hand-off direction address-to-install would be home, but OQ-R1/OQ-R2 give the proof review to recharge.
  Recommendation: recharge is home; address-to-install links. Not blocking (review lines only).

## netbox-recovery (472bb3f)
- NB1. Exit OS's forced closure needs an offboarding cap with no code default, so with none set an exit stays in
  offboarding. Under D6/D7 that is the main path as written. Settled by the rulings; confirm in the netbox revise.

## booking-fee-to-address and address-to-install (a3b51e6)
- BP1. Wiom Hub's per-bill plan refund (the Wiom CX team can refund a plan, including a booking payment that
  carries the first plan): each folder's row points at the other, so neither is the home. (a) recharge is home,
  under the 2026-10-09 Refunds ruling ("refunds by what is refunded": plan refunds belong to recharge);
  (b) booking-fee-to-address is home, by the upstream rule (D8). Recommendation (a). Owner question.
- Orchestrator fixed: recharge's verification tracks row no longer says address-to-install names the dominance pilot.

## Owner questions to send
1. RC1: the name "Dominance month credit".
2. BP1: home of the per-bill plan refund row.
(SV1 and NB1 are settled by D6/D7 and land in the netbox and service revise; RC2 settled as recommended.)

## Owner rulings, 2026-10-14
| Id | Ruling | Applied in |
|---|---|---|
| RC1 | Not "Dominance month credit": dominance is a temporary programme. Confirmed in code: the install pays one Installation ISP Renewal Payout at the dominance plan's rate (₹750 for 90 days, ₹1,000 for 120); each further month (months 2 onwards) is recorded as one ISP renewal for the bonus of the cycle it falls in. Name: **Advance-month ISP renewal** | Operational Terminology v0.7 (§5.4 row, §8 deprecated); recharge-to-isp-renewal |
| BP1 | Recommendation accepted: recharge is home of the per-bill plan refund row | both terminology files; RULINGS.md SW-BP1 |
