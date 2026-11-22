# Wiom UX Writing Playbook — Detailed Reference

## The Wiom Voice

Wiom speaks like a helpful neighbor — someone who knows technology, explains it simply, and never makes you feel dumb for asking.

### Official Voice Attributes

| Attribute | What it means | Example |
|-----------|--------------|---------|
| Enthusiastic | Excited energy, not hype | "बधाई हो! आपने बेस्ट चॉइस की 🎉" |
| Sincere | Honest, transparent, no hidden catches | "₹100 (रिफ़ंडेबल)" — always mention refund |
| Casual | Like a helpful neighbor, not corporate | "आइए, शुरू करते हैं" not "प्रक्रिया शुरू करें" |
| Respectful | Honors user's time and intelligence | "चिंता न करें" before explaining problems |
| Dreamer/Explorer | Encourages imagining what great internet brings | "सपनों के साथ जुड़ें!" |

### Tone in Practice
| Warm | "आइए, शुरू करते हैं" — inclusive |
| Simple | No jargon, no tech-speak |
| Reassuring | Calms anxiety, builds safety |
| Celebratory | "बहुत बढ़िया!", "बेस्ट चॉइस!" |

## Screen-by-Screen Writing Patterns

### Screen Headers
- **Character limit:** 40-50 characters
- **Style:** Action-oriented, benefit-driven
- **Casing:** Title Case for 2-4 word headers
- **Example:** "सपनों के साथ जुड़ें!" (Dreams Unlimited with Wiom!)

### Onboarding Screens
```
Headline: What this screen is about (benefit-framed)
Subtitle: Why the user should care / what happens next
Fields: Clear labels + helpful placeholders
CTA: What the NEXT screen is about (prepares mentally)
```

**Example:**
- Headline: "अपना पता बताइए"
- Subtitle: "नेट बॉक्स यहीं भेजा जाएगा"
- CTA: "वाई-फ़ाई का नाम रखें" ← tells user what's next

### Payment Screens
```
Amount: Large, clear, with "(रिफ़ंडेबल)" if applicable
Trust: Security badges, regulatory logos
Options: Equal weight (never force one path)
Help: Always visible at bottom
```

### Success Screens
```
Hero: Big confirmation (checkmark + amount)
Reassurance: Refund/safety messaging immediately
Proof: Receipt with all IDs, copyable
Next Steps: Numbered, with time estimates
Celebration: Positive framing ("बधाई हो!", "बेस्ट चॉइस!")
```

### Error Screens
```
Acknowledge: What happened (neutral language)
Reassure: Money/data is safe (FIRST thing after error)
Explain: System blame, never user blame
Resolve: Primary retry CTA + low-pressure escape
Help: Specific help for this exact scenario
```

### Pop-Ups & Dialogs
- **Title:** 30-40 characters, clear guidance or alert
- **Body:** 80-100 characters, empathetic and solution-oriented
- **Tone:** Empathetic — "Oops!" is okay, blame is not
- **Example:** "कनेक्शन असफल रहा. पुनः प्रयास करें।"

### Tooltips & Microcopy
- **Character limit:** Max 50 characters
- **Tone:** Conversational, context-sensitive, helpful
- **Example:** "यहां क्लिक करें।"

### Notifications
- **Title:** 30-40 characters
- **Body:** 80-100 characters
- **Tone:** Clear, time-sensitive but not alarming
- **Best practice:** Use urgent language sparingly, focus on benefit
- **Example:** "अगले 10 दिनों में चार्ज करें।"

### Forms
- **Placeholders:** Use examples, NOT instructions (see Input Field Pattern below)
- **Progressive disclosure:** Multi-step forms reveal fields gradually
- **Don't:** Overload forms with unnecessary fields
- **Do:** Show CTA only when all required fields are filled

### Error States
- **Tone:** Supportive and reassuring
- **Pattern:** Acknowledge → Reassure → Provide resolution path
- **Example:** "कुछ गड़बड़ हो गई. कृपया पुनः प्रयास करें।"

### Negative Scenarios
- **Tone:** Reassuring and supportive
- **Guidelines:** Provide clear steps for resolution; maintain empathy
- **Never:** Blame the user or use scary language
- **Example:** "भुगतान नहीं हो पाया. कृपया पुनः प्रयास करें।"

## CTA Writing Guide

### The 3-Word Rule
Best CTAs are exactly 3 words:

| CTA | Communicates |
|-----|-------------|
| अब पता बताइए | Next step is address |
| दोबारा भुगतान करें | Retry payment |
| वाई-फ़ाई नाम रखें | Next step is WiFi naming |
| होम पर जाएं | Go back to safety |
| परिवार को बताएं | Share the good news |

### CTA Context Types
- **Next Screen Context:** Tells what the next page is about
  - "अपना प्लान कन्फर्म करके पेमेंट करें"
- **Same Screen Context:** Directs action on current screen
  - "OTP वेरीफाई करें"

### CTA Casing (Double-Casing Method)
- **1-3 words → Title Case:** "Know More", "Confirm Plan", "अब पता बताइए"
- **4+ words → Sentence case:** "अपना प्लान कन्फर्म करके पेमेंट करें"

