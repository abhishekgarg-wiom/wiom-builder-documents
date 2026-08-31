# **APPLIED — sitting §11 T3.3 Route A · applied by the operator to SC_DRAFT.md + SLOT_KEY_MAP.md (v1.1 → v1.2), Aug 31 2026 (authorization on record: `DESIGN_RUN_PLAN.md` §11, Ashish Agrawal, Aug 31 2026)**

# SoT AMENDMENT RIDER 1 — S8–S10 message-surface keys — renewal-success-share

**Drafted:** 2026-08-31 by spec-author-agent (amendment mode), on the sitting's standing instruction — not a new lock request. Authorization chain: sitting §11 **T3.3 = ROUTE A** ("spec-author mints SC §2 key rows (rider amendment)") · **T3.1** (M2/B1 partner messages covered as **CSP-register message surfaces**; CM-STRINGS closes completely) · **T3.2** (Usage Rule 7 wins on the bell — supersedes the shipped BSN grouped-form term convention for this event) · **CONFIRM** row (copy-agent v1.1 scope active — CH-13 Branch A applied).
**Amends (operator applies):** `SC_DRAFT.md` v1.1 → **v1.2** · `SLOT_KEY_MAP.md` v1.1 → **v1.2**. `VS_DRAFT.md` and `MODULE_TEMPLATE_DRAFT.md` are **not touched** (no on-screen slot, no §0E/§3.2/§3.3 consequence — B1/M2 behavior is already asserted in SC §4.3 BA-EV.1/BA-EV.2, unchanged).
**Hard-rule conformance:** keys minted per the shipped `recharge.*` convention (dotted lowercase segments, camelCase leaves; additions only); **zero values** — any Devanagari below is prose citation of a locked glossary rule or an upstream file, never a key value; **zero payload fields invented** — the §1.5 BSN shape is byte-identical, only its annotations change to stop contradicting the new registry rows.

---

## §1 — `SC_DRAFT.md` v1.1 → v1.2 diffs

### R-01 · NEW §2.8 — Message-surface keys (B1 bell / M2 push)

**Insert after §2.7 (Superseded keys), before the key-count cross-check line:**

> ## 2.8 — Message-surface keys (B1 bell / M2 push; audience: CSP; value owner: copy-agent under its v1.1 surface-scoped contract — sitting §11 T3.1/CONFIRM; W-10 wioms-way pass condition rides)
>
> Minted per sitting §11 **T3.3 Route A**. These are **not label-bundle keys**: B1/M2 `title`/`body` are server-composed (BSN §1.1/§3.2) — the registry row governs the contract (key + intent + envelope + register class) and the resolved value is **fed to the backend composer** by the value owner (COMMS §4 ownership wrinkle (a)), never resolved from the app bundle. One §1.5 payload shape serves both channels; each channel renders its own key pair (bell item composition per BSN §1.1; FCM data-message composition per BSN §3.2).
>
> **Term note (prose, not a hint):** CSP-audience surfaces — glossary **Usage Rule 7** applies (CSP-scope term). For the bell's grouped form, sitting §11 **T3.2** rules Usage Rule 7 **wins over the shipped BSN grouped-form convention** ("N रिचार्ज" shape, BSN §1.1) — the bell says रिन्यूअल; the shipped-side BSN copy-update rides the Builder-Mode backend brief + a term-audit row (T3.2's own routing). Term binding is the glossary's, never this column's.
>
> | Key | Semantic intent | Placeholders | Register hint | Source |
> |---|---|---|---|---|
> | `recharge.push.confirmRecorded.title` | M2 unseen-success push title: the confirm is recorded — count carried when grouped; **never customer names, never amounts — lock-screen-visible surface** (COMMS S8 privacy rule) | `{count}` (= §1.5 `grouped_count`; grouped form only — single-event form must read without it) | push title, lock-screen-visible; calm record register; no congratulation, no urgency, no fear; count-agnostic composition | SC §1.5 BSN payload contract (`event_type RECHARGE_CONFIRM_RECORDED`, FCM data message BSN §3.2); COMMS §4 S8 + M2 row; sitting §11 T3.1 + T3.3-A |
> | `recharge.push.confirmRecorded.body` | M2 push body: the रसीद-retrieval fact — ready to share whenever the CSP wants; a record, not a demand; **same lock-screen privacy constraint: no customer names, no amounts** | — | push body; calm record-keeping register; benefit-available framing without pressure; no congratulation, no urgency | same §1.5 contract; COMMS §4 S9 + M2 row ("no congratulation — Constitution §5; no urgency, no fear"); sitting §11 T3.1 + T3.3-A |
> | `recharge.bell.confirmRecorded.title` | B1 bell item title: retrieval record of the recorded confirm — count interpolated when the 1h window groups events | `{count}` (= §1.5 `grouped_count`) | bell item title; retrieval-record register (record, not news); quiet; count-agnostic composition | SC §1.5 BSN payload contract (bell item shape BSN §1.1, 1h `group_key`, 7-day read persistence per ATTENTION R-3); COMMS §4 S10; sitting §11 T3.1 + **T3.2** + T3.3-A |
> | `recharge.bell.confirmRecorded.body` | B1 bell item body: what tapping retrieves — the recorded set's रसीद via the §1.5 `deep_link` (re-entry mode); routing register, no claim beyond the record | — | bell item body; routing/retrieval register; quiet; no urgency | same §1.5 contract + COMMS §4 S10 ("same intent family as S8/S9, record register"); sitting §11 T3.1 + T3.3-A |
>
> **Envelopes (channel limits, carried verbatim from COMMS §4 — hard limits for the value owner):** S8 title ≤ ~30 Devanagari graphemes, collapsed-safe · S9 body ≤ ~45 Devanagari graphemes, collapsed-safe · S10 title/body per the BSN §1.1 item-shape envelope with grouped-count interpolation (no numeric bound exists in BSN to cite — none invented; the item shape governs).
>
> **Behavior unchanged:** send discipline, caps, TTL, cancel-on-seen and grouping stay exactly BA-EV.1/BA-EV.2 + INV-A1 — this section adds string contracts, zero behavior.

