# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 15 (mobile recharge history)
Ask: show the customer's mobile recharge history, from customer-addons, on a new app screen (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-app-kotlin | - | "customer-addons" has no repo; gaps.md says it is called from customer-app-kotlin; "screen in the app" | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| customer-app-ios | - | same flow | iPhone copy of the Android app's journeys | medium |
| customer-gateway-service | - | entry point | customer app's route to backend services | low |
| wiom-payment | - | other meaning | "recharge" can mean the home internet recharge payment | low |

## Not in index

- customer-addons (mobile recharge history): called from customer-app-kotlin

## Open question

- none

## Index warnings

- wiom-payment: legacy (.NET); a Java rewrite exists but is not live

Next: return to caller
