# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 11 (outage alerts and tickets)
Ask: when an outage is detected in an area, notify affected customers and open a support ticket for each (router, customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| router-outage-detection | - | "internet outage", "detected" match its search words and Owns (spotting outages, sending alerts) | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| message-orchestrator-service | - | downstream | "notify customers" matches customer notification | high |
| ticket-service-java | - | downstream | "support ticket" matches its search words; in outage's Works with | high |
| telemetry-service-java | - | upstream | router ping intake; word-index outage also-look-at | medium |
| tickets-service-net | - | old copy | older support tickets | medium |
| csp-os-yaml | services/csp-support-resolution-service | other meaning | "ticket" can mean the CSP-side complaint task; service ticket flow step | medium |
| ivr-service | - | downstream | in outage's Works with (calls to customers) | low |
| wiom-user-agent | - | downstream | in outage's Works with (support agent) | low |

## Not in index

- none

## Open question

- Is "support ticket" only the customer ticket, or should it also start the CSP-side complaint task?

## Index warnings

- router-outage-detection: last checked 23 Aug 2026, may be out of date
- tickets-service-net: last checked 20 Aug 2026, may be out of date
- tickets-service-net: legacy (.NET), being replaced by ticket-service-java
- ticket-service-java: replacing tickets-service-net
- wiom-user-agent: early build (Release 1 in progress)

Next: return to caller