### R-02 · §1.5 — annotations reconciled to §2.8 (payload shape unchanged)

**(i) JSON `title`/`body` placeholder lines, old:**
> `"title": "[SERVER-COMPOSED — BSN; value owner per COMMS CM-STRINGS, not this registry]",`
> `"body": "[SERVER-COMPOSED — same]",`

**New:**
> `"title": "[SERVER-COMPOSED — BSN; value governed by §2.8: bell item renders recharge.bell.confirmRecorded.title, M2 push renders recharge.push.confirmRecorded.title — value owner copy-agent (sitting §11 T3.1/T3.3-A), fed to the backend composer]",`
> `"body": "[SERVER-COMPOSED — same, per-channel §2.8 .body keys]",`

**(ii) Third bullet, old:**
> "B1/M2 `title`/`body` are server-composed strings, **deliberately NOT in §2** — they are not label-bundle keys and their value owner is the CM-STRINGS human copy owner (COMMS §4)."

**New:**
> "B1/M2 `title`/`body` are server-composed strings, now **contract-registered in §2.8** (sitting §11 T3.3 Route A — supersedes this note's earlier exclusion): still not label-bundle keys — the value owner (copy-agent, CSP register, sitting §11 T3.1; CM-STRINGS **closed**) feeds the backend composer per COMMS §4 ownership wrinkle (a). Payload shape unchanged."

### R-03 · Key-count cross-check line

**Old:**
> "**Key-count cross-check:** 15 (§2.1) + 7 (§2.2) + 5 (§2.3) + 2 (§2.4) + 6 (§2.5) + 4 (§2.6) = **39 keys**, every one traced to a Hierarchy slot or a COMMS artifact slot in `SLOT_KEY_MAP.md`. No orphans minted."

**New:**
> "**Key-count cross-check:** 15 (§2.1) + 7 (§2.2) + 5 (§2.3) + 2 (§2.4) + 6 (§2.5) + 4 (§2.6) + 4 (§2.8) = **43 keys**, every one traced to a Hierarchy slot, a COMMS artifact slot, or a COMMS message slot (S8–S10) in `SLOT_KEY_MAP.md`. No orphans minted. (§2.7 lists superseded keys, outside the count; the §F ledgerLocator stays dormant and uncounted.)"

---

## §2 — `SLOT_KEY_MAP.md` v1.1 → v1.2 diffs

### R-04 · NEW section — message surfaces (insert between the `recharge-customer-list` table and "## Coverage cross-checks")

> ## Message surfaces (COMMS §4 slots — not hierarchy slots; declared per the toast/chrome convention)
>
> | COMMS slot | surface | SC key(s) | Notes |
> |---|---|---|---|
> | S8 | M2 push title | `recharge.push.confirmRecorded.title` | `{count}` = §1.5 `grouped_count`, grouped form only; lock-screen privacy rule rides the key |
> | S9 | M2 push body | `recharge.push.confirmRecorded.body` | — |
> | S10 | B1 bell item title + body | `recharge.bell.confirmRecorded.title` + `recharge.bell.confirmRecorded.body` | BSN item shape carries two fields — "two keys, one slot", declared here exactly as COMMS §4 defines S10 ("B1 bell title/body"); T3.2: Usage Rule 7 governs the grouped-form term |

### R-05 · Coverage cross-checks updated (count change explicit)

**Slot-coverage bullet, old:**
> "**Slot coverage:** every text-carrying slot in SCREEN_HIERARCHY.md appears exactly once above (28 slot rows incl. the re-entry headline variant row). …"

**New:**
> "**Slot coverage:** every text-carrying slot in SCREEN_HIERARCHY.md appears exactly once above (**28 hierarchy slot rows**, incl. the re-entry headline variant row — unchanged), **plus 3 COMMS message-slot rows (S8–S10, Rider 1)** which are message surfaces, not hierarchy slots. …" (rest unchanged)

