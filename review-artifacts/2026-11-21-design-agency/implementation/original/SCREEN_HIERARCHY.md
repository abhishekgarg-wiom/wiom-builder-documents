# Screen Hierarchy — install-execution-wizard rating completion

Status: PROPOSAL / ADAPTED; 21 November 2026. Interactive prototype + guidance only. Concept selection is authorized by MISSION_NOTEBOOK §5; specs, copy and final acceptance are not locked. One changed screen, final closeStep(RATING). This document specifies English intent, never product strings or component choices.

## Authority and evidence

Read hierarchy-agent in the supplied original package verbatim; MISSION_NOTEBOOK §3, PERSONA_BRIEF §5, DIAGNOSIS, SOLUTION_CONCEPT, JOURNEY_MAP revision 2, SHIPPED_BASELINE, CODE_TRUTH_REPORT and shared/TRIAL. Boundary Map was read as an index; routed sources are wiom-design-ux SKILL.md (principles 4, 6, 9–12 and Character Limits), design-rules.md and writing-playbook.md. Binding ordering constraints are hierarchy-agent R1–R8. UX skill prose is advisory; illustrative optimistic reassurance never licenses an unsupported claim. Customer-app doctrine is not applicable to this CSP surface.

Baseline is CODE ONLY at 1f4e642c386470c9febd0cb378f1312c0f473739. No screenshot, deployed-build parity, runtime or measured fold fit is claimed. Flat rating structure remains; no new app-wide attention surface. All uncertain-result protocol and reopened access are conditional proposals, not current capabilities.

## Shared ordering contract

Existing order is preserved: Close/Help → rating heading → scale explanation → five-star rating → conditional bottom action. New benefit, result and remaining-step slots are inserted without reordering those baseline sections. The heading retains its rating purpose; it is not replaced by a generic completion heading. The scale explanation and star row remain recognizable, including after submission, with the existing selected value where authorized and available. A missing authorized rating value is not fabricated. Input is editable only when authoritative eligibility permits it; otherwise its role is retained context.

All slots target above-fold in a 360×720 review frame. This is a budget to verify, not a capture: preserve header, scale and stars; restrict each inserted meaning to one concise microcopy unit, and avoid developer details or an additional result page. Do not silently shrink, restack or remove baseline content to fit. H-FOLD requires downstream rendered Hindi and large-text review. Optional engineering provenance stays outside the product screen.

There is at most one primary-action location. Its meaning varies by permitted state and it is absent when there is no permitted operation. Header Help remains the sole help location; do not duplicate it beside the primary. Close/system Back preserves the existing exit confirmation boundary; no direct silent exit is introduced. H-OVERLOADED carries the literal max-two-actions conflict with baseline Close + Help + primary rather than hiding that conflict.

