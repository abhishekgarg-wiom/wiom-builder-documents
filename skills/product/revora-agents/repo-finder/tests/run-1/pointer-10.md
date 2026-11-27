# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 10 (login OTP on WhatsApp)
Ask: let customers get their login OTP on WhatsApp instead of SMS (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-management-service | - | "customer login", "OTP" match its search words and the word-index customer login row | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| message-orchestrator-service | - | downstream | "WhatsApp", "SMS" match its search words | high |
| user-registry-java | - | same flow | "login", "OTP" match its search words; works with message-orchestrator-service | medium |
| user-registry | - | old copy | older login with OTP | medium |
| customer-gateway-service | - | entry point | login hand-off for the customer app | medium |
| customer-app-kotlin | - | entry point | customer sees the OTP choice in the app | low |
| customer-app-ios | - | entry point | iPhone copy of the app | low |
| csp-os-yaml | services/csp-gateway-service | other meaning | "login, OTP" can mean CSP login; input says customers | low |
| wiomnet-core | - | other meaning | "login, OTP" can mean captive portal login; input says customers | low |

## Not in index

- none

## Open question

- Do customers log in through customer-management-service yet, or still through user-registry-java while accounts move one at a time?

## Index warnings

- user-registry: last checked 23 Aug 2026, may be out of date
- user-registry: legacy (.NET), being replaced by user-registry-java
- user-registry-java: replacing user-registry (in progress)
- wiomnet-core: replacing wiomnet-service (in progress)

Next: return to caller
