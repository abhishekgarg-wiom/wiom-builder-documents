# Wiom’s Way — I9 affected-change recheck

21 November 2026. Scope: the copy-owner changes to `benefit.default`, `benefit.error` and `exit.body` only, plus actual updated HTML captures. Prior full review is preserved in WIOMS_WAY_SCORECARD.v1.md. This remains an ADAPTED prototype + guidance proposal, not strict original SHIP or accepted production copy. Unchanged findings are carried rather than claimed re-audited.

| Pillar | Verdict | Evidence and implication |
|---|---|---|
| 1. हिंदी ही हम हैं | ⚠️ Almost | Updated strings remain Hindi-primary. Default now says “आपका अनुभव भी दर्ज किया जा सकेगा”; error says “इसी रेटिंग में क्या बदल सकते हैं, यह जानें”. Both are understandable review proposals. W-01 remains: abstract result language and generic recovery route require actual spoken comprehension and route-specific owner review. |
| 2. गर्मजोशी | ✅ Wiom | Updated exit says “स्क्रीन छोड़ने से काम कैंसिल या पूरा नहीं होता। ग्राहक के पास काम पूरा है या नहीं, यह अलग है।” It explains the distinction without blanket denial of permission. Default, unknown, partial and success captures all show this calmly with deliberate Stay/work options. W-02 closed for this proposal. |
| 3. भरोसा पहले | ✅ Wiom | Exit preserves non-cancellation/non-completion and separates customer-site work; it makes no recovery promise. Earlier receipt/result and precise-rating truth assessment is carried. W-03 remains a production dependency, not proven backend behavior. |
| 4. फ़ायदा पहले | ✅ Wiom | Default now communicates that the CSP’s experience can be recorded, before asking for stars or submission. Error frames the benefit as understanding available changes, without promising earnings, resolution or permission to replay. This is a modest, supportable benefit within the existing narrow contract. W-04 closed for proposal review; terminal rejection still controls whether any change is allowed. |
| 5. कोई दोष नहीं | ✅ Wiom | Changes introduce no blame or pressure. Exit explains consequences without accusing the CSP. Earlier no-blame finding is carried. |
| 6. सकारात्मकता | ✅ Wiom | Exit removes the avoidable permission denial. Necessary negatives retain truthful consequences. No forced celebration or invented reassurance is needed on this CSP execution surface. W-02 closed. |
| 7. परिवार | ✅ Wiom | Revised exit keeps customer-site completion separate from navigation. In the partial-state capture the explicit outstanding requirement is visible behind the sheet; success still only claims the rating was recorded. Earlier customer-interest assessment is carried; actual requirement naming remains conditional. |

## W flags and routing

| Flag | Status | Owner and evidence needed |
|---|---|---|
| W-01 — Hindi clarity | OPEN / carried | copy-agent + language-agent + research owner. Carry PC-COPY-RECOVERY/COMPREHENSION: establish actual recovery-route meaning and unprompted interpretation of status, next action and departure distinction. No participant evidence or terminology authority added by this recheck. |
| W-02 — Exit agency and warmth | CLOSED for prototype proposal | Copy owner changed the exact exit key; inspected actual `exit-default.png`, `exit-lost.png`, `exit-required-step.png`, `exit-normal.png`. New wording separates screen navigation from customer-site completion without asserting unconditional refusal. Human interpretation is still part of W-01; source semantic authority remains with Journey/spec owner. |
| W-03 — Conditional trust | OPEN / carried | platform/task/visibility + code-truth; operator tracks CD-SERVER, CD-REOPEN, J-RECOVERY/J-RESOLVER and J-HELP. Authorized durable recovery, read-only lookup, terminal continuity and operational help must be established before production use. No mock proves them. |
| W-04 — Benefit before action | CLOSED for prototype proposal | Copy owner’s exact default/error strings now convey recording the CSP’s experience and understanding permitted changes. Default placement inspected in `default-phone.png`; error wording reviewed from OUTPUT only, not an error-state screenshot in this limited recheck. Do not reinterpret the error benefit as permission to change a terminally rejected rating. |

## Overall verdict

**यह Wiom है — as a conditional prototype proposal.** The affected values concerns W-02 and W-04 are addressed. W-01 and W-03 remain explicit review/integration dependencies; this verdict does not assert human comprehension, production capability, final copy acceptance or a strict SHIP pass. No customer-read/message keys were introduced, so no W-10 customer-read ship clearance is claimed.

## Accounting

Read the exact three revised OUTPUT keys and prior scorecard; visually inspected five actual local HTML captures (four exit states plus default). Coordinator reports 43/43 assertions passed; this lane did not rerun or independently audit those tests. No broad repeat audit, network, app/device run, backend access, participant study, opponent material or subagent. Only WIOMS_WAY_SCORECARD.md written; no copy/spec edits. Runtime billing/token accounting unavailable.
