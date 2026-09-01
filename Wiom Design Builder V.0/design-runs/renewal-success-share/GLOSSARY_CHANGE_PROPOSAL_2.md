# GLOSSARY_CHANGE_PROPOSAL_2 — Renewal | रिन्यूअल (NEW, audience-scoped) + Recharge & Receipt scope amendments

Drafted by language-agent, 2026-08-27, run `renewal-success-share`.
**Status: DRAFT — awaiting human application.** The substance is **pre-approved by the lock authority** (Ashish Agrawal, standing terminology rule, 2026-08-27, via operator): *CSP and technician surfaces say "Renewal"; customer surfaces say "recharge".* This document drafts the precise glossary form of that rule; it does not relitigate it. One drafting-level resolution point (**R-A**, §3) needs explicit confirmation at apply time.
Companion ruling: `TERM_RULING.md`, section dated 2026-08-27 (audience-scoped supersession).

---

## 1. Proposed entries and amendments

### 1.1 NEW entry — Renewal (glossary § User Actions, adjacent to Recharge; row position non-semantic)

| English | Hindi | Usage Rule |
|---------|-------|-----------|
| Renewal | रिन्यूअल | CSP and technician surfaces only — the partner-side term for the act the customer calls रिचार्ज (paying/claiming to continue a connection's plan). Always Devanagari; never on customer-audience or customer-co-audience surfaces. See Usage Rule 7. |

**Devanagari vs whitelist decision (resolved):** the CSP-surface form is **Devanagari रिन्यूअल**. Latin "Renewal" is NOT in copy-agent's CSP allowed-English whitelist {NetBox, UPI, OTP, Recharge}, and **no whitelist amendment is needed**, because no surface requires the Latin form — exactly the pattern of कमीशन/कन्फर्म/कैंसिल (Devanagari loanwords, no whitelist entry). Consequence noted, not proposed: the whitelist's "Recharge" member becomes vestigial for CSP-audience strings under the audience rule (it remains valid for customer-co-audience artifact surfaces); any whitelist cleanup rides the standing whitelist-reconciliation proposal, not this one.

**Spelling:** रिन्यूअल matches the only in-repo precedent (`wiom-csp-app-jul28/docs/features/foundation/CSP_App_Component_Registry_v1_1.md:354` — "Renewal | रिन्यूअल"). Variants रिन्युअल / रिनुअल / रिन्यूवल: zero repo occurrences. Google Trends spelling check not runnable in this environment → **L-UNVALIDATED** (waivable by the lock authority, as L-3 was for रसीद; recommended before apply).

### 1.2 CHANGE — Recharge (glossary § User Actions): customer scope + CSP/technician exception

| English | Hindi | Usage Rule |
|---------|-------|-----------|
| Recharge | रिचार्ज | Customer-audience surfaces only (customer app; customer-read artifacts and co-audience surfaces, e.g. the shared रसीद). On CSP and technician surfaces this concept is रिन्यूअल (see Renewal entry) — never रिचार्ज. See Usage Rule 7. |

### 1.3 CHANGE — Receipt (glossary § Payment & Billing): compound becomes audience-scoped

The just-locked entry's compound "रिचार्ज रसीद" was scoped to "recharge context"; under the audience rule the compound follows the audience of the surface it renders on:

- **Customer-audience / co-audience surfaces — including the shared artifact itself:** compound stays **रिचार्ज रसीद**. The artifact is read by the customer (COMMS receiver profile; SC §2.2 audience: CUSTOMER); the customer's word governs it.
- **CSP/technician-only surfaces needing disambiguation:** compound is **रिन्यूअल रसीद**. (This run's CSP strings use plain रसीद — the compound was reserved for the artifact — so no current CSP string uses either compound; this clause is forward-looking coherence, not a re-resolution trigger.)

### 1.4 NEW numbered Usage Rule (glossary § Usage Rules)

Rule 7, carrying the audience partition and its boundary tiebreak (see R-A, §3):

> **Renewal vs Recharge is audience-scoped** (lock ruling 2026-08-27): CSP and technician surfaces say रिन्यूअल; customer surfaces say रिचार्ज. Any surface the customer reads — even when rendered inside a partner app (shared artifacts, receipt capture regions, customer-co-audience cards) — follows the customer term रिचार्ज. Code identifiers, key namespaces, and schema enums (`recharge.*` keys, `RENEWAL_DUE`, routes) are not surfaces and never rename under this rule.

---

## 2. Authority trail

1. **Lock-authority standing instruction** — Ashish Agrawal, 2026-08-27, via operator: CSP/technician = "Renewal", customer = "recharge"; glossary addition pre-approved. This is the ruling authority; it supersedes the CSP-scope of the earlier evidence-based ruling (`TERM_RULING.md` §2026-08-27 feature-area).
2. Devanagari-form precedent: Component Registry v1.1 line 354 (sole in-repo रिन्यूअल occurrence — previously flagged L-1 REGISTRY-DRIFT, now **withdrawn**: the registry row agrees with the CSP-scope term).
3. copy-agent CSP language policy: whitelist check performed (§1.1) — no conflict once the form is Devanagari; **no L-CONFLICT raised**.
4. **Reservations of record** (drafter's evidence notes, preserved per the lock instruction, not relitigated):
   - 253 shipped रिचार्ज occurrences across 51 files in `wiom-csp-app-jul28` (re-verified today), including `recharge_labels_v1.0_hi_en.json` (42) and `assurance_strip_labels_v1.0_hi_en.json` (20) — all CSP-audience.
   - The shipped schema→UI mapping deliberately renders server states as the customer word on CSP surfaces: `home_labels_hi_en.json:634-639`, `reason.RENEWAL_DUE` → "रिचार्ज बाकी है", `reason.RENEWAL_OVERDUE` → "रिचार्ज में देरी". These now become term-audit backlog (§4b).
   - **L-COMPREHENSION (advisory):** shipped usage suggests रिचार्ज is the CSP's habitual word; रिन्यूअल comprehension for the CSP persona is unvalidated. Recommend a field/Trends check alongside the spelling check. Advisory only — the lock stands.
5. Workspace limits: customer app and technician app are not in this workspace; technician-surface and customer-surface shipped usage could not be cross-checked. Noted for the applier.

---

## 3. Resolution point R-A — co-audience tiebreak (confirm at apply)

The pre-approved rule partitions by audience but does not name the boundary case: **surfaces rendered in the CSP app but read by the customer** (the shared रसीद artifact; the receipt-card capture region whose field labels the customer reads standalone in ~10 s). Drafted resolution: **co-audience follows the customer term रिचार्ज** (Usage Rule 7), because the artifact's proof job is to the customer and "रिन्यूअल" on a customer-read proof would break receiver-baseline comprehension.

R-A decides whether this run's two co-audience keys re-resolve (§4a). Confirm or reverse at apply; the diff in §6 encodes the drafted resolution.

---

## 4. Impact plan

### 4a. THIS run (`renewal-success-share`) — stage-7 re-resolution after apply

Of stage 7's 32 resolved strings (`OUTPUT.md`), **11 carry रिचार्ज**. Split by audience:

**Re-resolve — 9 CSP-audience keys** (copy-agent re-run of affected keys only, post-apply; no strings proposed here — values are copy-agent's lane):

| # | Key | OUTPUT.md line |
|---|---|---|
| 1 | `recharge.success.title` | 27 |
| 2 | `recharge.success.title.reentry` | 28 |
| 3 | `recharge.success.batchContext` | 31 |
| 4 | `recharge.success.cta.continue` | 32 |
| 5 | `recharge.share.fallback.status` | 40 |
| 6 | `recharge.confirm.sheet.title` | 47 |
| 7 | `recharge.processing.title` | 57 |
| 8 | `recharge.fail.title` | 64 |
| 9 | `recharge.unknown.title` | 75 |

Term-level envelope note for the re-run: रिन्यूअल is 8 code points vs रिचार्ज's 7 (+1 per substitution). Tightest affected envelope: `recharge.success.title` at 48 cp against a 40–50 ceiling. All length verdicts are copy-agent's C-checks to re-run, not this document's.

**Hold pending R-A — 2 customer-co-audience keys** (stay रिचार्ज if R-A confirms as drafted; re-resolve only if R-A reverses): `recharge.receipt.label.amount` (line 35, "रिचार्ज अमाउंट"), `recharge.receipt.label.reference` (line 36, "रिचार्ज नंबर").

**Unaffected:** the remaining 21 in-scope keys (no रिचार्ज in value). The 7 out-of-scope CM-STRINGS keys (audience: CUSTOMER) are unaffected — their ruled term रिचार्ज रसीद stands under the customer scope, so the OUTPUT.md out-of-scope note (line 129) remains correct.

### 4b. Shipped strings — scheduled term-audit backlog, NOT an immediate re-run

The **253 shipped रिचार्ज occurrences across 51 files** become one backlog item: a scoped `TERM_AUDIT.md` sweep of `wiom-csp-app-jul28` that classifies every occurrence CSP-audience vs customer-co-audience under Usage Rule 7, then hands the CSP-audience set to copy-agent as module-batched re-runs on the lock authority's schedule. Named members: `recharge_labels_v1.0_hi_en.json` (42), `assurance_strip_labels_v1.0_hi_en.json` (20), `home_labels_hi_en.json` (8, incl. the `reason.RENEWAL_DUE`/`RENEWAL_OVERDUE` renderings), `wallet_labels_v1.2_hi_en.json` (5), `pickup_labels_v1.0_hi_en.json` (3), `restore_labels_v1.0_hi_en.json` (1), plus docs/maestro/code-literal occurrences to be triaged surface-vs-identifier in the audit. **No shipped string changes now.**

### 4c. Locked SoTs of this run — amendment check (performed)

| SoT | रिचार्ज exposure | Verdict |
|---|---|---|
| `SC_DRAFT.md` §2 register hints & semantic intents | **Zero term-carrying hints** (spec-author R2 verified across all 39 rows) | No drift; no amendment from hints |
| `SC_DRAFT.md` prose | 2 occurrences, both citations: line 34 ("Terms in prose above are TERM_RULING citations (रसीद, रिचार्ज)") and line 193 §2 header ("रिचार्ज is glossary-locked; the रसीद entry is pending human lock") | **Stale after apply** (unscoped रिचार्ज citation; रसीद already locked). Route to spec-author as a prose-citation reconciliation, bundled with the PC-COPY-6 housekeeping pass. No structural amendment |
| `VS_DRAFT.md`, `MODULE_TEMPLATE_DRAFT.md`, `SLOT_KEY_MAP.md` | Zero occurrences | No amendment |
| Key namespace `recharge.*`, screen id `renewal-success`, route/deep-link | Code identifiers, not surfaces (Usage Rule 7; house rule: keys never renamed) | Unchanged |

---

## 5. Downstream routing after apply

1. copy-agent: re-resolve the 9 keys in §4a (plus the 2 R-A keys only if R-A reverses); re-run C-checks.
2. spec-author-agent: SC prose-citation reconciliation (§4c), bundled with PC-COPY-6.
3. language-agent: shipped-strings `TERM_AUDIT.md` sweep per §4b, on schedule.
4. ds-steward-agent: L-1 REGISTRY-DRIFT withdrawal notice — the registry icon row (line 354) now matches the CSP-scope term; no registry fix needed.
5. CM-STRINGS human copy owner: no action — customer-audience keys keep रिचार्ज / रिचार्ज रसीद.

---

**Status: LOCKED & APPLIED — all §6 diffs applied to glossary.md on Aug 27 2026 by the operator on Ashish Agrawal's instruction. Guardrail R-A applied as drafted (customer-read surfaces in partner apps follow the customer term — shared artifact stays रिचार्ज रसीद); L-UNVALIDATED spelling check waivable, carried.**

## 6. Exact skill-text diff for human application

File: `/Users/wiom/.claude/skills/wiom-design-ux/glossary.md`

```diff
 ## User Actions

 | English | Hindi | Usage Rule |
 |---------|-------|-----------|
 | Choose/Select | चुनें | |
-| Recharge | रिचार्ज | |
+| Recharge | रिचार्ज | Customer-audience surfaces only (customer app; customer-read artifacts and co-audience surfaces, e.g. the shared रसीद). On CSP and technician surfaces this concept is रिन्यूअल (see Renewal entry) — never रिचार्ज. See Usage Rule 7. |
+| Renewal | रिन्यूअल | CSP and technician surfaces only — the partner-side term for the act the customer calls रिचार्ज (paying/claiming to continue a connection's plan). Always Devanagari; never on customer-audience or customer-co-audience surfaces. See Usage Rule 7. |
 | Book | बुक | |
```

```diff
-| Receipt | रसीद | Money-proof document only (payment/recharge acknowledgement, shown or shared as proof); compound in recharge context: रिचार्ज रसीद. Never for receiving goods/inventory. |
+| Receipt | रसीद | Money-proof document only (payment acknowledgement, shown or shared as proof). Never for receiving goods/inventory. Compound is audience-scoped (Usage Rule 7): customer-audience/co-audience surfaces incl. the shared artifact — रिचार्ज रसीद; CSP/technician-only surfaces needing disambiguation — रिन्यूअल रसीद. |
```

```diff
 6. When in doubt, validate with Google Trends for the more commonly used Hindi spelling
+7. **Renewal vs Recharge is audience-scoped** (lock ruling 2026-08-27): CSP and technician surfaces say रिन्यूअल; customer surfaces say रिचार्ज. Any surface the customer reads — even when rendered inside a partner app (shared artifacts, receipt capture regions, customer-co-audience cards) — follows the customer term रिचार्ज. Code identifiers, key namespaces, and schema enums (`recharge.*` keys, `RENEWAL_DUE`, routes) are not surfaces and never rename under this rule.
```

---

## 7. Apply checklist for humans

- [ ] Confirm or reverse **R-A** (co-audience tiebreak, §3) — decides whether the 2 hold keys join the re-run
- [ ] (Recommended) Google Trends spelling check: रिन्यूअल vs रिन्युअल — closes L-UNVALIDATED, or waive
- [ ] Apply diff §6 to `glossary.md`
- [ ] Trigger copy-agent re-resolution: 9 keys (§4a), +2 if R-A reversed
- [ ] Route spec-author SC prose reconciliation (§4c, with PC-COPY-6)
- [ ] Schedule the shipped-strings term audit (§4b) — explicitly NOT an immediate re-run
- [ ] Acknowledge L-COMPREHENSION advisory (no action required to apply)
