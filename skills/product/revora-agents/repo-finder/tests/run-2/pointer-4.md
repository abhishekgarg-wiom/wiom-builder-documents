# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · input 4 excerpt
Ask: let ops waive the late fee on a customer's security deposit from the hub (staff tools, customer side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| customer-profile-service | - | "late fee", "waive", customer "security deposit" match Owns | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| wiom-hub | - | entry point | "hub": staff admin website where ops would waive | high |
| internal-user-service | - | entry point | staff tools go through the admin gateway; staff roles and permissions | medium |
| customer-java | - | same flow | customer "security deposit" also listed in its Owns | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- customer-profile-service: last checked 23 Aug 2026, may be out of date

Next: return to caller
