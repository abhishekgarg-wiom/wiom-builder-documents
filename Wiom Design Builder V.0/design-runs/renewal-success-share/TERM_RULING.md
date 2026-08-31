# TERM_RULING — renewal-success-share (accumulating)

Lane L, language-agent. Rulings append as dated sections; none overwrites another.
Precedence note: a ruling binds copy-agent runs only via a locked glossary entry; until then it is advisory (copy-agent's own terminology lock governs inside its runs).

---

## 2026-08-27 — Term Ruling — feature-area term: "renewal" vs "recharge"

**[SUPERSEDED for CSP/technician scope — see the audience-scoped ruling of 2026-08-27 (later section). The evidence base below stands as the reservations of record; the customer-scope conclusion (रिचार्ज) stands.]**

- **Ruling: रिचार्ज (English form, where English is required: "Recharge")**
- **Scope:** CSP App surfaces (this run's target). The authority entry `Recharge | रिचार्ज` is app-wide in the glossary, so the ruling generalizes; customer-app strings were not checkable in this workspace (only CSP repo variants present).
- **Authority:**
  - Glossary, wiom-design-ux `glossary.md` § User Actions: `Recharge | रिचार्ज` — locked entry. **No "Renewal" entry exists in the glossary.**
  - copy-agent CSP language policy: allowed-English whitelist is exactly {NetBox, UPI, OTP, **Recharge**} (`copy-agent.md` C5/R3). "Renewal" is not whitelisted — English "Renewal" cannot appear on CSP surfaces at all.
  - Shipped usage: रिचार्ज appears **253 times across 51 files** in `wiom-csp-app-jul28`, including every relevant shipped label asset: `recharge_labels_v1.0_hi_en.json` (42, e.g. `recharge.released.title`: "रिचार्ज सफल"; `recharge.confirm.title.one`), `home_labels_hi_en.json` (8), `assurance_strip_labels_v1.0_hi_en.json` (20), `wallet_labels_v1.2_hi_en.json` (5, e.g. "रिचार्ज से कमाई").
  - **The schema→UI mapping is already shipped convention:** `home_labels_hi_en.json:634-639` renders the server states `reason.RENEWAL_DUE` → "रिचार्ज बाकी है" and `reason.RENEWAL_OVERDUE` → "रिचार्ज में देरी". Schema says RENEWAL; the user reads रिचार्ज. This run continues that convention, it does not arbitrate a live conflict.
  - Shipped en-side strings: zero occurrences of "renew/renewal" in any label JSON `en` value.
- **Rejected:**
  - रिन्यूअल — exactly **1 occurrence** in the entire repo, in `docs/features/foundation/CSP_App_Component_Registry_v1_1.md:354` (icon table "Renewal | रिन्यूअल"). A design-doc label, never a shipped string; contradicts the glossary and 253 shipped occurrences → registry drift, flagged L-1 below, not a candidate.
  - English "Renewal" — not in the CSP whitelist; zero shipped usage.
- **Collision check:**
  - This word, other meanings: searched रिचार्ज across the repo (253 hits) — all hits denote the same concept: paying/claiming to continue a customer connection's plan (flow labels, home reasons, assurance strip, wallet earnings-source "रिचार्ज से कमाई"). No second meaning found (specifically checked wallet: no "wallet top-up" sense).
  - This meaning, other words: रिन्यूअल (Component Registry only — the drift above); no third word found (searched रिन्यू/रिनुअल/रिनूअल variants: 0 further hits).
- **Boundary notes (not part of the ruling):**
  - Code/schema identifiers (`RENEWAL_DUE`, `renewal_flow_type`, `/renewal/trigger`, `feature/recharge*`) are code truth, not user-facing vocabulary. No rename implied or requested; this ruling governs surface vocabulary only.
  - Shipped "ISP रिचार्ज" (`home_labels_hi_en.json:546`) uses English "ISP", which the glossary keeps English but the CSP whitelist omits — this is the known standing whitelist-reconciliation item, already covered by the standing glossary change proposal; no new L-CONFLICT raised.
- **Flags:**
  - **L-1 (REGISTRY-DRIFT):** `CSP_App_Component_Registry_v1_1.md:354` icon row "Renewal | रिन्यूअल" contradicts glossary `Recharge | रिचार्ज` and all shipped usage. Registry amendments are ds-steward-agent's lane → route L-1 to ds-steward-agent post-run (expected fix direction: icon row term becomes रिचार्ज; English column per steward's registry conventions). *(Withdrawn by the later 2026-08-27 audience-scoped ruling — the registry row now matches the CSP-scope term.)*
- **Glossary impact:** none — `Recharge | रिचार्ज` is already locked. **This ruling therefore binds copy-agent immediately.**

---

## 2026-08-27 — Term Ruling — the acknowledgement artifact the CSP shares with the customer

- **Ruling: रसीद** (fixed term-phrase in this feature area, where disambiguation is needed: **रिचार्ज रसीद**)
- **Scope:** CSP App surfaces, including the shared artifact itself (it travels to the customer via WhatsApp share, so customers read this word too). Customer-app cross-check not possible in this workspace — noted for the glossary-lock reviewer.
- **Authority:**
  - wiom-design-ux Trust Building framework: the fear "सबूत कहाँ?" (where's proof?) is answered by "Full receipt + copy/share link" — the doctrine names the artifact a *receipt*.
  - Glossary: **silent** — no entry for receipt/acknowledgement/proof → NEW ENTRY proposed (see `GLOSSARY_CHANGE_PROPOSAL.md`, this run dir).
  - Shipped usage in the payment-document sense: none anywhere in the CSP repo (code truth confirms: no receipt artifact exists — that is what this run is building). रसीद is the default Bharat term for a money-proof document (kirana/agent/bill contexts), but see L-3.
- **Rejected:**
  - **सबूत** — already owns a different meaning in the CSP App: proof-of-work the CSP must submit with a task (`home_labels_hi_en.json:899` "इस काम में सबूत देना है"). Using it for a customer-facing artifact = one-word-two-meanings. (सबूत remains the *fear* word in doctrine; रसीद is the *artifact* that answers it.)
  - **पर्ची** — already owns a third meaning: the physical ID slip/sticker on a NetBox device (`netbox_swap_labels_hi_en.json:155` "…ID पर लगी पर्ची…"). Also connotes an informal slip, weak proof-value.
  - **पावती** — zero shipped usage; formal/postal register with comprehension risk for both CSP and customer; loses to रसीद on expected common usage (subject to L-3 validation).
  - **English "receipt" / "proof"** — not in the CSP whitelist {NetBox, UPI, OTP, Recharge}; barred on CSP surfaces.
- **Collision check:**
  - This word, other meanings: **collision found.** NetBox inventory already uses रसीद in the *goods-receipt* sense — `netbox_labels_v1.2_hi_en.json:762-772` (`inventory.bucket.pendingCspReceipt` / `pendingReceipt`: "रसीद बाकी") and `:2402-2408` (`netbox.v2.receipt.title`: "रसीद कन्फर्म करें" = scan the received NetBox). Two meanings would coexist → **L-2**, resolution direction below.
  - This meaning, other words: searched रसीद, पावती, सबूत, प्रूफ, पर्ची, and "receipt/invoice/txn/pdf" (via code-truth greps) — no existing word owns the payment-acknowledgement-document meaning in the CSP App. The meaning is unowned; रसीद claims it cleanly once L-2 resolves.
- **L-2 resolution direction (proposal, not an edit):** the payment-document sense wins रसीद — it is the primary Bharat meaning and the customer-facing one. The NetBox inventory concept "devices received from Wiom" should migrate off रसीद in a future copy-agent re-run; its sibling bucket labels already use the verb-family house style ("जमा करना बाकी", "देना बाकी" — shipped, cited), so a मिलना/प्राप्त verb-family term is the natural direction for that concept. Exact replacement labels are copy-agent's lane after glossary lock. Affected keys listed in `GLOSSARY_CHANGE_PROPOSAL.md`.
- **Flags:**
  - **L-2 (COLLISION):** रसीद double-meaning vs NetBox inventory goods-receipt labels (keys above). Owner: humans at glossary lock (accept usage rule + schedule NetBox copy-agent re-run) → then copy-agent.
  - **L-3 (UNVALIDATED):** Google Trends validation (रसीद vs पावती, spelling stability) could not be run in this environment. Required before glossary lock per wiom-design-ux Hindi-First rule; until validated the ruling stands on doctrine + register evidence only.
- **Glossary impact:** **NEW ENTRY proposed** — `Receipt | रसीद` with a sense-restricting usage rule; full entry, authority trail, affected strings, and exact skill-text diff in `GLOSSARY_CHANGE_PROPOSAL.md` (this run dir). **Until humans lock it, this ruling is advisory to copy-agent**; the run plan already gates stage 7 on the glossary lock (DESIGN_RUN_PLAN §3.3 lane L).

---

## 2026-08-27 — Term Ruling — feature-area term, audience-scoped: रिन्यूअल (CSP/technician) / रिचार्ज (customer) — SUPERSEDES the CSP-scope of the feature-area ruling above

- **Ruling: audience-scoped pair.** CSP and technician surfaces: **रिन्यूअल** (Devanagari; English reference form "Renewal"). Customer surfaces, including customer-co-audience surfaces rendered inside partner apps (shared artifacts, receipt capture regions): **रिचार्ज** (unchanged). The two scopes are disjoint by rule; the co-audience tiebreak (customer term wins on customer-read surfaces) is drafting resolution **R-A**, held for explicit confirmation at glossary apply (`GLOSSARY_CHANGE_PROPOSAL_2.md` §3).
- **Scope:** app-wide, partitioned by audience. This section supersedes the CSP-scope conclusion of the earlier feature-area ruling (this file, first 2026-08-27 section); that ruling's customer-scope conclusion and its entire evidence base stand.
- **Authority:**
  - **Lock-authority standing instruction** — Ashish Agrawal, 2026-08-27, via operator: "for CSP and technician surfaces the term is 'Renewal'; for customer surfaces it is 'recharge'", glossary addition pre-approved. A human lock instruction outranks this lane's evidence-based ruling; the ruling is applied, not relitigated.
  - Devanagari-form precedent: `CSP_App_Component_Registry_v1_1.md:354` ("Renewal | रिन्यूअल") — the sole in-repo रिन्यूअल occurrence, spelling adopted.
  - copy-agent CSP policy compatibility: resolved form is Devanagari, so the absence of Latin "Renewal" from the CSP whitelist is not a conflict; **no whitelist amendment needed** (`GLOSSARY_CHANGE_PROPOSAL_2.md` §1.1). No L-CONFLICT.
- **Rejected:**
  - Latin "Renewal" on CSP surfaces — not whitelisted; Devanagari suffices (कमीशन/कन्फर्म pattern).
  - रिन्युअल / रिनुअल / रिन्यूवल spellings — zero repo occurrences; no precedent (subject to L-UNVALIDATED below).
- **Collision check:**
  - This word, other meanings: रिन्यूअल — repo-wide grep, 1 hit (registry:354), same meaning. No other meaning owns the word. Clean.
  - This meaning, other words: रिचार्ज owns the identical meaning. The lock deliberately creates a **governed two-words-one-meaning partition** — an explicit, scoped exception to R2's many-words-one-meaning direction, carried in glossary text as Usage Rule 7 so the partition is rule-bound, not drift. Integrity condition: the scopes must stay disjoint (R-A defines the boundary); any surface carrying both words is a defect for future Term Audits. *(Granularity superseded 2026-08-31 — the integrity test is per-region, not per-screen; see the 2026-08-31 section below and PC-COPY-7, DESIGN_RUN_PLAN §10 item 4.)*
- **Reservations of record** (preserved per the lock instruction; not relitigated): 253 shipped रिचार्ज occurrences across 51 files (re-verified 2026-08-27); the shipped deliberate schema→UI mapping `reason.RENEWAL_DUE` → "रिचार्ज बाकी है" / `RENEWAL_OVERDUE` → "रिचार्ज में देरी" (`home_labels_hi_en.json:634-639`); whitelist "Recharge" membership. All now route to the scheduled shipped-strings term audit (`GLOSSARY_CHANGE_PROPOSAL_2.md` §4b), not to an immediate re-run.
- **Supersessions and withdrawals:**
  - Supersedes: CSP-scope of the first 2026-08-27 feature-area ruling (रिचार्ज on CSP surfaces).
  - Withdraws: **L-1 (REGISTRY-DRIFT)** — the registry icon row now matches the CSP-scope term; ds-steward notified via `GLOSSARY_CHANGE_PROPOSAL_2.md` §5.
  - Amends coherently: the रसीद compound becomes audience-scoped (customer/co-audience: रिचार्ज रसीद, unchanged incl. the shared artifact; CSP/technician-only disambiguation: रिन्यूअल रसीद) — `GLOSSARY_CHANGE_PROPOSAL_2.md` §1.3. No current CSP string uses either compound, so no re-resolution triggers from this amendment alone.
- **Flags:**
  - **L-UNVALIDATED:** रिन्यूअल spelling not Google-Trends-validated (environment limit); sole precedent registry:354. Recommend Trends before apply; waivable by lock authority (as L-3 was).
  - **L-COMPREHENSION (advisory):** shipped usage indicates रिचार्ज is the CSP's habitual word; रिन्यूअल comprehension for the CSP persona is unvalidated. Advisory only; the lock stands.
  - **R-A:** co-audience tiebreak (customer term on customer-read surfaces) requires explicit confirmation at apply — decides whether `recharge.receipt.label.amount` / `recharge.receipt.label.reference` join this run's re-resolution set.
- **Impact on this run (term-level; values are copy-agent's lane):** 11 of stage 7's 32 resolved strings carry रिचार्ज — **9 CSP-audience keys re-resolve** (`recharge.success.title`, `.title.reentry`, `.batchContext`, `.cta.continue`, `recharge.share.fallback.status`, `recharge.confirm.sheet.title`, `recharge.processing.title`, `recharge.fail.title`, `recharge.unknown.title`); **2 co-audience keys hold on R-A**; 21 unaffected; the 7 CM-STRINGS customer keys unaffected. SoT check: SC §2 register hints carry zero terms (R2 clean); SC prose citations at lines 34/193 go stale after apply → spec-author reconciliation bundled with PC-COPY-6; VS/MT/SLOT_KEY_MAP carry zero occurrences; `recharge.*` key namespace and `renewal-success` ids are code identifiers, unchanged. Full plan: `GLOSSARY_CHANGE_PROPOSAL_2.md` §4.
- **Glossary impact:** **NEW ENTRY (Renewal | रिन्यूअल) + CHANGE (Recharge scope) + CHANGE (Receipt compound) + NEW Usage Rule 7 proposed** — exact skill-text diff in `GLOSSARY_CHANGE_PROPOSAL_2.md` §6, pre-approved in substance, awaiting human application. **Until the diff is applied, copy-agent re-resolution does not start** (the lock instruction is standing, but binding on copy-agent flows through the applied glossary per this file's precedence note).

---

## 2026-08-31 — Amendment to the audience-scoped partition — integrity test granularity: per-REGION (supersedes the per-screen defect sentence of 2026-08-27) + O-TERM-APPEND (row 124) disposition

- **Ruling (granularity, not a new term):** the रिन्यूअल/रिचार्ज partition's integrity test is **per-region, never per-screen**. A region is an audience-scoped content area; the customer-read region types inside partner apps are Usage Rule 7's own enumeration: shared artifact, receipt capture region, customer-co-audience card. A CSP/technician screen embedding a customer-read region is **SANCTIONED co-occurrence** — रिन्यूअल in the CSP-audience regions, रिचार्ज inside the customer-read region. The Term-Audit defect test: a *region* whose words contradict its own audience (रिचार्ज in a CSP-audience region; रिन्यूअल anywhere the customer reads; both words inside one region) — never the mere presence of both words on one screen.
- **Supersedes:** the integrity-condition sentence of the 2026-08-27 audience-scoped section above ("any **surface** carrying both words is a defect for future Term Audits"), which read at screen granularity. Annotated in place per this file's pointer convention; original text preserved.
- **Scope:** app-wide — the granularity rule travels with the partition itself.
- **Authority:** PC gate record, `DESIGN_RUN_PLAN.md` §10 item 4 — **PC-COPY-7 (row 126) (A) RATIFIED per-region granularity** by the lock authority (Ashish Agrawal, Aug 31 2026, via operator); "Usage Rule 7 gains the co-occurrence clause"; the one-clause diff routed to this lane, riding O-TERM-APPEND (124). Origin instance: copy-agent amendment run A1 (plan §5n / row 126) — the renewal-success screen's CSP headline (रिन्यूअल) above the customer-read capture region's field labels ("रिचार्ज अमाउंट" / "रिचार्ज नंबर", held per confirmed R-A, row 119). Copy-agent recommended (A); the gate ratified it.
- **Collision check (delta only):** no new word, no new meaning — the governed two-words-one-meaning exception of 2026-08-27 is refined at its boundary test, not widened in vocabulary. Verified the clause sanctions co-occurrence only *across* an audience boundary within one screen; a single region carrying both words remains a defect in both directions, so R2's one-word-one-meaning discipline holds inside every region.
- **Flags:** none new. **TERM-AUDIT (row 123)** inherits the per-region test: the scheduled 253-occurrence sweep classifies each occurrence against its region's audience, and the A1 co-occurrence screen is conformant, not a finding.
- **String impact: zero.** No term value changes; §9.B's "any consequence of the PC-COPY-7 ruling" resolves to nil at string level — no copy-agent re-run arises from this ruling.
- **Glossary impact:** **CHANGE proposed** — one-clause extension of Usage Rule 7. Exact old→new skill-text diff in `GLOSSARY_CHANGE_PROPOSAL_3.md` (this run dir), marked **PRE-AUTHORIZED** per gate item 4; the operator applies on the lock authority's ruling. Per this file's precedence note, the per-region test binds Term Audits and copy-agent flows through the applied glossary text.

### O-TERM-APPEND (row 124) disposition

Row 124 (orchestrator observation §5l) recorded that the audience-scoped supersession ruling existed in `GLOSSARY_CHANGE_PROPOSAL_2.md` with no dated section appended to this accumulating file (file mtime then 14:45). Verified 2026-08-31: the ruling **is present** as this file's third dated section (2026-08-27, audience-scoped supersession) — the append convention's requirement is met in substance; if that append post-dated the §5l observation, its lateness is hereby on record. This 2026-08-31 section is the lane's on-record confirmation and itself carries the PC-COPY-7 amendment the gate routed to ride row 124. **Recommendation to the orchestrator: mark row 124 CLOSED** (the ledger is the orchestrator's file; this lane does not edit it).
