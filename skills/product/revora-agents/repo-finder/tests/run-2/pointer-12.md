# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 12 excerpt
Ask: add a new reason code when a CSP declines an install lead in the CSP app (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-os-yaml | services/csp-demand-allocation-service | "declines": acceptance and reallocation on decline in Owns | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-tas-service | same flow | "lead" in the CSP app means an install booking pushed to the CSP | medium |
| wiom-csp-app-apr09 | - | entry point | "CSP app" where the CSP declines | high |
| csp-os-yaml | services/csp-gateway-service | entry point | CSP app calls go through the CSP gateway | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- csp-os-yaml: code is generated from the specs in os/ and yaml-prd/; a rule change usually starts in the spec

Next: return to caller
