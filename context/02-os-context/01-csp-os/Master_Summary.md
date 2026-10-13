# Part F — Doc-vs-Code Sync Audit: Master Summary (All 13 OSes)

Each row compares that OS's design doc against the real code in `wiom-tech/csp-os-yaml`
(verified fresh via `gh api` this session, not from tracker documents). **A** = documented
but missing from code. **B** = real in code, not in the doc. **C** = documented and coded,
but disagreeing. Full citations (doc section/ID + exact code file/method) are in each OS's
own report, linked below.

| # | OS | A | B | C | Confidence | Report |
|---|----|---|---|---|------------|--------|
| 1 | Asset Custody | 5 | 7 | 6 | Medium-High | [os-01-asset-custody/Asset_Custody_OS_Sync_Audit.md](os-01-asset-custody/Asset_Custody_OS_Sync_Audit.md) |
| 2 | Capability Intervention | 4 | 4 | 6 | High | [os-02-capability-intervention/Capability_Intervention_OS_Sync_Audit.md](os-02-capability-intervention/Capability_Intervention_OS_Sync_Audit.md) |
| 3 | Capacity Coverage | 5 | 4 | 6 | Medium-High | [os-03-capacity-coverage/Capacity_Coverage_OS_Sync_Audit.md](os-03-capacity-coverage/Capacity_Coverage_OS_Sync_Audit.md) |
| 4 | Compensation | 2 | 10 | 8 | Medium-High | [os-04-compensation/Compensation_OS_Sync_Audit.md](os-04-compensation/Compensation_OS_Sync_Audit.md) |
| 5 | Connection Lifecycle | 2 | 6 | 7 | Medium-High | [os-05-connection-lifecycle/Connection_Lifecycle_OS_Sync_Audit.md](os-05-connection-lifecycle/Connection_Lifecycle_OS_Sync_Audit.md) |
| 6 | Customer Access Entitlement | 3 | 7 | 6 | High | [os-06-customer-access-entitlement/Customer_Access_Entitlement_OS_Sync_Audit.md](os-06-customer-access-entitlement/Customer_Access_Entitlement_OS_Sync_Audit.md) |
| 7 | Demand Allocation | 5 | 8 | 9 | High | [os-07-demand-allocation/Demand_Allocation_OS_Sync_Audit.md](os-07-demand-allocation/Demand_Allocation_OS_Sync_Audit.md) |
| 8 | Enforcement | 3 | 6 | 5 | High | [os-08-enforcement/Enforcement_OS_Sync_Audit.md](os-08-enforcement/Enforcement_OS_Sync_Audit.md) |
| 9 | Exit | 4 | 3 | 6 | Medium-High | [os-09-exit/Exit_OS_Sync_Audit.md](os-09-exit/Exit_OS_Sync_Audit.md) |
| 10 | Payment Settlement | 3 | 8 | 7 | Medium-High | [os-10-payment-settlement/Payment_Settlement_OS_Sync_Audit.md](os-10-payment-settlement/Payment_Settlement_OS_Sync_Audit.md) |
| 11 | Quality | 2 | 5 | 6 | Medium-High | [os-11-quality/Quality_OS_Sync_Audit.md](os-11-quality/Quality_OS_Sync_Audit.md) |
| 12 | Support Resolution | 3 | 6 | 9 | Medium-High | [os-12-support-resolution/Support_Resolution_OS_Sync_Audit.md](os-12-support-resolution/Support_Resolution_OS_Sync_Audit.md) |
| 13 | Visibility | 5 | 3 | 5 | Medium-High | [os-13-visibility/Visibility_OS_Sync_Audit.md](os-13-visibility/Visibility_OS_Sync_Audit.md) |
| | **Total** | **46** | **77** | **86** | | |

## Cross-OS patterns worth flagging

1. **Docs lagging shipped code, repeatedly.** At least 5 OSes (Compensation, Connection
   Lifecycle, Customer Access Entitlement, Capacity Coverage, Quality) have features the
   doc still calls "pending" / "draft" / "TBD" that are already fully live in code — this
   is the single most common failure mode across the audit, more common than the reverse
   (doc describing vapor-ware).
2. **Financial/safety promises that aren't enforced.** Enforcement OS's "never claw back
   more than the estimated amount" cap is not implemented in code at all — every deduction
   call site passes the raw value through uncapped. This is the audit's most concrete
   risk finding.
3. **Undocumented manual/admin override paths.** Exit OS, Connection Lifecycle OS, and
   Support Resolution OS all have real human-operable endpoints (manual stage advance,
   manual classification, admin cancel) that bypass the doc's stated "no human
   discretion" invariants — a recurring doc/code contradiction, not a one-off.
4. **Dead or inert mechanisms.** Visibility OS's staleness detector, Capacity Coverage's
   `OPERATIONAL_HOLD`, Demand Allocation's dead parameter, and Compensation's inert
   `recoverySource` field are all real code with zero production callers — built but
   never wired in.
5. **One suspicion disproved.** Payment Settlement's `INV-PS-SD-09` — flagged going in as
   possibly dead code — was traced end-to-end and found to be actively wired and
   reachable via a real customer flow. Not every flagged concern held up; this audit
   caught that too.

---

*All 13 reports generated via fresh `gh api` verification against `wiom-tech/csp-os-yaml`
(main branch), OS by OS, in this session — no reliance on Part A/B/C tracker documents or
memory of a prior read.*
