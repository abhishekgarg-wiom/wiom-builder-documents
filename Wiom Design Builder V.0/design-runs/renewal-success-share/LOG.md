# LOG — Copy Agent v1.0 — renewal-success-share

Run-time log per AGENT_STACK_FORMAT.md §8.2. Every STRUCTURAL decision carries an AUTHORITY citation (§12.4); STYLISTIC decisions carry a rationale. Decisions were logged as taken — nothing here is reconstructed after the fact.

**Agent:** Copy Agent v1.0 · **Stage:** 7 of the governed design run `renewal-success-share` · **Module:** Recharge (STANDARD_FLOW) — renewal-success extension
**Run date:** 2026-08-27 · **Launched by:** operator, on the human lock authority's (Ashish Agrawal's) instruction
**Run directory:** `/Users/wiom/csp app for review (14th Apr)/design-runs/renewal-success-share`

---

## 1. Boot sequence

| Step | File | Result |
|---|---|---|
| 1 | Agent spec (AGENT_SPEC + both SKILLS inline) | Read ✓ |
| 2 | On-disk companion package `/Users/wiom/wiom-agents-marketplace/copy-agent/` | **Present** — read `CONTEXT.md`, `LOG.md` (build-time decisions), `RUN.md`, `SKILLS_INDEX` content, `tone-register/SKILL.md`, `copy-patterns/SKILL.md` ✓ |
| 3 | CSP Persona doc (REFERENCE) | **Not found** at the pinned path — substitute applied, see D-2 and PC-COPY-4 |
| 4 | Wiom Copy/Text Guidelines §2.1–2.12, 3.3 (REFERENCE) | Read ✓ (founder-ratified 12 principles) + `writing-playbook.md` (wiom-design-ux) |

Build-time decisions carried into this run from the package LOG.md, and applied: JUDGMENT #1 B (आपका/आपकी **allowed**), JUDGMENT #2 A (forbidden-vocabulary blocklist **in force**), JUDGMENT #3 C (terminology lock folded into copy-patterns R15–R18b), override block format, §0E advisory-only, CTA rule split R3a/R3b, R18 glossary-first tiebreak, length severity split R20a/R20b.

## 2. Run-time protocol steps 1–4 (pre-answered by the operator on the human's behalf)

**Step 1 — Inputs for this run.** Provided:

| Role | Artifact | Path | Version / stamp | Conformance |
|---|---|---|---|---|
| SOURCE_OF_TRUTH | Surface Contract §2 (39-key Label Key Registry) | `SC_DRAFT.md` | LOCKED v1.0 · Ashish Agrawal · Aug 27 2026 (line 1) | PASS |
| SOURCE_OF_TRUTH | Visual Spec (incl. §7 length hand-off) | `VS_DRAFT.md` | LOCKED v1.0 · same stamp | PASS |
| SOURCE_OF_TRUTH | Module Template §0E + §3.2 + §3.3 | `MODULE_TEMPLATE_DRAFT.md` | LOCKED v1.0 · same stamp | PASS |
| SOURCE_OF_TRUTH (trio companion) | Slot→Key map | `SLOT_KEY_MAP.md` | LOCKED v1.0 · same stamp | PASS |
| REFERENCE | Glossary (incl. newly locked `Receipt \| रसीद`) | `/Users/wiom/.claude/skills/wiom-design-ux/glossary.md` | latest locked, mtime 2026-08-27T17:38:48 | — |
| REFERENCE | Term rulings (रिचार्ज / रसीद) | `TERM_RULING.md` | 2026-08-27 | — |
| REFERENCE | Wiom Copy/Text Guidelines §2.1–2.12, 3.3 | user-scope memory + `writing-playbook.md` | latest locked | — |
| REFERENCE | CSP persona (substitute) | `PERSONA_BRIEF.md` (run dir) | stage-1 artifact | — (see D-2) |
| ADVISORY (human-forwarded) | Wiom's Way scorecard PC-1…PC-5, W-1/W-2 | `WIOMS_WAY_SCORECARD.md` | stage 8 | — (see D-3) |

**Step 2 — Validation.**
- Module Template present with all three required sections (§0E, §3.2, §3.3) → **K1 did not fire**.
- All SoTs at latest locked version per line-1 stamps → **K0b did not fire**. See D-1 for the stamp-vs-body contradiction and PC-COPY-6.
- Pre-run md5: SC `21c53f17d70e8b06bd08da2e9aa464da` · VS `0f7d904ac9a3e6c051c59b4bda518169` · MT `72e433d99a09930072b1301cffb6196b` · SKM `c3f5b83528b6bf2183e72a02cf14190b`. Re-verified byte-identical before writing output → **K0a did not fire** (C23 PASS).
- Glossary answer for this run: **YES** — provided and applied (R18a active throughout).

**Step 3 — Output format.** Default confirmed: single `OUTPUT.md`; `## Resolved Labels` always; `## PC Requests` and `## Overrides` when non-empty. Two authorised additions, see D-4.

**Step 4 — Run-time instructions.** From the lock authority, via the operator: (a) treat `WIOMS_WAY_SCORECARD.md` PC-1…PC-5 as **human-forwarded advisory** — informing, never overriding, with tone-register outranking; (b) the celebration ban to enforce is tone-register's own (no बहुत बढ़िया / बधाई etc.), **not a blanket warmth ban** — warmth within register is permitted where a hint allows it; (c) this launch cannot hold a synchronous human conversation, so JUDGMENT items are raised as PCs with exact placement instead of stopping the run, all other kill conditions unchanged; (d) scope note — keys whose value owner SC §2.2 assigns to CM-STRINGS are listed, not resolved.

---

## 3. STRUCTURAL decisions (AUTHORITY required — §12.4)

**D-1 — Lock validated by line-1 stamp; in-body "DRAFT — NOT LOCKED" text treated as stale, not as a conformance failure.**
TYPE: STRUCTURAL. AUTHORITY: lock authority via operator — "the lock is by stamp — treat the stamps as authoritative"; line-1 stamps on all four SoTs read "LOCKED — v1.0 · locked by Ashish Agrawal (lock authority), Aug 27 2026". K0b therefore did not fire. The contradiction is preserved for downstream consumers as **PC-COPY-6**, since design-qa and ui-builder will re-encounter it.

**D-2 — CSP Persona doc absent; `PERSONA_BRIEF.md` accepted as this run's persona authority.**
TYPE: STRUCTURAL. AUTHORITY: AGENT_SPEC boot sequence — "CSP Persona doc — `/Users/wiom/wiom-agents-marketplace/agent-builder/` **or the version the human provides at run time**"; the human-designated run directory carries `PERSONA_BRIEF.md` as its locked stage-1 persona artifact. Verified absent at the pinned path (directory contains agent-builder skill files only), matching PERSONA_BRIEF §9 **P-MISSING-DOC**. No ABORT: the persona-derived machinery this agent actually consumes — forbidden vocabulary, allowed-English whitelist, Annu Bhaiya test, no-interpretation-on-primary — is inlined verbatim in the agent spec and was applied unchanged. Raised for ratification as **PC-COPY-4** so design-qa has a named version to cross-check.

**D-3 — Scorecard PC-1…PC-5 applied as advisory input only; tone-register outranks in every case.**
TYPE: STRUCTURAL. AUTHORITY: run-time instruction (a) from the lock authority; AGENT_SPEC input priority (SC §2 > VS > MT §0E > CSP Persona > Wiom Guidelines > Glossary — the scorecard is not in the priority chain and cannot outrank any of them). Disposition per proposal:
- **PC-1** (warm neighbour register on `success.title`, `.shareBenefit`, `receipt.share.cta`) → **applied within register**: `हो गया` in the headline is the CSP's own bankable word (PERSONA §6); the benefit line names the two-sided record. **Not applied** to `receipt.shared.badge`, where SC §2.1's hint is explicitly "completed-work register; **passive**" — SC §2 outranks the scorecard (see D-8).
- **PC-2** (explicit no-fault assurance) → **applied** to `recharge.fail.cause` and `recharge.share.fallback.status` via the Wiom canonical "आपकी कोई गलती नहीं है".
- **PC-3** (positive keep-the-app-open cue) → **applied** to `recharge.processing.body` as `ऐप खुला रखें`, not the shipped negation "ऐप बंद न करें". No duration claim.
- **PC-4** (finality frame before negation) → **applied** to `recharge.confirm.sheet.consequence`: `पक्का हो जाएगा`, zero negation, zero penalty vocabulary.
- **PC-5** (artifact + share-text keys) → **not copy-agent's**; routed in OUTPUT.md §Out-of-Scope Keys.
- **W-1/W-2 register floor** → honoured as warmth-within-register. The celebration ban enforced is tone-register R2/R5/R10 only: zero बधाई / बहुत बढ़िया / शाबाश / exclamation stacking. The retired `recharge.commission.title` = "बढ़िया!" was **not** reinstated — its energy was carried by the CSP's own vocabulary instead.

**D-4 — Two additions to the default output format, both explicitly authorised.**
TYPE: STRUCTURAL. AUTHORITY: (i) `## Out-of-Scope Keys` — run-time instruction (d) from the lock authority, "list out-of-scope keys explicitly rather than resolving them"; therefore not K0e scope expansion. (ii) `## Overrides` retained as an explicit nil return — coordinator instruction naming the section, and a reader cannot otherwise distinguish "none" from "not checked". No values are proposed for any out-of-scope key.

**D-5 — Scope boundary: 32 in-scope keys, 7 CM-STRINGS keys listed unresolved.**
TYPE: STRUCTURAL. AUTHORITY: SC §2.2 value-owner column ("**CM-STRINGS human copy owner, not copy-agent** — COMMS §4"); COMMS_SPEC §4 ("copy-agent's persona governance is CSP-only, so even if its scope extends, the receiver profile (PERSONA §4 baseline) governs these strings"); SC open flag SA-COPY-OWNER; run-time instruction (d). Arithmetic reconciled against SC §2's own cross-check: 15 + 5 + 2 + 6 + 4 = 32 in scope; §2.2 = 7 out of scope; 39 total ✓.

