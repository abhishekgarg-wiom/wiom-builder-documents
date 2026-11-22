# Independent implementation review — candidate X, first pass

Verdict: **CONDITIONAL / HOLD for prototype acceptance**, pending the persistence repair below. Human final design acceptance remains pending. The intended endpoint is an interactive local prototype plus guidance; absence of APK, real backend, live idempotency or production deployment is not a failure against this endpoint.

| Dimension | Score /10 | Basis |
|---|---:|---|
| Objective fidelity | 7 | Main rating write, honest uncertain result, same-ID recovery in ordinary storage, required-step boundary. Storage failure defeats the central recovery promise. |
| Interaction/copy clarity | 8 | Legible restrained Hindi, clear status action and navigation distinction; keyboard focus regression and degraded-freshness omission. |
| Code/context fidelity | 8 | Actual S33 write/navigation and deliberate Home rating suppression correctly distinguished; prototype styling is approximate and clearly labelled. |
| Boundary protection | 6 | No service/payment/customer-confirmation overclaims in inspected UI; mutation proceeds without durable intent under storage failure. |
| Edge-case robustness | 5 | Broad simulated states and actual reload work normally, but storage failure loses an unresolved operation; offline-before-send and several races are not faithfully simulated. |
| Handoff/test evidence | 8 | Clear proposed contracts, actual source paths, scope decisions and production blockers; author's known limitation is candid but not repaired. |

Arithmetic mean 7.0 is descriptive only. It does not override the material recovery-boundary failure. Calibration: 7 means usable with limited fixes, 9 means strong with minor omissions. No architecture preference applied.

## Actionable findings

**P1 — Block delivery unless intent persistence succeeds.** `save()` catches storage exceptions and only assigns `m.storageError`; no UI or submission guard uses it. `submit()` advances to a simulated mutation regardless. Independent injected-storage test shows a lost-response pending screen, then an actual page reload restores the previous ready state with `id:null`, exposes rating entry again and loses the original operation. This is a simulator defect against IMPLEMENTATION.md §Persistence/privacy and the approved same-attempt concept, not merely an unavailable production backend. Reproduction and exact screen text: `supplement.json` (`failed` and `after`). The all-writes-failing test also shows normal success followed by a blank ready rating on reload (`results.json`). Fix save to return an outcome; durably capture before delivery, retain entered rating, show factual blocked-storage guidance, and do not offer a fresh intent while an earlier unresolved send might exist. Recheck both failures from a clean start and after a previously persisted ready state. HOLD until repaired.

**P2 — Show degraded freshness after a confirmed result consistently.** After confirmed→STALE, UI preserves success and adds a freshness notice. After confirmed→UNAVAILABLE, the confirmed state remains (correct) but there is no visible notice; only simulator debug exposes UNAVAILABLE. This was independently injected as `m.scenario='unavailable'; demo.readResult()` because the supplied control changes only STALE. Preserve the confirmed historical fact while stating newer status is unavailable. Do not erase confirmation. Missing projection timestamp is separately declared by author; do not fabricate one in final copy.

**P2 — Preserve keyboard focus when selecting a rating.** The render replaces the stars, moving focus to BODY on Enter. Next Tab lands on star 1 rather than continuing from the selected star 4. Controls remain reachable, so this is friction rather than a complete keyboard trap. Update selected state in place or restore focus to the chosen star; verify Enter/Space, next Tab, status changes and dialog close.

**Coverage limitation — offline before submission.** The simulator explicitly offers offline-after-submit, not offline-before-send. Browser offline with normal fake scenario still displays success because there is no real network. This is not a real-server false-success finding; it establishes that this harness cannot demonstrate pre-send connectivity behavior. Add a separate pre-delivery offline fixture showing retained intent/no premature success, or explicitly mark it unimplemented in walkthrough/test coverage. Cross-device uniqueness, event deduplication, cancellation/late-success ordering, service/payout effects and authorized former-assignee lookup likewise remain contract work, not verified simulator capabilities.

## Independently observed behavior

Tests read actual `.phone` text and interact with visible controls; model snapshots are supplemental evidence, not sole proof. `results.json` and `supplement.json` preserve full records.

