# Component Spec — install-execution-wizard rating completion

Status: PROPOSAL / ADAPTED · 21 November 2026. Interactive prototype + guidance only. No final lock, app modification or build. Notebook §3 and shared/TRIAL govern scope. Supplied concept selection is accepted under notebook §5; production contracts remain unverified.

## Sources and precedence

Read original ui-elements-agent and Boundary Map verbatim; current hierarchy, journey, baseline, code truth, persona, diagnosis, concept and notebook supplied by operator. Baseline source index F/T/B/E/W/K in SHIPPED_BASELINE.md is incorporated by reference at SHA `1f4e642c386470c9febd0cb378f1312c0f473739`. Inspected complete F:1276–1365, E:41–115, T:42–120 and W:77 onward; no captures exist. Evidence is CODE ONLY, not deployed parity. Source prefix below uses that index, not a second source version.

Vendored DS foundations, Compose layout rules, CTA and bottom-sheet skills consulted under `02-implementation-design-agent/skills/wiom-design-system/skills/` at library revision `f745f15917336f63b041d5d383319f42d10ec629`. Shipped realization wins over DS for this existing screen under ui-elements Doctrine and R9. No new status card, banner, badge or full-page error replacement is introduced. Added text reuses the existing flat body Text treatment; it is new content in a shipped section, not a new component type. DS skills are conflict checks, not authority to replace the baseline.

## Containers

| Surface | Decision and source |
|---|---|
| install-execution-wizard-rating, all 12 states | Existing full-screen flat Column F:1283–1339, bgScreen; preserve shipped container under Doctrine/R9. Journey identifies one final-rating decision and in-place result recovery. No toast can carry persistent uncertain/confirmed result. No new modal or success page. |
| Existing exit boundary, all 12 parent states | Existing fully expanded ModalBottomSheet E:45–57, drawn above current rating screen. Preserve shipped container under Doctrine/R9; H-EXIT-ID remains Journey inventory flag, not a new screen id. CTA skill §6 bottom-sheet dominant + soft-dismiss pairing supports stacked Primary then Tertiary. Underlying screen is inert while open. |
| Help | Existing dialer boundary T:86–89; outside app surface specification. No new help container. |

## install-execution-wizard-rating (states: default, loading, empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success)

Every row below is instantiated exactly once in order in every named state. Visibility/interaction matrix below refines rows, never reorders them. Full slot prefix is `install-execution-wizard-rating.`.

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.close | LightTopBarWithTitle T:42–78 | Existing close icon and system Back handler | WiomSpacing.xs; WiomColors.textPrimary | Preserve source asset/target; U-SHIPPED-VS-DS. Opens existing exit sheet. |
| install-execution-wizard-rating.help | LightTopBarWithTitle T:82–98 | showHelp=true; existing dialer callback | WiomTextStyle.labelMd; WiomColors.brandPrimary | Existing target, no second help slot. |
| install-execution-wizard-rating.headline | LightTopBarWithTitle Text T:102–117 | Existing rating-purpose title | WiomTextStyle.headingLg; WiomColors.textPrimary; WiomSpacing.lg/sm | Remains in header, not moved into body/result. |
| install-execution-wizard-rating.scale | RateCustomerScreen Text F:1302–1309 | Existing flat explanatory Text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Retain five-point meaning. |
| install-execution-wizard-rating.benefit | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; wrapping text, no surface | WiomTextStyle.bodyLg; WiomColors.textSecondary | One concise meaning; no decorative icon or card. |
| install-execution-wizard-rating.rating | Row + StarOption F:1313–1324,1343–1364 | Existing five stars; selection retained only when authorized; interaction gated below | WiomColors.stateWarning / WiomColors.strokeSecondary | Source sizes/assets preserved as baseline exceptions, not invented tokens. Read-only is proposal interaction gating; do not dim retained evidence or replace row with score pill. |
| install-execution-wizard-rating.result | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Same neutral text treatment in every state, including success/error. Meaning comes from copy, not green/red fill or a new icon. No default claim. |
| install-execution-wizard-rating.remaining | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Only applicable authorized requirements; cannot be hidden behind Help. |
| install-execution-wizard-rating.primary | AnimatedVisibility + WizardCtaBar + WiomButton F:1327–1337; B:31–42; W:77–104,158–172 | Primary, Standard, fillMaxWidth; no icons; enabled when visible and permitted; loading=false because loading state has no action | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight; WiomSpacing.lg/md/xl | Preserve bottom location. Change operation by authoritative state; no implicit write on navigation. |

