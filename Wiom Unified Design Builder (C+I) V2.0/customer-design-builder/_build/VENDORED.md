# Vendored-file manifest — Customer V1.0 (C+I)

Byte-identical copies of CSP-builder canon. **Never edited here** — changes route through the CSP home's channels; this copy is re-vendored after. `check_vendored.sh` beside this file compares every pair and exits 1 on any difference; run it (and re-vendor from CSP `main`) before declaring a tag merge-ready.

**CSP source of truth:** the CSP builder in the same folder, `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/`, branch `main`. `check_vendored.sh` reads it as `../csp-design-builder` by default, so the check needs nothing outside the V2.0 folder.
**Re-pointed 2026-11-20** from `Wiom Design Builder V.0/`. Before re-pointing, the CSP builder got the V.0 changes it had missed (PRs #60, #61, #62: persona, motion, question-bank and doctrine fixes), so 11 of 13 files match byte for byte. The other 2 are item 4 below, reported as `KNOWN`, not as drift.
**Earlier baseline:** `f619a9f` (2026-10-14), vendored from `Wiom Design Builder V.0` (itself carried from `4abce0e`, 2026-10-13).

| Vendored file (this folder) | CSP source path (V.0 path; V2.0 path in `check_vendored.sh`) |
|---|---|
| `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` | `skills/problem-diagnosis/SKILL.md` |
| `01-conceptual-design-agent/skills/problem-diagnosis/question-bank.md` | `skills/problem-diagnosis/question-bank.md` |
| `01-conceptual-design-agent/skills/problem-diagnosis/diagnosis-format.md` | `skills/problem-diagnosis/diagnosis-format.md` |
| `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` | `skills/problem-diagnosis/concept-format.md` |
| `01-conceptual-design-agent/skills/problem-diagnosis/CHANGELOG.md` | `skills/problem-diagnosis/CHANGELOG.md` |
| `01-conceptual-design-agent/skills/problem-diagnosis/bankcheck.py` | `skills/problem-diagnosis/bankcheck.py` |
| `01-conceptual-design-agent/skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` | `skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` |
| `01-conceptual-design-agent/skills/customer-persona-brief/references/customer-personas.md` | `skills/persona-brief/references/customer-personas.md` |
| `02-implementation-design-agent/skills/wiom-motion/SKILL.md` | `skills/wiom-motion/SKILL.md` |
| `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` | `skills/wiom-design-ux/customer-adoption-doctrine.md` |
| `00-shared/skills/wiom-customer-ux/glossary.md` | `skills/wiom-design-ux/glossary.md` |
| `00-shared/skills/wiom-customer-ux/design-rules.md` | `skills/wiom-design-ux/design-rules.md` |
| `00-shared/skills/wiom-customer-ux/writing-playbook.md` | `skills/wiom-design-ux/writing-playbook.md` |

**Not in this manifest, and why.** `00-shared/rulebook/org-context/` is also carried external canon, but it is a folder-level **snapshot**, not a file-level vendoring: its provenance, scope, exclusions and re-sync live in `00-shared/rulebook/org-context/SNAPSHOT.md`, and `check_vendored.sh` does not cover it.

**Name exemption (M5, carried).** `problem-diagnosis` and `wiom-motion` keep their unprefixed names ONLY because this manifest guarantees they stay identical to CSP — identical names, identical bytes, no collision risk. A vendored file that ever needs customer-specific edits loses the exemption: fork it under a `customer-` name and remove it from this manifest.

**Known accepted drift of reference, not bytes.** Four places where a vendored file's wording no longer matches this builder's structure. **None is fixed by editing the vendored file** — items 1–3 are resolved by the alias table in the root `README.md`, item 4 by the two-concept overlay it names:
1. `problem-diagnosis/SKILL.md` names `diagnosis-critic-agent`; here the operator launches `customer-diagnosis-critic-agent`.
2. `problem-diagnosis/SKILL.md` §7 step 1 names `wiom-design-ux`, "the design-builder `doctrines/` folder" and the Technician Positioning Principles. Here those are `00-shared/skills/wiom-customer-ux/`, `00-shared/rulebook/doctrines/`, and **not a customer source** (a technician question hands off: `O-CSP-SURFACE`).
3. `problem-diagnosis/concept-format.md` lists §1–§12, §K, §F, §G and does **not** list **§L**, which `customer-system-design-lens` writes between §11 and §12. The lens declares the placement and the gap (its §1); the root `CHANGELOG.md` carries it as a proposal for the format's owner.
4. `problem-diagnosis` (its `SKILL.md` §4 and §7, `concept-format.md`) describes **one** concept. Since 2026-10-26 C3 writes **two** — the CSP builder's two-concept change, carried here as an overlay: `01-conceptual-design-agent/skills/customer-conceptual-design-agent/two-concepts.md` says how the vendored text reads for a pair (Gate C C-1–C-7, rule R12, Phase B per pair, the concept-format additions) and governs in this builder where they differ. The CSP builder made the same change inside its own (non-vendored) problem-diagnosis; when this manifest is re-pointed at the CSP V1.0/V2.0 folder, the overlay folds back into the vendored files and this item closes.
