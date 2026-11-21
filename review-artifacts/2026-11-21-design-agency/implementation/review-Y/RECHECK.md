# Candidate Y — targeted final recheck

**Prior external-review HOLD cleared for the local prototype endpoint. Human final acceptance remains pending.** First-pass6.83/HOLD remains preserved in REVIEW.md; this does not resolve separate formal-package gates or establish production readiness.

Verified current prototype SHA256 `03d207bedbb8370576f12be3b97d69f4e10575c9a0440e9db47084cdb5abc121`, matching coordinator's frozen final. Read semantic simulator.js and EXTERNAL_REPAIRS.md, then independently executed `recheck.cjs`; author14/14 and47/47 counts were not substitutes for testing.

**Material repair verified:** after actual reload with malformed stored JSON, and separately with forced getItem exception, phone shows truthful Hindi “previous result could not be read; do not resend; get help.” Rating controls are disabled, no primary submission appears, and direct selection/submission attempts create no ID or delivery. Both remain blocked/storage-read. The original fail-open acceptance blocker is repaired.

Other targeted outcomes:

- Offline-before reconnect now offers a phone status action. Lookup keeps the answer explicitly unsent, with zero deliveries; only explicit subsequent submission sends the same intent. No false rejection wording in this path.
- Actual reload preserves terminal rejection/no retry, correctable rejection/permitted retry, and empty disposition. Previous fallthrough to unknown is repaired.
- Enter preserves star4 focus, ArrowRight selects/focuses star5, and Tab proceeds to primary. Roving radio behavior improves keyboard continuity.
- Confirmed result remains while current-version stale and newer unavailable responses append visible freshness qualifiers. Lower-version outcomes are still ignored; this is order protection rather than proof that every old injected response should change freshness. No timestamp is invented.
- At360px viewport, document scrollWidth is360; prior horizontal overflow is repaired.

Inspected actual screenshots `v2-storage-read.png`, `v2-freshness.png`, `v2-mobile.png` using view_image: Hindi readable, blocked input clear, freshness below confirmed rating, mobile CTA intact. These are HTML browser images, not Android captures. Full UI strings/model snapshots in `recheck-results.json`.

Remaining minor wording: connected-but-unsent state still carries a generic “when internet returns” benefit line, although actionable state correctly knows connectivity returned. Terminal rejection shares “learn what can change” benefit copy with correctable rejection, while its result correctly prohibits resubmission. Clarify these in language polish; neither is a remaining mutation-boundary breach. Freshness could more explicitly distinguish historic confirmation from inability to retrieve newer status. Formal copy/human comprehension review remains valuable.

**Current delta scores:** objective8, interaction/copy8, code/context8, boundary8, robustness8, handoff8; mean8.0. Improvements reflect independently verified recovery, reload taxonomy, keyboard and mobile behavior. First-pass scores are not overwritten. This is a targeted recheck, not exhaustive revalidation of all original states or production contracts.

Same limitations: local fake outcomes do not establish backend uniqueness, authorization continuity, side-effect dedupe, actual Home resume route, resolver ownership or real connectivity integration. Human acceptance, production contracts, runtime and comprehension remain pending. Reviewer knows authorship and is warmed by both candidates.

Accounting: work began shortly after13:46UTC request; tests/hash check complete explicit13:47:14UTC; screenshots/report finished about13:48UTC2026-11-21. One successful local Chromium run,15s launch/5s locators, all external requests blocked; no author edits, real APIs or communications. Visible source/tool text approximately6k–8k tokens; generated script/report approximately1.5k–2.5k tokens by rough text proxy, not billing. Evidence confined to review-Y.