## install-execution-wizard-rating (state: default)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Provide the benefit of giving the customer-experience rating and establish the final action will record it | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | No result claim before submission | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Only identify authoritative remaining on-site requirements, if present | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Explicitly submit selected rating once; visible only after valid selection and eligibility | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: loading)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Preserve the selected rating and explain what the user is waiting to establish | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Distinguish local submission in flight from a read-only result lookup; neither establishes server receipt | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Retain any known required on-site work; navigating away does not authorize departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | No additional primary action while the current operation is in flight; ordinary header escape remains | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: empty)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain that the authorized task or result cannot currently be found without inventing another attempt | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Absence of a lookup result does not prove completion or rejection | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Do not infer that requirements vanished with an empty lookup | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Return to existing work through established navigation; never create a replacement attempt | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: receipt-pending)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain that obtaining the result avoids repeating the same work | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Server receipt exists; business outcome is not yet confirmed | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep separately required work visible without implying site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Read-only result check only if supported and currently available; no write retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: unknown)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the value of recovering the existing result before repeating work | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Submission outcome remains unknown, including after lost response | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep known customer/on-site requirements visible; navigation is not clearance to leave | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Supported authorized read-only result check; no mutation retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: offline)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Retain the selected work where available and explain checking can resume when connectivity permits | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Distinguish known no-send from an already uncertain delivery; offline is not server rejection | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep known remaining requirements; no background-send or completion promise | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Read-only result check only when connectivity and authorization permit; otherwise absent | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: stale)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Help the CSP recognize that current confirmation is still needed | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Identify source-declared stale information; preserve newer confirmed results and last-known provenance | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Only show authorized known requirements; do not derive completion or replay permission from stale data | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Supported read-only refresh; no resubmit | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: unavailable)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Keep the unresolved work identifiable without making a resolution promise | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Current result source is unavailable; do not call the action rejected | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Retain known requirements and the distinction between screen navigation and site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Later supported read-only check when available; otherwise absent and retain existing help/escape | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: error)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the verified problem without blame and preserve reusable entered work where permitted | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Specific authoritative rejection of this action; distinguish correctable from terminal | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Show any required prerequisite before a permitted correction | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | One authorized correction or proven safe replay action; terminal rejection has no retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: blocked)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the authorized limitation without revealing another assignee’s data | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Show current permitted disposition for reassignment, cancellation, permission loss, missing route or unknown schema | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Name an authoritative missing prerequisite only if permitted; no client inference | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | One supported prerequisite or authorization recovery route if supplied; otherwise absent with existing help/escape | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: partial)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Make the recorded action useful by showing exactly what still needs doing | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Only the rating action is confirmed recorded; whole task completion is not established | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Identify the separate required step before its action; missing route yields blocked disposition | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Use the existing supported required-step route; no replay of happy-code or rating | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: success)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Allow ordinary continuation after a trustworthy action result | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Confirm only this rating recorded; task completion only when separately attested | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Show any separately attested requirements; never infer access, activation, payout, customer confirmation or site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Ordinary existing work navigation; not a compulsory acknowledgement or another submission | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## Existing exit boundary — preserved, not a new screen-id

H-EXIT-ID: Journey §3 escape must explicitly retain the baseline ExitDialog and assign its inventory treatment. Hierarchy does not create an immutable screen-id. The following subordinate slots belong to the existing rating exit boundary and apply whenever Close/system Back opens it, from every state above. No new screen or new decision is introduced.

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.exit-warning | status | Preserve existing caution before leaving the wizard | above-fold | on-demand |
| 2 | install-execution-wizard-rating.exit-heading | headline | Preserve exit decision context | above-fold | on-demand |
| 3 | install-execution-wizard-rating.exit-body | support | Explain screen exit and any known required work; no implied cancellation, confirmed completion or permission to leave site | above-fold | on-demand |
| 4 | install-execution-wizard-rating.exit-stay | primary-action | Dismiss exit boundary and retain current rating disposition | above-fold | on-demand |
| 5 | install-execution-wizard-rating.exit-confirm | secondary-action | Existing deliberate navigation exit; proposed unresolved-operation continuity remains a backend/persistence dependency | above-fold | on-demand |

Ordering rationale: preserve warning → heading/body → stay → exit exactly as baseline. Two actions only within the exit boundary; parent actions are not simultaneously interactive. The support slot answers wrong departure and lost-recovery fears before the navigation decision. Existing route persistence is not proof of durable command recovery.

## Shipped departures (screens that already ship)

| shipped section (SHIPPED_BASELINE row) | kept / moved / removed | where the new slots sit | ruling or H-SHIPPED-DEPARTURE |
|---|---|---|---|
| Rating 1 Close and Help | kept | Existing header; no duplicate help | H-OVERLOADED: baseline action-count conflict |
| Rating 2 Heading | kept | Existing header, rating intent retained | None |
| Rating 3 Scale explanation | kept | Before benefit insertion and stars | None |
| Rating 4 Five stars | kept | After inserted benefit, before result/remaining | None; read-only presentation after submit is proposed behavior |
| Rating 5 Conditional bottom bar | kept | Existing last action location, after result/remaining | State-specific legal action proposal; no baseline structural departure |
| Exit 1 Warning | kept | First within existing exit boundary | None |
| Exit 2 Heading and body | kept | After warning, before both actions | Proposed body meaning needs copy review |
| Exit 3 Stay | kept | First exit action | None |
| Exit 4 Exit | kept | Last exit action | None; operation persistence remains conditional |

