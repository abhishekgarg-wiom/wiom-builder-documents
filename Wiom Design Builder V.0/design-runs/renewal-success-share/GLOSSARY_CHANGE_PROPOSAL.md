# GLOSSARY_CHANGE_PROPOSAL — Receipt | रसीद (NEW ENTRY)

Drafted by language-agent, 2026-08-27, run `renewal-success-share`.
**Status: LOCKED & APPLIED — diff §5 applied to glossary.md on Aug 27 2026 by the operator on Ashish Agrawal's lock instruction. L-3 (Google Trends check) waived by the lock authority; L-2 usage rule accepted; NetBox re-run (§3 keys) remains scheduled.**
Run-plan gate: must be human-locked before stage 7 (copy-agent) of this run (DESIGN_RUN_PLAN §3.3 lane L, §7).

## 1. Proposed entry

| English | Hindi | Usage Rule |
|---------|-------|-----------|
| Receipt | रसीद | Only for a money-proof document (payment/recharge acknowledgement shown or shared as proof). Never for receiving goods/inventory — that concept must use a different term. Feature-context compound: रिचार्ज रसीद. |

- **Meaning being claimed:** the artifact that answers the trust fear "सबूत कहाँ?" — a document/card proving money was received and the service action completed, shareable with the customer.
- **Section placement:** glossary § Payment & Billing.
- **Scope:** app-wide entry (as all glossary entries are); first consuming surface is CSP App (this run). Customer-app strings could not be cross-checked in this workspace — reviewer should confirm no conflicting customer-app usage before lock.

## 2. Authority trail

1. wiom-design-ux Trust Building framework: fear "सबूत कहाँ?" → design answer "Full receipt + copy/share link"; Transaction-ID-visible = proof feeling. The doctrine already names this artifact a receipt; it lacked a locked Hindi term.
2. Glossary today: silent on receipt/acknowledgement/proof (checked all sections of `glossary.md`).
3. Shipped usage, payment-document sense: none (code-truth confirmed ABSENT — no receipt artifact exists yet; `CODE_TRUTH_REPORT.md` row at line 19). The entry is genuinely new, not a codification of drift.
4. Alternatives rejected with evidence — सबूत (owns task proof-of-work: `home_labels_hi_en.json:899`), पर्ची (owns device ID-slip: `netbox_swap_labels_hi_en.json:155`), पावती (zero shipped usage, formal register), English "receipt"/"proof" (outside CSP whitelist {NetBox, UPI, OTP, Recharge}). Full ruling: `TERM_RULING.md`, section dated 2026-08-27.
5. **Validation gap (L-3, blocks lock):** Google Trends check (रसीद vs पावती; spelling stability) not runnable in this environment. Per the Hindi-First rule ("validate terminology via Google Trends"), run it before locking.

## 3. Known collision the usage rule resolves (L-2)

NetBox inventory currently uses रसीद in the goods-receipt sense, which the proposed usage rule forbids:

| File | Key | Current hi string |
|---|---|---|
| `wiom-csp-app-jul28/app/src/main/assets/netbox_labels_v1.2_hi_en.json:762` | `inventory.bucket.pendingCspReceipt` | "रसीद बाकी" |
| `…netbox_labels_v1.2_hi_en.json:770` | `inventory.bucket.pendingReceipt` | "रसीद बाकी" |
| `…netbox_labels_v1.2_hi_en.json:2402` | `netbox.v2.receipt.title` | "रसीद कन्फर्म करें" |
| (same keys recur at lines 2323, 2335, 2487, 2655) | — | "रसीद बाकी" |

Resolution direction (term-level only): the goods-received concept moves to a मिलना/प्राप्त verb-family term, consistent with the shipped sibling bucket style ("जमा करना बाकी", "देना बाकी"). Exact replacement strings are copy-agent's lane after this entry locks.

## 4. Affected shipped strings and locked modules → copy-agent re-runs after lock

| Module / SoT | Impact | Action after lock |
|---|---|---|
| NetBox labels (`netbox_labels_v1.2_hi_en.json`, keys in §3) | Violates new usage rule | copy-agent re-run, NetBox module, affected keys only |
| `recharge-batch-flow` (ISP_Recharge_Visual_Spec v1.1 LOCKED) | No string uses रसीद today; unaffected by the entry itself | none (this run's new surface consumes the entry via its own stage 7) |
| This run (`renewal-success-share`) | First consumer of the entry | stage 7 copy-agent run proceeds once SoTs + this entry lock |

No other shipped file contains रसीद (repo-wide grep, all CSP repo variants in the workspace).

## 5. Exact skill-text diff for human lock

File: `/Users/wiom/.claude/skills/wiom-design-ux/glossary.md`

```diff
 ## Payment & Billing

 | English | Hindi | Usage Rule |
 |---------|-------|-----------|
 | Pay/Payment | भुगतान | |
+| Receipt | रसीद | Money-proof document only (payment/recharge acknowledgement, shown or shared as proof); compound in recharge context: रिचार्ज रसीद. Never for receiving goods/inventory. |
 | Online | ऑनलाइन | |
```

(Row position within the table is non-semantic; placing after Pay/Payment keeps money-proof terms adjacent.)

## 6. Lock checklist for humans

- [ ] Run Google Trends: रसीद vs पावती (closes L-3)
- [ ] Confirm no conflicting customer-app usage of रसीद
- [ ] Accept usage rule (closes L-2 at the rule level)
- [ ] Apply diff §5 to `glossary.md`
- [ ] Schedule copy-agent re-run: NetBox module keys in §3
- [ ] Unblock this run's stage 7 (with the other SoT locks per DESIGN_RUN_PLAN §3.2)
