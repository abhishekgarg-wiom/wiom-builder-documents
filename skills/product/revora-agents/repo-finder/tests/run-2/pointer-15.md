# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 15 excerpt
Ask: show the customer's mobile recharge history from customer-addons on a new screen in the customer app (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-app-kotlin | - | "new screen in the app"; calls customer-addons (mobile recharge history) | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| customer-app-ios | - | entry point | "app": iPhone copy of the Android journeys | medium |
| customer-gateway-service | - | entry point | customer app calls go through the customer gateway | low |

## Not in index

- customer-addons (mobile recharge history), seen from customer-app-kotlin

## Open question

- none

## Index warnings

- none

Next: return to caller
