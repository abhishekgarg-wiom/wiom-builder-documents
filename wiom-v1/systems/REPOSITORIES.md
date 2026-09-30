# Code and runtime wiring — checked 30 September 2026

Read-only discovery was performed with the current GitHub account. Source-tree access is not evidence of a successful build, deployed revision, runtime authority or access in another person's environment. No production operation was attempted.

## Repository evidence

| Repository | Read-only evidence | Remaining question |
|---|---|---|
| [csp-os-yaml](https://github.com/wiom-tech/csp-os-yaml) | Metadata and root tree readable; main; docs/services/CLAUDE.md present | Which OS/services/revision govern the chosen pilot? |
| [customer-java](https://github.com/wiom-tech/customer-java) | Metadata and root tree readable; main; pom.xml/src present | Relevant service and deployed revision |
| [customer-profile-service](https://github.com/wiom-tech/customer-profile-service) | Metadata and root tree readable; main; pom.xml/src present | Relevance to selected pilot |
| [customer-app-kotlin](https://github.com/wiom-tech/customer-app-kotlin) | Metadata and root tree readable; main; app/settings.gradle.kts present | Current target branch, runbook and deployed build |
| [wiom-csp-app-apr09](https://github.com/wiom-tech/wiom-csp-app-apr09) | Metadata and root tree readable; master; app/settings.gradle.kts present | Is this the governing CSP app? |
| [CspApp](https://github.com/wiom-tech/CspApp) | Metadata and root tree readable; main; app/settings.gradle.kts present | Is this the governing CSP app? |
| [wiom-csp-mobile](https://github.com/wiom-tech/wiom-csp-mobile) | Repository metadata visible; no default branch reported and root tree not readable | Do not treat as usable code or current app |

The older names wiom-csp-app and CustomerApp-KOTLIN did not resolve in wiom-tech for this account. Discovery found the candidates above; names/case alone do not establish equivalence. No need to request blanket GitHub access before identifying the correct pilot repos.

## Environment evidence

- No identified customer/CSP app checkout found in a bounded search of common local project folders; no saved Codex projects were returned. This is not an exhaustive machine inventory.
- Python 3.9.6, Node v24.13.1, Java 21.0.10 and ADB 1.0.41 executed successfully.
- Docker and emulator commands were not on PATH; that does not establish whether installed elsewhere. No target device/app/test account was verified.
- Wiom Analytics and Metabase tools are not exposed in this session. [Analytics prerequisites](../../analytics/README.md) identify the expected semantic layer and Metabase DB 113. No live business query was run.

## Connect only what the pilot needs

The agent records relevant local roots, commits, instructions, contract/event locations and actual executed commands. Deployed revision/configuration are recorded separately. Code discovery will establish current IA and adjacent flows; it does not require new workflow narratives.

Specific requests and closure evidence live in [PILOT_READINESS.md](../PILOT_READINESS.md), W01–W05. Access uses the team's existing secure route; never commit credentials, test-account passwords or production personal data.
