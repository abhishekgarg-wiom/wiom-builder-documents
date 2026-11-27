# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: why a given CSP was suspended last week (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-enforcement-service | - | "suspended" matches "suspension" in its search words and word-index "CSP suspension" | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-capacity-coverage-service | other meaning | "suspended" can mean zone eligibility | medium |
| csp-os-yaml | services/csp-demand-allocation-service | other meaning | "suspended" can mean exposure band | medium |
| wiom-hub | - | other meaning | TEMP_SUSPENDED is a partner status in the hub | medium |
| csp-os-yaml | services/csp-visibility-service | downstream | "why ... last week" matches audit trail (CSP) | low |
| csp-capability-intervention-svc | - | upstream | in enforcement's Works with; underperforming CSP plans | low |

## Not in index

- none

## Open question

- Which suspension: enforcement action, zone eligibility, allocation exposure band, or the TEMP_SUSPENDED status in the hub?

## Index warnings

- csp-os-yaml: being split up; code is generated from specs in os/ and yaml-prd/

Next: return to caller
