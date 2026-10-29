# Wiom Mobile App Design Rules

Comprehensive component-level rules for mobile app design. These rules are non-negotiable and apply to all Wiom mobile products (Customer App, Partner App).

## CTAs (Call-to-Action Buttons)

| Rule | Detail |
|------|--------|
| No questions | CTA text must be a declarative statement, never a question |
| Appear only when enabled | CTA appears only after user has completed all required inputs |
| Next page context | CTA text should give context of what the next page is about |
| Sentence casing | Sentence case for 4+ words, Title Case for 1-3 words |
| Keep short | Short, simple, easy to understand |
| Max 2 CTAs | Never more than 2 CTAs on a screen at a time |
| Text CTA = low priority | Text-based CTAs only for low-priority actions (Help, Know More, Check Details) |
| Sticky at bottom | CTA bar sticks to bottom of page |
| Keyboard responsive | Primary CTA moves up when keyboard opens, returns when keyboard closes. Secondary CTA does NOT move. |
| Follow design system | All CTAs must follow the design system CTA component |
| Padding & margins | Must follow specified padding and margins from CTA anatomy |
| Shadow rule | Shadow behind CTA bar is visible ONLY if the page has scrollable content |

## Pages

| Rule | Detail |
|------|--------|
| Header required | Every page must have a header giving context of the page |
| Header text optional | Header may or may NOT have text |
| Header casing | Title Case when 2-4 words |
| Header elements | Help icon (if available), triple-dot menu, back button (if necessary), language switch icon |
| Standalone pages | When user can only go forward (no back), replace back button with Wiom logo |

## Pop-Up / Dialog Box

| Rule | Detail |
|------|--------|
| Nature | Can be blocker (must complete to proceed) or optional |
| Blocker behavior | User MUST complete necessary steps to proceed |
| Max CTAs | Maximum 2 CTAs telling user what actions to complete |
| Single CTA | Acceptable depending on action priority |
| Tertiary CTA | Only for universal actions: language change, close icon, edit |
| Follow design system | Must follow dialog box design guidelines |

## Input Fields

| Rule | Detail |
|------|--------|
| Placeholder content | Use EXAMPLES as placeholders, NOT instructions ("राम कुमार" not "अपना नाम लिखें") |
| Error display | Show a lined error text when user gives wrong input |
| Label behavior | Bold title when field is inactive → Regular when user starts typing |
| CTA trigger | Show CTA only when all required details are filled |
| Icon required | Every input field should have an icon at the beginning |
| Phone number | Numeric keyboard only. Show CTA at 10 digits. Don't block at 10 — educate about errors (wrong number, too long, etc.) |
| Name field | Alphabet keyboard only. If name is the ONLY required field, enable CTA after 1st character. If not the only field, enable CTA when ALL mandatory fields are done. |
| SSID | Allow alphanumeric + some special characters |
| Device ID | Alphanumeric keyboard as default |

## Bottom Sheet

| Rule | Detail |
|------|--------|
| Purpose | Give context of the current page action taken by user |
| Overlay | Opens OVER the page where user took the action |
| Default height | Opens at 1/3 page height |
| Scaling | Can scale up to full page with scrollable behavior |
| Content limits | Only selection items + maximum 2 text input fields |
| Header | Required on every bottom sheet (exceptions rare) |
| CTAs | Maximum 1-2 CTAs |

## Icon & Graphic Sizing

| Type | Size | Where |
|------|------|-------|
| System icon | 48×48 px | Dialog boxes, action icons |
| Graphic | 96×96 px | Dialog boxes, feature graphics |
| Page illustration | 240×240 px | Full-page illustrations, empty states |

## Shimmer / Loading States

- Design shimmer to mirror the layout of the final loaded state
- Reduces user anxiety during screen loading
- Shapes and positions should approximate the real content

## PIP (Picture-in-Picture)

- PIP window must show the current state of the user's journey from where they triggered PIP
- Maintains continuity and context

## Error & No-Internet Pages

| Scenario | Treatment |
|----------|-----------|
| No internet | Generic full-page error screen with illustration |
| API failure | Generic full-page error screen with illustration |
| Specific errors | Show unique error code on UI for communication and resolution |

**Rules:**
- Always provide a retry/resolution action
- Show error codes to help support teams identify issues
- Tone: supportive, never blaming

## Empty States

| Rule | Detail |
|------|--------|
| Prevention | Do NOT navigate the user to an empty page |
| Education | If an empty state is needed, show a message with an illustration explaining the page's relevance |
| Handholding | Use the empty state to educate/guide the user about what this page will eventually contain |

## General Principles

1. **One primary action per screen** — Don't overwhelm
2. **Progressive disclosure** — Reveal complexity gradually
3. **Consistent patterns** — Same component = same behavior everywhere
4. **Design system compliance** — All components must follow the Wiom design system
5. **Mobile-first** — Design for 360px width, scale up