### CTA Pairs (Primary + Secondary)
When offering two paths, make both feel safe:
- Primary (filled): The main forward action
- Secondary (outline): The escape/later option
- NEVER make secondary feel like punishment

**Example:**
- Primary: "दोबारा भुगतान करें" (retry)
- Secondary: "बाद में करें — होम पर जाएं" (later — no pressure)

### CTA Anti-Patterns
- Questions: "क्या आप भुगतान करना चाहते हैं?" — never "?" in CTAs
- Too vague: "आगे बढ़ें" (proceed) — proceed to what?
- Too long: "अपना भुगतान अभी पूरा करने के लिए यहाँ क्लिक करें"
- Scary: "अभी भुगतान करें नहीं तो..." (pay now or else...)
- English: "Continue" / "Submit" — use Hindi
- Appearing before user has completed required inputs
- More than 2 CTAs on one screen

### Question Mark Rule
- **Never** use "?" in CTA buttons
- **Allowed** in conversational contexts (chat, tooltips, confirmation dialogs)
- If a question must appear on screen, keep it short and contextual

## Text Casing Quick Reference

| Element | Casing | Example |
|---------|--------|---------|
| Page title (2-4 words) | Title Case | "भुगतान करें" |
| Section title | Sentence case | "अपना UPI ऐप चुनें" |
| Field names | Sentence case | "फ़ोन नंबर" |
| CTA (1-3 words) | Title Case | "Know More" |
| CTA (4+ words) | Sentence case | "अपना प्लान कन्फर्म करके पेमेंट करें" |
| Card title | Sentence case | "घर का नेट: चालू है" |
| Placeholders | Sentence case | "पूरा नाम लिखें" |

**Never:** camelCase, lowercase conjunctions in titles

## Character Limits Quick Reference

| Element | Limit |
|---------|-------|
| Screen header | 40-50 chars |
| CTA (short) | 2-3 words |
| CTA (descriptive) | 4-5 words |
| Pop-up title | 30-40 chars |
| Pop-up body | 80-100 chars |
| Tooltip | Max 50 chars |
| Notification title | 30-40 chars |
| Notification body | 80-100 chars |

## Placeholder & Helper Text

### Input Field Pattern
```
Label: What this field is (bold when inactive, regular when active)
Placeholder: EXAMPLE of valid input (grey, inside field) — NOT instructions
Helper: Why this matters or format hint (below field, small)
Icon: Always at the beginning of the field
```

**Examples:**
| Field | Label | Placeholder | Helper |
|-------|-------|-------------|--------|
| Name | आपका नाम | पूरा नाम लिखें | — |
| Phone | फ़ोन नंबर | +91 फ़ोन नंबर दर्ज करें | इसी नंबर पर आगे की जानकारी मिलती है |
| Address | पूरा पता | मकान नं, गली, मोहल्ला | — |
| Pincode | पिनकोड | 6 अंकों का पिनकोड | — |
| WiFi Name | वाई-फ़ाई का नाम | जैसे: Ramesh_Home_WiFi | यह नाम सबके फ़ोन में दिखेगा |
| Password | पासवर्ड | कम से कम 8 अक्षर | अक्षर, नंबर और चिह्न मिलाएं |

### Input Field Keyboard Rules
- Phone number → numeric keyboard only, 10 digits
- Name → alphabet keyboard only
- SSID → alphanumeric + special characters
- Device ID → alphanumeric default

## Captive Portal / Recovery Tone

When the user's service is paused or being recovered:
- **No urgency language** — no countdowns, no "hurry"
- **No red/alert colors** — use the info tokens (`bg.info.subtle`, `text.info`, `icon.info`) for status, never a raw hex
- **No gain/loss framing** — present options neutrally
- **Both options equal** — recharge and return are equally valid
- **Calm boundary clarification** — "कुछ भी जल्दी नहीं है। अपनी सुविधा से फ़ैसला करें।"

## Common Hindi Phrases (Wiom Dictionary)

| English | Wiom Hindi | Tone |
|---------|-----------|------|
| Welcome / Let's start | आइए, शुरू करते हैं | Inclusive, warm |
| Congratulations | बधाई हो! | Celebratory |
| Excellent | बहुत बढ़िया! | Encouraging |
| Don't worry | चिंता न करें | Reassuring |
| Your money is safe | आपका पैसा सुरक्षित है | Trust-building |
| Not your fault | आपकी कोई गलती नहीं है | No-blame |
| Best choice | बेस्ट चॉइस | Validating |
| Tell your family | परिवार को बताएं | Social sharing |
| Talk to us | हमसे बात करें | Support available |
| At your convenience | अपनी सुविधा से | No pressure |
| Fully refundable | पूरी तरह रिफ़ंडेबल | Trust |
| Deposit received | जमा राशि मिल गई | Deposit framing |
| Dreams unlimited | सपनों के साथ जुड़ें! | Aspirational |

For the full 140+ term English→Hindi glossary, see [glossary.md](glossary.md).
