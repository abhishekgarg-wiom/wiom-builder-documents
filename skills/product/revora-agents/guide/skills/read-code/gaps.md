# Gaps and traps

Index date: 27 Nov 2026. What this index does not cover, and names that mislead.

Contents:
1. Limits of this index
2. Services with no repo in the index
3. Old and new pairs
4. Names that mislead
5. Repos to never name

## 1. Limits of this index

- The org has about 226 repos. This index covers 57. Absence here does not mean a thing does not exist.
- Not indexed and known to exist: a customer OS family (`customer-agentic-platform`, `customers-os`, `customer-os-internal`, plus b2i, recovery, routing and payment services) and parts of the router and telemetry cluster. If the input points there, say "not in index" and name the likely area.
- The index is a snapshot. Each repo entry shows its last-checked date. Treat entries older than 60 days before the index date (before 28 Sep 2026) as "may be out of date" and say so.
- The index does not update itself. When the input names a repo or service that is not here, say so in code facts `## Not checked`; do not guess its owner.

## 2. Services with no repo in the index

Code calls these, but no readable repo was found. If the input leads to one, list the calling repo in code facts `## Repos` and the missing one in `## Not checked`.

| Service | Seen from |
| --- | --- |
| `csp-admin-service` | `wiom-hub`, `internal-user-service` |
| `ginie-service`, `genie-allocation-service` | `booking-service-java`, `internal-user-service` (may relate to `genie-serviceability`, not confirmed) |
| `customer-polygon-service` | `internal-user-service` (may be `polygon`, not confirmed) |
| `remote-service` | `booking-service-java`, `csp-os-yaml/csp-tas-service` |
| `router-service` | `internal-user-service` |
| `task-service` | `booking-service-java`, `customer-app-kotlin` (may be `installation`, which calls itself "Tasks") |
| `logs-service`, `spartan-den-service` | `internal-user-service` |
| `customer-user-chat` | `customer-app-kotlin` (support chat) |
| `customer-addons` | `customer-app-kotlin` (mobile recharge history) |
| `es-netbox-recovery-service` | `csp-os-yaml` specs; may be a part of `csp-os-yaml/csp-tas-service` |
| `partner-rating-service`, `rating-microservice` | config only |
| `csp-spr-service` (runtime settings) | old branch only; not on main |

Name aliases (same thing, different name): `booking-service` = `booking-service-java`; `customer-service` = `customer-java`; `ticket-service` = `ticket-service-java` (older: `tickets-service-net`); `payment-old-service`, `PaymentClient`, `i2e1-payment` = `wiom-payment`; `ivr-service-v2` = `ivr-service`; `data-usage-aggregator-service` = `data-usage-aggregator`; `user-registry-service` = `user-registry` or `user-registry-java`.

## 3. Old and new pairs

Both sides are live. Read the newer one first only if it owns the thing today (find the owner in code); list both in code facts `## Repos`, with `old copy` or `new copy` in Why.

| Older | Newer | State |
| --- | --- | --- |
| `wiomnet-service` | `wiomnet-core` | being moved |
| `user-registry` | `user-registry-java` | being moved |
| `tickets-service-net` | `ticket-service-java` | older listeners off; Kapture CX to partner still in older |
| `wiom-router` | `router-api-java`, `router-commands` | being moved |
| `booking-service-java` | `customer-internet-service` | new one being built; old one is still the live booking path |
| `wiom-payment` | `payments-service` | different jobs today: renewals in `wiom-payment`, booking payments in `payments-service`. Do not treat as a straight swap |
| `installation` | `csp-os-yaml/csp-tas-service` | install tasks run in TAS; `installation` still gets told |
| `csp-os-yaml/services/<9 services>` | their own repos | the 9 split-out services live only in their own repos now |

## 4. Names that mislead

- 13 CSP services also have same-name deploy repos (for example a repo named `csp-tas-service`). Those hold synced copies for deployment. The code is in `csp-os-yaml`; point there.
- `csp-os-yaml` code is generated from the specs in `os/` and `yaml-prd/`. A change to business rules usually starts in the spec. When the change lives in a `csp-os-yaml` folder, say this in code facts `## Not checked` or the fact it affects.
- `customer-gateway` is an empty repo; the code is `customer-gateway-service`.
- `CspApp` is an old prototype; the live CSP app is `wiom-csp-app-apr09`.
- `wiom-payment-java` is a rewrite that is not live; nothing calls it.
- `payments-service` is customer payments; CSP money is `csp-os-yaml/csp-payment-settlement-service` and `csp-compensation-service`.
- `inventory-service` is warehouse and partner stock; CSP-held devices are `csp-asset-custody-service`.
- `dbt-transformations` holds reports, not running code. Point here only for data or reporting.
- `customer-continuity-service` has no business logic yet.

## 5. Repos to never name

Tooling, docs, sites, test rigs or prototypes. Never read these for code facts: `sample-oms-test`, `ros-review-sandbox`, `wiom-builder-documents`, `builder-mode-workspace`, `wiom-tv-legal`, `.github-private`, `agent-hub`, `agentic`, `bunnyshell-env-config`, `bunnyshell-mcp`, `datadog-monitor`, `devops-workflows`, `e2e-test-service`, `regression-suite`, `wiom-dashboard`, `wiom-marketing`, `wiom-official`, `wiom-os-docs`, `wiom-ops`, `CspApp`, `customer-gateway`, `wiom-payment-java`.
