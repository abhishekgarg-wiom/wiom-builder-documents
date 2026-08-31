# GLOSSARY_CHANGE_PROPOSAL_3 — Usage Rule 7 extension: per-REGION granularity for the रिन्यूअल/रिचार्ज partition (PC-COPY-7)

Drafted by language-agent, 2026-08-31, run `renewal-success-share`.
**Status: APPLIED (operator, Aug 31 2026, on gate item 4 authority) — was PRE-AUTHORIZED — gate record `DESIGN_RUN_PLAN.md` §10 item 4.** The lock authority (Ashish Agrawal, Aug 31 2026, via operator) ratified **PC-COPY-7 (row 126) option (A): per-region granularity**, and ruled "Usage Rule 7 gains the co-occurrence clause," routing the one-clause diff to this lane (riding O-TERM-APPEND, row 124). The operator applies this diff on that ruling; no further lock sitting is required. Humans/operator apply — this lane never edits the glossary.
Companion ruling: `TERM_RULING.md`, section dated 2026-08-31 (granularity amendment + row-124 disposition).

---

## 1. Proposed change — one clause appended to Usage Rule 7 (glossary § Usage Rules)

**What the clause does:** the audience partition's integrity test becomes **per-region, never per-screen**. A CSP/technician screen that embeds a customer-read region — the rule's own enumerated types: shared artifact, receipt capture region, customer-co-audience card — is **sanctioned co-occurrence**: रिन्यूअल in the CSP-audience regions, रिचार्ज inside the customer-read region. Term audits judge each region against its own audience; the mere presence of both words on one screen is not a defect. A single region carrying both words remains a defect in both directions.

**New clause text (verbatim, appended as the final sentence of Rule 7):**

> Granularity is per-region, not per-screen (lock ruling 2026-08-31, PC-COPY-7): a CSP/technician screen embedding a customer-read region (shared artifact, receipt capture region, customer-co-audience card) is sanctioned co-occurrence — रिन्यूअल outside the region, रिचार्ज inside it — and term audits judge each region by its own audience, never the screen as a whole.

---

## 2. Authority trail

1. **Lock-authority gate ruling** — `DESIGN_RUN_PLAN.md` §10 item 4 (Ashish Agrawal, Aug 31 2026, via operator): PC-COPY-7 **(A) RATIFIED per-region granularity; Usage Rule 7 gains the co-occurrence clause**; language-agent drafts the one-clause diff. This is the ruling authority; the clause encodes it, it does not relitigate it.
2. **Origin flag** — PC-COPY-7 (ledger row 126), raised by copy-agent in amendment run A1 (§5n): post-GCP-2, both terms legally co-occur on the renewal-success screen — CSP headline रिन्यूअल above the customer-read capture region's field labels ("रिचार्ज अमाउंट" / "रिचार्ज नंबर", held per confirmed R-A, row 119). Copy-agent recommended (A); the gate ratified it.
3. **Continuity with GCP-2** — the co-occurrence follows mechanically from Usage Rule 7's own co-audience tiebreak (R-A, confirmed as drafted at apply, §5m): once customer-read regions inside a partner app must say रिचार्ज while the host screen says रिन्यूअल, region-boundary co-occurrence is the rule working, not failing. This clause makes the audit test match the partition's actual boundary.
4. **Lane integrity note** — the 2026-08-27 audience-scoped ruling (`TERM_RULING.md`) carried the integrity condition "any surface carrying both words is a defect for future Term Audits," written at screen granularity. The companion 2026-08-31 ruling section supersedes that sentence; this diff carries the same supersession into the locked skill text.

---

## 3. Affected shipped strings and locked modules

- **Shipped strings: none change.** No term value moves; this amends the audit test only. The TERM-AUDIT backlog sweep (row 123, GCP-2 §4b — 253 shipped रिचार्ज occurrences across 51 files) now classifies **per-region**: each occurrence is judged against its region's audience, and host-screen co-occurrence across an audience boundary is conformant.
- **This run's strings: none re-resolve.** §9.B's "any consequence of the PC-COPY-7 ruling" resolves to **nil at string level** — the A1 co-occurrence screen (headline `recharge.success.title` रिन्यूअल; capture-region labels `recharge.receipt.label.amount` / `.reference` रिचार्ज) becomes sanctioned as shipped in A1. No copy-agent re-run arises from this proposal.
- **Locked SoTs of this run: no amendment.** SC §2 hints carry zero terms (verified in GCP-2 §4c); VS/MT/SLOT_KEY_MAP carry zero occurrences; the SC prose-citation staleness already routed with PC-COPY-6 (rows 103/116) is unchanged by this clause.
- **Ledger consequences (orchestrator's file — recommendations only):** row 126 (PC-COPY-7) closable on apply; row 124 (O-TERM-APPEND) closable per the disposition in `TERM_RULING.md` §2026-08-31; row 123 (TERM-AUDIT) inherits the per-region test.

---

## 4. Exact skill-text diff for application

File: `/Users/wiom/.claude/skills/wiom-design-ux/glossary.md` (§ Usage Rules, currently line 211). Old line quoted verbatim; the extension is one appended clause — no existing wording changes.

```diff
-7. **Renewal vs Recharge is audience-scoped** (lock ruling 2026-08-27): CSP and technician surfaces say रिन्यूअल; customer surfaces say रिचार्ज. Any surface the customer reads — even when rendered inside a partner app (shared artifacts, receipt capture regions, customer-co-audience cards) — follows the customer term रिचार्ज. Code identifiers, key namespaces, and schema enums (`recharge.*` keys, `RENEWAL_DUE`, routes) are not surfaces and never rename under this rule.
+7. **Renewal vs Recharge is audience-scoped** (lock ruling 2026-08-27): CSP and technician surfaces say रिन्यूअल; customer surfaces say रिचार्ज. Any surface the customer reads — even when rendered inside a partner app (shared artifacts, receipt capture regions, customer-co-audience cards) — follows the customer term रिचार्ज. Code identifiers, key namespaces, and schema enums (`recharge.*` keys, `RENEWAL_DUE`, routes) are not surfaces and never rename under this rule. Granularity is per-region, not per-screen (lock ruling 2026-08-31, PC-COPY-7): a CSP/technician screen embedding a customer-read region (shared artifact, receipt capture region, customer-co-audience card) is sanctioned co-occurrence — रिन्यूअल outside the region, रिचार्ज inside it — and term audits judge each region by its own audience, never the screen as a whole.
```

---

## 5. Apply checklist (operator, on the standing gate ruling)

- [ ] Apply diff §4 to `glossary.md` (pre-authorized — gate item 4; no new confirmation needed)
- [ ] Ledger: mark row 126 (PC-COPY-7) CLOSED — ratified (A), clause applied
- [ ] Ledger: mark row 124 (O-TERM-APPEND) CLOSED per `TERM_RULING.md` §2026-08-31 disposition
- [ ] Note on row 123 (TERM-AUDIT): sweep test is now per-region — no scope change, classification rule only
- [ ] No copy-agent re-run, no spec-author amendment, no CM-STRINGS action from this proposal