### State and visibility matrix

Close, Help, headline, scale and benefit stay visible in all states. Stars stay visible in all states; if selected value is unavailable or unauthorized, show no fabricated selection. Retained authorized value is context, not evidence of server receipt. Remaining is visible exactly when an authorized requirement exists, except partial requires that meaning explicitly. Missing action or unknown eligibility means **absent**, not a disabled fake retry. Hidden rows consume no text height or gap. Header escape remains available during loading.

| State | rating interaction | result row | primary operation / visibility |
|---|---|---|---|
| default | Editable only when eligible, not already submitted | Absent | Submit once, only valid selected rating + eligibility; otherwise absent |
| loading | Read-only | Visible; distinguish submission in flight from read-only lookup | Absent |
| empty | Read-only | Visible; missing result is not rejection/success | Existing work navigation if available |
| receipt-pending | Read-only | Visible; receipt only | Read-only check iff supported/available/authorized |
| unknown | Read-only | Visible; outcome unknown | Read-only check iff supported/available/authorized; no mutation retry |
| offline | Read-only while disposition unresolved | Visible; distinguish known no-send from uncertain send | Absent until connectivity and authorized read-only check permit it |
| stale | Read-only | Visible; stale provenance without downgrading newer confirmation | Supported authorized read-only refresh |
| unavailable | Read-only | Visible; source unavailable | Absent until supported read-only check is available |
| error | Editable only if an authoritative correction specifically permits rating edit | Visible; authoritative rejection only | One authorized correction or proven safe replay; terminal rejection has no retry |
| blocked | Read-only | Visible; permitted scoped limitation | Supported authorized prerequisite/recovery route, otherwise absent |
| partial | Read-only | Visible; rating recorded only | Existing supported required-step route; missing route yields blocked |
| success | Read-only | Visible; rating recorded, other outcomes only independently attested | Existing work navigation, not resubmit/compulsory acknowledgement |

Read-only star appearance is the shipped row with tap handling suppressed, not a new visual disabled variant. Prototype must label simulation outside the product frame. A loading transition removes the action immediately; repeated activation must not create a second logical attempt. Component mapping does not establish backend idempotency or durable recovery.

### Layout

Retain full-width header, weighted body Column and bottom WizardCtaBar. Body owns horizontal WiomSpacing.lg and inter-child WiomSpacing.md. Retain original additional WiomSpacing.md spacer before stars; insert benefit before that spacer, keeping scale and star order. Result and remaining follow stars at the same parent-owned md rhythm. No nested gutter, fixed-height text, borders, shadows or extra surface padding on added rows. Bottom bar keeps navigation insets and lg/md/lg/xl padding from B:31–42. Header retains T's own xs chrome padding and lg/sm title padding. Text wraps intrinsically; do not shrink text or remove baseline elements to force fit. H-FOLD remains a rendered Hindi and enlarged-text check. This is a placement specification, not measured fit.

## Existing exit boundary (all parent states)

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.exit-warning | Existing Box + WarningAmber E:59–71 | Existing warning circle and asset | WiomColors.bgWarningLegacy; WiomColors.stateWarning | Preserve; raw source dimensions remain baseline exception |
| install-execution-wizard-rating.exit-heading | Text E:74–82 | Centered, wrapping | WiomTextStyle.headingLg; WiomColors.textPrimary | Existing title purpose |
| install-execution-wizard-rating.exit-body | Text E:83–89 | Centered, wrapping | WiomTextStyle.body; WiomColors.textSecondary | New meaning cannot promise durable recovery/site clearance |
| install-execution-wizard-rating.exit-stay | WiomButton E:99–104 | Primary Standard full-width | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Dismiss, restore same disposition |
| install-execution-wizard-rating.exit-confirm | WiomButton E:106–111 | Tertiary Standard full-width, stacked below Stay | WiomColors.brandPrimary; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Existing explicit navigation exit |

