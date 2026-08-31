# **LOCKED — v1.1 · Amendment Bundle 1 applied by the operator on the lock authority's sitting ruling (§11), Aug 31 2026**

# MODULE TEMPLATE (partial) — Renewal Success & Share

**Module:** Recharge (STANDARD_FLOW) — renewal-success extension
**Template convention:** Template v1.5 as evidenced by the shipped exemplar (`docs/features/wallet/surface-contract.md` cites `module-design.md` v1.2, Template v1.5 — §0E rows convert 1:1 to SC §4 assertions; §3.2 blocked conditions source the blocked-reason keys; §3.3 sources the "Structural consequence" blocks). This draft fills **only the three sections copy-agent consumes (§0E, §3.2, §3.3)** — the run's third SoT. Copy-agent K1 STOPs without it; humans lock it together with SC_DRAFT + VS_DRAFT.
**Sources:** `PERSONA_BRIEF.md` §5–§7 (fears/constraints — quoted lines below are upstream persona evidence, not copy), `JOURNEY_MAP.md` §3–§6, `SCREEN_HIERARCHY.md`, `ATTENTION_SPEC.md` R-1…R-4, `COMMS_SPEC.md`, `SC_DRAFT.md` (cross-refs).

---

## §0E — Behavioral constraints (fear/emotion rows)

Each row: the felt constraint, its user-voice signal (verbatim from PERSONA §5), the design obligation, and the SC §4 assertion it converts to (conversion rule per Template v1.5; coverage check in SC §4.2).

| # | Constraint | User-voice signal [PERSONA §5, verbatim] | Design obligation (owning slots/keys) | Converts to |
|---|---|---|---|---|
| 0E.1 | **Portal-truth doubt** — Wiom cannot attest the third-party portal's success; any overclaim burns trust at the doorstep | "Portal pe sach me ho gaya?" | Headline + artifact claim Wiom-side record only (H-4 scoping); reference id surfaced verbatim answers "सही जगह गए?" — `recharge.success.title`, `recharge.receipt.label.reference` | BA-0E.1 |
| 0E.2 | **Proof void** — cash leaves no trail; the CSP has nothing to put in the customer's hand | "सबूत कहाँ?" | Per-customer रसीद unit, self-sufficient at customer baseline (~10s read), shareable one tap; text form always available — receipt-card slots, `recharge.receipt.*`, COMMS M1/M1a | BA-0E.2 |
| 0E.3 | **Commission distrust** — backend-decided amounts plus a shipped history of pre-release promises (OQ-5) | "कमीशन पक्का मिलेगा?" | Commission line renders post-release, server-asserted fields only, no delivery-time promises — `recharge.success.commission.recorded`, SC INV-T1/T2 | BA-0E.3 |
| 0E.4 | **Irreversibility dread** — the confirm cannot be undone; an earlier shipped version threatened penalty (जुर्माना memory) | "गलत दबा दिया तो?" | Roster verification + calm consequence line before commit (no penalty vocabulary); unknown outcomes recheck-first, idempotent retry — §2.3/§2.6 keys, SC INV-C4 | BA-0E.4 |
| 0E.5 | **Later-dispute exposure** — the CSP is the accountable node with nothing in writing when the customer returns | "बाद में customer वापस आया तो?" | Share = durable two-sided record; artifact carries past-tense facts only so it can never expire or turn false; recent retrieval (E3) covers the interrupted case — `recharge.success.shareBenefit`, COMMS §1.3.4, SC §1.3 | BA-0E.5 |
| 0E.6 | **Performing competence** — mid-batch, a watching customer; slowness is reputational cost | Looking slow or incompetent in front of the customer [PERSONA §5] | n=1 fastest path all above-fold (glance → share → continue); motion never gates content; waiting always has feedback — Hierarchy H-6 ordering, MOTION S-1/S-5, `recharge.processing.body` | BA-0E.6 |

Mirror fears from the watching customer ("पैसे कट गए?" "सही जगह गए?" "धोखा तो नहीं?" — PERSONA §5) are absorbed by 0E.1/0E.2's obligations — the artifact is the answer the CSP hands over; no separate row needed (they are the customer's voice of the same constraints).

