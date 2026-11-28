# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 14 (support bot plan expiry)
Ask: let the customer support chat bot answer when a customer's plan expires (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| wiom-user-agent | - | "support chat bot" matches its search words (support bot, customer chat agent) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| customer-java | - | upstream | "plan" matches its search words (customer account, plan) | medium |
| message-orchestrator-service | - | same flow | word-index support bot also-look-at; chat suggestions | medium |
| msg-intent-classifier | - | upstream | reads the customer's chat message intent | medium |
| customer-app-kotlin | - | entry point | owns support chat in the app | medium |
| csp-os-yaml | services/csp-crv-service | other meaning | "plan expiry" in its search words (CSP side) | low |
| csp-os-yaml | services/csp-rv-service | other meaning | expiry sweep, plan catalog (CSP side) | low |
| partner-slot | - | other meaning | owns plan expiry for network users | low |

## Not in index

- customer-user-chat: support chat service, called from customer-app-kotlin

## Open question

- Which plan expiry should the bot read: the customer's home plan, the CSP-side expiry, or a network user's plan?

## Index warnings

- wiom-user-agent: early build (Release 1 in progress)
- partner-slot: last checked 20 Aug 2026, may be out of date
- csp-os-yaml: being split up; 9 services already moved to their own repos

Next: return to caller
