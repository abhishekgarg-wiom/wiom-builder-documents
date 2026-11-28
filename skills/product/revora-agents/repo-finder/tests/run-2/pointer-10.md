# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 10 excerpt
Ask: send customers their login OTP on WhatsApp instead of SMS (customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-management-service | - | customer "login OTP" matches Owns (OTP login) | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| message-orchestrator-service | - | downstream | "WhatsApp", "SMS" match Search words | high |
| user-registry-java | - | old copy | customer "OTP" also in its Owns; accounts still moving from the old system | medium |
| customer-gateway-service | - | entry point | customer login hand-off goes through the customer gateway | medium |
| user-registry | - | old copy | older customer OTP login | low |

## Not in index

- none

## Open question

- Which customer login path should change: the new customer-management-service, or the older user-registry-java and user-registry still used for accounts not yet moved?

## Index warnings

- user-registry-java: replacing user-registry (in progress)
- user-registry: legacy (.NET), being replaced by user-registry-java; last checked 23 Aug 2026, may be out of date

Next: return to caller
