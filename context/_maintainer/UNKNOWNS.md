# Unknowns register

Status: living list · Started 2026-10-13 (owner ruling: record every UNKNOWN to resolve later) · Not published

Every open unknown that more than one file depends on, with where to update once it is answered. A folder's own
unknowns stay in its `00-core.md` §9; this file holds the ones that cross files or need someone outside the code to
answer. When one is answered: write the answer and date here, update every file in "Update when answered", then tick
it.

## Terminology and ownership

| # | Unknown | Who can answer | Update when answered | Source |
|---|---|---|---|---|
| U1 | Who works a service task moved to the PLATFORM executor (Wiom Ops team, Wiom CX team, or another) | Owner, Support Resolution OS owner | System Terminology §2.1 (Service task row); `service-task-to-resolution` core §2 and §9, `01-actions.md` | T4, T26 |
| U2 | Which system serves the CSP app's `isp/api/v1` and `isp/api/v2` calls (ISP renewal trigger, pending claims, portal exists); the calls look like dead code. Likely an older version of the legacy ISP integration service (`partner-isp-integration-service`, which TAS calls at `/api/v3/`), but the app's base URL routes to no matching gateway route, so unconfirmed (2026-10-14) | CSP app owner | System Terminology §3; `recharge-to-isp-renewal` terminology file and step 7 | T23, G1 |
| U3 | Which repository is the legacy task service at `task.i2e1.in` | Engineering | System Terminology §9; `netbox-recovery` (pickup photo verdicts) | T6 |
| U4 | Which payment service serves production: `wiom-payment` (.NET) or `wiom-payment-java` | Engineering | System Terminology §9; `recharge-to-isp-renewal` and `booking-fee-to-address` (payments, refunds) | T24 |
| U5 | Which record service is live for service tasks: the legacy tickets service, `ticket-service-java`, or both | Engineering | System Terminology §9; `service-task-to-resolution` core §9, step 1 | Q7 (2026-10-08 run) |
| U6 | Expansions of PTL, NUT and SE | Owner | Operational Terminology §10, §3.3, §11 | Operational §10 |
| U7 | Netbox Risk Exposure's sign convention; Bonus tier band names; app-facing Hindi labels; who governs IX metric names | Owner | Operational Terminology §5.4, §10 | Operational §10 |
| U8 | CBS, ACS, the ES prefix, the quality domain codes II/SS/SR/CE, P-numbers, the CSP exit stage names S0–S6 | Owner, platform team | System Terminology §7; `netbox-recovery` (exit stages) | System §7 |
| U9 | Who holds the permissions for Wiom Hub's Enable CSPs, Dominance Opt-In and offer screens | Engineering | `recharge-to-isp-renewal` `01-actions.md` | 2026-10-09 run |
| U10 | Which user registry serves `user-registry.i2e1.in` in production: the .NET legacy user registry or its Java port | Engineering | `address-to-install`; System Terminology §9 (legacy user registry) | 2026-10-13 terminology pass (A2) |
| U11 | Whether the post-install welcome call is in place: IVR builds a list of newly installed customers for staff to call (code exists), but whether anyone calls it, and which team, is unknown | Owner, Wiom CX team | `address-to-install` (out-of-scope hand-off row, step 6) | Owner, 2026-10-14 (Q3) |

## Production values (code can't settle these)

The current list is in `OPEN-ITEMS.md`, "Production checks": the booking group split, `renewal_flow_type`,
`netbox_swap_enabled`, the proof review's dispatcher token, EventBridge's handling of a past time, who calls the
expiry sweeps, the Netbox-side signal's sender, which push-provider campaigns exist. Each lists the issue it settles;
update that folder's register and core §9 when answered.