**Key-coverage bullet, old ending:**
> "…**Dormant key declaration:** the prepared `recharge.success.commission.ledgerLocator` (Bundle §F) maps to **no slot** and joins no count until hierarchy-agent admits the locator (SA-UPSTREAM-3); active registry count remains 39."

**New ending:**
> "…**§2.8 message keys** (`recharge.push.confirmRecorded.title/.body`, `recharge.bell.confirmRecorded.title/.body`) map to the COMMS message slots S8–S10 in the message-surfaces table above — exactly once each, no hierarchy slot claimed. **Dormant key declaration:** the prepared `recharge.success.commission.ledgerLocator` (Bundle §F) maps to **no slot** and joins no count until hierarchy-agent admits the locator (SA-UPSTREAM-3); **active registry count 39 → 43 (Rider 1, +4 message keys)**."

### R-06 · Stale help rows (flagged by the bundle applier — CH-10 closure carried into the map)

**Line 41, old:**
> "| recharge-customer-list.fail-help | confirm-failed | `recharge.fail.help` | destination pending (SA-UPSTREAM-1) |"

**New:**
> "| recharge-customer-list.fail-help | confirm-failed | `recharge.fail.help` | destination = the shipped feature/support surface (PC gate §10 item 12, applied at the §11 lock — Bundle 1 CH-10; SA-UPSTREAM-1 closed at design level; code-truth verifies the route pre-build) |"

**Line 45, old:**
> "| recharge-customer-list.unknown-help | confirm-unknown | `recharge.unknown.help` | same open destination |"

**New:**
> "| recharge-customer-list.unknown-help | confirm-unknown | `recharge.unknown.help` | same resolved destination (CH-10 closure) |"

---

## §3 — Change ledger

| # | File · § | Change | Authority |
|---|---|---|---|
| R-01 | SC §2.8 (new) | 4 message-surface key rows minted for COMMS S8–S10: `recharge.push.confirmRecorded.title` / `.body`, `recharge.bell.confirmRecorded.title` / `.body` — key + intent + placeholders + register-class hint; lock-screen privacy constraint on both push keys; T3.2 term note as prose citing glossary Usage Rule 7, never a hint term | Sitting §11 T3.3 **Route A** + T3.1 (CSP-register surfaces; CM-STRINGS closes) + T3.2 (bell term); COMMS §4 S8–S10 rows + M2/B1 ladder rows; SC §1.5 BSN payload contract (BSN §1.1/§3.2); shipped `recharge.*` naming convention |
| R-02 | SC §1.5 | `title`/`body` annotations + the "deliberately NOT in §2" bullet reconciled to §2.8 — consequential self-consistency fix (QA-13 class), payload shape byte-identical, zero fields added | Entailed by T3.3-A; COMMS §4 ownership wrinkle (a) |
| R-03 | SC key-count | 39 → **43** (+4, §2.8); cross-check sentence extended to name COMMS message slots | R-01 |
| R-04 | MAP (new section) | 3 message-slot rows (S8, S9, S10) mapped to the 4 keys; S10 declared "two keys, one slot" per the BSN two-field item shape | R-01; map's own toast/chrome declaration convention |
| R-05 | MAP cross-checks | Slot count stated as 28 hierarchy + 3 message rows; active key count 39 → 43 explicit | R-01/R-04 |
| R-06 | MAP lines 41/45 | Help-row notes updated to the CH-10 closure (destination = shipped feature/support surface; SA-UPSTREAM-1 closed at design level) — stale rows flagged by the bundle applier | PC gate §10 item 12, applied at the §11 lock (Bundle 1 CH-10/CH-C7/CH-D4); applier's flag |

**Observed residuals — NOT drafted (outside this rider's authorization; route to the next housekeeping amendment):** (a) MAP line 5 preamble still says "…except §2.2-flagged rows whose value owner is the CM-STRINGS human copy owner" — stale after CH-13 Branch A + T3.1; (b) SC §4-end Open-flags **SA-COPY-OWNER** row still carries the pre-Branch-A ownership text ("value ownership sits with the CM-STRINGS human copy owner… Humans confirm the split at lock") — stale the same way; CM-STRINGS (ledger row 36) and W-10's owner-absence half also close per T3.1 and belong to the orchestrator's ledger flip, not this rider.

**Downstream:** the 4 new keys join the §B copy re-run batch (copy-agent v1.1, CSP register; W-10 wioms-way pass condition rides them per the CONFIRM row); values are fed to the backend composer — delivery mechanics ride the Builder-Mode backend brief (with the T3.2 BSN copy-update rider and the Q1(b) formatter question); CM-ROUTE/ME-EVENT-TRUTH-1 verification is untouched and still gates any behavior claim.

---

*End SOT_AMENDMENT_RIDER_1_DRAFT — renewal-success-share — PRE-AUTHORIZED per sitting §11 T3.3 Route A; the operator applies these diffs to `SC_DRAFT.md` (v1.1 → v1.2) and `SLOT_KEY_MAP.md` (v1.1 → v1.2). Drafted by spec-author-agent, Aug 31 2026.*
