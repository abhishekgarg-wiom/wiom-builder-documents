# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: where the device swap confirmation flow is, which is slow for technicians in the field (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-asset-custody-service | - | "device swap" confirm: swap owner in Owns; device swap flow step | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-support-resolution-service | same flow | swap flow step; "device swap" also in its Owns | medium |
| Technician-App | - | entry point | "technicians in the field": technician app does netbox swap | high |
| csp-os-yaml | services/csp-tas-service | same flow | swap flow step after custody | medium |
| csp-os-yaml | services/csp-gateway-service | entry point | swap flow step: partner apps reach services through it | medium |
| wiom-csp-app-apr09 | - | entry point | swap flow starts in the CSP app | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- flows.md: last checked 17 Oct 2026, may be out of date
- Technician-App: last checked 20 Aug 2026, may be out of date

Next: return to caller
