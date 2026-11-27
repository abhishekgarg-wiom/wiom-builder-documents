# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 11 excerpt
Ask: when an area outage is detected, notify affected customers and open a support ticket for each (router, customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| router-outage-detection | - | "outage detected" matches Owns (spotting outages, sending alerts) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| message-orchestrator-service | - | downstream | "notify customers": customer messages | high |
| ticket-service-java | - | downstream | "support ticket": create tickets | high |
| telemetry-service-java | - | upstream | router pings the outage check reads; word-index Also look at | medium |
| csp-os-yaml | services/csp-support-resolution-service | same flow | service ticket flow: ticket goes on to the CSP complaint step | medium |
| tickets-service-net | - | old copy | older support tickets | low |

## Not in index

- none

## Open question

- none

## Index warnings

- flows.md: last checked 17 Oct 2026, may be out of date
- router-outage-detection: last checked 23 Aug 2026, may be out of date
- ticket-service-java: replacing tickets-service-net
- tickets-service-net: legacy (.NET), being replaced by ticket-service-java; last checked 20 Aug 2026, may be out of date

Next: return to caller
