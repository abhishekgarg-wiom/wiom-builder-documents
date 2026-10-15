# Wiom Figma Components — Full Catalog

Source: Figma CA_Design-System (`T0klEs1aPBk7BOVZonc8JC`) + CA-Jan-Sprint-2024 (`yjO3m8qZfJiM2BmT6VBT7z`)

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

## Part 2: Atomic Design System Components

Full component specifications from the CA-Jan-Sprint-2024 design system documentation. Use these specs when building raw frames or when referencing Wiom component standards.

---

### ATOMS

#### Colors
See [tokens.md](tokens.md) for all palette and semantic color tokens.

#### Typography
See SKILL.md Typography section. 19 active styles in D/T/L/B naming system (Display, Title, Label, Body). Weights: Regular (400), SemiBold (600), Bold (700). No Medium (500).

#### Spacing
12 values: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 72, 84px. See [tokens.md](tokens.md).

#### Border Radius
6 values: 4dp, 8dp, 12dp, 16dp (main), 24dp, 888 (full). See [tokens.md](tokens.md).

#### Icons
Large icon library in CA_Design-System (page `80:467`). Key system icons:
- `ic_home_wifi` — House outline + signal bars (custom VectorDrawable)
- `ic_language` — Composite A/अ icon (custom VectorDrawable)
- `ic_customer_care` — Headset person icon (custom VectorDrawable)
- Standard Material icons for navigation (back, close, more_vert, call)

---

### MOLECULES

#### Actions / Button

5 size variants, 3 states each (Primary, Secondary, Disabled).

| Variant | Width | Height | Radius | Usage |
|---------|-------|--------|--------|-------|
| Full CTA | 328px | 48px | 24dp | Primary screen-wide CTA |
| Half CTA | 160px | 48px | 24dp | Side-by-side in dialogs |
| Dialog CTA | 264px | 48px | 24dp | Inside dialog/modal |
| Coupon Button | ~80px (hug) | 28px | 4dp | Inline "Apply" actions |
| Icon Button | 24px | 24px | — | Icon-only actions |

**Primary State:**
- Background: `#D9008D` (brand/600)
- Text: `#FAF9FC` (neutral/white), L1_16_Bold
- Shadow: pink-glow-4dp on hover/focus

**Secondary State:**
- Background: `#FFE5F6` (brand/100)
- Text: `#D9008D` (brand/600), L1_16_Bold
- Border: none

**Disabled State:**
- Background: `#A7A1B2` (neutral/500)
- Text: `#FAF9FC` (neutral/white), L1_16_Bold

**Spacing:**
- Full CTA: horizontal padding 24px, centered text
- Half CTA: horizontal padding 16px, centered text
- Coupon: horizontal padding 12px, vertical padding 4px

#### Input-Field

Standard input field component with label + input area.

| Property | Value |
|----------|-------|
| Width | 328px |
| Height | 80px (label 20px + gap 4px + input 56px) |
| Input height | 56px |
| Corner radius | 12dp (radius-inner-card) |
| Border | 1px inside, `#D7D3E0` (neutral/300) |
| Background | `#FAF9FC` (neutral/white) |
| Padding | 16px horizontal, 16px vertical (inside input) |

**7 States:**

| State | Border Color | Label Color | Content Color |
|-------|-------------|-------------|---------------|
| Default | `#D7D3E0` | `#665E75` | `#A7A1B2` (placeholder) |
| Focused | `#D9008D` | `#D9008D` | `#161021` |
| Filled | `#D7D3E0` | `#665E75` | `#161021` |
| Error | `#D92130` | `#D92130` | `#161021` |
| Success | `#008043` | `#008043` | `#161021` |
| Disabled | `#E8E4F0` | `#A7A1B2` | `#A7A1B2` |
| Read-only | `#E8E4F0` | `#665E75` | `#665E75` |

**2 Types:**
- **Text Input** — Standard keyboard input
- **Dropdown** — Trailing chevron icon, opens selection

**Typography:**
- Label: L3_12_Semibold (12sp, SemiBold 600)
- Content/Value: B2_14_Regular (14sp, Regular 400)
- Helper/Error text: B3_12_Regular (12sp, Regular 400)

**Layout pattern (label above field):**
```
[Label Text — L3_12_Semibold, #665E75]
  ↕ 4px gap
[Input Box — 328x56, 12dp radius, 1px #D7D3E0 border]
  [Icon 24dp] [Value Text — B2_14_Regular] [Trailing Icon]
  ↕ 4px gap (if helper text)
[Helper Text — B3_12_Regular, #665E75 or #D92130 for error]
```

#### Navigation Bar

Bottom navigation bar for app-level navigation.