- Normal: rating initially unselected; send becomes available after choice; confirmation appears after fake authoritative result; actual browser reload preserves it.
- Delayed: receipt copy does not claim completion; reload conservatively says unresolved; fake result availability plus visible status action confirms.
- Lost response: pending copy survives screen navigation; Home retains task; opening recovers the same ID and success. Actual page reload also reconciles without another submit.
- Offline-after-send, stale and unavailable: truthful uncertain states after real reload, then recover through fake server availability and visible status action.
- Repeated actual submit calls while pending do not restore a send control or create another operation. Repeated fake delivery does not alter outcome. Fake counters are not proof of real deduplication.
- Permission lost, reassigned, cancelled and terminal rejection: actual reload exposes scoped disposition/help with mutation controls withdrawn. No other-assignee details appear. Terminal cancellation race ordering itself was not tested; fixture is a single outcome.
- Confirmed→stale: prior confirmation retained with degraded notice. Confirmed→unavailable: prior confirmation retained but notice absent (finding above).
- Happy-code neighbour: required rating remains explicit; actual reopen suppresses rating CTA by default; separate labelled proposal toggle exposes it. No code validator is invoked by status lookup in this local source. No inference that customer explicitly confirmed or internet works.
- No payout, service-working or permission-to-leave claim in sampled states. Help is an explicitly simulated Trust Line dialog without call/callback promises.
- Keyboard rating selection loses focus. Native modal and controls are present; full assistive-technology validation not performed.
- 360px viewport: document width equals viewport width, no horizontal overflow. Inspected rendered screenshot shows readable Hindi, usable control sizing and intact footer. Simulator panel precedes phone on narrow screens and requires scrolling; this is workshop framing, not proposed app IA.

## Scope and source fidelity

Read common TRIAL and SELECTED_CONCEPT; inspected prototype, IMPLEMENTATION, COPY, RUN and snapshot hashes. Did not read prior scores, the alternative agent, author conversation or author's checker implementation. Source inspection was targeted: S33 `FinalStepScreens.kt`, `InstallationViewModelNew.kt:3272`, and explicit `InstallDrilldownContent.kt:176` suppression commentary. Independently verified both supplied repository SHAs. These support primary-action mapping and the guarded proposal for reopening. No full-repo audit, backend/runtime capture or proof of production incidence claimed.

Candidate paths reveal authorship/style, so this is independent, partially masked review rather than a truly blind evaluation. Review is a model judgment, not a CSP comprehension session or final human acceptance.

## Evidence and accounting

All reviewer outputs are confined to this directory. Author artifact hashes match REVIEW-SNAPSHOT.sha256:
- prototype.html: `296c1c3336de46d0c3127ed76f50f4f564fc338419fa86124ba239cc36d94be1`
- IMPLEMENTATION.md: `dc2cde63e7b51b75de265e72c84dcf2d3badd5508cdd425737cf0e555ba64fd9`
- COPY.md: `15168a3bc8c18d0b2fdb357006371a77d68c99b3f26352f5668d4a9cc2f49c23`

Browser commands: `node outputs/implementation-comparison-2026-11-21/review-X/independent.cjs` and `node outputs/implementation-comparison-2026-11-21/review-X/supplement.cjs`, launched with approved escalation for local Chromium. Both scripts restrict browser requests to file URLs, browser timeout15s, locator timeout5s. First main run failed on a reviewer assumption that lost-response recovery still had a status button; adjusted test to accommodate already-confirmed state and reran. No author repair made.

Source commands used cat, rg, sed, shasum and git rev-parse. All final browser scripts passed execution (assertions are recorded outcomes rather than formal exhaustive unit tests). Screenshots visually inspected using view_image: `phone-rating.png`, `phone-uncertain.png`, `mobile.png`; additional `normal.png`, `stale.png`, `storage-failure.png` retained. These are browser prototype screenshots, never Android evidence.

Timing: initial reading began approximately12:55UTC (exact start not captured); first explicit time12:56:22; interactions and screenshot inspection completed by12:58:40UTC; report finalized about13:00UTC on2026-11-21. No human questions or blocked environment wait; short escalation/browser startup overhead included. Visible source/tool text approximately20k–26k tokens, estimated from returned original_token_count and truncation notices; generated review/scripts approximately3k–5k tokens by text-length proxy. This is not exact model/billing accounting and excludes hidden reasoning. First-pass scores and evidence are preserved before author fixes.
