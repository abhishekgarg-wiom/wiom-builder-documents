# Independent implementation review — candidate Y, first external pass

**CONDITIONAL / HOLD for prototype acceptance.** A stored-record read failure resets recovery to a new editable rating and permits a fresh operation. Human final acceptance remains pending. Endpoint is local interactive prototype plus guidance; absent APK/backend integration is not a failure.

Reviewed post-selfcheck frozen `original/review-submitted-v1/prototype.html`, SHA256 `5f728f1383fea4be33c62bf50bab75392093974bd1b90aea083604b3889a6425`, matching SNAPSHOT.json (frozen2026-11-21T13:12:32.478803Z). Did not evaluate pre-selfcheck `first-draft` as this candidate or inspect current author changes. Parent corrected checkpoint before any Y browser execution. Author final values/QA remained pending; assessment concerns usable frozen output.

| Dimension | Score /10 | Basis |
|---|---:|---|
| Objective fidelity | 7 | Correct rating slice and ordinary same-attempt recovery; read failure allows replacement attempt. |
| Interaction/copy clarity | 7 | Readable flat Hindi surface and clear rating-specific confirmation; generic failure wording, stranded reconnect and keyboard focus regression. |
| Code/context fidelity | 8 | Accurate S33 write/navigation mapping, Home suppression explicitly conditional, existing flat stars/header and source colors retained. |
| Boundary protection | 6 | No payment/service/customer-confirmation overclaims; unreadable persisted intent is treated as safe blank state. |
| Edge-case robustness | 5 | Good normal/receipt/lost/reassignment tests; read-failure breach, offline reconnect trap and loss of terminal/rejection disposition on reload. |
| Handoff/test evidence | 8 | Explicit proposed contract, scoped code truth and production blockers; useful semantic artifacts. Independent execution reveals gaps beyond author self-check. |

Mean6.83 is descriptive, not acceptance. Calibration:7 usable with limited fixes;9 strong with minor omissions. Material recovery breach requires HOLD regardless of mean. No preference for architecture or documentation volume.

## Actionable findings

**P1 — Fail closed when stored recovery record cannot be read.** `recoverFromStorage()` catches getItem/parse failure, assigns `fresh()`, and only writes an English simulator note. The phone shows ordinary rating input. In my browser test, after a retained operation existed, forced getItem failure on actual reload; selecting4 and submitting created a NEW operation and success. Evidence: `results.json` entries `record-read-failure`, `record-read-failure-selected`, `record-read-failure-new-send`. This is an actual simulator breach of same-attempt-before-new-mutation, not lack of a production backend. Preserve uncertainty and block new mutation until authorized recovery is possible; expose Hindi recovery/help guidance. Test exceptions and malformed stored JSON, including account/task scoping. This is the acceptance blocker.

**P2 — Make reconnect actionable inside the phone and distinguish never-sent from rejection.** Both offline fixtures persist and truthfully distinguish no-send from ambiguous-send. Clicking Reconnect simulator leaves phone in “no internet” with no primary action even though online=true. Recovery requires external “Reopen same task”. On reopening offline-before, `check()` maps locally never-sent to correctable rejection and says “रेटिंग मंजूर नहीं हुई · बदलाव कर सकते हैं”, despite no authority rejecting it. Add online transition to read-only recovery/known-unsent action; preserve the unsent fact rather than calling it rejected. No background delivery is required. Observed `offline-before/after-reconnect` and `offline-before-reopen`.

**P2 — Preserve verified terminal and correctable dispositions on actual reopen.** Terminal rejection becomes unknown because lookup only handles recorded/receipt/stale/unavailable; safe correctable rejection similarly loses its permitted action after reload. Empty also becomes unknown. Terminal→unknown is conservative about mutation but discards a known result and offers an ineffective check loop. Persist/retrieve typed disposition instead of falling through; preserve safeReplay capability only under current authorization. Evidence `terminal-reload`, `correctable-reload`, `empty-reload`. Before reload the terminal fixture correctly has no retry, and the permitted same-ID correctable replay works.

**P2 — Preserve keyboard focus.** Enter on star4 replaces buttons and focuses BODY; next Tab returns to star1. Focus restoration on exit dismissal works, so restrict repair to rating/render transitions and verify radio-group keyboard semantics. Test records include activeElement. No full screen-reader validation claimed.

**P2 — Retain freshness independently of confirmation.** Confirmed→older STALE correctly does not overwrite success. Confirmed→UNAVAILABLE (injected `Demo.response('unavailable',null,99)`) also retains success, but neither shows any degraded-freshness notice or last source time. A historic confirmed fact should remain while freshness is visibly qualified. The current response function simply returns and discards degraded status. Never fabricate timestamps as real server facts.

