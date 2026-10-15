# evidence/ — precedent pointers, not runs

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).

## The citation rule (carried from the CSP precedent)

Evidence folders exist because rules cite them. A doctrine row that claims a fact must point at the evidence that backs it; an experiment nothing cites is working files, not evidence, and does not belong here. This is the CSP builder's rule, carried over verbatim in spirit: the CSP system's `evidence/renewal-success-share/` (CSP builder @ bbca195) keeps the actual run files **because 53 doctrine rules cite them** — the citations are what make those files evidence rather than scrollback.

The converse binds too: a folder here that no rule cites is on notice. Either a rule comes to cite it, or it gets demoted back to working files (see `multi-account-identity-gap/`, the one folder currently in that state).

## What these five folders are — and are not

These five are **PRECEDENT POINTERS, not runs** (`_build/DECISIONS.md` decision 4). Unlike the CSP's renewal-success-share, the artifacts do NOT live in these folders: Rukmum's experiments pre-date this builder and their files live where they were made — HTML prototypes in the maintainer's `Downloads/` and `Documents/`, shared claude.ai artifacts, Google Docs/Figma, project-memory records. Copying them in would fork them from their live homes. Each folder therefore holds exactly one README recording:

1. **What was explored** — honest about DESIGN-STAGE vs tested.
2. **Where the artifacts live** — maintainer's-machine paths and artifact links, as recorded; existence not re-verified here.
3. **What it established** — findings labelled as hypotheses vs measured results. Only the cost-breakdown A/B/C/D carries a measured baseline; the rest are design explorations.
4. **Evidence class** — OBSERVED / DESIGN-EXPLORATION / HYPOTHESIS.
5. **What cites it** — the draft doctrines, by section/row.
6. **Verification TODO** — what must be checked before any citing row can lock.

## The five folders

| Folder | One line | Evidence class | Cited by (today) |
|---|---|---|---|
| `payment-psychology/` | Price-reveal timing, total-for-duration, two-price discipline, deposit-as-custody — four screen-exploration projects | DESIGN-EXPLORATION | `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` PFD-09/-12/-14 + §Deposit class; `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md` RBD-08/-09/-10; `skills/wiom-customer-ux/recharge-belief-model.md` RB-04 + §design-consequence rows |
| `recharge-calendar-iterations/` | 11-version home day-range calendar — days as the standing visible unit | DESIGN-EXPLORATION | `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md` RBD-12; `skills/wiom-customer-ux/recharge-belief-model.md` RB-20 |
| `cost-breakdown-ab-test/` | A/B/C/D on the Cost Breakdown screen; 32% drop-off baseline + the Book-Later bucket frame | OBSERVED (baseline) + HYPOTHESIS (buckets/targets) | `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` sources line (§header) |
| `first-recharge-experiment/` | L1 + L2 reframes of the booking fee as the first recharge | HYPOTHESIS / DESIGN-EXPLORATION | `doctrines/Payment_Flows_Doctrine_v0.1_DRAFT.md` §Booking-token class + §4 Q3 + sources line |
| `multi-account-identity-gap/` | Recharge-one-account-check-another; the identity-model gap behind "recharge not reflecting" CC calls | OBSERVED (qualitative, unquantified) | **No doctrine rule yet** — structural mentions only (`MANIFEST.md` §evidence, `_build/DECISIONS.md` decision 4) |

## Honesty discipline for anything written here

- No README states what the customer app does today unless it cites the CSP inventory's code-verified customer profiles ("[per CSP inventory @ bbca195]"); everything else about shipped behavior is `[ASSUMPTION — verify via customer-code-truth-agent]` (`_build/DECISIONS.md` convention 4).
- Maintainer project-memory records are point-in-time, maintainer-attested observations — they establish what was *designed and decided*, never what *shipped* or what *converted*.
- Prices, figures, and dates in these READMEs are quoted from the source records; several were explicitly placeholders there and are marked as such.

## Adding a sixth folder

Only when a rule needs it: write the citing row first (DRAFT), then the folder README that the row points at, in the same change. Never seed a folder "for later."

## Sitting record

*(empty — no sitting has reviewed this file)*