**Register governance note for copy-agent:** rows 0E.1–0E.6 define *what each key must accomplish emotionally*; register classes live per-key in SC §2. Two absolute tone constraints inherited from upstream: no penalty vocabulary anywhere in the confirm/failure family (retired-penalty history, Hierarchy); no congratulation/celebration register on any surface of this module — **scoped:** 'celebration' means congratulation vocabulary, festivity, and reward framing (**Constitution v2.2 §5 never-notify congratulatory row** — the pre-existing authority, cited via ATTENTION R-2, in the live merged v2.2 text; §5 scope CONFIRMED by Constitution owner, sitting §11 Q3; MOTION A6.4; M-CONFLICT-1 untouched — confetti and congratulatory pushes stay banned). **The ban does not extend to warmth:** SC §2's warm-neighbour register floor (Amendment 1 CH-06) applies alongside it — warm ≠ celebratory (W-2 guardrail). (v2.2 §12 is the capability-not-affordance/cancellation rule and is deliberately not cited as celebration authority.)

---

## §3.2 — Per-state action availability & blocked conditions

Every action per state, with its blocked conditions and the key that explains a block. Convention: an unavailable CTA is **absent, not disabled** (house discipline, SC INV-R2) — except the inherited list CTA whose disabled-with-prompt pattern is LOCKED behavior (VS v1.1 R-03, untouched).

### `renewal-success`

| State | Action | Available when | Blocked / absent when | Explains via |
|---|---|---|---|---|
| success (unshared) | Share (per unit) | `ctas.share.available` (server) — by design always offered, never gated (Journey: share is benefit-offered, never forced) | Platform failure at launch → state transitions to share-unavailable (not a block) | state substitution, `recharge.share.fallback.status` |
| success (unshared) | Exit — continue | `ctas.exit.variant == CONTINUE` (server) | variant DONE | server variant selection (SC INV-R2) — no blocked-reason key needed; never both |
| success (unshared) | Exit — done | `ctas.exit.variant == DONE` | variant CONTINUE | same |
| success (shared) | Re-send (per shared unit) | always (idempotent artifact — Journey §4) | never | — |
| share-unavailable | Fallback copy | always in this state | never (guaranteed text form — COMMS M1b ladder) | `recharge.share.fallback.cta`; post-copy `recharge.share.copied.toast` |
| artifact-degraded | Share (text form) | always — screen never blocks on artifact richness | never | no notice element, by design (Hierarchy) |
| re-entry mode | Share (per unit) | recent set present (SC §1.3) | recent set expired/unknown → route guard lands on list (INV-C8) — never a blocked state on this screen | — |
| re-entry mode | Exit — home | always (single variant) | — | — |
| re-entry mode | Commission line (render, not action) | `commission` block present (H-REENTRY-CLAIMS) | block absent → slot absent, silently | — (absence is the design; no explainer) |
| any | System back → Home | always | — | module rule (VS v1.1 R-07) |

### `recharge-customer-list` (delta states; inherited states' availability is LOCKED in VS v1.1)

| State | Action | Available when | Blocked when | Explains via |
|---|---|---|---|---|
| confirm decision | Commit | ≥1 selected (inherited guard, VS v1.1 E3/E5) | zero selected — unreachable (sheet opens only from enabled CTA) | — |
| confirm decision | Cancel (CTA/handle/scrim/back — one edge) | always | never | selections kept (VS v1.1 T6) |
| processing | — none — | zero actions; back has no edge (uninterruptible money commit — Journey §3) | — | feedback via `recharge.processing.title`/`.body` |
| confirm-failed | Retry | always (selections preserved — SC INV-C6) | never | `recharge.fail.cta.retry`; same `idempotency_key` (INV-C4) |
| confirm-failed | Dismiss → loaded | always (CTA/handle/scrim/back — one edge) | never | `recharge.fail.cta.dismiss` |
| confirm-failed | Help (human) | always, last-resort placement | never — destination = the shipped feature/support surface (gate item 12); code-truth verifies the route pre-build | `recharge.fail.help` |
| confirm-unknown | Recheck | always — the state's one real action | never | `recharge.unknown.cta.recheck` |
| confirm-unknown | Help | always, last-resort | same resolved destination (gate item 12) | `recharge.unknown.help` |
| confirm-unknown | Dismiss | **does not exist** — no dismiss edge in the journey (Journey §4); **system back mirrors Recheck** (wiom-dialog §3 back-parity — RATIFIED at sitting §11 Q2, QA-2/U-4), so back can never abandon the state | — | the absence is the design: never invite abandoning an unknown money state |