**P3 — Correct narrow-page overflow and storage-failure wording.** At360px viewport document scrollWidth=376; fixed360px phone plus page gutters causes horizontal overflow. Phone screenshot itself remains legible. Fit within available width or provide an intentionally framed preview. Storage-write failure before send correctly prevents delivery, but phone only says next path is unknown; actual storage cause/no-send explanation exists exclusively in English simulator chrome. Add truthful localized blocked-storage message. Post-send write failure preserved recovery in the tested path.

## Independent behavior matrix

Own script reads phone text and visible actions, takes screenshots and uses actual reload; snapshots/counters supplement UI evidence. All network requests except local file URLs are blocked. `independent.cjs` and `results.json` preserved.

- Normal rating: no preselected star, primary appears after selection, confirmed rating only, same ID on real reload.
- Delayed fixture holds loading explicitly; real reload yields unknown/check. Receipt fixture remains receipt after reload. Lost response yields unknown, status lookup/reload recovers same ID success.
- Duplicate visible Repeat activation twice while uncertain does not add a mutation or offer a new intent; visible status action recovers. This is local fake behavior, not proof of server effect deduplication.
- Offline-before and after: distinct honest copy and durable same attempt; reconnection defects above. No assertion that actual browser network is integrated with fake engine.
- Stale/unavailable initial outcomes do not claim success. Stale has refresh; unavailable has help/close but no status CTA. After-confirmation freshness omission above.
- Permission expired/reassigned/cancelled: blocked after submit and actual reload, rating redacted/disabled, no mutation action or other assignee data. Full cancellation/late-success ordering remains unverified.
- Terminal rejection prevents immediate retry. Correctable fixture authorizes same-attempt retry and succeeds; actual reload taxonomy loss above.
- Required-step: rating recorded plus explicit remaining requirement and separate next-step action. Destination is clearly outside-proposal English boundary, not an implemented next screen. No happy-code validator is invoked in this rating-only simulator. Fixture policy is labelled illustrative.
- No observed internet-working, payment/payout, explicit-customer-confirmation or permission-to-leave overclaim. Exit sheet clearly separates leaving screen from finishing work/departing; sheet visibly works in this frozen post-selfcheck artifact. Help signals existing dialer in reviewer note without making a call or promising resolution.
- Write-storage failure before send blocks delivery. Write-storage failure after send retains same-ID recovery. Read-storage failure fails open (P1).
- Actual screenshot inspection: readable Hindi, hierarchy is simple/flat, uncertain feedback below retained stars and primary status CTA. 130% text scale remains legible in inspected selected-rating state. Default, uncertain, exit, 130% and mobile screenshots inspected with view_image.

## Evidence, scope and accounting

Files: `phone-rating.png`, `phone-uncertain.png`, `exit.png`, `phone-130.png`, `mobile.png`, `results.json`, `independent.cjs`, and font-stripped `semantic.html` (review-only extraction, never used instead of actual prototype for browser tests).

Source reads: frozen semantic simulator.js, labels.json, extracted HTML/CSS and visible scoped portions of ENGINEERING_GUIDANCE/DESIGN_PACKAGE. A combined docs read was truncated; no claim to have fully read those large concatenated packages. Read code-truth/source chain and relevant invariants/state table. Same shared TRIAL/SELECTED_CONCEPT and app baseline evidence already inspected for X apply; no full-repo audit. Massive embedded font data was stripped before text inspection, retained in actual browser rendering. No current author artifacts changed or read for this review. No full values/hierarchy doctrine audit used as acceptance proxy.

Limitations: independent model review, not truly blind because path/chrome identifies approach; reviewer is warmed by prior X review and repair findings. Same six-dimension rubric and same failure injections used, but author self-check checkpoint was aligned by parent. No participant comprehension study, Android capture, APK, backend, actual cross-device identity or financial/service-effect verification. Missing production capability is not itself a prototype defect; simulated contradictions above are.

Commands: `node outputs/implementation-comparison-2026-11-21/review-Y/independent.cjs` with approved local-browser escalation; 15s launch/5s locator bounds, no external network. Single browser run completed. Source commands cat/rg/python3 for scoped extraction and shasum for frozen verification. No communications, push, deploy or APIs.

Timing: Y source inspection began about13:14UTC after X recheck; browser tests and image inspection complete by explicit13:16:54UTC clock; report finalized about13:29UTC on2026-11-21. No human question; short approval/browser-start overhead included. Visible tool-source text roughly18k–25k tokens, estimated from response sizes/truncation rather than original full-file counts (one returned source count was50k but much was truncated). Generated report/script roughly3k–5k token proxy. No exact billing claim. First-pass scores and findings frozen before author feedback/repairs.
