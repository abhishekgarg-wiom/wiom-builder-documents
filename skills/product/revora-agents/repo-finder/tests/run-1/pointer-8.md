# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 8 (success measure)
Ask: track booking-to-install conversion by city weekly on a dashboard (data, customer and CSP sides).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| dbt-transformations | - | "success measure", "conversion", "dashboard" match its Owns (metric, funnel, dashboard) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| booking-service-java | - | upstream | "booking" start of the booking-to-install flow; source data | medium |
| csp-os-yaml | services/csp-tas-service | upstream | booking-to-install flow step: install task completion | medium |
| csp-os-yaml | services/csp-connection-lifecycle-service | upstream | booking-to-install flow step: activation | medium |
| customer-internet-service | - | new copy | new booking journey replacing booking-service-java | medium |
| polygon | - | upstream | service area shapes (possible source of "city") | low |

## Not in index

- none

## Open question

- none

## Index warnings

- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)
- csp-os-yaml: being split up; 9 services already moved to their own repos

Next: return to caller
