# Wiom Figma Components — Full Catalog

Source: Vyom Design Generator plugin library. Design system of record: Figma **Wiom DS V2** (`ZPErh7YU7omdbyy2o268Qo`). Legacy screen templates below come from CA-Jan-Sprint-2024 (`yjO3m8qZfJiM2BmT6VBT7z`).

---

## Part 1: Vyom Design Generator Plugin Components

These are real component instances the Vyom Design Generator plugin can create.

### Chat Top app bar
- **Height:** 88px
- **Description:** Status bar + header row with avatar, title, subtitle, and trailing action icons
- **Place at:** y=0
- **Editable text:**
  - `title` — App/chat name (default: "व्योम")
  - `subtitle` — Status line (default: "ऑनलाइन")
- **Visual:** Circle avatar with lavender border + pink wave logo, "व्योम" title, "ऑनलाइन" in green, Call + More icons, bottom border

### Top app bar
- **Height:** 88px
- **Description:** Simple top app bar with back arrow and title text
- **Place at:** y=0
- **Use for:** Non-chat screens (onboarding, settings, forms)
- **Editable text:**
  - `title` — Screen title (default: "Title")

### NEW Sticky Top Bar
- **Height:** 80px
- **Description:** Net-card banner showing connection status and a CTA button
- **Place at:** Directly below top app bar (y=88)
- **Editable text:**
  - `heading` — Net owner/plan label (default: "घर का नेट: रमेश")
  - `status` — Connection status (default: "कनेक्ट है")
  - `ctaLabel` — CTA button text (default: "बुकिंग पूरी करें")
- **Visual:** Shadow (no border), 12dp padding, 24dp home_wifi icon (no grey circle)

### Chat Messages A11
- **Height:** ~120px (variable)
- **Description:** Chat bubble with message body, timestamp, and optional CTA button
- **Editable text:**
  - `messageBody` — Message text (default: "नमस्ते रमेश जी")
  - `timestamp` — Time shown (default: "12:00 PM")
  - `Button Text` — CTA button text (key is literally "Button Text")
- **Visual:** Grey `#EBEDF0` bot bubbles, white user bubbles, top-left bot tail, top-right user tail, dashed dividers, Medium 14sp CTA text
- **IMPORTANT:** Name is exactly `Chat Messages A11` — not "Chat Messages"

### Chat Typing Field
- **Height:** 56px
- **Description:** Input pill at the bottom of the chat screen
- **Place at:** y ~664 (bottom of screen)
- **Editable text:**
  - `hint` — Placeholder text (default: "यहाँ लिखें ....")
- **Properties:** Microphone/attachment leading icon, send trailing icon

### Input-Field
- **WARNING:** This component does NOT work reliably in the plugin. Use raw FRAME + TEXT nodes instead.
- **Editable text:** `title-text` (label), `content` (placeholder)

### actions (Frame Template)
- **Height:** ~80px
- **Description:** Bottom CTA section with pink button and terms text
- **Type:** Frame (not component) — plugin clones via `findFrameTemplate()` fallback
- **Editable text:** `buttonLabel`, `termsText`

### Status Bar
- **Height:** 24px
- **Description:** System status bar (time, battery, wifi, cellular)
- **Note:** Usually embedded inside `Chat Top app bar`. Only use standalone for custom headers.

### Text Override Matching

The plugin matches text overrides by **current text content**, not by node name:
```json
"textOverrides": {
  "Button Text": "पता लिखें"
}
```

---

## Part 2: Atoms, molecules, organisms → DS V2 component skills

The V1 atomic specs that used to live here (CA-Jan-Sprint-2024 buttons, input field, navigation bar, dialog, plan card, colour/type/spacing/radius atoms) were removed on Oct 5 2026 — they contradicted DS V2. Use:

| Need | Load |
|---|---|
| Colours, type, spacing, radius, stroke, shadow, scrim | `wiom-design-foundations` |
| Buttons / CTAs | `wiom-cta` |
| Input fields | `wiom-input-fields` |
| Navigation bar | `wiom-navigation-bar` |
| Top bar | `wiom-top-bar` |
| Dialog / modal | `wiom-dialog` |
| Bottom sheet | `wiom-bottomsheet` |
| List rows | `wiom-list-item` |
| Badges | `wiom-badge`, `wiom-icon-badge` |
| Checkbox / radio / switch | `wiom-selection-controls` |
| Tabs, filters, chips | `wiom-tabs-filters` |
| Toast | `wiom-toast` |
| Loaders, progress | `wiom-loader`, `wiom-progress-indicator` |

Plan Card has no DS V2 skill yet — compose it from `wiom-list-item` / `wiom-badge` / `wiom-cta` on a foundations card surface, and flag it as a GAP.

---

### TEMPLATES

