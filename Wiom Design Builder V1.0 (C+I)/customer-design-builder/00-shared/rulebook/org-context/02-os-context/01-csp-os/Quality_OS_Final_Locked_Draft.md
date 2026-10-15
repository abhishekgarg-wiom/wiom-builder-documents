# Quality OS — v1.15.1 (Locked) + v1.16.3 Amendment Merged
### Draft for human review and locking — prepared by Agent 12.11

> **What this document is:** the current locked Quality OS doc (v1.15.1), merged with the
> one genuinely pending amendment found in `working_amendments/` for this OS (v1.16.3,
> cumulative re-issue covering v1.16 → v1.16.1 → v1.16.2 → v1.16.3), in the doc's own
> original section format (Section 1–14, the doc's own numbering, not OSTF's raw
> numbering) — not a review report. Every place where the locked text and the amendment
> don't cleanly combine, or where this agent cannot determine the right call from source
> content alone, is marked inline with **[FOR HUMAN REVIEW — see #N]** and listed at the
> end. Nothing ambiguous has been silently resolved.
>
> Sources: Agent 1.11 (locked doc read, 2026-09-07) and Agent 2.11 (amendment mapping,
> 2026-09-07, content-verified). This agent does not re-read source repos itself and does
> not use Agent 4.11's OSTF-rubric review as an input.

---

## Section 1 — Objective

Quality OS is the single evaluative authority that scores connection-level and CSP-level
service quality against defined domains, producing a periodic verdict (COMPLIANT /
AT_RISK / NON_COMPLIANT) that downstream OSs — most importantly Compensation OS and
Allocation OS — consume as an input they do not re-derive themselves.

*No amendment touches this section's statement of objective.*

## Section 2 — Primitive Mapping

Unchanged by the amendment. (Agent 1.11's read did not capture the individual primitive
IDs mapped in this section beyond confirming the section is present in substance; this
document reproduces that section as-is pending a fuller extract — see note under Section
14.)

## Section 3 — State Definitions

Unchanged in structure by the amendment. Section 3.1 of the locked doc holds the **4
quality domain definitions** that this OS scores against:

- **II** — (domain fully defined locally in the locked doc's own §3.1 table; the
  two-letter code itself is not separately spelled out elsewhere in the document, only
  used).
- **SS** — Service Stability.
- **SR** — (domain fully defined locally; code not separately spelled out elsewhere).
- **CE** — (domain fully defined locally; code not separately spelled out elsewhere).

**Merged from v1.16.3 amendment:** the **Service Stability (SS) domain is dropped from
the verdict** — the amendment reduces the scored domain set so that the verdict is now
composed from 6 verdict metrics, M1–M6, rather than drawing a metric from all 4 domains.
**[FOR HUMAN REVIEW — see #1]** the locked v1.15.1 doc's own composite-derivation
brackets (Section 5) already top out at "5–6" PASS-count, which is consistent with a
6-metric model — it cannot be confirmed from source content alone whether the locked
doc's metric count was already 6 pre-amendment (i.e., SS was already non-scoring in
practice and this amendment only makes that explicit) or whether the amendment is an
active reduction from a larger set.

## Section 4 — Risk/Overlay Dimensions

Explicit **N/A** in the locked doc — Quality OS does not carry risk/overlay dimensions
of its own. Unchanged by the amendment.

## Section 5 — Evaluation Logic

*(This section is the doc's own non-OSTF insertion — see the numbering note under
Section 14. It carries the composite verdict derivation model.)*

**Locked v1.15.1 model (introduced at v1.15):** a metric-count composite derivation —
PASS-count across verdict metrics, with brackets 5–6 / 3–4 / 0–2 mapping to
COMPLIANT / AT_RISK / NON_COMPLIANT respectively.

**Merged from v1.16.3 amendment — per-metric cohort/formula specifications for M1–M6:**
the amendment supplies detailed cohort and formula specifications for each of the six
verdict metrics, resolving 28 previously open implementation questions against the
locked model. These specifications are folded into this section as the current
authoritative per-metric logic.

**PENDING (v1.16.3 amendment — not yet locked) — new Tier Mechanic:** two
telemetry-only metrics, **OOR** and **Peak Hour Speed**, are combined via a `GRID_3X3`
lookup into a tier band (**VG / GOOD / BASIC / NO_PAYOUT**) that feeds Compensation OS's
bonus rate card. This tier band is explicitly walled off from the verdict/eligibility
logic above by a signed **Founder-Approved Policy Decision** ("Telemetry-Out-Of-
Eligibility," dated May 2026) — notably, this founder signature is present, unlike the
document's own closing Determinism Certification (see Section 14, item #2 below).

**PENDING (v1.16.3 amendment — not yet locked) — two items still marked
`[REQUIRES PRODUCT DECISION]` in the amendment itself, carried forward unresolved:**
- The ticket-type "3 & 4" mapping for metric M6. **[FOR HUMAN REVIEW — see #8]**
- The M5 rating-volume sample-gate value. **[FOR HUMAN REVIEW — see #8]**

**[FOR HUMAN REVIEW — see #7]** Neither Agent 1.11's nor Agent 2.11's source material
resolves whether the pre-v1.16.3 metric count was 6 or larger before the SS-domain drop
described in Section 3 — see item #1, cross-referenced here since the composite
derivation brackets live in this section.

## Section 6 — System Lever Inventory

Locked v1.15.1: a **7-lever inventory**, under OSTF's cap of 10. Unchanged in count by
the amendment (the amendment's changes are to metric formulas in Section 5 and to the new
Tier Mechanic, not to this lever inventory).

**Carried forward unresolved — Parameters P01–P18:** almost entirely undefined
placeholders. This is self-flagged in the locked doc itself (RECON FIX-CRIT-040) as
blocking Enforcement OS and Compensation OS. The v1.16.3 amendment does not resolve
these placeholders — they persist unchanged in the amendment's own parameter table.
**[FOR HUMAN REVIEW — see #2]**

**[FOR HUMAN REVIEW — see #9]** The amendment separately declares dependence on SPR
v1.22 for roughly 24 new/changed parameter keys (supporting the Tier Mechanic and revised
M1–M6 formulas). It cannot be determined from source content alone whether any of those
~24 new SPR-dependent keys overlap with, or would resolve, the still-undefined P01–P18
placeholders, or whether they are entirely additive to that unresolved set.

## Section 7 — State Transition Logic

Locked v1.15.1: explicit **"Human Role: None"** on every state-transition row (i.e. all
verdict-cycle transitions are system-determined, no human-in-the-loop step). Unchanged
by the amendment.

## Section 8 — Consequence Mapping

Unchanged in structure by the amendment beyond the Section 5 changes to how the verdict
feeding this mapping is derived (SS-domain drop, M1–M6 formula detail, and the new
Tier Mechanic's Compensation OS bonus-rate-card feed, which is a new consequence path
alongside the existing verdict-driven consequence mapping — see Section 5).

## Section 9 — Cross-OS Interfaces

Locked v1.15.1 declares a **Cross-OS Circularity Assessment** satisfying OSTF §7.4:
Quality OS ↔ Allocation OS is circular, with a cycle-breaking mechanism declared in the
locked doc. The locked doc also self-declares an exception to OSTF §7.5's 4-OS write cap,
writing to 6 OSes, with "founder review invoked."

**Carried forward unresolved — ESR/Quality OS schema discrepancy:** the locked doc
self-acknowledges an ESR v2.27 vs. Quality OS v1.15 schema version discrepancy — event
schemas use a domain-based model, while the OS itself uses a metric-count model — left as
"ESR schemas are authoritative per governance" pending reconciliation. **[FOR HUMAN
REVIEW — see #3]** The v1.16.3 amendment declares a dependency on ESR v2.28 for two new
`EVALUATION_CYCLE_CLOSED` fields, but nothing in the amendment's own content (as read)
addresses or resolves the underlying domain-based-vs-metric-count model mismatch — it is
unclear whether ESR v2.28 is expected to close that gap or is unrelated to it.

**Carried forward unresolved — domain event shape:** a pre-existing self-flagged
`[REQUIRES HUMAN DECISION]` gap (RECON FIX-CRIT-012) over whether domain events should be
4 separate event types or 1 generic event with a domain field. Not addressed by the
amendment. **[FOR HUMAN REVIEW — see #4]**

**Carried forward unresolved — undefined consumer abbreviations:** the payload consumer
lists in this section use the abbreviations `ES`, `DAS`, `CIS`, `XS`, `CS` without
spelling any of them out anywhere in the document. **[FOR HUMAN REVIEW — see #5]**

**PENDING (v1.16.3 amendment — not yet locked):** the amendment's Tier Mechanic (Section
5) adds a new cross-OS write to Compensation OS's bonus rate card, on top of the 6 OSes
already declared above — this would raise the write count past what the locked doc's own
6-OS exception currently covers. **[FOR HUMAN REVIEW — see #10]**

## Section 10 — Invariants

Locked v1.15.1 invariant set, with a **self-acknowledged prefix inconsistency**: the same
document mixes `INV-QUAL-*`, `INV-QU-*`, and `QU-M-INV-*` prefixes, none of which purely
matches the OSTF Prefix Registry's "QUAL" prefix for this OS. **[FOR HUMAN REVIEW — see
#6]**

**Merged from v1.16.3 amendment:** three new invariants, `INV-QU-21`, `INV-QU-22`,
`INV-QU-23` (content as specified in the amendment's invariant table; these continue the
`INV-QU-*` prefix pattern already present in the locked doc, and so do not by themselves
resolve the prefix inconsistency flagged above).

## Section 11 — Message Block Hooks

Locked v1.15.1: complete. Unchanged by the amendment beyond the new
`EVALUATION_CYCLE_CLOSED` fields noted in Section 9 (dependent on ESR v2.28, not yet
locked in that upstream doc per Agent 2.11's scope boundary).

## Section 12 — Partner-Facing Policy Surface

Locked v1.15.1: complete. Unchanged by the amendment.

## Section 13 — Trade-offs Accepted

Locked v1.15.1: a fully populated 6-column trade-offs table. Unchanged by the amendment.

## Section 14 — Determinism Certification & Version History

**Carried forward unresolved — unsigned Determinism Certification:** the locked doc's
closing Determinism Certification block is unsigned (blank Signed/Date fields) despite
the document's own "Status: LOCKED" header — in direct tension with OSTF's own rule that
"an OS without a signed determinism certification is a draft." The v1.16.3 amendment does
not carry a signed certification for the base document either (only the Tier Mechanic's
narrower Founder-Approved Policy Decision is signed, per Section 5). **[FOR HUMAN
REVIEW — see #2, restated here as it governs the whole document's lock status]**

**Version History:** the locked doc's own Version History table confirms the v1.15
amendment (`Quality_OS_v1.15_READY_FOR_LOCK.md`) is already folded into v1.15.1 — no open
work there. The pending v1.16.3 amendment (this document's other source) is not yet
reflected in that table.

**[FOR HUMAN REVIEW — see #11]** the amendment's own companion folder contains
`Quality_OS_Consolidated_Amendment_Log_v1.15_to_v1.16.6.md`, whose filename references a
v1.16.6 endpoint, while the primary numbered amendment document identifies itself
throughout as "Quality OS v1.16.3." Agent 2.11 did not find any higher-numbered amendment
file in the same folder listing. It cannot be determined from source content alone
whether v1.16.4–v1.16.6 exist elsewhere and were missed, were withdrawn, or whether the
consolidated log's filename is simply ahead of the numbered-amendment naming.

**[FOR HUMAN REVIEW — see #12]** the v1.16.3 amendment's own header states "Pending
parallel lock with: Enforcement & FPV OS, Compensation OS v2.6 (amendment), SR OS (P91/P92
confirmation pending)." Per OSTF §6.2's Wave 1 Parallel Drafting Rule, neither Quality OS
nor Enforcement & FPV OS is authoritative until both lock together — meaning this
document, even once the items above are resolved, **cannot be finalized in isolation**.
This is a scheduling/sequencing decision for a human, not something resolvable from this
OS's own source content.

---

## For human review (every item this agent could not resolve from source content alone)

1. Whether the locked v1.15.1 doc's metric count was already 6 (consistent with its own
   5–6 top bracket) prior to the amendment's Service Stability domain drop, or whether
   the amendment is an active reduction from a larger set. — Section 3, Section 5
2. The closing Determinism Certification is unsigned despite the document's "Status:
   LOCKED" header, and Parameters P01–P18 are almost entirely undefined placeholders
   (self-flagged RECON FIX-CRIT-040, blocking Enforcement OS and Compensation OS) — both
   persist unchanged through the amendment. Governs whether this document can be
   considered anything more than a draft once locked. — Section 6, Section 14
3. Whether ESR v2.28 (which the amendment depends on for two new
   `EVALUATION_CYCLE_CLOSED` fields) is expected to reconcile the pre-existing ESR
   v2.27-vs-Quality-OS-v1.15 domain-based/metric-count schema discrepancy, or is
   unrelated to it. — Section 9
4. The pre-existing `[REQUIRES HUMAN DECISION]` gap (RECON FIX-CRIT-012) over whether
   domain events should be 4 separate event types or 1 generic event with a domain
   field remains open; the amendment does not address it. — Section 9
5. The consumer abbreviations `ES`, `DAS`, `CIS`, `XS`, `CS` appear in payload consumer
   lists without being spelled out anywhere in the document or the amendment. — Section 9
6. The invariant ID prefix inconsistency (`INV-QUAL-*` vs. `INV-QU-*` vs. `QU-M-INV-*`,
   none matching the OSTF Prefix Registry's "QUAL" prefix) is not resolved by the
   amendment's new invariants, which continue the `INV-QU-*` pattern. — Section 10
7. Cross-referenced with #1: the composite-derivation bracket structure in Section 5's
   Evaluation Logic needs a human to confirm the correct pre-/post-amendment metric
   count baseline. — Section 5
8. Two items the amendment itself still marks `[REQUIRES PRODUCT DECISION]`: the
   ticket-type "3 & 4" mapping for metric M6, and the M5 rating-volume sample-gate
   value. — Section 5
9. Whether any of the ~24 new/changed parameter keys the amendment depends on from SPR
   v1.22 overlap with, and resolve, the still-undefined P01–P18 placeholders, or are
   purely additive to them. — Section 6
10. The Tier Mechanic's new write to Compensation OS's bonus rate card would add to the
    locked doc's already-exceptional 6-OS write count (against OSTF §7.5's 4-OS cap) —
    unclear whether this needs a fresh founder-review invocation or falls under the
    existing one. — Section 9
11. `Quality_OS_Consolidated_Amendment_Log_v1.15_to_v1.16.6.md`'s filename references a
    v1.16.6 endpoint that does not match the primary amendment document's own
    self-identification as v1.16.3, and no higher-numbered amendment file was found in
    the same folder. — Section 14
12. The amendment cannot be locked in isolation: its own header declares a parallel-lock
    dependency on Enforcement & FPV OS, Compensation OS v2.6, and SR OS (P91/P92
    confirmation), per OSTF §6.2's Wave 1 Parallel Drafting Rule. This is a sequencing
    decision, not a content resolution. — Section 14

**Also carried forward, not a merge conflict but worth the reviewer's attention:** Agent
1.11 noted that the locked doc's own Section numbering is offset from OSTF's raw
numbering — the doc inserts a non-OSTF "Section 5: Evaluation Logic" between what would
otherwise be OSTF's §4 (Risk/Overlay Dimensions) and §5 (System Lever Inventory), so from
that point on the doc's Section N is OSTF's §(N−1). This document reproduces the doc's
own Section 1–14 numbering as its house format, per this agent's scope (matching the
OS's own format, not OSTF's) — the offset itself is a pre-existing documentation quirk in
the locked doc, not something this merge introduced or needs to fix.
