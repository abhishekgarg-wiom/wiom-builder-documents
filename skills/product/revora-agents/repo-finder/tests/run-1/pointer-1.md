# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 1 (CSP payout breakdown)
Ask: show CSPs, in the CSP app, a breakdown of their bonus tier and how their payout was worked out (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-compensation-service | - | "CSP payout", "bonus tier" match its search words and Owns (payout per recharge, bonus tiers) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| wiom-csp-app-apr09 | - | entry point | "CSP app" screen where the breakdown is shown; screens come from the server | high |
| csp-os-yaml | services/csp-gateway-service | entry point | partner app backend; pass-through endpoints the CSP app calls | medium |
| csp-quality-service | - | upstream | "tier" also matches its tier bands; listed under CSP payout in word-index; works with compensation | medium |
| csp-os-yaml | services/csp-payment-settlement-service | downstream | word-index "CSP payout" also-look-at (payout to bank, wallet) | medium |
| csp-os-yaml | services/csp-rv-service | upstream | holds payout settings; in compensation's Works with | low |

## Not in index

- none

## Open question

- none

## Index warnings

- csp-os-yaml: being split up; 9 services already moved to their own repos
- csp-os-yaml: code is generated from specs in os/ and yaml-prd/; rule changes usually start there

Next: return to caller
