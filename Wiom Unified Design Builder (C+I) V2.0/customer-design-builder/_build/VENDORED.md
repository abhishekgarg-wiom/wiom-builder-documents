# Vendored-file manifest — Customer V1.0 (C+I)

Byte-identical copies of CSP-builder canon. **Never edited here** — changes route through the CSP home's channels; this copy is re-vendored after. `check_vendored.sh` beside this file compares every pair and exits 1 on any difference; run it (and re-vendor from CSP `main`) before declaring a tag merge-ready.

**CSP source of truth:** `wiom-tech/wiom-builder-documents`, folder `Wiom Design Builder V.0`, branch `main`.
**Vendoring baseline:** `f619a9f` (2026-10-14) — verified byte-identical on 2026-10-14 while building V1.0. Carried forward unchanged from the V.0 baseline `4abce0e` (2026-10-13); no file drifted between the two.

> **Why the sources still come from CSP *V.0*, not CSP V1.0.** The CSP builder's own V1.0 (C+I) is itself a DRAFT awaiting Ashish Agrawal's lock, and it carries these same files byte-identical from its V.0. Vendoring from the locked-in-practice V.0 keeps one upstream, not two. Re-point this manifest at `Wiom Design Builder V1.0 (C+I)/` only once that folder is locked.

| Vendored file (this folder) | CSP source path (under `Wiom Design Builder V.0/`) |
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

**Known accepted drift of reference, not bytes.** Three places where a vendored file's wording no longer matches this builder's structure. **None is fixed by editing the vendored file** — each is resolved by the alias table in the root `README.md`:
1. `problem-diagnosis/SKILL.md` names `diagnosis-critic-agent`; here the operator launches `customer-diagnosis-critic-agent`.
2. `problem-diagnosis/SKILL.md` §7 step 1 names `wiom-design-ux`, "the design-builder `doctrines/` folder" and the Technician Positioning Principles. Here those are `00-shared/skills/wiom-customer-ux/`, `00-shared/rulebook/doctrines/`, and **not a customer source** (a technician question hands off: `O-CSP-SURFACE`).
3. `problem-diagnosis/concept-format.md` lists §1–§12, §K, §F, §G and does **not** list **§L**, which `customer-system-design-lens` writes between §11 and §12. The lens declares the placement and the gap (its §1); the root `CHANGELOG.md` carries it as a proposal for the format's owner.
