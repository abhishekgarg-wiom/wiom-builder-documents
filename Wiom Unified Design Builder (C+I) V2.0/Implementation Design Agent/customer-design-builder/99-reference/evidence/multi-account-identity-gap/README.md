# multi-account-identity-gap — precedent pointer

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).
**Evidence class: OBSERVED (qualitative, unquantified)** — a real customer-care pattern, maintainer-attested from CC exposure; no call-share, account-count, or ticket-tag data exists in the source record. Not a design exploration: no screens were made.

## What was explored

A problem definition, not a solution. One person holds 2+ Wiom accounts across phone numbers/devices; they recharge Account A, open the app on the phone carrying Account B, see the old balance, and call CC: "पैसा कटा, recharge नहीं दिख रहा." The recharge landed correctly — on the account they are not looking at.

**Root framing (the part rules should cite):** the system's identity model is 1 phone number = 1 account = 1 customer; the customer's mental model is "I am one person, I have Wiom at home." The gap surfaces at CC — an identity-architecture signal, not a CC-ticket problem. Suspected contributors (all unverified): UPI/shortlink recharge abstracting away which number got credit; dual SIM / SIM swap / shared family phones; recharges done by shopkeepers, relatives, agents; duplicate accounts after SIM change or reinstall. Same root cause plausibly drives duplicate accounts, broken tenure/loyalty, referral leakage, wrong segmentation.

Solution layers were sketched in the record only as bands — band-aid (CC lookup, post-recharge SMS with account ID), mid (self-serve "find my recharge", account linking), deep (Customer → N Connections identity model) — with the explicit instruction to answer three questions before any solutioning (see TODO).

## Where the artifacts live

- Source record: maintainer project memory — `project_multi_account_recharge_confusion`. That record IS the artifact; no prototypes, PRDs, or data files exist.

## What it established

- OBSERVED: the misattribution call pattern exists at CC (qualitative).
- HYPOTHESIS: everything else — the contributor list, the downstream-damage list, the share of "recharge not reflecting" calls this explains.
- For this builder, it is the standing counter-example to naive payment-confirmation design: a "recharge successful" surface that does not bind the success to a *named account identity* can be perfectly honest and still produce a failure belief on the customer's other phone — the belief-side shadow of PFD-13's payment-state honesty.

## What cites it

**Cited by:** the workflow inventory's `multi-account-recharge` entry (its Spec home and the identity-model gap in `plan-vs-payment-projection` gap (e)) — a map citation, not yet a doctrine rule. Structural mentions: `MANIFEST.md` §evidence and `_build/DECISIONS.md` decision 4. Under the citation rule in `evidence/README.md`, this is the weakest pointer here and is on notice: either a citing row lands or this demotes to working files. Candidate citing homes, in order of fit:

- `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` — a future row on confirmation identity-binding (which account a SUCCESS belongs to), adjacent to PFD-13.
- `doctrines/Belief_Stabilization_Doctrine_v0.1_DRAFT.md` — chat recharge-confirmation states: the confirmation must be narratable across devices.
- customer-measurement-agent — "recharge not reflecting" as a tagged query class in any funnel/VoC contract.

## Verification TODO

- [ ] The record's own three gating questions, in order: (1) what % of "recharge not reflecting" calls are misattribution vs actual failures; (2) how many customers hold multi-accounts; (3) is multi-account intentional (shop+home) or accidental — customer-insight-agent, CC tags + account data.
- [ ] Whether the shipped recharge-success surface or SMS names the credited account/number today: `[ASSUMPTION — verify via customer-code-truth-agent]`.
- [ ] Write the citing row (payment-flows or belief-stabilization, above) or demote this folder — decide at the first sitting that reviews the Payment Flows doctrine.

## Sitting record

*(empty — no sitting has reviewed this file)*