**Blocked-condition → key coverage check:** every blocked/absent condition above either (a) resolves through a server variant/visibility rule needing no reason string, (b) transitions to a state that owns its explanation, or (c) is an existing LOCKED behavior. Zero orphan blocked conditions; zero missing blocked-reason keys. (This module's block story is deliberately thin — the money-failure explanation load sits in the state keys §2.5/§2.6, not in CTA-block reasons.)

---

## §3.3 — Structural consequences (what happens if the user does nothing / leaves)

Per state: consequence of inaction or abandonment, and the recovery structure. Copy-agent reads this to know what each state's copy may truthfully promise about "what happens next."

| State | If the CSP does nothing / leaves | Recovery structure | Truthful-promise boundary for copy |
|---|---|---|---|
| success (unshared), exit or back without sharing | Allowed escape — share is offered, never forced (EC-6). Consequence: no durable रसीद in the customer's hands; retrieval remains possible within the recent window | E3 bell record (7-day read persistence — ATTENTION R-3) → re-entry mode; after the window, retrieval is J-HISTORY's problem | Copy may say the receipt can be sent now or later (within the recent window); may NOT promise permanent retrievability |
| success — batch continues (CONTINUE variant not taken) | Batch card persists on Home (Level-3, never suppressed — ATTENTION R-1); pending rows remain server truth | E2 re-entry any time | May reference remaining work; no urgency/threat framing (Constitution §5 via ATTENTION) |
| success — batch done (DONE) | Day's loop closes; ledger entry + card decrement are the only other truths (ATTENTION R-2) | — | No celebration register; mechanical truth only |
| re-entry mode, leaves without sharing | Same as unshared; window keeps shrinking toward `expires_at` | Bell item persists greyed to 7 days | Same boundary |
| confirm decision, cancels | Nothing committed; selections kept (T6) | Re-open any time | May reassure nothing happened |
| processing, app dies / force-exit (EC-2) | The confirm may still register server-side; on next load rows-gone = server truth | B1 bell (always) + M2 silent push (unseen-success, T+5, once — COMMS §2.1) → re-entry to the रसीद | Copy for B1/M2 (server-composed, CM-STRINGS) may promise the record exists; in-app copy never references the push |
| confirm-failed, dismisses and leaves | Nothing was recorded (definite failure); rows remain pending; batch card persists; **no escalation surface fires — silence is the ruling** (ATTENTION R-4) | E2 re-entry; retry with preserved selections while in-session (EC-3) | Safety copy may assert **exactly the attestable set: nothing was recorded, no double-claim occurred, selections are kept — and no more**. It may NOT assert money safety: in STANDARD_FLOW the app neither holds nor moves money (CODE_TRUTH row 1; W-13). May NOT promise follow-up contact, notifications, or auto-retry — none exist |
| confirm-failed, ignores help | No consequence — help is last-resort by placement (PERSONA §7) | — | Help copy may not pressure |
| confirm-unknown, leaves without rechecking | Outcome stays unknown to the CSP; if it registered, rows disappear on next load and the B1 record routes to the रसीद; if not, rows remain | Reload truth (E2) + B1 (registered case) | Copy may say checking will settle it; may NOT assert failure, and may NOT promise the system will notify on the failed case (it won't — R-4) |
| confirm-unknown, retries after recheck shows rows present | Safe by idempotency (SC INV-C4) | — | Copy may reassure no double-claim risk **only because** INV-C4 holds — if the backend declines idempotency, this promise dies with it (flag dependency) |

---

*End MODULE_TEMPLATE_DRAFT (§0E/§3.2/§3.3 only) — LOCKED v1.1 lineage (line-1 stamp governs). Locked with SC_DRAFT + VS_DRAFT + SLOT_KEY_MAP as the copy-agent SoT trio; the remaining Template sections (§0–§9) were not commissioned this run.*

---

**Amendment 1 applied (Aug 31 2026):** SoT Amendment Bundle 1 (`SOT_AMENDMENT_BUNDLE_1_DRAFT.md`) applied in place by the operator per the lock sitting record (`DESIGN_RUN_PLAN.md` §11) — v1.0 → v1.1. Diffs landed in this file: CH-D1 (Q3 CONFIRMED by the Constitution owner — celebration ban scoped, warm ≠ celebratory), CH-D2, CH-D3 (Q2 RATIFIED — back mirrors Recheck), CH-D4, CH-D5. Prior line-1 stamp: LOCKED v1.0, Ashish Agrawal, Aug 27 2026 (A-5 supersession confirmed in the same lock).
