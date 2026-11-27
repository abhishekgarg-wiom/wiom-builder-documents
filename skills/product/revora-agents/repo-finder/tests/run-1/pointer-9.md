# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 9 (secondary plan by UPI)
Ask: let public WiFi (captive portal) users extend their secondary plan and pay by UPI (public WiFi).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| wiomnet-core | - | "captive portal", "secondary plan", "public WiFi" match its search words; newer of the wiomnet pair | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| wiomnet-service | - | old copy | "extend" matches its Owns (get and extend plans, plan extension) | medium |
| payments-service | - | downstream | "UPI" matches its search words; in wiomnet-core's Works with | medium |
| wiom-net-backend | - | same flow | Wiom NET plan purchase and activation for secondary users | medium |
| wiom-secondary-signal | - | entry point | older captive portal login website with plan purchase | low |
| wiom-payment | - | other meaning | wiom-net-backend pays through it | low |
| wifidog-service-java | - | downstream | captive portal sessions | low |

## Not in index

- none

## Open question

- none

## Index warnings

- wiomnet-core: replacing wiomnet-service (in progress)
- wiomnet-service: last checked 23 Aug 2026, may be out of date
- wiomnet-service: being replaced by wiomnet-core
- wiom-net-backend: legacy (.NET)
- wiom-secondary-signal: legacy (.NET)
- wiom-payment: legacy (.NET)

Next: return to caller
