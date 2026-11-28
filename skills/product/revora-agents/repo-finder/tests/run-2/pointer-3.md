# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 3 excerpt
Ask: let customers reschedule their install slot from the customer app up to 2 hours before it (customer side, touches CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| booking-service-java | - | "install slot", "reschedule": Owns install scheduling, slot and address; booking-to-install flow slot step | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| partner-slot | - | same flow | "slot": install slot setup and availability | medium |
| customer-app-kotlin | - | entry point | "customer app" where customers reschedule | high |
| csp-os-yaml | services/csp-tas-service | downstream | booking-to-install flow: install task holds slots and technician | medium |
| customer-internet-service | - | new copy | new booking journey being built to replace booking-service-java | medium |
| customer-app-ios | - | entry point | "customer app": iPhone copy of the Android journeys | medium |
| customer-gateway-service | - | entry point | customer app calls go through the customer gateway | low |

## Not in index

- none

## Open question

- none

## Index warnings

- flows.md: last checked 17 Oct 2026, may be out of date
- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)
- partner-slot: last checked 20 Aug 2026, may be out of date

Next: return to caller
