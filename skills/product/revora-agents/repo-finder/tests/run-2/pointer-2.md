# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: which code to look at when customers who paid a renewal stay without internet for hours (customer and CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-customer-access-service | - | recharge flow end state: whether the connection should have access (CAEO); failing step not named | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-crv-service | same flow | recharge flow step: customer-paid recharge confirmed | medium |
| csp-bridge-service | - | same flow | recharge flow step: carries renewal payments to CRV | medium |
| customer-java | - | same flow | recharge flow step: renewal on the customer account | medium |
| wiom-payment | - | same flow | recharge flow step: renewal payment is taken here | medium |
| csp-os-yaml | services/csp-rv-service | same flow | recharge flow step: CSP side recharge validation | medium |
| csp-os-yaml | services/csp-connection-lifecycle-service | same flow | recharge flow step: connection state and activation | medium |
| router-outage-detection | - | other meaning | "no internet" could be an outage rather than access after payment | low |

## Not in index

- none

## Open question

- none

## Index warnings

- flows.md: last checked 17 Oct 2026, may be out of date
- wiom-payment: legacy (.NET); a Java rewrite exists but is not live
- router-outage-detection: last checked 23 Aug 2026, may be out of date

Next: return to caller
