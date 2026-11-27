# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 14 excerpt
Ask: let the customer support chat bot answer when a plan expires (customer side, support).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| wiom-user-agent | - | "support chat bot" matches Search words (support bot, AI agent) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| customer-java | - | upstream | "plan": customer account and plans the bot would read | medium |
| message-orchestrator-service | - | same flow | chat suggestions; in wiom-user-agent Works with | medium |
| msg-intent-classifier | - | upstream | chat message intent | medium |
| csp-os-yaml | services/csp-crv-service | other meaning | "plan expiry" on the CSP side | low |

## Not in index

- customer-user-chat (support chat), seen from customer-app-kotlin

## Open question

- none

## Index warnings

- wiom-user-agent: early build (Release 1 in progress)

Next: return to caller
