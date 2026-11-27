# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: question · question
Ask: where is the device swap flow whose confirmation is slow for technicians in the field (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-asset-custody-service | - | "device swap" matches its search words and the word-index swap row; step in device swap flow | medium |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-support-resolution-service | upstream | device swap flow step; its Owns also lists device swap | medium |
| csp-os-yaml | services/csp-tas-service | downstream | device swap flow step (task) | medium |
| Technician-App | - | entry point | "technicians in the field" use this app for netbox swap | high |
| wiom-csp-app-apr09 | - | entry point | device swap flow starts in the CSP app | medium |
| csp-os-yaml | services/csp-gateway-service | entry point | device swap flow step; partner apps reach services through it | medium |

## Not in index

- none

## Open question

- Which confirmation step is slow: the swap approval in support resolution, the custody update, or the task close in TAS?

## Index warnings

- Technician-App: last checked 20 Aug 2026, may be out of date
- csp-os-yaml: being split up; code is generated from specs in os/ and yaml-prd/
- flows.md: flows last checked 17 Oct 2026, may be out of date

Next: return to caller
