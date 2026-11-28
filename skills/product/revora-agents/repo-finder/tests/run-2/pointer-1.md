# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 1 excerpt
Ask: show CSPs a breakdown of their bonus tier and how their payout was worked out, in the CSP app (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-compensation-service | - | "payout", "bonus tier" match Owns (payout per recharge, bonus tiers) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| wiom-csp-app-apr09 | - | entry point | "CSP app" screen where the breakdown would show | high |
| csp-os-yaml | services/csp-gateway-service | entry point | CSP app reaches backend services through the CSP gateway | medium |
| csp-quality-service | - | upstream | "tier": tier bands live here and are in compensation's Works with | medium |
| csp-os-yaml | services/csp-payment-settlement-service | same flow | "payout" also matches payout to bank; word-index Also look at | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- none

Next: return to caller
