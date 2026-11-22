# SHARED_LOCKED_DOCTRINES — pointer registry

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).

This registry is the single list of locked canon that governs customer work but is **homed elsewhere**. The registry itself is DRAFT (the list could be wrong or incomplete); every doctrine it points to carries its own status from its own home, cited verbatim. Nothing listed here is editable in this folder — vendored copies are byte-identical mirrors for offline reading, never the source of truth [per DECISIONS.md #3, Provenance]. CSP counterpart: the CSP builder's doctrine set in this V2.0 folder (`csp-design-builder/00-shared/rulebook/`), first mirrored from Wiom Design Builder V.0 @ bbca195 (2026-09-30).

---

## 1. Customer Adoption Doctrine (Product Doctrine v1.0)

- **Status:** LOCKED — authority Ashish Agrawal.
- **Living home:** Ashish's Google Doc, ID `112_IA9WEaSAAd2WXYOWG0X1nxT50qFv1B9jI62U6kaw`.
- **Vendored here:** `skills/wiom-customer-ux/customer-adoption-doctrine.md` (byte-identical).
- **Governs:** EVERYTHING in this system — the customer milestone spine (First Recharge as the acquisition event), the no-pressure list, Operational Honesty, benefit-requires-recharge, no discounts, no manufactured urgency. Every doctrine authored in this folder derives from it; a conflict with it is a defect in the newer file.
- **Cited by:** all 18 agent lanes and all 6 skill lanes; it is the admission constraint for customer-attention-agent and the binding envelope for customer-payment-flows-agent, customer-recharge-understanding-agent, customer-comms-agent, and customer-wioms-way.

## 2. Wiom Motion Doctrine v1.0

- **Status:** LOCKED Aug 26 2026 — authority Ashish Agrawal.
- **Living home:** CSP builder `skills/wiom-motion/` + the DS repo's component skills (motion columns there defer to it).
- **Vendored here:** `skills/wiom-motion/SKILL.md` (byte-identical).
- **Governs:** every transition + duration + easing spec produced by the wiom-motion lane (§9 Motion Spec procedure). Note: the customer app shipped motion that was never audited against this doctrine — any divergence customer-code-truth-agent finds is an `[ASSUMPTION → verified]` divergence and a **new §7 backlog candidate routed through the CSP home**, never a local amendment.
- **Cited by:** wiom-motion (skill), customer-ui-elements-agent (component motion columns), customer-design-qa-agent, customer-code-truth-agent (divergence evidence).

## 3. The Glossary, incl. Usage Rule 7

- **Status:** LOCKED — lock ruling 2026-08-27; Usage Rule 7 added via PC-COPY-7, 2026-08-31. Authority Ashish Agrawal.
- **Living home:** CSP builder `skills/wiom-design-ux/` (glossary.md).
- **Vendored here:** `skills/wiom-customer-ux/glossary.md` (byte-identical). The customer-register overlay (नेट / नेट सेटअप / लगाना on customer surfaces) sits BESIDE it as `skills/wiom-customer-ux/glossary-customer-overlay-PROPOSAL.md` — **GLOSSARY_CHANGE_PROPOSAL, DRAFT, never citable as locked fact** [per DECISIONS.md convention 3].
- **Governs:** every term choice on every surface; one-word-one-meaning app-wide; Usage Rule 7 binds copy resolution.
- **Cited by:** customer-language-agent (owns change proposals), customer-copy-agent, customer-wioms-way, customer-design-qa-agent.

## 4. Sitting record, Sep 8 2026 (T-01 / T-02 / D-10)

- **Status:** LOCKED sitting rulings, Sep 8 2026 — authority Ashish Agrawal.
- **Living home:** CSP builder `workflow-funnel-doctrine.md` §13. Not vendored — cite the section.
- **Governs:** T-01 **no celebration until live** (no success/celebration moment before the customer's net is actually LIVE); T-02 **teaching boundary** (what a flow may teach vs. what it must defer); D-10 **QA enforcement scoping** (what design-qa checks mechanically vs. what stays judgment).
- **Cited by:** customer-journey-agent and wiom-motion (T-01 gates celebratory states/motion), customer-recharge-understanding-agent (T-02 is its boundary ruling, with WF-24b), customer-belief-stabilization-agent (T-01 on chat confirmations), customer-design-qa-agent (D-10 is its scope charter).

## 5. Wiom Principles of Design

- **Status:** PUBLISHED canon — owner Ashish Agrawal; individual rows derived from it carry their own grade (e.g. WF-13c ADVISORY).
- **Living home:** `ashishagrawal-iam.github.io/wiom-principles-of-design`. Not vendored.
- **Governs:** the principle citations behind inherited WF-rows and persona/hierarchy judgments; where a local rule cites a principle, the principle's published text is the source.
- **Cited by:** inherited rule rows across doctrines (e.g. WF-13c ADVISORY), customer-hierarchy-agent, customer-wioms-way.

## 6. The Wiom Design System

- **Status:** Shared living canon — owner **Abhishek Garg**; component/token changes lock in his repo, not here.
- **Living home:** `github.com/abhishekgarg-wiom/wiom-design-system`. Not forked. The vendored copy lanes read is the CSP builder's, in this V2.0 folder (`csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`, synced from the source, never edited in place); this folder's `skills/wiom-ds-design-lens/README.md` is a **pointer, never a copy** [per DECISIONS.md Provenance].
- **Governs:** every component / variant / token the ui-elements lane may name; chat renders as basic native bubbles per the lane map.
- **Cited by:** customer-ui-elements-agent, customer-ds-steward-agent (amendment proposals route to Abhishek), wiom-ds-design-lens (skill), customer-design-qa-agent.

## 7. Problem-diagnosis question bank v1.0

- **Status:** LOCKED v1.0, 2026-09-24 — owner Ashish Agrawal.
- **Living home:** CSP builder `skills/problem-diagnosis/`.
- **Vendored here:** `skills/problem-diagnosis/*` (byte-identical).
- **Governs:** Stage 0 — the interview questions, their answer-quality criteria, and the DIAGNOSIS.md / SOLUTION_CONCEPT.md contract.
- **Cited by:** problem-diagnosis (skill), customer-diagnosis-critic-agent (its review criteria ARE the bank's own criteria).

---

## Amendment rule

**None of these change here.** A customer run that needs any of the above changed writes a proposal flag (L- for glossary terms, ST- for DS, M-/§7 backlog for motion, DX- for the bank) and routes it to the named authority through that doctrine's own home and channel — Ashish's doc for №1, the CSP builder repo for №2/3/4/5/7, Abhishek's repo for №6. Editing a vendored copy in this folder is a drift defect, not an amendment [per DECISIONS.md Provenance].

---

## Sitting record

*(empty — no sittings held on this registry)*
