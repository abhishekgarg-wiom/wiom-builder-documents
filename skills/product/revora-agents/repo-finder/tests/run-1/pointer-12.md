# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 12 (lead decline reason)
Ask: add a new reason code when a CSP declines an install lead in the CSP app (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-os-yaml | services/csp-demand-allocation-service | "declines" matches its Owns (reallocation on decline); code is generated from specs in os/ and yaml-prd/, so the change usually starts there | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-tas-service | other meaning | "lead" in the CSP app is an install booking pushed to the CSP (install task) | medium |
| wiom-csp-app-apr09 | - | entry point | "CSP app" where the CSP declines | high |
| csp-os-yaml | services/csp-gateway-service | entry point | partner app backend the CSP app calls | medium |
| csp-os-yaml | services/shared-libs/csp-event-contracts | downstream | event shape, if the reason travels on a CSP event | low |
| csp-quality-service | - | downstream | in allocation's word-index row; works with allocation | low |
| lead-service | - | other meaning | "lead" can mean a sales lead | low |

## Not in index

- none

## Open question

- Is the decline the allocation acceptance (demand allocation) or declining an install task already assigned (TAS)?

## Index warnings

- lead-service: last checked 20 Aug 2026, may be out of date
- csp-os-yaml: being split up; 9 services already moved to their own repos

Next: return to caller