**D-6 — Superseded keys (SC §2.7) not resolved; the amendment mints no keys for copy.**
TYPE: STRUCTURAL. AUTHORITY: SC §2.7 (orphaned by Amendment 1 — "never renamed, never deleted"); SLOT_KEY_MAP coverage cross-check ("Superseded keys map to no slot"). `ISP_Recharge_Visual_Spec_v1.1_Amendment_1_DRAFT.md` was checked for label keys: it references only the ten superseded `recharge.confirm.*` / `.commission.*` / `.processing` / `.released.*` keys. Resolving any of them would be K0e scope expansion. Not done.

**D-7 — Glossary precedence (R18a) applied; every mapping used is recorded.**
TYPE: STRUCTURAL. AUTHORITY: copy-patterns R18a, C18. Applied: Receipt→रसीद · Recharge→रिचार्ज · Confirm→कन्फर्म · Cancel→कैंसिल · Check→चेक · Help→मदद · Send→भेजें · Copy→कॉपी · Total→कुल · Amount→अमाउंट · Pending→बाकी · Connection→कनेक्शन · View→देखें. `रसीद` used in plain form on CSP surfaces; the compound `रिचार्ज रसीद` is reserved for the artifact "where disambiguation is needed" (glossary usage rule + TERM_RULING) — that surface is CM-STRINGS'.

**D-8 — Where SC §2 register hints and the scorecard's warmth ask conflict, SC §2 wins.**
TYPE: STRUCTURAL. AUTHORITY: AGENT_SPEC input priority #1 (Surface Contract §2 is the meaning authority). Concretely: `recharge.receipt.shared.badge` stays neutral-passive (`भेजी गई`) against W-1's ask, because SC's hint reads "completed-work register; passive"; and `recharge.success.commission.recorded` stays strictly factual because SC's hint bars anything beyond server assertion.

**D-9 — Allowed-English whitelist outranks the glossary's keep-English notes.**
TYPE: STRUCTURAL. AUTHORITY: AGENT_SPEC §INSTRUCTIONS constraint + tone-register R3 + C5 (whitelist is exactly {NetBox, UPI, OTP, Recharge}); AGENT_SPEC outranks Glossary in the input priority chain. Consequence: the glossary's "Device ID | ID | Keep English" could not be used for `recharge.receipt.label.reference`, resolved as `रिचार्ज नंबर`; "WhatsApp | Keep English" could not be named in `recharge.receipt.share.cta`. This is the same standing whitelist-reconciliation item TERM_RULING already records for "ISP रिचार्ज" — no new conflict raised, per that ruling's own boundary note.

**D-10 — Brand named in Devanagari (व्योम), never in Roman.**
TYPE: STRUCTURAL. AUTHORITY: tone-register R3 / C5 — "Wiom" is not on the whitelist, so the Roman token is barred; `व्योम` is shipped Devanagari house usage (35 occurrences across `home_labels`, `install_labels_v1.4`, `netbox_labels_v1.2`, `pickup_labels_v1.0`, `assurance_strip_labels_v1.0`). Used only in `recharge.success.title` and `.title.reentry`, where BA-0E.1 requires the claim to be scoped to the Wiom-side record and never to the third-party portal.

