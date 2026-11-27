# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 4 (waive deposit late fee)
Ask: let ops waive the late fee on a customer's security deposit from the hub (customer side, staff tools).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-profile-service | - | "late fee", "waive", customer "security deposit" match its Owns and word-index row | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| wiom-hub | - | entry point | "hub" is the staff admin website | high |
| internal-user-service | - | entry point | gateway that routes admin calls, and staff roles and permissions | medium |
| customer-java | - | same flow | owns customer security deposits; word-index SD row | medium |
| polygon | - | upstream | holds security deposit settings per area | low |
| csp-os-yaml | services/csp-payment-settlement-service | other meaning | "security deposit" can mean CSP deposit; input says customer | low |

## Not in index

- none

## Open question

- none

## Index warnings

- customer-profile-service: last checked 23 Aug 2026, may be out of date

Next: return to caller
