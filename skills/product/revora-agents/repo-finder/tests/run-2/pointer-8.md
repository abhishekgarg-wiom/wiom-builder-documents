# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 8 excerpt
Ask: track booking-to-install conversion by city weekly on a dashboard as a success measure (data).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| dbt-transformations | - | "success measure", "conversion", "dashboard" match report and funnel Owns | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| booking-service-java | - | upstream | booking-to-install flow: bookings the report reads | medium |
| csp-os-yaml | services/csp-tas-service | upstream | booking-to-install flow: install task the report reads | medium |
| csp-os-yaml | services/csp-connection-lifecycle-service | upstream | booking-to-install flow: activation the report reads | medium |
| customer-internet-service | - | upstream | new booking journey being built; future booking data | low |

## Not in index

- none

## Open question

- none

## Index warnings

- flows.md: last checked 17 Oct 2026, may be out of date
- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)

Next: return to caller