> **Structure only.** These templates show layout order and spacing rhythm. Their colour, type and radius values are V1 (`T3_20_Bold`, `B2_14_Regular`, `#665E75`, 24 px button radius …). Resolve every value through `wiom-design-foundations` (legacy names → `references/typography.md` §Legacy Token Migration) and every component through its `wiom-<component>` skill.


#### Empty States

Full-screen empty state used when no data is available.

| Property | Value |
|----------|-------|
| Width | 360px (full screen) |
| Alignment | Center (both axes) |
| Padding | 32px horizontal |
| Content gap | 16px |

**Structure:**
```
[Illustration — 200x200px, centered]
  ↕ 24px
[Heading — T3_20_Bold, #161021, centered]
  ↕ 8px
[Description — B2_14_Regular, #665E75, centered, max 2 lines]
  ↕ 24px
[CTA Button — Full CTA 328x48, primary or secondary]
```

**Usage:** No connections found, no transactions, empty chat, no notifications.

#### Information Form

Form template with input fields and optional action link.

| Property | Value |
|----------|-------|
| Width | 360px (full screen) |
| Horizontal padding | 16px (content area 328px) |
| Field gap | 16px between fields |

**Structure:**
```
[Top app bar — 88px]
  ↕ 24px
[Headline — T3_20_Bold, #161021]
  ↕ 8px
[Subtitle — B2_14_Regular, #665E75]
  ↕ 24px
[Input-Field 1 — 328x80]
  ↕ 16px
[Input-Field 2 — 328x80]
  ↕ 8px
[Action Link — L2_14_Semibold, #D9008D, optional]
  ↕ flex spacer
[Bottom CTA — Full CTA 328x48 + 8px + Terms text B3_12_Regular]
  ↕ 24px bottom padding
```

**Usage:** Name & Phone, Address, WiFi Setup, any data collection screen.

---

### PAGES

#### Walkthrough / Onboarding Carousel

Full-bleed image page with gradient overlay and bottom CTA area.

| Property | Value |
|----------|-------|
| Width | 360px |
| Height | 720px |
| Image | Full-bleed, covers entire screen |
| Gradient | Bottom 40% — transparent → `#161021` at 80% opacity |

**Structure:**
```
[Full-bleed Image — 360x720]
[Gradient Overlay — bottom 40%]
  [Content Area — bottom-aligned, 16px horizontal padding]
    [Title — T1_32_Bold, #FAF9FC]
      ↕ 8px
    [Subtitle — B1_16_Regular, #FAF9FC, max 2 lines]
      ↕ 24px
    [Pagination Dots — 4-8 dots, active=#D9008D, inactive=#A7A1B2]
      ↕ 16px
    [CTA Button — Full CTA 328x48, primary]
      ↕ 8px
    [Skip Link — L2_14_Semibold, #FAF9FC, centered]
      ↕ 24px bottom padding
```

**Usage:** App onboarding carousel, feature introduction, first-time user experience.

#### Homepage

Main landing screen with branded header, greeting, and action cards.

| Property | Value |
|----------|-------|
| Width | 360px |
| Background | `#FAF9FC` |

**Structure:**
```
[Branded Header — 360px wide, #443152 (brand secondary) bg]
  [Wiom Logo — pink wave, left-aligned]
  [Notification Bell — right-aligned, 24dp, white]
  [Greeting — T2_24_Bold, #FAF9FC, "नमस्ते, रमेश!"]
  [Subtitle — B2_14_Regular, #E8E4F0]
  ↕ curved bottom edge (24dp radius)

[Content Area — 16px horizontal padding]
  ↕ 16px
  [Status Card — 328px, white bg, 16dp radius, 2dp shadow]
    [Connection status, plan info, usage bar]
    ↕ 12px
  [Expandable Row — 328px, white bg, 16dp radius]
    [Icon + Label + Chevron, tappable]
    ↕ 12px
  [Quick Actions Row — horizontal scroll]
    [Action pills — auto width, 24dp radius, 8dp gap]
    ↕ 24px
  [CTA Card — 328px, brand/100 bg, 16dp radius]
    [Heading + Description + CTA Button]
```

**Usage:** App home screen after login, dashboard landing.

---

## Components NOT in the plugin (build as frames to the DS V2 spec)

Build these as FRAME + TEXT nodes following the named skill. Take every value from foundations:
- Input fields → `wiom-input-fields`
- CTA buttons → `wiom-cta`
- Cards → foundations card surface (`bg.default`, `radius-large`, `shadow.md`)
- Badges / tags → `wiom-badge`
- Progress bars, steppers, timelines → `wiom-progress-indicator`
- Bottom sheets → `wiom-bottomsheet`
- Navigation bars → `wiom-navigation-bar`
- Upload areas, QR codes → no DS V2 component yet — flag as a GAP