Sheet keeps WiomColors.dialogBg, WiomRadius.dialog top corners, WiomSpacing.xxl gutters/bottom, xl outer gaps, sm heading/body gap, xs spacer, md button gap. Source already owns modal scrim/handle through ModalBottomSheet defaults; do not invent replacements. All text remains content-height. No extra destructive CTA.

## GAPs

- GAP-SOURCE-SIZES → ds-steward: shipped StarOption and exit warning use literal dimensions/assets without named token coverage in their source; nearest foundation icon sizes are not permission to substitute. Preserve source baseline for prototype, flag as unresolved DS migration. No new component GAP is required: all new meanings fit the existing flat body Text home.
- GAP-COPY-LIMIT → spec-author/copy: shipped Text and WiomButton expose no hard character-count enforcement. Do not invent a component hard maximum. Carry hierarchy's review envelopes below and verify rendered Hindi. A copy overflow triggers review, not truncation of uncertainty/required work.

## Hand-off notes

| Slots (full rating prefix above) | Surface type | Hard component limit / inherited review envelope |
|---|---|---|
| headline | Header Text | No component hard count; hierarchy 40–50 characters |
| scale, benefit, result, remaining | Flat body Text | No component hard count; hierarchy max 50 characters each |
| close, help, primary, exit-stay, exit-confirm | Existing action/icon accessibility label | No component hard count; hierarchy 2–3 words, descriptive 4–5 maximum |
| rating | Existing five-star control | Five positions; no new text input or component copy |
| exit-warning | Existing decorative warning icon | No visible string |
| exit-heading | Sheet Text | No component hard count; hierarchy 30–40 characters |
| exit-body | Sheet Text | No component hard count; hierarchy 80–100 characters |

These are declared limits, with the hard-limit absence explicit; spec-author must not promote review envelopes into a locked measured component fact. Copy values remain copy-agent's ownership. Renderer consumes original source token values via SHIPPED_BASELINE's index; it must not replace source stars with Unicode glyphs or invent icon approximations. Build integration remains future work; app/schema ownership in docs/CLAUDE.md applies.

## Open flags

- U-SHIPPED-VS-DS → ds-steward: baseline uses Icons.Filled, source literals for star/warning size, legacy color namespaces, headingLg exit title and xxl sheet gutters, versus vendored foundations/Compose icon, token and bottomsheet conventions. Preserve all under baseline-first rule. W uses min-height token while generic Compose guidance prefers intrinsic sizing; no unilateral migration.
- U-ACTION-COUNT → Journey/decider: carries H-OVERLOADED (Close + Help + primary). No removal authorized.
- U-EXIT-ID → Journey: carries H-EXIT-ID; existing boundary explicitly mapped without creating another screen.
- U-FOLD → render/copy: carries H-FOLD; target and large-text fit unverified, no app capture.
- U-ERROR-PATTERN → decider: carries H-ERROR-PATTERN; flat preserved surface overrides replacing screen with generic error illustration under this scoped proposal.
- U-CONTRACT → platform: carries CD-SERVER/CD-REOPEN/J-RECOVERY and unknown protocol/authorization. Read-only/visibility state bindings proposed, not current app functionality.

## Verification and accounting

Mapped nine unique rating slots × twelve named states using one shared ordered table plus complete state matrix; mapped five inherited exit slots. No slot reordered, omitted, invented or merged. No new container, asset, copy value or component type. Documentation-only; pre-build, app tests, APK and device checks N/A. Visual fit, Hindi wrap and runtime verification pending downstream. Only COMPONENT_SPEC.md written. No human question, network, device or environment wait. Source reads included truncation: approximately 30–40k visible tool-source tokens, not billing, and no assertion truncated portions were fully inspected. Targeted rereads cover source realization and state mappings; original agent contract/Boundary Map read in full. Artifact word count and completion timestamp reported to operator after write.