| Property | Value |
|----------|-------|
| Width | 360px (full screen) |
| Height | 80px |
| Background | `#FAF9FC` (neutral/white) |
| Shadow | Elevation-UP/-2dp (0, -2, blur 6, `#00000026`) |
| Border | 1dp top, `#E8E4F0` |

**Anatomy:**
- Leading slot: Back arrow or hamburger (24dp icon)
- Title: T4_16_Bold, centered or left-aligned
- Trailing slot: Up to 3 icon buttons (24dp each, 8px gap)

**Icon states:**
- Active: `#D9008D` (brand/600) icon + L3_12_Semibold label
- Inactive: `#A7A1B2` (neutral/500) icon + L3_12_Semibold label
- Item spacing: equal distribution across 360px width

---

### ORGANISMS

#### Dialog / Modal

Centered modal overlay with optional icon, title, description, and stacked buttons.

| Property | Value |
|----------|-------|
| Width | 312px |
| Corner radius | 24dp |
| Background | `#FAF9FC` (neutral/white) |
| Shadow | 4dp-shadow (0, 4, blur 12, `#00000026`) |
| Overlay | `#352D42` at 50% opacity |
| Padding | 24px all sides |
| Content gap | 16px between elements |
| Button gap | 8px between stacked buttons |

**3 Icon Variants:**

| Variant | Icon Size | Icon Area |
|---------|-----------|-----------|
| No Icon | — | — |
| Small Icon | 48x48px | Circle with colored background |
| Large Icon | 96x96px | Circle with colored background |

**Content Structure:**
```
[Overlay — #352D42 at 50%]
  [Dialog Card — 312px, 24dp radius, white bg, 4dp shadow]
    [Icon Circle — optional, centered]
      ↕ 16px
    [Title — T3_20_Bold, #161021, centered]
      ↕ 8px
    [Description — B2_14_Regular, #665E75, centered]
      ↕ 24px
    [Primary Button — 264x48, brand/600, 24dp radius]
      ↕ 8px
    [Secondary Button — 264x48, brand/100, 24dp radius]
```

**Icon circle colors (by type):**
- Info: `#F1E5FF` bg + `#6D17CE` icon
- Success: `#E1FAED` bg + `#008043` icon
- Warning: `#FFE6CC` bg + `#FF8000` icon
- Error: `#FFE5E7` bg + `#D92130` icon

#### Plan Card

Recharge plan selection card with collapsed/expanded and selected/unselected states.

| Property | Value |
|----------|-------|
| Width | 156px (fits 2 per row with 16px gap + 16px margins) |
| Corner radius | 16dp (radius-main-card) |
| Background | `#FAF9FC` (neutral/white) |
| Border (unselected) | 1px inside, `#D7D3E0` |
| Border (selected) | 2px inside, `#D9008D` |
| Padding | 16px all sides |
| Inner gap | 8px |

**States:**

| State | Border | Badge | Height |
|-------|--------|-------|--------|
| Collapsed + Unselected | 1px `#D7D3E0` | None | ~100px |
| Collapsed + Selected | 2px `#D9008D` | Pink "चुना गया" | ~100px |
| Expanded + Unselected | 1px `#D7D3E0` | None | ~160px |
| Expanded + Selected | 2px `#D9008D` | Pink "चुना गया" | ~160px |

**Content (Collapsed):**
- Plan name: L2_14_Semibold, `#161021` (e.g., "Super")
- Price: T2_24_Bold, `#161021` (e.g., "₹250")
- Duration: B3_12_Regular, `#665E75` (e.g., "/महीना")
- Speed badge: L3_12_Semibold in colored pill

**Content (Expanded — adds):**
- Speed: B2_14_Regular, `#665E75`
- Data limit: B2_14_Regular, `#665E75`
- Validity: B2_14_Regular, `#665E75`
- Dashed divider between collapsed and expanded sections

**Selection badge:**
- Background: `#FFE5F6` (brand/100)
- Text: `#D9008D` (brand/600), L3_12_Semibold
- Corner radius: 4dp
- Position: Top-right of card

---

### TEMPLATES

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

## Components NOT Available (Build as Raw Frames)

These elements must be built as raw FRAME + TEXT nodes:
- Custom input fields (use Information Form template pattern)
- CTA buttons (use Actions/Button specs above)
- Cards (16dp radius, white bg, 2dp shadow, 16px padding)
- Badges/tags (4dp radius, brand/100 bg, brand/600 text)
- Progress bars, steppers, timelines
- Upload areas, QR codes
- Bottom sheets (24dp top radius, white bg, 4dp shadow, handle bar)
- Custom navigation bars
