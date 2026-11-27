# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 3 (reschedule install slot)
Ask: let customers reschedule their install slot from the customer app, up to 2 hours before the slot (customer side, crosses to CSP).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| booking-service-java | - | "install slot" matches its Owns (install scheduling, slot); still the live booking path | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| partner-slot | - | upstream | "slot" and "slot availability" match its search words | medium |
| csp-os-yaml | services/csp-tas-service | downstream | booking-to-install flow step: install task holds slots and technician | medium |
| customer-app-kotlin | - | entry point | "customer app" where the customer reschedules | high |
| customer-internet-service | - | new copy | new booking journey replacing booking-service-java | medium |
| customer-gateway-service | - | entry point | customer app's route to backend services | medium |
| customer-app-ios | - | entry point | iPhone copy of the Android app's journeys | medium |
| installation | - | downstream | booking-to-install flow: old task system is still told | low |

## Not in index

- none

## Open question

- none

## Index warnings

- booking-service-java: customer-internet-service is being built to replace it
- customer-internet-service: replacing booking-service-java (in progress)
- partner-slot: last checked 20 Aug 2026, may be out of date
- installation: last checked 20 Aug 2026, may be out of date
- installation: legacy (.NET); install tasks now run in csp-os-yaml/csp-tas-service

Next: return to caller