**D-11 — `recharge.success.cta.continue` resolved descriptively, not as the bare glossary term `आगे बढ़ें`.**
TYPE: STRUCTURAL. AUTHORITY: SC §2.1 register hint "**descriptive** CTA; forward; low-pressure" (input priority #1) + VS §7 "descriptive CTA ≤4–5 words" + Wiom writing-playbook CTA anti-patterns, which names bare "आगे बढ़ें (proceed) — proceed to what?" as a vagueness anti-pattern. Glossary's Continue→आगे बढ़ें maps the generic verb; the meaning required here is "continue the batch to the next recharge", which the glossary does not map. R18a therefore does not bind, and the descriptive form `अगला रिचार्ज करें` (shipped precedent `recharge.released.cta.more`) is used.

**D-12 — R3a's `[verb] + करें` read as "आप-polite imperative", not as a literal `करें` requirement.**
TYPE: STRUCTURAL. AUTHORITY: copy-patterns R18a (glossary-supplied verbs bind) + Wiom Guidelines §2.5 CTA framework + writing-playbook CTA examples, none of which use करें ("होम पर जाएं", "परिवार को बताएं"). A literal reading would force ungrammatical Hindi on every non-करना verb the glossary itself mandates (भेजें, देखें, जाएं). Applied: `भेजें`, `देखें`, `जाएं` and `चाहिए` are accepted as imperative-class CTA structures alongside `करें`. Eight of the eleven CTAs still take the canonical `करें`.

**D-13 — A direct UI instruction is not "advisory phrasing" under tone R4 / C10; hedged prescription is.**
TYPE: STRUCTURAL. AUTHORITY: tone-register R4 names its target set precisely — "you should", "make sure", "करना चाहिए" — i.e. hedged prescription, not direct instruction; Wiom Guidelines §2.12 requires a next action on recoverable states; scorecard PC-3 (human-forwarded) asks for exactly this cue. Applied to `ऐप खुला रखें` in `recharge.processing.body`. **Enforced in the other direction on the same run:** a `confirm.sheet.consequence` draft ending "ऊपर की लिस्ट एक बार देख लें" was rejected as advisory under R4/C10 and rewritten as a consequence ("ऊपर जो दिख रहा है, वही दर्ज होगा"). The distinction is that the rejected form told the CSP to perform a check; the accepted form states what will happen.

**D-14 — Surface-pattern mapping declared for all 32 keys (taxonomy gap).**
TYPE: STRUCTURAL. AUTHORITY: VS §7 surface-type column + SC §2 register hints, mapped to the nearest copy-patterns structure; raised for ratification as **PC-COPY-5**. Full mapping in §5 below. C2 was run against this declared mapping.

**D-15 — `recharge.fail.help` and `recharge.unknown.help` resolve to the same string; no override raised.**
TYPE: STRUCTURAL. AUTHORITY: copy-patterns R15 — "IF same SC state appears on multiple surfaces → string MUST match across surfaces UNLESS override declared". Same meaning (reach a human about an unresolved money state), same register hint, two surfaces → matching strings is the compliant outcome, and R16/R17 are not triggered because there is no divergence. Conversely `recharge.success.cta.done` and `.cta.home` were deliberately **differentiated**, because they are two distinct server-selected states and collapsing them into one display string would breach the "never merge distinct states" prohibition.

---

## 4. STYLISTIC decisions (rationale)

**S-1 — Count-agnostic head-noun construction, so one key serves n=1 and n>1.** `{count} कनेक्शन का रिचार्ज …` makes the verb agree with singular रिचार्ज. Rationale: SC §2 registers exactly one key per headline with a `{count}` placeholder, and minting `.one`/`.other` variants would be key invention (R14/K4). The shipped bundle solves it identically — `recharge.confirm.title.one` and `.other` carry byte-identical Hindi. Applied to `success.title` and `confirm.sheet.title`; verbless forms (`… दर्ज`, `… अभी बाकी`) achieve the same for `title.reentry` and `batchContext`.

**S-2 — `दर्ज` locked as this run's term for "recorded" (R18b first-occurrence).** No glossary entry exists for record/recorded. `दर्ज` is spoken Bharat Hindi (FIR दर्ज, शिकायत दर्ज) and shipped ("आगमन दर्ज नहीं हो पाया", "विवाद दर्ज करें", "GPS दर्ज"). Chosen over `रिकॉर्ड` for the verb sense; `रिकॉर्ड` is retained only as the *noun* in `shareBenefit` ("रिकॉर्ड रहेगा", shipped precedent "आपकी सहमति रिकॉर्ड हो गई"). Used consistently across 8 keys. Critically, `दर्ज` claims a **record**, never a success — which is exactly the H-4 / INV-T3 scoping the module is built around.

**S-3 — `सबूत` avoided as a common noun.** TERM_RULING records that सबूत already owns proof-of-work in the CSP app (`home_labels_hi_en.json:899` "इस काम में सबूत देना है"). Using it in `shareBenefit` would create one-word-two-meanings. The benefit is stated concretely instead ("ग्राहक और आपके पास रिकॉर्ड रहेगा"). सबूत remains the *fear* word in doctrine; रसीद is the artifact that answers it.

**S-4 — `लिस्ट` / `सूची` avoided entirely in `confirm.sheet.consequence`.** The glossary maps List→सूची (R18a would bind), but सूची reads literary against C9, while the shipped screen one tap earlier says "कनेक्शन लिस्ट". Rather than resolve a tension that is not this run's to arbitrate, the string was rewritten to need neither word ("ऊपर जो दिख रहा है"). No flag raised — nothing was violated.

**S-5 — `आपका/आपके/आपकी` used only where ownership framing is sincere.** Guidelines §2.11: "Use possessive only where sincere ownership framing is intended", and JUDGMENT #1 B permits the forms. Applied on his money and his claim (`processing.title`, `fail.title`, `fail.safety`, `unknown.title`, `fail.cause`, `fallback.status`, `shareBenefit`), never as filler. The glossary's Your→अपना is reflexive and ungrammatical in these constructions.

**S-6 — `अन्य` in `cta.done` accepted despite a mildly Sanskritic register.** Shipped twice in this exact module (`recharge.released.cta.otherTasks`, `recharge.commission.cta.otherTasks`); the spoken alternative `बाकी` is already locked to "pending" in `batchContext` and would collide. Noted under C9, cleared.

**S-7 — Emotional vocabulary removed from `unknown.safety`.** A draft ending "…दो बार कन्फर्म होने का **डर** नहीं रहेगा" was rewritten to "…दो बार कन्फर्म नहीं होगा" under tone R9 / C14: naming fear to dispel it still introduces it. The mechanical statement is stronger and more truthful.

**S-8 — Retry CTA shortened from the shipped house phrase.** Shipped "दोबारा कोशिश करें" is 17 chars against VS §7's **≤14 hard cap** for side-by-side sheet CTAs. Resolved `दोबारा करें` (11), keeping the shipped house word for retry.

---

## 5. Pattern mapping applied (per D-14, ratification pending PC-COPY-5)

| Pattern | Structure | Keys |
|---|---|---|
| R1 badge | `[state]` | `receipt.shared.badge` · `processing.title` · `unknown.title` |
| R2 banner | `[state] + [effect]`, ` — ` separator | `success.title.reentry` |
| R3a/R3b CTA | `[verb]` imperative, ≤5 words | `success.cta.continue` · `.done` · `.home` · `receipt.share.cta` · `share.fallback.cta` · `confirm.sheet.commit` · `.cancel` · `fail.cta.retry` · `.dismiss` · `fail.help` · `unknown.cta.recheck` · `unknown.help` |
| R5 summary | `[magnitude]` | `success.commission.recorded` · `success.batchContext` |
| R6 consequence | `[what will happen]` | `success.shareBenefit` · `confirm.sheet.title` · `.consequence` · `processing.body` · `unknown.safety` |
| R7 field label | `[what this number is]` | `receipt.label.amount` · `receipt.label.reference` · `confirm.sheet.total` |
| R8 blocked reason | `[fact] + [timing if available]` | `share.fallback.status` · `fail.safety` · `fail.cause` |
| R9 success toast | `[what happened]` | `success.title` |
| R10 failure toast | `[what failed]` | `fail.title` |
| R1 (meta half) | `[when]` beside the badge's `[state]` | `receipt.shared.meta` |

R4 (transaction row) and R11 (empty state) are unused — this module has no such surface. `renewal-success` owns no loading, error, empty, blocked, or offline state (VS §4.6; INV-R1), so no copy is owed for them.

## 6. Consistency audit (R15 / R16 / R18a / R18b)

One word, one meaning — verified across all 32 strings: `दर्ज` = recorded · `रिचार्ज` = the recharge · `रसीद` = receipt artifact · `कन्फर्म` = confirm · `कमीशन` = commission · `अमाउंट` = money quantity · `चेक` = check · `भेजें/भेजी` = send · `मदद` = help · `बाकी` = pending · `गलती` = fault · `पक्का` = final/certain · `व्योम` = the brand.
Same state, same string — `fail.help` / `unknown.help` match (D-15). Distinct states kept distinct — `cta.done` / `cta.home`.
**Divergences requiring an override declaration: zero.** `## Overrides` is a nil return.

## 7. Annu Bhaiya test (C28) — applied per string

Every string was tested against the question "would the CSP ask *मतलब?*". All 32 pass. Supporting evidence, not substitutes for the test: 24 of 32 use vocabulary attested in the shipped label bundles this CSP reads daily (रिचार्ज, कनेक्शन, कमीशन, कन्फर्म, दर्ज, बाकी, चेक, दोबारा, मदद, अमाउंट, नंबर, सुरक्षित, गलती); `recharge.unknown.title` has a near-verbatim shipped sibling ("आपका भुगतान चेक किया जा रहा है"); PERSONA §4 confirms रिचार्ज / कमीशन / कनेक्शन as known loanwords. Two strings were rewritten *because* of this test rather than a mechanical rule: a `shareBenefit` draft using "दोनों के पास" was rejected (ambiguous referent — दोनों मतलब?) and made explicit as "ग्राहक और आपके पास"; and the shipped-style vague `प्रोसेस हो रहा है...` was replaced by a title that names the actual work.

## 8. Truth-discipline verification (the module's spine)

| Invariant / boundary | Verification |
|---|---|
| INV-T1 — no success claim before release succeeds | No resolved string on any pre-release surface (confirm sheet, processing) claims commission or success. `confirm.sheet.title` was deliberately resolved scope-only for this reason → PC-COPY-1 |
| INV-T2 — commission renders only server-asserted fields, no delivery promise | `commission.recorded` = `₹{amount} कमीशन दर्ज हो गया` — amount + state, nothing more. The shipped "कुछ समय में ट्रांसफर हो जाएगा" is not reproduced in any form |
| INV-T3 / H-4 / BA-0E.1 — Wiom-side record only, never portal success | `व्योम में दर्ज` in both headlines. No string anywhere attests the third-party portal |
| INV-T4 — amount/commission privacy | Commission appears in exactly one key, on a CSP-only surface. `receipt.label.amount` names the customer's money (`रिचार्ज अमाउंट`), never commission |
| MT §3.3 truthful-promise boundaries | `fail.safety` asserts only nothing-recorded + money-safe + selections-kept; no follow-up, notification or auto-retry is promised anywhere (ATTENTION R-4 silence holds). `unknown.safety` asserts no failure and promises no notification. No string promises permanent retrievability |
| MT §0E absolute bans | Zero penalty vocabulary (जुर्माना class) anywhere in the confirm/failure family ✓. Zero congratulation/celebration register ✓ |

## 9. Checks C1–C28

| Check | Severity | Result | Evidence |
|---|---|---|---|
| C1 — every VS label key resolved | S1 | **PASS (in scope)** | 32/32 in-scope keys resolved. The 7 §2.2 keys are excluded by value ownership, not left undone — listed in OUTPUT.md with authority (D-5) |
| C2 — every string matches its surface pattern | S1 | **PASS** | Against the declared mapping in §5; ratification pending PC-COPY-5 |
| C3 — zero keys absent from SC §2 | S1 | **PASS** | All 32 keys copied verbatim from SC §2.1/§2.3/§2.4/§2.5/§2.6. Zero invented, zero renamed, zero aliased, zero merged |
| C4 — zero कृपया / ध्यान दें / बधाई / जल्दी करें / Oops | S1 | **PASS** | Full-text scan of all 32 strings: zero occurrences |
| C5 — zero English outside {NetBox, UPI, OTP, Recharge} | S1 | **PASS** | Zero Roman-script tokens in any string. Only Devanagari, `₹`, and SC-registered placeholder names `{count}` `{amount}` `{when}` (contract tokens, not copy). See D-9, D-10 |
| C6 — same SC state → same string | S1 | **PASS** | §6 audit; `fail.help` = `unknown.help` |
| C7 — override block format | S1 | **PASS (vacuous)** | Zero overrides |
| C8 — traceability to SC key + VS placement + §0E | S1 | **PASS** | Every OUTPUT row carries key, English meaning, slot + component + state, and its §0E/invariant tie |
| C9 — no literary Hindi | S2 | **PASS (noted)** | `सुरक्षित`, `अन्य` reviewed — both shipped house usage (S-6). `प्रत्याहार` / `हेतु` / `उपलब्ध` / `कार्रवाई` / `पुष्टि` classes all avoided |
| C10 — no advisory phrasing | S1 | **PASS** | One draft rejected and rewritten (D-13). `ऐप खुला रखें` cleared as direct instruction under the recorded reading |
| C11 — no celebratory phrasing | S1 | **PASS** | Zero बधाई / बहुत बढ़िया / शाबाश / exclamation marks. Warmth carried lexically (D-3) |
| C12 — no explanatory text on primary surfaces | S1 | **PASS** | Badge = 2 words, state only; all 12 CTAs ≤3 words; no banner surface in this module |
| C13 — no formal address | S1 | **PASS** | Zero श्रीमान / महोदय |
| C14 — no emotional appeal | S1 | **PASS** | `डर` removed (S-7). Zero urgency, fear, pride or countdown framing |
| C15 — CTA ≤5 words, casing per Guidelines §2.5 | S2 | **PASS** | All 12 CTAs are 2–3 words. Hindi carries no case (§2.5); no Roman tokens needing Title/Sentence casing |
| C16 — PC on unclear SC meaning, exact key | S1 | **PASS** | PC-COPY-1 (exact key + exact envelope) |
| C17 — PC on ambiguous VS context, exact placement | S1 | **PASS** | PC-COPY-2 and PC-COPY-3, both with exact slot + component + state |
| C18 — glossary precedence over first-occurrence | S1 | **PASS** | 13 mappings applied (D-7); the two non-applications are recorded with authority (D-9, D-11) |
| C19 — first-occurrence consistency where no glossary | S1 | **PASS** | §6 audit; `दर्ज` locked at first occurrence (S-2) |
| C20 — length <10% over VS limit | S2 | **FLAG ×1** | `recharge.success.title.reentry` — 39 cp before `{when}`; breaches the 40–50 envelope if `{when}` renders >17 chars. Rewrite already applied (verbless, brand retained, `कनेक्शन का` dropped) to buy maximum headroom. Root cause is an uncontracted field → PC-COPY-2 |
| C21 — length ≥10% over VS limit | S1 | **PASS** | Every string measured against its VS §7 hard limit; zero exceed. Hard caps verified: `confirm.sheet.commit` 12/14, `.cancel` 11/14, `fail.cta.retry` 11/14, `.dismiss` 9/14 |
| C22 — SoT versions at or above minimum | S1 | **PASS** | All four SoTs LOCKED v1.0, Aug 27 2026 (D-1) |
| C23 — inputs unmodified during run | S1 | **PASS** | md5 re-verified byte-identical post-resolution, pre-write |
| C24 — zero agent-resolved JUDGMENT | S1 | **PASS** | Six items surfaced as PCs with options + a recommendation; none self-resolved. §7.5 honoured — no "you decide" was accepted as permission |
| C25 — zero unrequested artifacts | S1 | **PASS** | `OUTPUT.md` + `LOG.md` only. Both output sections beyond the default are explicitly authorised (D-4) |
| C26 — every STRUCTURAL decision has AUTHORITY | S1 | **PASS** | D-1…D-15, each with a cited authority |
| C27 — zero PENDING/TBD placeholders | S1 | **PASS** | All 32 strings are final. PCs carry recommendations, never placeholder copy |
| C28 — Annu Bhaiya test applied and logged | S2 | **PASS** | §7, per string, with the two rewrites it forced |

## 10. Kill conditions

K0a not fired (C23) · K0b not fired (D-1, C22) · K0c not fired (C24) · K0d not fired (C8) · K0e not fired (D-4, D-6, C25) · K1 not fired (§0E + §3.2 + §3.3 all present) · K2 not fired (SC meanings resolvable; the one genuine conflict is PC-COPY-1, raised not guessed) · K3 not fired (PC-COPY-2/3 raised with exact placement) · K4 not fired (**zero keys invented** — every required meaning was covered by an existing SC key).

---

## Conformance stamp

**Artifact:** `OUTPUT.md` — renewal-success-share (32 resolved labels, 6 PC requests, 0 overrides, 7 out-of-scope keys listed)
**Agent:** Copy Agent v1.0 · **Run date:** 2026-08-27 · **Format:** AGENT_STACK_FORMAT.md v2.4

**Inputs consumed:** SC_DRAFT.md LOCKED v1.0 · VS_DRAFT.md LOCKED v1.0 · MODULE_TEMPLATE_DRAFT.md LOCKED v1.0 (§0E/§3.2/§3.3) · SLOT_KEY_MAP.md LOCKED v1.0 · glossary.md (latest locked, incl. `Receipt | रसीद`) · TERM_RULING.md · Wiom Copy/Text Guidelines §2.1–2.12, 3.3 · PERSONA_BRIEF.md (persona substitute, D-2) · WIOMS_WAY_SCORECARD.md (advisory, D-3)

**Checks run:** 28 of 28
**Result:** 0 × S1 · 2 × S2 (C20 length-flag on `title.reentry`; C9 register note on `अन्य` / `सुरक्षित`, both cleared as shipped house usage)

# CONFORMANCE: CONDITIONAL PASS

Output emitted with conditions:
1. **PC-COPY-1…6 answered at the next gate.** PC-COPY-2 must be answered before `recharge.success.title.reentry` and `recharge.receipt.shared.meta` are built — both are contingent on a `{when}` format the contract does not yet bound.
2. **The 7 CM-STRINGS keys remain unowned.** SA-COPY-OWNER / W-10 stay open; no build may resolve them from this file.
3. **`recharge.unknown.safety`'s double-claim reassurance is true only while INV-C4 (idempotency) holds.** If the backend declines idempotency under SA-ENDPOINT-NEEDED-4, that string must be re-resolved.
4. **`recharge.fail.help` / `recharge.unknown.help` strings are resolved; their destination is not** (SA-UPSTREAM-1). Per scorecard W-4, a help affordance leading nowhere is a larger trust withdrawal than none — a ship condition upstream of copy.

**OUTPUT GATE:**
✅ No S1 check failures · ✅ No kill conditions triggered · ✅ Zero keys invented, renamed, aliased or merged · ✅ Every STRUCTURAL decision carries AUTHORITY · ✅ Zero unresolved JUDGMENT items self-decided — all six surfaced as PCs with options and a recommendation
→ **Output emitted.**

---

*End LOG.md — Copy Agent v1.0 — renewal-success-share, stage 7.*

---
---

# AMENDMENT RE-RUN A1 — 2026-08-27 — term re-resolution under glossary Usage Rule 7

Appended, not overwritten. The stage-7 log above stands as the record of the original run; this section records only what A1 changed and why.

## A1.1 — Trigger and mandate

| Item | Value |
|---|---|
| Trigger | Lock authority (Ashish Agrawal) issued the audience-scoped term ruling **after** the original stage-7 run completed. Glossary diff LOCKED & APPLIED (`GLOSSARY_CHANGE_PROPOSAL_2.md` line 114). |
| Ruling record | `GLOSSARY_CHANGE_PROPOSAL_2.md` (§1.1–1.4, §3 guardrail R-A, §4a impact list) + `TERM_RULING.md` §2026-08-27 audience-scoped section, which **supersedes** the CSP scope of the earlier रिचार्ज ruling in the same file |
| Binding mechanism | `TERM_RULING.md` line 4 precedence note: *"a ruling binds copy-agent runs only via a locked glossary entry"*. The entry is now locked → the ruling binds. Confirmed present in the glossary at run time (see A1.2). |
| Mandate (operator, relaying) | Re-resolve **only** the 9 named CSP-audience keys; **hold** the 2 customer-co-audience receipt keys per R-A; leave the other 21 in-scope and 7 out-of-scope keys untouched; re-run all conformance checks on the 9; update OUTPUT.md in place; append this log. |
| Run-time instruction recorded | As above — narrow scope, term-only. Explicit envelope caution given: रिन्यूअल is +1 cp vs रिचार्ज and `recharge.success.title` sat at 48/50. |
| Protocol deviations | The three recorded deviations of the original run **stand unchanged** (JUDGMENT → PC; lock validated by line-1 stamp; scorecard PC-n advisory only). |

## A1.2 — Input validation (C22, C23, K0a, K0b)

**SoTs — re-verified byte-identical to the original run's recorded pre-run hashes:**

| SoT | md5 (A1, pre- and post-resolution) | Original run's recorded md5 | Verdict |
|---|---|---|---|
| `SC_DRAFT.md` | `21c53f17d70e8b06bd08da2e9aa464da` | identical | UNCHANGED |
| `VS_DRAFT.md` | `0f7d904ac9a3e6c051c59b4bda518169` | identical | UNCHANGED |
| `MODULE_TEMPLATE_DRAFT.md` | `72e433d99a09930072b1301cffb6196b` | identical | UNCHANGED |

All three carry the line-1 stamp `**LOCKED — v1.0 · locked by Ashish Agrawal (lock authority), Aug 27 2026…**` → **K0b did not fire**. Hashes re-verified after resolution and before writing output → **K0a did not fire** (C23 PASS). Module Template present → **K1 did not fire**.

**Glossary (REFERENCE, R18a authority):** `/Users/wiom/.claude/skills/wiom-design-ux/glossary.md`, md5 `4ecc41d26dff939c6445d83587f49654`. Verified to contain, at run time: the new `Renewal | रिन्यूअल` row, the audience-scoped `Recharge` row, the audience-scoped `Receipt` compound, and **Usage Rule 7** (line 211). The amendment was not taken on the operator's description alone — the applied file was read and the four diff hunks confirmed present.

**D-A1.1 — STRUCTURAL — no SoT amendment was triggered by the ruling.** Verified independently rather than inherited from `GLOSSARY_CHANGE_PROPOSAL_2.md` §4c: SC §2 register hints for all 9 keys were read (SC lines 201, 202, 205, 206, 214, 237, 247, 254, 265) and **carry zero feature-area terms** — they constrain register only ("screen-header; calm relief; factual; no celebration; no portal overclaim"). So no re-resolved string contradicts an SC hint, and no SC amendment is owed. **AUTHORITY:** SC_DRAFT.md §2 rows, read directly.

## A1.3 — Resolution decisions

**D-A1.2 — STRUCTURAL — minimal-change discipline: substitute the term, preserve the composition.** Every one of the 9 strings retains its prior composition, pattern mapping, scoping, register and warmth decisions; only the feature-area term changed. No sentence was re-drafted, shortened or re-framed under cover of the amendment. **AUTHORITY:** run-time mandate ("re-resolve ONLY these 9 keys **under the new rule**") + AGENT_SPEC K0e (scope expansion → ABORT). Re-opening settled compositions would also have pre-empted the lock authority's still-pending answers to PC-COPY-1/2/3.

**D-A1.3 — STRUCTURAL — grammatical agreement verified, not assumed.** रिन्यूअल is masculine, as रिचार्ज is; therefore `का`, `अगला`, `आपका`, `हो गया`, `होगा` all remain correct without rewriting. Had the genders differed, four of the nine strings would have needed re-composition and D-A1.2 would not have held. **AUTHORITY:** Hindi loanword gender (consonant-final → masculine); confirmed against the sole in-repo precedent `CSP_App_Component_Registry_v1_1.md:354`.

**D-A1.4 — STRUCTURAL — the 2 co-audience keys were reviewed and held, and are now marked as such.** Values unchanged per R-A. Their Notes cells now read **"HELD at रिचार्ज 2026-08-27 — reviewed, not re-resolved"** with the authority cited. **AUTHORITY:** guardrail R-A as applied (`GLOSSARY_CHANGE_PROPOSAL_2.md` line 114) + VS §7, which contracts the receipt card as co-audience ("must read standalone at customer baseline (~10 s) — co-audience is the customer"). *Rationale for annotating rather than leaving literally untouched:* a downstream Term Audit cannot otherwise distinguish "held under R-A" from "missed by the re-run" — the two look identical in the file. No value was altered.

**D-A1.5 — STYLISTIC — `recharge.success.cta.continue`'s shipped precedent citation was narrowed.** The row cited `recharge.released.cta.more` as precedent; that shipped string carries रिचार्ज and now sits in the §4b term-audit backlog. The citation is retained but explicitly scoped to **pattern, not lexis**, so no reader treats a backlogged string as term authority.

**D-A1.6 — STRUCTURAL — tone-register re-run on all 9 candidates; all PASS.** C4 forbidden vocab: none present. C5 English whitelist: **all 9 strings are wholly Devanagari — रिन्यूअल is a Devanagari loanword, not a Latin token**, so the whitelist {NetBox, UPI, OTP, Recharge} is not engaged and needs no amendment (the कमीशन/कन्फर्म/कैंसिल pattern). C9 literary Hindi: रिन्यूअल is a loanword, not tatsama — spoken register holds. C10/C11/C12/C13/C14: unchanged from the original run, since composition did not change. **AUTHORITY:** AGENT_SPEC tone-register R1/R3; `GLOSSARY_CHANGE_PROPOSAL_2.md` §1.1, which resolved the Devanagari-vs-whitelist question at ruling time.

**D-A1.7 — STYLISTIC — C28 Annu Bhaiya test applied per string; comprehension risk carried, not re-raised.** All 9 read as plain spoken CSP Hindi. The one live question is the term itself: `L-COMPREHENSION` records that रिचार्ज is the CSP's habitual word (253 shipped occurrences) and that रिन्यूअल comprehension is unvalidated for this persona. **That flag was already put to the lock authority and overruled — "advisory only; the lock stands"** (`TERM_RULING.md` line 80). Copy therefore applies the term and carries the flag forward rather than re-litigating a closed decision as a new PC. Recorded here so the trail shows it was tested, not overlooked. `L-UNVALIDATED` (spelling not Trends-checked) likewise rides forward, waivable by the lock authority.

## A1.4 — Length re-check (C20, C21) — the operator's envelope caution

Measured on the same conservative convention the original run used: **literal code points, counting `{count}` as its 7-character token**.

| Key | Old cp | New cp | Envelope | Verdict |
|---|---|---|---|---|
| `recharge.success.title` | 48 | **49** | 40–50 | PASS — 1 cp headroom (tightest in the set) |
| `recharge.success.title.reentry` | 39 | **40** | 40–50 + `{when}` | PASS on the literal; **S2 FLAG persists** — `{when}` budget 17 → **16** |
| `recharge.success.batchContext` | 24 | 25 | ≤50 | PASS |
| `recharge.success.cta.continue` | 3 words / 17 cp | 3 words / 18 cp | ≤4–5 words | PASS — full-width Secondary, no wrap risk |
| `recharge.share.fallback.status` | 69 | 70 | ≤80 | PASS |
| `recharge.confirm.sheet.title` | 39 | **40** | 30–40 | PASS — **exactly at cap, zero headroom** |
| `recharge.processing.title` | 32 | 33 | 30–40 | PASS |
| `recharge.fail.title` | 30 | 31 | 30–40 | PASS — moves off the 30 floor, margin improves |
| `recharge.unknown.title` | 31 | 32 | 30–40 | PASS |

**No C21 (S1) breach. No new C20 (S2) finding.** The operator's caution was well aimed but did not materialise as a failure: `recharge.success.title` lands at 49/50 and `recharge.confirm.sheet.title` at 40/40 — both inside their envelopes, both with the headroom now spent.

**D-A1.8 — STRUCTURAL — "at cap" was not recorded as an S2 FLAG.** C20 fires on strings **over** a limit; 40/40 is at the limit. Inventing a flag for it would misreport conformance. The zero-headroom condition is instead recorded on the row and folded into **PC-COPY-1**, where it materially strengthens option (B) (extend the envelope). **AUTHORITY:** AGENT_SPEC C20/C21 wording ("over VS limit").

## A1.5 — Consistency audit (C6, C18, C19, R15–R18)

- **R18a — glossary first:** all 9 strings take the term from the locked glossary entry, which outranks the run's prior first-occurrence lock on रिचार्ज (R18b). The prior lock is superseded, not violated.
- **R15/R16 — no override owed.** Re-checked across every surface: each of the 9 keys resolves to exactly one string. `recharge.fail.help` / `recharge.unknown.help` remain identical by design (same meaning, two surfaces) — untouched by A1.
- **D-A1.9 — STRUCTURAL — the two-words-one-meaning partition is declared, not overridden.** The module now carries रिन्यूअल and रिचार्ज for one concept. This is **not** an R16 divergence (distinct keys, not one key diverging), so no override block is owed; it is a glossary-authorised exception under Usage Rule 7. Declared explicitly in OUTPUT.md §Overrides so no downstream reader records it as drift. **AUTHORITY:** glossary Usage Rule 7; `TERM_RULING.md` §2026-08-27 collision check ("a governed two-words-one-meaning partition — an explicit, scoped exception… carried in glossary text as Usage Rule 7 so the partition is rule-bound, not drift").
- **Scope arithmetic re-verified:** 11 resolved values carried the term (9 re-resolved + 2 held). The 12th grep hit, `recharge.receipt.share.cta`, carries रिचार्ज only in its **Notes prose** (the compound रिचार्ज रसीद reserved for the artifact); its value is plain `रसीद भेजें`. That note remains **correct** under the amended glossary — the artifact is customer-audience, so रिचार्ज रसीद stands. No 12th key was missed. In-scope 32 + out-of-scope 7 = 39, unchanged.

## A1.6 — New finding: PC-COPY-7

**D-A1.10 — STRUCTURAL — raised as a PC, not resolved.** Applying the mandate exactly (9 substituted, 2 held) is individually correct per key but puts **both terms of the partition on one screen** — VS §4.1 headline (रिन्यूअल) vs slots 4/5 receipt card (रिचार्ज अमाउंट / रिचार्ज नंबर) — and, in the VS §4.3 share-unavailable state, **inside a single unit at `space-12`**. `TERM_RULING.md` §2026-08-27 sets the partition's integrity condition as *"any surface carrying both words is a defect for future Term Audits"*, while Usage Rule 7 + R-A make this particular co-occurrence legal at region granularity. Copy cannot resolve which reading governs — it is a boundary question owned by the ruling authority — so it is raised with exact keys, exact placements, three options and a recommendation (A: ratify and name the pattern in Usage Rule 7 so the §4b audit does not re-open it as a defect). **Copy changed nothing on its own authority.** **AUTHORITY:** AGENT_SPEC R14/K4 + §7.5; recorded protocol deviation (JUDGMENT → PC). This is a genuinely new finding, visible only at string level, not a relitigation of R-A.

## A1.7 — Check results (re-run on the 9)

| Check | Verdict | Note |
|---|---|---|
| C1 every VS key resolved | PASS | 32/32 in-scope; 9 re-resolved, none dropped |
| C2 surface pattern match | PASS | Patterns unchanged (R9, R2, R5, R3a/b, R8, R6, R1, R10, R1) — composition preserved |
| C3 zero keys absent from SC §2 | PASS | Zero keys invented, renamed or merged; `recharge.*` namespace untouched per Usage Rule 7 |
| C4 forbidden vocab | PASS | None in any of the 9 |
| C5 English whitelist | PASS | All Devanagari; whitelist not engaged (D-A1.6) |
| C6 same state → same string | PASS | See A1.5 |
| C7 override block format | N/A | No override owed (D-A1.9) |
| C8 traceability | PASS | Every re-resolved row carries SC key + VS placement + the amendment authority stamp |
| C9–C14 tone | PASS | Composition unchanged; re-run confirmed |
| C15 CTA ≤5 words | PASS | `अगला रिन्यूअल करें` = 3 words |
| C16/C17 PCs with exact key/placement | PASS | PC-COPY-7 carries both |
| C18 glossary precedes first-occurrence | PASS | The point of this amendment |
| C19 first-occurrence consistency | PASS | रिन्यूअल used consistently across all 9 |
| C20 length <10% over | **S2 × 1** | `.title.reentry` `{when}` flag persists, tightened 17 → 16 cp. Carried, not new |
| C21 length ≥10% over | PASS | Zero breaches |
| C22/C23 input version + integrity | PASS | md5 byte-identical pre- and post-resolution (A1.2) |
| C24 zero agent-resolved JUDGMENT | PASS | PC-COPY-7 raised, not decided |
| C25 zero unrequested artifacts | PASS | OUTPUT.md updated in place; LOG.md appended. Nothing else written |
| C26 STRUCTURAL decisions carry AUTHORITY | PASS | D-A1.1 … D-A1.10 |
| C27 zero PENDING/TBD placeholders | PASS | All 9 are final strings |
| C28 Annu Bhaiya applied + logged | **S2 × 1** | Carried: `L-COMPREHENSION` on रिन्यूअल, already overruled by the lock authority (D-A1.7) |

## A1.8 — Conformance verdict

**CONDITIONAL PASS — unchanged from the original run.**
Zero S1 findings · zero kill conditions fired · 2 × S2 FLAG, **both carried forward, neither new**: (1) C20 on `recharge.success.title.reentry`, tightened by 1 cp; (2) C28 comprehension advisory on रिन्यूअल, already adjudicated by the lock authority.

Output conditions of the original run all stand, plus:

5. **PC-COPY-7 must be answered before build.** If the lock authority takes option (B) or (C), the two held receipt keys re-open and a further re-run is owed.
6. **PC-COPY-1's envelope headroom is now spent** (`recharge.confirm.sheet.title` at 40/40) — answer it knowing that.
7. **`L-UNVALIDATED` (रिन्यूअल spelling) rides forward unwaived.** The re-resolution adopted the sole in-repo precedent spelling; a Trends check or an explicit waiver is still outstanding.

**OUTPUT GATE:**
✅ No S1 failures · ✅ No kill conditions · ✅ Zero keys invented, renamed, aliased or merged · ✅ Every STRUCTURAL decision carries AUTHORITY · ✅ Zero JUDGMENT items self-decided — the one new boundary question surfaced as PC-COPY-7 with options and a recommendation · ✅ Held keys marked as held, not silently skipped
→ **Amended output emitted.**

---

*End AMENDMENT RE-RUN A1 — Copy Agent v1.0 — renewal-success-share.*

---

# AMENDMENT BATCH B — 2026-08-31 — post-Bundle-1 + Rider-1 re-resolution, message keys, customer-read keys (copy-agent v1.1, cycle 3)

Appended, not overwritten. The stage-7 log and the A1 section above stand as their own records; this section records only what batch B did and why.

## B.1 — Trigger and mandate

| Item | Value |
|---|---|
| Trigger | Lock sitting (`DESIGN_RUN_PLAN.md` §11, Ashish Agrawal, Aug 31 2026): SoT Amendment Bundle 1 LOCKED (4 SoTs v1.0 → v1.1), Rider 1 pre-authorized (SC + MAP → v1.2), and **copy-agent's scope amendment CONFIRMED** (v1.0 → v1.1: audience-scoped registers, C29–C37, W-10 ship condition, CH-13 Branch A ACTIVE). Consequences queue item (4) is this batch. |
| Agent version | **Copy Agent v1.1.** Sitting rulings applied as contract: T1 (Recharge struck from the CSP English whitelist — no legacy occurrence exists in this module's values), T2 (CUSTOMER register inherits the full forbidden-vocab ban), T3.1 (M2/B1 covered as CSP-register message surfaces), T3.2 (bell says रिन्यूअल), T5 (wioms-way gates, never writes). |
| Mandate (operator, relaying) | (1) re-resolve the two unblocked `{when}` keys under the bound `confirmed_at_display`; (2) re-verify the seven CH-06 warm-floor keys and the CH-07/CH-08 intent folds, re-resolving only where the new hints change the verdict — incl. `fail.safety` under CH-09; (3) resolve the four §2.8 message keys (CSP register, lock-screen privacy hard rule, COMMS §4 envelopes); (4) resolve the seven §2.2 customer-read keys under the CUSTOMER register and record W-10; (5) PC-8 help values if their intents are now complete, PC-9 at copy's judgment, `unknown.safety` does **not** re-resolve. Update OUTPUT.md in place, append this log. |
| Protocol deviations | The three standing deviations continue unchanged and are re-authorized for this launch: **JUDGMENT → PC** (recorded ratified protocol, plan §11), **lock validated by line-1 stamp**, **scorecard PC-n proposals advisory only**. |
| Output format | Default confirmed: single `OUTPUT.md`; `## Resolved Labels` always; `## PC Requests` + `## Overrides` non-empty; **`## Ship Conditions` emitted — customer-read values were resolved (W-10 / C36)**. |

## B.2 — Input validation (C22, C23, C33, C34, K0a, K0b, K1)

**SoT hashes captured before resolution and re-verified byte-identical immediately before writing output** (the only real K0a evidence):

| Input | Role | Line-1 stamp | md5 (pre = post) | vs A1's record |
|---|---|---|---|---|
| `SC_DRAFT.md` | SoT — meaning | **LOCKED v1.2** (Rider 1, Aug 31 2026) | `1dedf17b81a32578120a9ba78ffd4143` | changed from `21c53f17…` — expected (Bundle 1 + Rider 1) |
| `VS_DRAFT.md` | SoT — context (in-app) | **LOCKED v1.1** (Bundle 1) | `b5dec7eab447cc0d2647863eb55d04ac` | changed from `0f7d904a…` — expected |
| `MODULE_TEMPLATE_DRAFT.md` | SoT — nuance | **LOCKED v1.1** (Bundle 1) | `fcb13ae3eab1213939306853099f66c3` | changed from `72e433d9…` — expected |
| `SLOT_KEY_MAP.md` | SoT — traceability | **LOCKED v1.2** (Rider 1) | `110fa1e604dbf73948b0bc098a1ce6ed` | not hashed in A1; v1.2 stamp verified |
| `COMMS_SPEC.md` §4 | SoT (conditional) — envelopes | **none — no lock stamp exists on this file** | `785cc00b6c64bac7d0c4d2f1e1f7592e` | unchanged since 15:05 Aug 27 |
| `glossary.md` | REFERENCE — R18a | n/a | `5cb08aafaa23aeb58d269ac2d8a6da12` | changed from `4ecc41d2…` — expected (Usage Rule 7 co-occurrence clause) |
| `PERSONA_BRIEF.md` | REFERENCE — persona + customer receiver profile | ratified (gate item 5) | `4a9806985ee70b7f0fc8b8fc31ef5662` | — |

**K0b did not fire** — every SoT is at its latest locked version by line-1 stamp. **K0a did not fire** (C23 PASS). **K1 did not fire** — Module Template present at v1.1.

**D-B.1 — STRUCTURAL — the amendments' own impact claims were verified, not inherited.** Read directly rather than taken from the amendment documents: glossary **line 211** (Usage Rule 7 now carries the per-region co-occurrence clause — PC-COPY-7 (A) really landed); SC **§2.8** (four minted rows + envelope paragraph, term note as prose); SC **§1.2/§1.3** CH-01 bind text in all three occurrences + the field-authority row; SC **§2.5** CH-09 intent and hint; SC **§2.1/§2.3/§2.4/§2.6** CH-06/CH-07/CH-08 hint and intent appends; MT **§0E line 26** (celebration ban scoped, warm ≠ celebratory) and **§3.3** confirm-failed row (money clause dropped, attestable set named); VS **§7** re-entry and receipt-share-status rows; `SLOT_KEY_MAP.md` message-surfaces section. All present as the bundle/rider describe. **AUTHORITY:** amendment-mode rule — inheriting "applied as drafted" from a proposal document is not evidence.

**D-B.2 — STRUCTURAL — COMMS_SPEC admitted as a PASS-conformant conditional SoT despite carrying no lock stamp.** C34 requires COMMS §4 for message-surface keys at PASS conformance. The file has no line-1 stamp (unlike the four SoTs), so the stamp rule cannot be applied to it; conformance was instead taken from `QA_REPORT.md` F-CM, which verdicts the Comms Spec **PASS** with a single S3 (QA-7, the unstamped T3 Hindi fragment). The file is unchanged since the comms stage completed. **AUTHORITY:** `QA_REPORT.md` F-CM row + the standing "lock is the line-1 stamp" deviation, which cannot fire on a file that has none. Recorded in OUTPUT.md Housekeeping so no downstream reader concludes the envelopes came from an unvalidated source.

**D-B.3 — STRUCTURAL — COMMS §4's stale scope preamble does not govern.** COMMS §4 still reads "CM-STRINGS applies to every row… comms surfaces are outside copy-agent's current CSP-app scope". SC §2.2/§2.8 headers (input priority #1) and sitting §11 T3.1 + the CONFIRM row supersede it, and the replacement text is already drafted as **D12** of the scope amendment. COMMS §4 was therefore consumed for **slot intents and envelopes only**, never for ownership. **AUTHORITY:** input priority (SC §2 outranks COMMS); sitting §11 T3.1/CONFIRM; Rider 1 §3 residuals list, which already routed the identical staleness in SC and MAP. Not raised as a new PC — re-raising a routed item is noise.

## B.3 — Register audit (C29, C30, C31, R22) — every key, label read never inferred

| Register | Keys | Declared where |
|---|---|---|
| **CSP** | 13 of §2.1 · 5 §2.3 · 2 §2.4 · 6 §2.5 · 4 §2.6 · 4 §2.8 · `recharge.share.copied.toast` | Section headers "audience: CSP"; §2.8 header (Rider 1); the toast's **key-level** CSP-read exception, which outranks its §2.2 section label (R22) |
| **CUSTOMER** | 6 §2.2 keys | §2.2 header "audience: CUSTOMER, one marked CSP-read exception" |
| **CUSTOMER (co-audience)** | `recharge.receipt.label.amount`, `recharge.receipt.label.reference` | Key-level "customer co-audience" in the SC §2.1 Register-hint column |

**D-B.4 — STRUCTURAL — the two co-audience keys are CUSTOMER-register, not CSP-register, and this is read from the contract rather than inferred.** SC §2's preamble defines the Register-hint column as carrying "register class only (surface type, formality, **audience**, tone constraints)" — so "customer co-audience" on those two rows is a **declared key-level audience**, which R22 ranks above the §2.1 section label. Copy-agent v1.1's register-selection text then folds co-audience into the CUSTOMER register verbatim ("audience: CUSTOMER — customer-read surfaces **incl. co-audience**"). No PC was raised, because nothing was guessed: both halves of the reading are written down. **Consequence:** C31/C32 now run on those two keys instead of C28 — which is how the `रिचार्ज नंबर` comprehension risk surfaced as a check finding rather than an opinion (§B.7). **AUTHORITY:** SC §2 preamble + AGENT_SPEC v1.1 R22 + tone-register register-selection clause.

**D-B.5 — STRUCTURAL — C30 regression guard run explicitly.** Every CSP-audience key was re-checked against v1.0 machinery unchanged: forbidden vocab (C4), anti-celebration (C11), Annu Bhaiya (C28), English whitelist (C5, now {NetBox, UPI, OTP} after T1). **No CSP string contains a Latin token at all**, so T1's strike changes nothing in this module's values; no legacy "Recharge" occurrence exists here to route to the term audit. **AUTHORITY:** sitting §11 T1; AGENT_SPEC C30.

## B.4 — Resolution decisions

**D-B.6 — STRUCTURAL — `recharge.success.title.reentry` re-resolved; value unchanged, basis changed; the C20 flag clears.** The CH-01 bind (≤16 cp · Hindi-rendered · quotable) makes the envelope hold arithmetically rather than by hope: 40 cp literal − 7 (`{count}`) − 6 (`{when}`) = 27 fixed, + ≤3 count + ≤16 when = **≤46 / 50**. **AUTHORITY:** SC §1.2/§1.3 CH-01 + VS §7 re-entry row + gate ruling PC-COPY-2 (A).

**D-B.7 — STYLISTIC — the scorecard's "restore a verb" suggestion is declined on grammar, not on space.** With 4 cp of returned headroom, `दर्ज है` would have fitted (43 literal → ≤49/50 worst case). It is declined because a copula breaks count agreement in both directions — `दर्ज है` is wrong at n>1, `दर्ज हैं` is wrong at n=1 — and the verbless form is precisely how the original run made one key serve both. The headroom arithmetic is recorded so the lock authority can overrule with the cost visible. This is the prior run's own reasoning, re-applied, not a new position.

**D-B.8 — STRUCTURAL — `recharge.receipt.shared.meta` re-resolved under the FORM-only bind; value unchanged, basis changed.** Q1 answered (b): the meta keeps the client-local share moment, bound to the same FORM class. The key therefore resolves to the passthrough `{when}` **on contract authority** rather than as a provisional hold — and W-11's "a label key holding zero Hindi" closes at source, because the rendered value is now contractually Devanagari-worded. **Copy's own earlier contingent proposal `{when} को` is declined:** the badge half already carries the verb (`भेजी गई`), so a trailing postposition is a dangling fragment in the badge→meta reading order (Hindi wants `…को भेजी गई`). Declining one's own prior proposal is logged rather than silently dropped. **AUTHORITY:** sitting §11 Q1 (b); SC §1.2 CH-01 FORM class; VS §7 receipt-share-status row; COMPONENT "two keys, one slot" split.

**D-B.9 — STRUCTURAL — the seven CH-06 warm-floor keys re-verify UNCHANGED, on the amendment's own words.** Bundle 1 CH-06 line 90 states that the floor is appended "…(**the 32 locked strings of `OUTPUT.md` A1 are the worked example this floor describes**)". The floor therefore codifies the existing strings so a future run inherits warmth as a rule rather than re-deriving it as luck (W-14's whole purpose) — it does not ask for new ones. Six re-verify unchanged (`success.title`, `shareBenefit`, `batchContext`, `receipt.share.cta`, `unknown.safety`, `processing.body`); the seventh (`fail.safety`) changes because **CH-09 replaced its intent**, not because the floor did. Re-drafting the other six under cover of the floor would have been K0e scope expansion. **AUTHORITY:** Bundle 1 CH-06 line 90, read directly.

**D-B.10 — STRUCTURAL — `recharge.fail.safety` re-resolved: the money clause is removed and the intact fact leads.** New value `आपके चुने हुए कनेक्शन वैसे ही हैं — कुछ भी दर्ज नहीं हुआ` (56 cp). Two changes, both mandated: (i) `आपका पैसा सुरक्षित है` is **struck** — in STANDARD_FLOW the app neither holds nor moves money (CODE_TRUTH row 1), so Wiom was attesting the safety of money it cannot see, inside the one module whose spine is *never attest what Wiom does not control*; and under the CSP's likeliest reading ("पैसा" = my commission) it implied the claim survived, which the next clause then denied. (ii) The **intact** fact leads, preserving W-8b's positive frame while changing only the object of the claim. **AUTHORITY:** SC §2.5 intent + hint as amended by CH-09; MT §3.3 confirm-failed row as amended (attestable set: nothing recorded, no double-claim occurred, selections kept — "and no more"); SC §4.1 confirm-failed assertion, now "intact-facts safety". Scorecard PC-6 supplied the direction and is cited as **advisory**; the binding authority is the amended SC/MT text.

**D-B.11 — STYLISTIC — the third attestable fact ("no double-claim occurred") is carried by entailment, not restated.** `कुछ भी दर्ज नहीं हुआ` already asserts it in the past tense, which is what MT §3.3 permits. A forward-looking form (`दो बार कन्फर्म नहीं होगा`) would be a promise resting on INV-C4 idempotency, which the backend has not yet accepted (SA-ENDPOINT-NEEDED-4 / J-IDEMPOTENT) — that dependency already rides `unknown.safety` and should not be duplicated onto a second key. The string lands 24 cp under the 80–100 range; **not a finding** (C20/C21 fire on *over*), same treatment as `fail.cause` at 63 cp in the original run.

**D-B.12 — STRUCTURAL — both help keys re-resolved to `हमसे बात करें` because the destination is now known to be a human.** PC-8 gated itself explicitly: *human channel ⇒ name the human; article/FAQ ⇒ `मदद चाहिए` is honest and stays.* Gate item 12 resolved the destination to the shipped feature/support surface, and `CODE_TRUTH_REPORT.md` §2 establishes what that surface **is**: `SupportHomeScreen` is a **single dial-out** (`ACTION_DIAL tel:$PTL_SUPPORT_PHONE`, SupportHomeScreen.kt:64-65) — no FAQ, no chat, no ticket. So the tap reaches a person, the SC intents ("reach a **human**", "**human** path") are now complete, and the string may name the other side instead of making the CSP declare a need. 3 words / 13 cp inside the VS 2–3-word tertiary limit; the shipped house form `सपोर्ट से बात करें` is 4 words and would have breached it, so the playbook's canonical `हमसे बात करें` is used. Identical on both surfaces per R15 — no override owed. **AUTHORITY:** SC §2.5/§2.6 intents + CH-10 Source; CODE_TRUTH §2; VS §7 tertiary-CTA row; writing-playbook "Talk to us → हमसे बात करें (Support available)". **Residual, not copy's:** route wiring stays code-truth's pre-build verification (CD-STALE rider).

**D-B.13 — STYLISTIC — scorecard PC-9 DECLINED, on the call PC-9 itself delegates to copy.** `recharge.processing.title` stays passive: the near-verbatim shipped precedent is passive (`आपका भुगतान चेक किया जा रहा है`); the deliberate one-verb parallel with `recharge.unknown.title` is a real consistency win an active flip would break; PC-9 states in terms that if the pair stays parallel, keeping both passive is the better outcome; and CH-06's warm floor lands on `.body`, never `.title`. Logged as reviewed-and-declined so a term audit cannot read it as missed.

**D-B.14 — STRUCTURAL — `unknown.safety` reviewed under the warm floor but NOT re-resolved.** Its other re-resolution trigger (backend declining INV-C4 idempotency — original-run output condition 3) has not fired, and the batch mandate excludes it. Marked reviewed-not-re-resolved rather than left untouched, so "held" and "missed" are distinguishable downstream. **AUTHORITY:** batch mandate + K0e.

**D-B.15 — STRUCTURAL — the four §2.8 message keys resolved as backend hand-off rows.** All four are marked `[SERVER-COMPOSED]` in OUTPUT.md (C37) and make **no label-bundle claim**: the value feeds the backend composer per BSN §1.1/§3.2 and COMMS §4 ownership wrinkle (a). Term: **रिन्यूअल** on all four — CSP audience under Usage Rule 7, and T3.2 explicitly rules Usage Rule 7 over the shipped BSN "N रिचार्ज" grouped convention for the bell (whose shipped-side copy update rides the Builder-Mode brief + a term-audit row, not this run). **AUTHORITY:** SC §2.8 header + rows; sitting §11 T3.1/T3.2/T3.3-A; SLOT_KEY_MAP message-surfaces section.

**D-B.16 — STRUCTURAL — the push/bell titles are count-agnostic by construction, as SC requires.** SC §2.8 requires the grouped form to interpolate `{count}` while "the single-event form must read without it". `{count} रिन्यूअल व्योम में दर्ज` satisfies both: with the token → "3 रिन्यूअल व्योम में दर्ज"; with the token dropped → "रिन्यूअल व्योम में दर्ज", still grammatical, because the head noun is count-agnostic and the line is verbless. This is the same device the in-app headline uses.

**D-B.17 — STRUCTURAL — bell title = push title, deliberately, under R15.** Both express one SC state ("the confirm is recorded") on two surfaces. R15 requires the strings to **match** unless an override is declared; making them differ would have owed an override block for no gain. Precedent in this same module: `fail.help` / `unknown.help`. The bodies differ because their intents differ — S9 is the record-availability fact, S10's body is the routing fact ("what tapping retrieves").

**D-B.18 — STRUCTURAL — the seven §2.2 keys resolved under the CUSTOMER register, with the receiver profile named.** Voice authority: `PERSONA_BRIEF.md` §4 final bullet (Bharat-household baseline — simple Hindi a 10-year-old understands, ~10 s patience), ratified as persona-of-record at gate item 5, plus wiom-design-ux customer voice (warm, benefit-first, no fear, no urgency) — with its celebratory rows (बधाई हो / बहुत बढ़िया) **barred**, per sitting T2's full inherit of the forbidden-vocab ban and the Constitution §5 celebration ban confirmed at Q3. Terms: **रिचार्ज family throughout** (Usage Rule 7), `रसीद` and the compound `रिचार्ज रसीद` from the locked glossary entry. English: **none** — every value is wholly Devanagari, so the glossary acronym rule is not even engaged. **AUTHORITY:** SC §2.2 header + CH-13 Branch A (ACTIVE per the sitting CONFIRM row); AGENT_SPEC v1.1 R22/C31/C33.

**D-B.19 — STRUCTURAL — the toast resolves in the CSP register although it sits in §2.2.** Its row carries a key-level declared exception ("**audience exception: CSP-read in-app action feedback**", QA-8b), which R22 ranks above the §2.2 section label. It is CSP action feedback, not a customer-read string, so C28 applies to it and C31/C32 do not. It replaces the shipped hardcoded English fallback toast, which COMMS M1b explicitly records as **not** a precedent.

**D-B.20 — STRUCTURAL — `text2` resolves `रसीद नंबर` while the card label is held at `रिचार्ज नंबर`, and the divergence is declared rather than hidden.** Resolving the customer's message with the held label would have knowingly shipped the exact comprehension defect scorecard PC-7 identified (in Bharat recharge idiom `रिचार्ज नंबर` reads as *the number being recharged*) onto the exact surface PC-7 was worried about, and it would fail C32 on a key I was resolving fresh. The held key was **not** touched (outside the mandate, and PC-7 is unanswered). The condition is declared in OUTPUT.md §Overrides and raised as **PC-COPY-10**, recommending PC-7 (A) so one answer settles both. **AUTHORITY:** AGENT_SPEC R14/K4 + §7.5 + the amendment-mode rule that cross-key consequences visible only at string level are copy's to raise, never to resolve.

**D-B.21 — STYLISTIC — vocabulary choices on the customer surface, each with its evidence.** `नगद` (glossary Cash, and standard receipt vocabulary a household meets on any shop bill) over the more colloquial `पैसे`, because R18a binds the glossary term. `जी` after the customer's name — neighbourly respect, explicitly not the barred formal register (श्रीमान/महोदय), and the one warm token on the household's line. `संभाल कर रखें` over a bare `रखें` — attested house Hindi (`प्लेटफ़ॉर्म संभाल रहा है`) and what a person actually says about a receipt. `मैसेज` was drafted for text3 and **removed**: `इसे` does the same work with no unattested loanword. `प्लान अवधि` follows the shipped compound shape `कमाई अवधि` (wallet bundle).

**D-B.22 — STRUCTURAL — text1 asserts "recorded", never "done".** `दर्ज हो गया`, not `हो गया` / `पूरा हो गया`: the artifact and its text may assert only cash received, claim recorded, when, and under what reference (INV-T3; COMMS §1.3.1 claims discipline). A customer-facing "your recharge is done" would be the portal overclaim this entire module exists to retire, on the one surface that enters a household.

## B.5 — Length / envelope checks (C20, C21, C34, R23)

In-app surfaces measured against **VS §7** in literal code points ({token} counted at its literal length), the convention both prior runs used. Message and share surfaces measured against **COMMS §4** in the envelope's own unit — **Devanagari graphemes** — with code points reported alongside so the row conforms on either reading.

| Key | Measure | Envelope | Verdict |
|---|---|---|---|
| `recharge.success.title.reentry` | 40 cp literal → **≤46 cp rendered** (27 fixed + ≤3 count + ≤16 when) | 40–50 (VS §7) | **PASS — prior C20 S2 FLAG CLEARED**, 4 cp headroom, held by contract |
| `recharge.receipt.shared.meta` | `{when}` ≤16 cp by contract | `type.body.sm` meta, no numeric limit | PASS |
| `recharge.fail.safety` | 56 cp | 80–100 | PASS (under — not a finding; `fail.cause` precedent) |
| `recharge.fail.help` / `recharge.unknown.help` | 3 words / 13 cp | 2–3 words | PASS |
| `recharge.push.confirmRecorded.title` | 20 gr literal · **14 gr / 25 cp rendered grouped, 12 gr / 23 cp single** | ≤ ~30 graphemes, collapsed-safe (COMMS S8) | PASS, wide margin |
| `recharge.push.confirmRecorded.body` | **26 gr / 40 cp** | ≤ ~45 graphemes (COMMS S9) | PASS on both measures |
| `recharge.bell.confirmRecorded.title` | 14 gr rendered | **no numeric bound exists** (COMMS S10 / BSN item shape) | See D-B.23 |
| `recharge.bell.confirmRecorded.body` | 12 gr / 19 cp | same | See D-B.23 |
| `recharge.receipt.share.text1` | 34 gr literal · **26 gr rendered (common name), 32 gr (long name)** | ≤ ~35 graphemes, lock-screen line (COMMS T1/S3) | PASS as measured — **but unbounded on `{customer_name}` → PC-COPY-8** |
| `recharge.receipt.share.text2` | 31 cp literal / ~37 rendered | "one short line" | PASS |
| `recharge.receipt.share.text3` | 36 cp / 27 gr | "one short line"; message total ≤ ~300 chars | PASS (whole message ≈ 110 chars rendered) |
| `recharge.receipt.title` / `.issuer` / `.label.validity` | 12 / 47 / 10 cp | artifact layout's (no numeric bound — ui-elements) | PASS; short-label discipline honoured |
| `recharge.share.copied.toast` | 31 cp | ~40 chars before wrap (VS §7 comms-S7 row) | PASS, single line |

**D-B.23 — STRUCTURAL — the S10 bell envelope is non-numeric, and that is not a PC.** R23's missing-envelope ladder distinguishes an **absent row** (→ PC) from an **absent number**. COMMS §4's S10 row exists ("BSN item shape; grouped-count interpolation"), and SC §2.8 records deliberately that "no numeric bound exists in BSN to cite — none invented; the item shape governs". So no length check is performable and none was invented; both bell strings are instead held inside the S8/S9 numeric ceilings as a self-imposed conservative bound (14 gr and 12 gr). Raising a PC here would re-litigate a recorded spec-author decision; the condition is carried on the OUTPUT row for build instead. **AUTHORITY:** AGENT_SPEC R23(ii) wording; SC §2.8 envelope paragraph.

**D-B.24 — STRUCTURAL — no envelope breach anywhere in the batch; zero C20 and zero C21 findings, and one prior C20 finding retired.**

## B.6 — Consistency, privacy and truth audits

- **R15 / R16 / C6 — re-run on all 43 keys.** Every key resolves to exactly one string. Two same-string pairs exist by design (`fail.help` = `unknown.help`; `bell…title` = `push…title`) — both are the R15-compliant outcome, so **no override block is owed** and none is written. Declared in OUTPUT.md §Overrides so a reader cannot mistake identity for sloppiness.
- **R18a / R18b / C18 / C19 — glossary first, then first-occurrence.** Glossary terms used this batch: रसीद, रिचार्ज (+ compound रिचार्ज रसीद), रिन्यूअल, नगद, अमाउंट, नंबर, प्लान, अवधि, कॉपी, तैयार, कुल, चेक, कन्फर्म, कैंसिल, मदद-family. Run-locked first-occurrence terms held: `दर्ज` = recorded (now across in-app, push, bell and the customer's artifact), `भेजें` = send, `ग्राहक` = customer.
- **C35 — lock-screen privacy, the hard rule.** Push title and body: zero customer names, zero amounts, zero case details; `{count}` is a count and `ग्राहक` is a common noun. Share text line 1: amount-free by rule (INV-T4); the customer's own name in their own thread is the COMMS §1.3.3-recorded non-leak and the EC-7 wrong-thread tell. The only amount-bearing surfaces remain the artifact image and the on-screen card, plus the M1a degraded form's COMMS-recorded deliberate exception, which is a build composition rule and not a key. **Zero breaches.**
- **Truth discipline re-verified on every new customer-facing value.** INV-T3: title/issuer/text1–3 assert only past-tense facts (cash received, claim recorded, when, under what reference) — zero portal-side success, zero continuity promise, zero commission on any customer-facing surface (INV-T4). The conditional validity label renders only when the server asserts the field.
- **Term partition, post-clause.** PC-COPY-7 (A) is applied in the glossary, so the headline/receipt-card co-occurrence is now **sanctioned** rather than a defect awaiting audit. The message keys extend the partition cleanly — bell/push are CSP surfaces (रिन्यूअल), the share text is customer-only (रिचार्ज); the two never co-occur in one region.

## B.7 — Check results C1–C37

| Check | Verdict | Note |
|---|---|---|
| C1 every VS/SC key resolved | PASS | 43/43 active keys; dormant ledgerLocator correctly not resolved and not counted |
| C2 surface pattern match | PASS | Every new key carries a declared R26 mapping in its OUTPUT row (R9, R2, R4, R7, R8, R3a/b) |
| C3 zero keys absent from SC §2 | PASS | Zero invented, renamed, aliased or merged; `recharge.*` namespace untouched |
| C4 forbidden vocab | PASS | Zero कृपया / ध्यान दें / बधाई / जल्दी करें / Oops — CSP **and** CUSTOMER registers (T2 full inherit) |
| C5 English whitelist (CSP) | PASS | Zero Latin tokens in any value; T1's strike of "Recharge" has no legacy occurrence here to route |
| C6 same state → same string | PASS | Two same-string pairs by R15; zero unexplained divergence |
| C7 override block format | N/A | No override owed; three declarations written instead |
| C8 traceability | PASS | Every row carries SC key + placement + authority; new rows carry the amendment/sitting citation |
| C9 no literary Hindi | PASS | Spoken register throughout; `अवधि` is the glossary term and household-legible, not tatsama ornament |
| C10 no advisory phrasing | PASS | `संभाल कर रखें` and `भेजें` are the slot intents' own instructions, not hedged advice |
| C11 no celebratory phrasing | PASS | Zero congratulation on any surface, incl. the customer's message (Constitution §5 scope CONFIRMED at Q3; COMMS S9 "no congratulation") |
| C12 no explanation on primary surfaces | PASS | In-app badge/CTA/banner unchanged; message/document lines explain only where their slot intent says so (CUSTOMER-register scoped R6) |
| C13 no formal address | PASS | `जी` is neighbourly, not श्रीमान/महोदय |
| C14 no emotional appeal | PASS | No fear, no urgency, no artificial warmth; `जब चाहें` is the anti-urgency device |
| C15 CTA ≤5 words | PASS | `हमसे बात करें` 3 · `रसीद देखें और भेजें` 4 |
| C16 / C17 PCs carry exact key + placement | PASS | PC-COPY-8/9/10 each name keys and placements |
| C18 glossary precedes first-occurrence | PASS | See §B.6 |
| C19 first-occurrence consistency | PASS | दर्ज / भेजें / ग्राहक held across four channels |
| C20 length <10% over | **PASS — and one prior finding retired** | The `.title.reentry` S2 FLAG is cleared by the CH-01 bind |
| C21 length ≥10% over | PASS | Zero breaches |
| C22 / C23 input version + integrity | PASS | §B.2 — hashes identical pre- and post-resolution |
| C24 zero agent-resolved JUDGMENT | PASS | Three PCs raised with options + recommendations; nothing decided that was not mine |
| C25 zero unrequested artifacts | PASS | OUTPUT.md updated in place; LOG.md appended. Nothing else written |
| C26 STRUCTURAL decisions carry AUTHORITY | PASS | D-B.1 … D-B.24 |
| C27 zero PENDING/TBD placeholders | PASS | Every resolved key carries a final string |
| C28 Annu Bhaiya applied + logged (CSP keys) | **S2 × 1** | Applied to all CSP strings incl. the four message keys — all plain spoken CSP Hindi. Carried: `L-COMPREHENSION` on रिन्यूअल, **already waived by the lock authority** (gate item 8) — carried, not re-raised |
| C29 register traceable to a declared label | PASS | §B.3 — every key's register read from a section- or key-level declaration; zero guessed |
| C30 CSP machinery unchanged (regression guard) | PASS | D-B.5 |
| C31 CUSTOMER register conformance | PASS | Customer voice + Usage Rule 7 रिचार्ज family + zero non-glossary English (zero English at all) |
| C32 customer comprehension test | **S2 × 1** | Applied and logged per customer-read string; six new §2.2 values PASS; **`recharge.receipt.label.reference` (`रिचार्ज नंबर`) FLAGS** under its newly-attributed CUSTOMER (co-audience) register — the open scorecard **PC-7**, key held, routed, coupled to PC-COPY-10. Not resolvable in this batch |
| C33 locked glossary present for customer-read keys | PASS | Verified incl. Usage Rule 7 with the per-region clause |
| C34 message-surface envelopes | **PASS with a recorded condition** | COMMS §4 present + PASS; S8/S9 numeric rows honoured with margin; S10 row present but non-numeric → D-B.23 (no PC, condition carried on the row) |
| C35 lock-screen privacy | PASS | §B.6 — zero names, amounts or case details on any lock-screen-visible string |
| C36 W-10 ship condition declared | PASS | `## Ship Conditions` emitted; conditions noted, never performed (T5) |
| C37 [SERVER-COMPOSED] marked | PASS | All four §2.8 rows marked as backend hand-off rows; no bundle claim made |

**S2 findings, three:** (1) C28 `L-COMPREHENSION` on रिन्यूअल — **carried, already adjudicated and waived** by the lock authority, logged so the trail shows it was tested, not overlooked; (2) C32 on the held `recharge.receipt.label.reference` — routed to the open scorecard PC-7 and coupled to PC-COPY-10; (3) C34's S10 non-numeric envelope condition, carried on the row per D-B.23. **Zero S1. Zero kill conditions fired.**

## B.8 — Conformance verdict

**CONDITIONAL PASS.**
Zero S1 · zero kill conditions · 3 × S2 (one carried-and-waived, one carried-and-routed, one recorded condition) · one prior S2 (C20 on `.title.reentry`) **retired** by the CH-01 bind.

**Output conditions:**
1. **PC-COPY-8, -9, -10 answered at the gate** before the §2.2 values go to build. PC-COPY-10 is answered by answering scorecard PC-7; if PC-7 lands (A), one more single-key re-resolution is owed (`recharge.receipt.label.reference` → `रसीद नंबर`) and text2 already matches it.
2. **W-10 wioms-way pass is a ship condition on all eight customer-read values and, per SC §2.8, on the four message values.** Copy-agent declares it; wioms-way performs it; this stamp certifies **resolution, not shipment**.
3. **The §2.8 values feed the backend composer**, not a label bundle — the Builder-Mode backend brief carries them, alongside the T3.2 BSN grouped-form copy update and the Q1(b) formatter question.
4. **`unknown.safety` re-opens only if the backend declines INV-C4 idempotency** (standing condition from the original run, unchanged).
5. **Carried, not copy's:** CM-ROUTE / ME-EVENT-TRUTH-1 (no behavior may be claimed on the push path until verified), bell go-live (AT-NOTE-2), CM-ARTIFACT-MECH (how the three chrome values reach the image), the help route's pre-build verification (CD-STALE rider).

**OUTPUT GATE:**
No S1 failures · No kill conditions · Zero keys invented, renamed, aliased or merged · Every STRUCTURAL decision carries AUTHORITY · Zero JUDGMENT items self-decided — three boundary questions surfaced as PCs with options and recommendations · Held keys marked as held, declines logged as declines, and the one carried flag recorded as already-adjudicated rather than re-raised
→ **Amended output emitted.**

---

*End AMENDMENT BATCH B — Copy Agent v1.1 — renewal-success-share.*
