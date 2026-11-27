# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: which code to look at when customers who paid a renewal stay without internet for hours (customer and CSP sides).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-customer-access-service | - | "no internet after paying" matches customer access (CAEO), the recharge flow step that decides access after payment | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-crv-service | upstream | recharge flow step: customer-paid recharge confirmed (CRV) | medium |
| csp-bridge-service | - | upstream | recharge flow step: carries renewal payments to CRV | medium |
| wiom-payment | - | upstream | "renewal payment" word-index row; renewals are paid here, not payments-service | medium |
| customer-java | - | upstream | "renewal" word-index row; recharge flow step after payment | medium |
| csp-os-yaml | services/csp-rv-service | same flow | recharge flow step: CSP side validates (RV) | medium |
| csp-os-yaml | services/csp-connection-lifecycle-service | downstream | recharge flow step: connection state (activation) | medium |
| csp-os-yaml | services/csp-recharge-automation-service | other meaning | "renewal" may mean renewal on the ISP portal by robot | low |
| csp-os-yaml | services/csp-tas-service | other meaning | "recharge" may mean ES recharge task or supply recharge task | low |

## Not in index

- none

## Open question

- Which renewal is meant: a Wiom app renewal confirmed through CRV, or a CSP whose customers are renewed on an ISP portal (H8, Elxire, Jaze)?

## Index warnings

- wiom-payment: legacy (.NET); a Java rewrite exists but is not live
- wiom-payment and payments-service: old and new pair with different jobs today (renewals in wiom-payment); not a straight swap
- csp-os-yaml: being split up; code is generated from specs in os/ and yaml-prd/
- flows.md: flows last checked 17 Oct 2026, may be out of date

Next: return to caller
