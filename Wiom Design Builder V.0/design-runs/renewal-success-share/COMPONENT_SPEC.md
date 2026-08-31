# Component Spec — renewal-success-share

Stage: ui-elements. Scope: which sanctioned DS component / variant / token realizes each slot of
`SCREEN_HIERARCHY.md`, and which container each surface lives in. Slot ids, meanings, and order
are inherited unchanged. No copy, no code, no Figma JSON.

Doctrine loaded (repo `wiom-design-system` @ origin/main — no installed `wiom-*` component
skills at project/user level; `wiom-design-ui` fallback NOT used, repo covers everything cited):
`wiom-design-foundations` (SKILL.md + color/patterns.md), `wiom-compose-layout-rules`,
`wiom-cta`, `wiom-dialog`, `wiom-bottomsheet`, `wiom-list-item`, `wiom-loader`, `wiom-badge`,
`wiom-toast`. Inputs: `SCREEN_HIERARCHY.md`, `JOURNEY_MAP.md` §2/§4, `CODE_TRUTH_REPORT.md`
(read-only), `COMMS_SPEC.md` M1/M1a/M1b + CM-ARTIFACT-MECH (mechanism cross-refs only).

---

## Containers

| screen-id (state) | Container | DS decision-table rule that forced it |
|---|---|---|
| `renewal-success` (default · shared · artifact-degraded · re-entry mode) | **Full screen** (pushed route; `bg.default`; scrolling content + StickyCtaBar) | wiom-bottomsheet §4 surface table: *"Payment / recharge / refund outcome → … or **Full Screen receipt for end-of-flow**"* + §6 rule 15: *"Full Screen for … end-of-flow money receipts. Money moments never go to Toast."* The journey merged the confirmation dialog into this surface (Journey M-1), and the multi-unit रसीद list + per-unit actions + persistent exit bar exceed what the Illustration sheet's fixed anatomy (one badge + heading + subtext) can hold. Money outcome → never toast (same table). |
| `renewal-success` (share-unavailable) | **No new surface** — in-place unit-state change on the full screen (status row + fallback action substitute the unit's share action). Mechanism per COMMS M1b: fallback action = clipboard copy of the M1a text (shipped precedent `IspAccountActions.kt:147-157`); post-copy guidance (comms string S7) rides a transient `wiom-toast` — Type=`Success`, behavior=`Informational` (auto-dismiss, no action, no close) | wiom-bottomsheet §4: *"Non-essential acknowledgment — 'Saved', **'Copied'**, 'Sent' → Toast."* The copy-confirmation is exactly the sanctioned toast class; the failure itself is not a money event (hierarchy: "explicitly not a money event"), so no feedback sheet/dialog is warranted. The toast is action-feedback on the user's own tap, not an arbitrated attention surface (ATTENTION_SPEC governs bell/banner/FPN/push/CT/home-card) — noted for attention-agent's awareness, not arbitration. COMMS M1b leaves system-chooser-vs-clipboard to this lane: **clipboard chosen** (works offline, no third-app dependency, shipped precedent); system-chooser recorded as an alternative for spec-author. |
| `recharge-customer-list` (loading · error · empty · loaded) | Inherited unchanged from LOCKED VS v1.1 (full screen, shipped chrome). This run realizes nothing here. | Locked spec — out of this run's realization scope per hierarchy scope ruling 1. |
| `recharge-customer-list` (confirm decision) | **`wiom-bottomsheet` · `Is Modal = true`** · `Size = Half` when the assembled content fits the Half budget (typical n ≤ 2), else `Size = Expanded` with the roster as the internal scroll region | Commit moment → `Is Modal = true` always (wiom-bottomsheet §4 Is-Modal table). Dialog excluded by the DS's own caps: Selection caps at 4 rows and *"a scrollable list inside a dialog is an anti-pattern; that pattern belongs in a bottom-sheet"* (wiom-dialog §6.9, §6.10) — the roster is runtime-variable and must scroll internally (hierarchy). Nearest moment row: *"Multi-select with Apply / Cancel → Bottom Sheet · Expanded + Apply CTA — apply-or-revert commit pattern; rows scroll"* (wiom-bottomsheet §4). Size selection is count-driven by the §4 size table itself (Compact ≤2 / Half 3–4 / Expanded 5+); `Size` is the one variant parameter allowed to change dimensions (wiom-compose-layout-rules §7). Sheet dismiss affordances (handle · scrim tap · back) all wire to the **cancel** edge — selections kept (VS T6), so the sheet's inherent dismissability matches the journey's escape exactly. |
| `recharge-customer-list` (processing) | **`wiom-dialog` · `Type = Loading`** · non-cancellable: `cancel = null` (`Show Link Button = false`) + `backDismissible = false` | wiom-dialog §4: *"Foreground loading that blocks the UI? → Dialog (Loading) — must always have an error fallback path."* Back is uninterruptible during the commit (Journey §3) → the skill's non-cancellable pattern (§7 `WiomLoadingDialog`, §9 anti-pattern pairing `cancel = null` with `backDismissible = false`). The mandated error fallback exists structurally: confirm-failed / confirm-unknown. |
| `recharge-customer-list` (confirm-failed) | **`wiom-bottomsheet` · `Size = Illustration` · `Is Modal = true`** · illustration tone `Critical` | wiom-bottomsheet §4, verbatim row: *"Feedback that needs acknowledgment or an action — **'Payment failed — Retry'** → Bottom Sheet · Illustration · Modal — more than a Toast can carry; visual + multi-line subtext + CTA."* Money failure with two support paragraphs exceeds a Dialog Alert's single short body ("short critical confirm — ≤ 1 line text"). Sheet dismiss affordances (handle · scrim · back) wire to the **dismiss → loaded** edge (selections kept, EC-3) — the journey defines this escape, so the sheet contract fits. |
| `recharge-customer-list` (confirm-unknown) | **`wiom-dialog` · `Type = Alert`** · header icon-badge tone `info` · `backDismissible = false` | wiom-dialog §4: *"Critical alert blocking all interaction → Dialog — centered halt; no escape until dismissed"* + §3: dialog is *"always dismissed by an explicit CTA … never by tapping the scrim."* Journey §4 defines **no dismiss edge** for this state (recheck / help only) — a bottom sheet's contract mandates handle + scrim-tap dismissal (wiom-bottomsheet §6.3), which would manufacture an escape the journey does not define; the dialog is the only DS surface whose contract is explicit-CTA-only. Back-press: no dismiss action exists to mirror → `backDismissible = false`; flagged (U-4) for journey/spec confirmation. Tone `info`, never `critical`/`warning` — H-7: the state must read as checking, not failure (icon-badge tone table: info = "informational · explanatory"). |

**No overlay-above-NavHost surface exists in this run** — every non-full-screen surface above is
a standard dialog or modal bottom sheet on its owning screen; motion-agent applies surface
enter/exit per its own doctrine, page motion for the `renewal-success` push and its exits.

**Chrome note — `renewal-success` ships without a `wiom-top-bar` instance.** Hierarchy defines
no title/back chrome slot; the explicit exit is the `exit-action` slot and system back → Home is
platform-level (Journey §3). DS tables are silent on success-screen chrome → flag U-5; adding a
top bar would require a new hierarchy slot, not a container decision here.

---

## renewal-success  (state: default — "success (unshared)")

Surface: full screen · `bg.default` · vertically scrolling content column (units in a lazy list
for n>1) · `StickyCtaBar` (wiom-cta §9) fixed at bottom. Screen body gutter `space-16` (surface
owns; foundations §11).

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| renewal-success.headline | text (wiom-design-foundations typography) | page title class | `type.heading.lg` + `text.default` | Foundations: "Page … headers default to `heading.lg`". Wraps to 2 lines max at 40–50 chars; no fixed height on the text frame (compose rules §2). Carries the count — copy lane. |
| renewal-success.commission-status | trust-marker row (wiom-design-foundations, color/patterns.md "Trust markers") | leading check glyph + single text | icon `ic_check_circle_rounded` @ `icon.sm` (20 dp) tinted `icon.positive` · text `type.body.lg` + `text.default` · row gap `space-8` | Patterns.md trust-marker: check icon → `icon.positive`; body on positive context → `text.default` (foundations rule 8 — `text.positive` reserved for headings/emphasis). No banner container fill — inline on `bg.default` keeps the relief block light; content = server display-ready fields only (renderer doctrine; spec-author contract). Tone family must follow the server-asserted state — non-positive states render the same row with `icon.nonAction` neutral glyph; mapping = spec-author contract note. |
| renewal-success.share-benefit | text (foundations typography) | microcopy | `type.body.md` + `text.subtle` | Benefit-before-ask line; sits directly above the first unit, gap `space-16` to it. |
| renewal-success.receipt-card | **GAP-1 — no sanctioned receipt/acknowledgement card exists** (CODE_TRUTH row 19). Interim realization: foundations Card pattern (SKILL.md Component Quick-Build "Card"), money-surface exception | container: `bg.default` + `shadow.md` **+** `stroke-small` × `stroke.subtle` (the one sanctioned shadow-AND-border pairing — foundations cross-rule 1 exception: *"critical interactive surfaces (payment cards)"* for budget-device robustness) · `radius-large` · padding `space-16` | field stack, order fixed by hierarchy: identity `type.title.sm` + `text.default` → amount label `type.body.sm` + `text.subtle`, amount value `type.heading.md` + `text.default` → reference (slot below) → date-time `type.body.sm` + `text.subtle`. Label→value gap `space-4`; field→field gap `space-12`. No dividers (≤5 fields; if ever added they inset to card padding, `stroke-small` × `stroke.default`). ≤5 fields total. **Shareable-image constraint (COMMS CM-ARTIFACT-MECH):** this card composable is the capture boundary if the client-render mechanism is chosen — nothing interactive inside it, opaque `bg.default` fill, content self-sufficient at customer baseline; render-to-bitmap itself is build-side. Share CTA and share-status live in the unit but **outside** the card bounds. |
| renewal-success.receipt-reference | field inside receipt-card (foundations typography) | label + full-id value | label `type.body.sm` + `text.subtle` · value `type.body.lg` + `text.default` | **Never truncated**: value Text has no maxLines and no ellipsis — wraps across lines (hierarchy hard rule; proof value dies with truncation). Copyable-feel = full id rendered verbatim; no interactive copy affordance inside the capture region. No monospace style exists in the 13-token type scale — `body.lg` is the realization; not treated as a gap (scale is deliberately closed). |
| renewal-success.receipt-share-action | wiom-cta | per-unit ladder (see note): first unshared unit `Primary`; other unshared units `Secondary`; `fillMaxWidth()` inside the unit · `Show Leading Icon = true`, leading `ic_share_rounded` (interim — see GAP-2) · `Show Trailing Icon = false` | per wiom-cta §4.1/§4.2 state tables (Default/Pressed/Disabled/Loading) · icon @ `icon.sm` tinted per type (`icon.inverse` / `icon.brand`) | Pairing: wiom-cta §6 inline row *"Card primary action → full-width inside card → Primary"* gives the in-unit placement; universal rule 2 (*max 1 Primary per screen*) forbids repeating Primary across n units → single-Primary ladder: the **first unshared unit in server order** holds the screen's one Primary; remaining unshared units are Secondary (alternate prominent action). The DS pairing table has no repeated-per-unit row → U-1. CTA fires the WhatsApp direct intent (COMMS M1 mechanics — comms/build lane). CTA text never wraps/truncates (rule 7). |
| renewal-success.batch-context | text in StickyCtaBar (wiom-cta §9 bar anatomy) | centered microcopy above the exit CTA | `type.body.md` + `text.subtle` · gap to CTA `space-8` | Hierarchy allowed it to ride the persistent bar — **that call is made here: it rides the bar**, keeping it adjacent to the continue-vs-done decision. Bar owns gutter `space-16`, top `space-16` / bottom `space-12` + safe-area, `bg.default`, 1 dp top border `stroke.subtle`, `shadow.none` (wiom-cta §5). |
| renewal-success.exit-action | wiom-cta | `Secondary` · `fillMaxWidth()` in StickyCtaBar · no icons · server-decided label variant (continue / done per pendingCount — Journey §7) | wiom-cta §4.2 (2 dp `stroke.brand.focus` border, `text.brand`, pressed `bg.brand.subtle`) | Sticky placement per wiom-cta §5: removing it would leave no way to complete the screen's purpose (advance/close) → sticky-bottom; always visible without scrolling (hierarchy above-fold demand). Type Secondary, not Primary: the screen's one Primary is the unit-ladder share action (the screen's reason to exist, H-2); Secondary standalone is sanctioned-but-rare (wiom-cta §3 "rarely standalone") and the sticky-bar pairing table has no lone-Secondary row → U-2. Not Tertiary — a forward batch-advance is not a soft dismiss. |

Layout notes: root Column, horizontal padding `space-16` (surface owns gutter); vertical rhythm
via `Arrangement.spacedBy` on parents, never child margins: headline → commission-status
`space-8` (one relief block); → share-benefit `space-16`; → first unit `space-16`; unit → unit
`space-16` (between-cards default). Unit = Column gap `space-12`: [receipt-card] →
[receipt-share-status, shared state only] → [share action]. All text frames content-driven
height, `fillMaxWidth()` default; units in `LazyColumn` for n>1 (units 2..n below fold by
necessity — hierarchy). No fixed dimensions anywhere; CTA heights emerge from `space-12`
vertical padding + 24 sp line-height.

## renewal-success  (state: success (per-customer shared))

Delta only — one slot inserted per shared unit; that unit's share action changes variant:

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| renewal-success.receipt-share-status | wiom-badge (Label) + meta text (foundations typography), one status row | Badge/Label · `Size = Small` · `Color = Positive` · `Style = Tinted` (Small ships Tinted only) + trailing timestamp text · row gap `space-8` | badge `bg.positive.subtle` + `text.positive` (`type.label.sm` at Small) · timestamp `type.body.sm` + `text.subtle` | Badge carries the shared-state term (badge caps short copy — wiom-badge §3: Label, "Confirmed" class; passive, never tappable); the when-shared rides the adjacent meta text. Sits above the unit's share action (hierarchy 4a: status-before-action). Positioned inside the unit, **outside** the capture-region card. |
| renewal-success.receipt-share-action (shared units) | wiom-cta | `Tertiary` (re-send: soft, repeatable) · `fillMaxWidth()` · leading `ic_share_rounded` | wiom-cta §4.3 | Re-send is idempotent/harmless (Journey §4) → demoted to the soft inline class (wiom-cta §6 inline "Single inline action → Tertiary"). Unit keeps its list position (no reshuffle — hierarchy). The single-Primary ladder re-evaluates: Primary always sits on the first **unshared** unit; when all units are shared, no Primary remains among units (all Tertiary re-send) — exit stays Secondary. |

## renewal-success  (state: share-unavailable — scoped to the failed unit)

Substitution within the unit; rest of screen unchanged. Screen still holds one primary
(fallback action inherits the replaced share action's ladder position) and one secondary (exit).

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| renewal-success.share-fallback-status | status row (foundations typography + iconography) | leading info glyph + text, first in the unit's reading order | `ic_info_rounded` @ `icon.sm` tinted `icon.info` · text `type.body.md` + `text.default` · row gap `space-8` | Info family = "explanatory feedback / neutral status" (rule 8: info body may be `text.default`) — deliberately NOT critical/warning: not a money event, no blame (hierarchy). No container fill — a tinted banner would over-weight a delivery hiccup. |
| renewal-success.share-fallback-action | wiom-cta | same Type as the share action it replaces (ladder position inherited: Primary / Secondary / Tertiary) · `fillMaxWidth()` · leading `ic_content_copy_rounded` @ `icon.sm` | per wiom-cta §4 tables for the inherited type | Fires clipboard copy of the M1a text form (COMMS M1b; shipped precedent). Post-copy: `wiom-toast` Type=`Success` behavior=`Informational` — container `bg.default`, `radius-small`, `shadow.lg`, icon `ic_check_circle_rounded` @ 24 dp `icon.positive`, message `type.body.lg` + `text.default` (string = comms S7 via CM-STRINGS; shipped English toast is not a precedent). Toast gutter conflict flagged U-3. |

## renewal-success  (state: artifact-degraded (partial))

No realization delta on-screen — same components, same tokens, same order (hierarchy:
"identical hierarchy is the point"). The on-screen card is already the content-complete text
form. The only change is build/comms-side: the share intent payload drops `EXTRA_STREAM` and
sends M1a `text/plain` (COMMS ladder). No degradation-notice element exists, by design.

## renewal-success  (state: re-entry mode)

Same components as default; deltas:

| slot-id | delta realization |
|---|---|
| renewal-success.headline | Unchanged component/tokens; recency anchor is copy content within the same envelope. |
| renewal-success.commission-status | Same trust-marker row; **renders only when the E3 contract returns commission fields** (H-REENTRY-CLAIMS) — visibility is server-driven, never client-inferred; component unchanged when present. |
| share-benefit / receipt-card / receipt-reference / receipt-share-action | Unchanged (share ladder identical; units = E3 confirmed set). |
| renewal-success.batch-context | **Absent** — StickyCtaBar carries the exit CTA only. |
| renewal-success.exit-action | wiom-cta `Secondary`, single label variant (home only). |

---

## recharge-customer-list  (delta states only)

`loading` / `error` / `empty` / `loaded`: inherited unchanged from LOCKED VS v1.1 — named here
for design-qa matching; no realization emitted by this run.

### recharge-customer-list  (state: confirm decision)

Container: `wiom-bottomsheet` Modal (per Containers). Sheet booleans: `Show Handle = true`,
`Show Title = true`, `Show Top Safe Space = true`, `Show Button Group = true`.

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| recharge-customer-list.confirm-headline | wiom-bottomsheet Header (`2993:8`) | `Show Title = true`; no leading icon, no subtitle, no trailing action | Title `type.heading.md` + `text.default` · header padding 8T/16R/16B/16L · 1 dp divider `stroke.subtle` below | Dialog-title envelope 30–40 chars incl. count fits heading.md. |
| recharge-customer-list.confirm-roster | wiom-list-item, one row per selected customer + total row when n>1 | `Type = Default` · `State = Default` · `Has Leading = false` · `Has Trailing Icon = false` (status/info row — no chevron) · `Has Trailing Meta = true` · non-interactive (`onClick = null`) · total row: same variant, meta = total amount | Primary `type.body.lg` + `text.default` (identity) · Trailing Meta `type.body.sm` + `text.subtle` (amount) · row padding `space-16` (row-owned) · min-height 48 dp · rows stack 0-gap, no dividers (wiom-list-item §6.8) · edge-to-edge in the sheet (sheet contract §3) | Rows are display, not navigation — chevron off per the component's own boolean purpose ("status rows — info display"). Amount rides Trailing Meta per component ship — emphasis limitation flagged GAP-3. The roster is the sheet's internal scroll region: hosted in its own capped scrolling list so consequence + action bar stay on-screen for large n (compose rules §2 sanction `heightIn(max)` with a named reason — "internal roster scroll keeps commit context visible"; cap computed from the sheet size budget at build, no raw value specced). Row primary ships `maxLines = 1` — identity truncation risk routed to spec-author (hand-off). |
| recharge-customer-list.confirm-consequence | text in sheet content (foundations typography) | one paragraph between roster and action bar | `type.body.md` + `text.subtle` · horizontal padding `space-16` (plain text has no row-owned gutter) · gap above `space-16` | Calm stakes line; tone/wording is copy/wioms-way lane. Sits outside the roster scroll region — always visible. |
| recharge-customer-list.confirm-commit-action | wiom-cta in the sheet Action Bar (Button Group) | `Primary` · side-by-side **right** slot · `weight(1f)` · no icons | wiom-cta §4.1 | Pairing: wiom-cta §6 bottom-sheet row *"Dominant + weighty dismiss → side-by-side · Secondary (left) + Primary (right)."* Not Destructive — claiming commission is a forward commit, not data loss (§3: red is for losing data). Side-by-side hard limit: ≤14 Hindi chars per slot. |
| recharge-customer-list.confirm-cancel-action | wiom-cta in the same Button Group | `Secondary` · side-by-side **left** slot · `weight(1f)` | wiom-cta §4.2 | Weighty dismiss (returns to loaded, selections kept — VS T6); also wired to handle/scrim/back dismissal so every escape is the same edge. ≤14 Hindi chars. |

Layout notes: sheet owns surface (top `radius-xlarge`, `shadow.md`, no border, `bg.scrim` when
modal); content → action bar gap `space-48` (V2 ship); action bar `px-16 · pb-16 · pt-0`,
Button Group internal gap 12 dp.

### recharge-customer-list  (state: processing)

Container: `wiom-dialog` `Type = Loading`, non-cancellable (per Containers).

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| recharge-customer-list.processing-status | wiom-dialog Loading (title + body text block) + wiom-loader | dialog `Type = Loading` · `Show Link Button = false` · spinner = wiom-loader `Type = Spinner` · `size = md` · `color = brand` (20 dp inside the 40 dp header container, per wiom-dialog §2) | dialog surface `bg.default` · `radius-xlarge` · `shadow.xl` + platform scrim · padding `space-24` · Title `type.heading.md` + `text.default` · Body `type.body.md` + `text.subtle` · centered | ONE slot realized across the component's Title + Body props (the component requires a Title; the expectation cue rides Body) — key split is spec-author's mapping call, noted in hand-off. Zero CTAs is correct and component-sanctioned (Loading uses 0..1). Covers the whole calculate+release chain as one state (M-1). |

### recharge-customer-list  (state: confirm-failed)

Container: `wiom-bottomsheet` `Size = Illustration` Modal, tone `Critical` (per Containers).

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| recharge-customer-list.fail-headline | wiom-bottomsheet Illustration Block heading (+ wiom-icon-badge Lg) | badge glyph `ic_error_rounded` · tone `Critical` · centered | badge `bg.critical.subtle` + `icon.critical` (96 dp Lg) · heading `type.heading.md` + `text.default` · block `pt-16 · pb-48 · px-16`, badge→text `space-24` | Critical tone is sanctioned for "payment failure" (wiom-bottomsheet §5 tone table). No-blame wording is copy lane. |
| recharge-customer-list.fail-safety | text — first paragraph of the block's body region | centered · first in reading order | `type.body.md` + `text.subtle` · heading→body gap `space-12` | The component's Figma `Subtext` is a single prop; this state needs two distinct support slots → realized via the sheet's slot-based content (sanctioned Compose API), Figma prop gap flagged GAP-4. |
| recharge-customer-list.fail-cause | text — second paragraph, same region | centered | `type.body.md` + `text.subtle` · paragraph gap `space-8` | Framing must cover EC-5 without blame — copy lane. |
| recharge-customer-list.fail-retry-action | wiom-cta in Action Bar | `Primary` · side-by-side right · `weight(1f)` | §4.1 | wiom-cta §6: dominant + weighty dismiss → side-by-side Secondary (left) + Primary (right). ≤14 Hindi chars each. |
| recharge-customer-list.fail-dismiss-action | wiom-cta in Action Bar | `Secondary` · side-by-side left · `weight(1f)` | §4.2 | Also the target of handle/scrim/back dismissal → loaded, selections kept (EC-3). |
| recharge-customer-list.fail-help | wiom-cta, inline in content (NOT in the Action Bar) | `Tertiary` · hugs content, centered below the body region · no icons | §4.3 (`text.brand`, transparent, pressed `bg.brand.subtle`) | wiom-cta §6 inline row: "Single inline action → hugs → Tertiary." Keeps the retry/dismiss pair clean per hierarchy (help is not a CTA-bar occupant). Destination unresolved (H-HELP-DEST / J-ESCALATION-TARGET) — target pending, realization stands. |

### recharge-customer-list  (state: confirm-unknown)

Container: `wiom-dialog` `Type = Alert`, `backDismissible = false` (per Containers).

| slot-id | component (skill) | variant / props | tokens | notes |
|---|---|---|---|---|
| recharge-customer-list.unknown-headline | wiom-dialog Alert Title (+ wiom-icon-badge Md header) | badge `size = md` (48 dp) · tone `info` · glyph `ic_sync_rounded` · left-aligned per Alert | badge `bg.info.subtle` + `icon.info` · Title `type.heading.md` + `text.default` · dialog padding `space-24`, header→text `space-16` | Info tone, checking glyph — H-7: must never read as failure; critical/warning tones excluded. |
| recharge-customer-list.unknown-safety | wiom-dialog Alert Body | single body | `type.body.md` + `text.subtle` · title→body `space-8` | Reason-before-ask; fits the component's one-body anatomy exactly. |
| recharge-customer-list.unknown-recheck-action | wiom-cta in dialog button group | `Primary` · **Stacked** layout · `fillMaxWidth()` | §4.1 · main→buttons gap `space-48` · group gap 12 dp | Stacked is the dialog default and required here: recheck may need a descriptive 4–5-word label (hierarchy allows), which the ~126 dp side-by-side cell would truncate (wiom-dialog §1 callout). |
| recharge-customer-list.unknown-help | wiom-cta in the same stacked group | `Tertiary` · stacked below Primary · `fillMaxWidth()` | §4.3 | Only one real action exists in this state (hierarchy), so help-as-stacked-Tertiary is the dialog anatomy's lowest-priority tappable position — 2 CTAs total, rule 6 holds; Tertiary never beside Primary (stacked only) holds. Same unresolved destination as fail-help. |

---

## GAPs  (route: ds-steward-agent — open until drafted or rejected by the DS owner)

| # | GAP | What is missing | Nearest existing component considered | Interim in this spec |
|---|---|---|---|---|
| GAP-1 | **Receipt / acknowledgement card component** (predicted by CODE_TRUTH row 19 — ABSENT app-wide and DS-wide) | A registry-level रसीद artifact card: fixed field anatomy (identity → amount → reference → date-time), customer-baseline legibility, and a **capture-region contract** for render-to-bitmap sharing (COMMS CM-ARTIFACT-MECH: no interactive children, opaque fill, self-sufficient content) | Foundations Card quick-build (used as interim); wiom-list-item stack (rejected — rows are navigation/selection/display, not a proof document, §6.9); wiom-loader Skeleton Card (placeholder only) | Foundations Card pattern with the payment-card shadow+stroke exception, fully token-specced above — candidate anatomy for the registry proposal |
| GAP-2 | **WhatsApp brand glyph** in the DS icon library | The habitual-channel signal on the share CTA; WhatsApp is not in Material Symbols Rounded and no `ic_partner_whatsapp` drawable is documented in DS (pathshala's `WhatsAppShareButton` is app-local, not a DS asset) | `ic_share_rounded` (generic share, Material Symbols Rounded mirror) | `ic_share_rounded` as leading icon; never a look-alike substitute (compose rules §5) |
| GAP-3 | **wiom-list-item trailing-meta emphasis variant** | A money-verification row needs the amount at more than `type.body.sm` + `text.subtle`; the component ships exactly one meta style | wiom-list-item `Has Trailing Meta` (used as interim) | Component ship values used verbatim — no inline override |
| GAP-4 | **wiom-bottomsheet Illustration: second body-text slot** | confirm-failed carries two distinct support slots (safety, cause); the Figma Illustration variant exposes a single `Subtext` prop | wiom-bottomsheet Illustration `Subtext` (holds one) | Two `type.body.md` paragraphs via the sheet's slot-based Compose content (sanctioned API); Figma prop parity is the registry ask |

---

## Hand-off notes

### Toward copy / spec-author (declared input for VS/SC drafts; hard limits are source values the Visual Spec carries verbatim; spec-author turns this into SLOT_KEY_MAP.md — copy-agent reads only the locked SoTs)

| slot-id | surface type | hard limit from the chosen component |
|---|---|---|
| renewal-success.headline | full-screen page header (`type.heading.lg`) | envelope 40–50 chars incl. count; wraps ≤2 lines; no component truncation |
| renewal-success.commission-status | inline trust-marker text (`type.body.lg`) | ≤50 chars + amount; server display-ready fields only |
| renewal-success.share-benefit | inline microcopy (`type.body.md`) | ≤50 chars |
| renewal-success.receipt-card | card field labels + values | ≤5 fields; labels sentence case, `type.body.sm`; content must read standalone at customer baseline (~10 s) — co-audience is the customer |
| renewal-success.receipt-reference | card field: label + verbatim id | label ≤20 chars; **id never truncated/abbreviated — realization wraps, never ellipsizes** |
| renewal-success.receipt-share-action | per-unit CTA (Primary/Secondary/Tertiary ladder) | short CTA 2–3 words; CTA text never wraps/truncates/shrinks (wiom-cta rule 7) |
| renewal-success.receipt-share-status | badge label + meta timestamp | badge = short state term only (Label badge caps short copy, ~2 words); when-shared rides the meta text (`type.body.sm`) — two keys, one slot |
| renewal-success.batch-context | sticky-bar microcopy | ≤50 chars incl. count; single line preferred |
| renewal-success.exit-action | sticky-bar CTA (Secondary, full-width) | descriptive CTA ≤4–5 words; never wraps; two server-decided label variants (continue/done) + re-entry home-only variant |
| renewal-success.share-fallback-status | in-unit status row (`type.body.md`) | ≤80 chars; no-blame, not-a-money-event framing |
| renewal-success.share-fallback-action | in-unit CTA (inherited ladder type) | short CTA 2–3 words |
| (comms S7, not a hierarchy slot) | toast message (`type.body.lg`) | single line preferred (~40 chars before wrap); string owned by comms CM-STRINGS, never copy-agent |
| recharge-customer-list.confirm-headline | bottom-sheet Header Title (`type.heading.md`) | 30–40 chars incl. count token |
| recharge-customer-list.confirm-roster | list-item Primary (identity) + Trailing Meta (amount) | **row primary ships `maxLines = 1`** — long identities will ellipsize; spec-author must either bound the identity field in the contract or this becomes a GAP-3-adjacent variant ask |
| recharge-customer-list.confirm-consequence | sheet inline body (`type.body.md`) | 80–100 chars; no penalty vocabulary (wioms-way sensitive) |
| confirm-commit-action / confirm-cancel-action | side-by-side sheet CTAs | **≤14 Hindi chars each** (side-by-side hard cap, wiom-cta §6¹) |
| recharge-customer-list.processing-status | Loading-dialog Title + Body | one slot → two keys (Title 30–40; Body carries the expectation cue, ≤50) — mapping is spec-author's call, declared here |
| recharge-customer-list.fail-headline | Illustration-sheet Heading (`type.heading.md`) | 30–40 chars; no blame |
| fail-safety / fail-cause | sheet body paragraphs (`type.body.md`) | 80–100 chars each; safety paragraph first |
| fail-retry-action / fail-dismiss-action | side-by-side sheet CTAs | ≤14 Hindi chars each |
| fail-help / unknown-help | Tertiary text CTA | 2–3 words |
| recharge-customer-list.unknown-headline | Dialog Alert Title (`type.heading.md`) | 30–40 chars; forbidden frame: failure vocabulary |
| recharge-customer-list.unknown-safety | Dialog Alert Body (`type.body.md`) | 80–100 chars |
| recharge-customer-list.unknown-recheck-action | Dialog stacked Primary (full-width) | 2–3 words; descriptive 4–5 allowed (stacked layout chosen to permit it) |

Additional spec-author notes: commission-status tone mapping per server state (positive vs
neutral) belongs in the surface contract; clipboard-vs-system-chooser decision recorded as
clipboard (M1b) with chooser as the documented alternative; E3 conditional rendering of
commission-status is contract-driven (H-REENTRY-CLAIMS).

### Toward build (component skill + variant per slot = the build contract — wiom-figma generation and ui-builder consume this spec + OUTPUT.md; nobody re-derives components; figma-analyst applies only once a Figma file exists)

- Figma node ids for instancing: CTA set `2038:116` (+ Button Group `2982:357`) · Dialog set
  `2151:348` (Loading `2151:336`, Alert `2151:7`) · Bottom Sheet set `3022:424` (Half `3020:124`,
  Expanded `3020:227`, Illustration `3021:403`) + Header `2993:8` · List Item set `1655:487` ·
  Badge Label `1499:962` · Toast set `2222:478` · Spinner `2043:38`. Variant strings are
  case-sensitive per each skill's §1.
- Icons cited: `ic_check_circle_rounded`, `ic_share_rounded`, `ic_info_rounded`,
  `ic_content_copy_rounded`, `ic_error_rounded`, `ic_sync_rounded` — all from the bundled
  Material-Symbols-Rounded mirror set. Per wiom-compose-layout-rules §5: if any is absent from
  the bundle, stop and flag — never substitute a look-alike.
- Receipt-card capture region (GAP-1 interim): the card composable is the bitmap boundary if
  CM-ARTIFACT-MECH resolves to client-render; keep it free of interactive children and
  independent of screen scroll state. Render-to-bitmap mechanism itself is build-side
  (spec-author + code-truth carry the mechanism decision).
- Single-Primary share ladder is data-driven (first unshared unit in server order) — a variant
  swap on the same component instance, no dimension change (compose rules §7).
- Sheet/dialog dismissal wiring: confirm sheet → cancel edge; fail sheet → dismiss edge;
  unknown dialog → no back dismiss (`backDismissible = false`); processing dialog non-cancellable.
- CD-STALE (CODE_TRUTH) applies to the shipped-precedent file:line cites (IspAccountActions) —
  re-verify before build.

---

## Open flags

| Flag | What | Routed to |
|---|---|---|
| U-1 | wiom-cta §6 pairing master table has no row for a **repeated per-unit action list**; realized here as the single-Primary ladder (first unshared unit Primary → other units Secondary → shared units Tertiary re-send) to hold universal rule 2 (max 1 Primary/screen). If the ladder's variant-by-position reads as inconsistent in testing, the fix is a DS pairing-table amendment, not per-screen improvisation | ds-steward (pairing-table row proposal); hierarchy-agent awareness (slot priorities unchanged) |
| U-2 | Sticky-bar pairing table has no **lone-Secondary bar** row; exit-action realized as standalone Secondary ("rarely standalone" — sanctioned but unlisted) because the screen's Primary lives in the unit ladder | ds-steward (pairing-table clarification) |
| U-3 | **Doctrine conflict:** foundations §11 surface-gutter table says toast gutter = 8 dp each side; wiom-toast §2 says the toast surface owns `space-16` start/end. Affects the M1b copied-feedback toast | ds-steward (token-conflict ruling) |
| U-4 | confirm-unknown realized as a Dialog with `backDismissible = false` because Journey §4 defines no dismiss edge for the state; the resulting back-press dead-key needs journey/spec confirmation (alternative: back triggers recheck — a journey-lane decision, not made here) | journey-agent + spec-author |
| U-5 | `renewal-success` ships without `wiom-top-bar` — no chrome slot exists in the hierarchy and DS decision tables are silent on success-screen chrome; system back → Home covers escape (Journey §3). If a title/back affordance is wanted, it is a new hierarchy slot | hierarchy-agent awareness; ds-steward (chrome guidance candidate) |
| U-6 | The M1b post-copy toast is action-feedback, not an arbitrated attention surface — asserted here from ATTENTION_SPEC's surface roster (bell/banner/FPN/push/CT/home-card); attention-agent should confirm the roster reading since R-2 ("zero interrupting surfaces on the success moment") is otherwise absolute | attention-agent |
