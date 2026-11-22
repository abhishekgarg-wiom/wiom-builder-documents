DRAFT — NOT LOCKED

# Visual Spec — retained final rating surface

Trial v1, PROPOSAL / ADAPTED. Sources: JOURNEY_MAP revision 2; SCREEN_HIERARCHY; COMPONENT_SPEC; MOTION_SPEC; code-only SHIPPED_BASELINE at `1f4e642c386470c9febd0cb378f1312c0f473739`; MISSION_NOTEBOOK §3/§5. No app capture or deployed parity claimed. Schema determines action availability and state meanings; SC_DRAFT §4 supplies exact state→key binding, SLOT_KEY_MAP supplies all textual slots. No preview strings authored.

## §1 Layout and realization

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


## §2 Shipped departures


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


## §3 Motion

Carry MOTION_SPEC §§1–4 unchanged: semantic updates use motion.instant; navigation motion.page/ease.standard; inherited exit sheet motion.surface/ease.standard; primary reveal/withdraw spring.settle, guards immediate. No spinner, celebration, automatic timed navigation or animated result layout. Reduced motion preserves identical information/actions. M-STEP-TIMING and M-BASELINE remain unresolved/current-departure disclosures.

## §4 Copy envelopes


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


## §5 Review status

All twelve states share the nine-slot layout plus existing five-slot exit boundary. Nine-slot order and baseline sections are preserved. Character envelopes are review guidance, not hard component maxima. Render Hindi plus enlarged text before claiming fit; never truncate uncertainty/remaining work. Existing literal source sizes and icon assets remain baseline exceptions, not new token inventions. No runtime or pixel parity established. Carries upstream component/hierarchy/motion flags and SC dependency flags; final human acceptance pending.