No baseline section moved, merged, removed or restacked. Additions are benefit before rating, result and applicable remaining requirements after rating. No approval to redraw the flat baseline as grouped containers follows from these slots.

## Hand-off notes

- headline: existing rating purpose; UX screen-header envelope 40–50 characters. Do not substitute new completion copy merely to fit.
- scale, benefit, result and remaining: each is microcopy, max 50 characters under UX Character Limits. A state needing more truth than fits triggers H-FOLD/copy revision, not omitted uncertainty or requirements. Default result has no visible claim.
- rating: preserve existing scale and selection mechanics; no new text input or feedback survey. PERSONA fear of repeated work is answered by retained authorized value; actual persistence requires J-RECOVERY.
- primary, close, help, exit-stay and exit-confirm: short action 2–3 words, descriptive 4–5 words maximum; exact values belong to copy-agent. Primary must name actual next operation, especially submission versus read-only check versus navigation.
- exit-heading: dialog title 30–40 characters; exit-body: 80–100 characters. These envelopes are source guidance, not a fabricated current label-key lock.
- uncertain recording is owned by result; repeated work by rating + benefit; wrong site departure by remaining + exit-body; lost recovery by result + exit-body, with no unsupported persistence assurance. PERSONA §7 capabilities were not supplied: Hindi literacy and large-text needs require review, not invented research.
- UI-elements chooses existing components and token mappings; copy-agent supplies proposed Hindi and semantics without modifying slot order. Journey owns screen ids/routes; server owns legal next action. No payment or money input exists here, so a new money trust-signal is not applicable; do not add payout guarantees.

## Open flags

| Flag | Owner / closing evidence |
|---|---|
| H-OVERLOADED | Journey/decider: literal R3 max-two-actions and design-rules CTAs conflict with preserved Close + Help + primary. Keep baseline pending ruling; do not silently drop an escape or help, or call this fully compliant. |
| H-EXIT-ID | Journey: explicitly inventory inherited exit boundary and its all-state escape behavior; no new screen-id invented here. |
| H-FOLD | UI/render/copy: verify all proposed state meanings at 360×720 with actual Hindi and enlarged text; source-only baseline cannot prove fit or parity. Escalate a needed baseline move under H-SHIPPED-DEPARTURE. |
| H-ERROR-PATTERN | Decider: design-rules Error & No-Internet Pages and Empty States describe full-page illustrations; single retained rating surface and R8 prohibit introducing those replacements unilaterally. This proposal follows selected concept and preservation scope; discrepancy remains explicit. |
| H-PERSONA | Research/operator: no capability §7 supplied; no validated comprehension or literacy claims. |
| H-CONTRACT | Platform/workflow: carry J-RESULT, J-RECOVERY, J-RATING, J-RESOLVER and code-truth CD-SERVER/CD-REOPEN; no hierarchy can prove safe replay, durable continuity, terminal resolution or reopened eligibility. |

## Verification and accounting

Checked all 12 Journey §4 state names, stable slot ids, one primary location, baseline row completeness and named fear owners. Read app docs/CLAUDE.md: renderer ownership/no client business inference applies to this proposal. Rules 1–12 and pre-build, post-build, post-edit test, regression and APK gates are N/A because this lane writes documentation only and changes no app code. No build, device, network, screenshots or live milestones run. Final visual/behavior acceptance remains pending.

Accounting: targeted source read plus one documentation write and structural check; no human questions or external/environment waits. Tool-visible source output was approximately 50k tokens including duplicated concatenation and truncated material; this is output-volume accounting, not billing or a claim that truncated text was fully read. First completed artifact and validation timestamps are reported to operator from filesystem/tool output.
