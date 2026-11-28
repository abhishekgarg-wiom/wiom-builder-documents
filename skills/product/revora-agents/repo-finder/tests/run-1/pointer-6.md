# Repo pointer

agent: repo-finder 1.0 · index date: 27 Nov 2026
Input: document · excerpt 6 (zone capacity caps)
Ask: raise zone capacity caps so a CSP can take more connections in dense areas (CSP side).

## Main repo

| Repo | Folder | Why | Confidence |
| --- | --- | --- | --- |
| csp-os-yaml | services/csp-capacity-coverage-service | "zone", "capacity caps" match its Owns; code is generated from specs in os/ and yaml-prd/, so the rule change usually starts there | high |

## Other repos to explore

| Repo | Folder | Role | Why | Confidence |
| --- | --- | --- | --- | --- |
| csp-os-yaml | services/csp-demand-allocation-service | downstream | "take more connections" matches allocation; word-index zone row also-look-at | medium |

## Not in index

- none

## Open question

- none

## Index warnings

- csp-os-yaml: being split up; 9 services already moved to their own repos

Next: return to caller
