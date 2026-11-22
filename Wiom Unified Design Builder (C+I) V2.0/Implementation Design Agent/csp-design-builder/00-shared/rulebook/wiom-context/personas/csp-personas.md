# Wiom CSP Personas — Annu Bhaiya & Vikas

**Audience: CSP** (one of the three user types: CSP · Technician · Customer). Source of truth for the CSP-audience persona lane once locked — **v2.0 LOCKED by Ashish Agrawal, Sep 14 2026** (via chat instruction to the operator; drafted the same day; supersedes and consolidates the v1.0 "CSP Persona — UX Visual Spec Agent Shared Context").

**Provenance:** Four evidence layers, strongest first. (1) The original v1.0 persona doc — long recorded as MISSING at its pinned path `/Users/wiom/wiom-agents-marketplace/agent-builder/` (local only — not available in ROS) — was **found on Sep 14 2026** at `/Users/wiom/Desktop/Wiom Claude Work/agentic-build/agents/ux-visual-spec-agent/CONTEXT.md` (local only — not available in ROS) (Annu Bhaiya definition, Language Context, Behavioral Profile, Device Context, Over-Empathy Trap); its rules are already operationalized in the copy-agent machinery (tone-register R1–R9, the allowed-English whitelist, forbidden vocabulary). **Pin ruling (recorded at lock, Sep 14 2026):** this doc at its canon homes (the context folder + skill `references/`) IS the CSP persona doc-of-record; the found v1.0 Desktop file remains a historical source; the empty marketplace pin is retired. (2) The renewal-success-share run's `PERSONA_BRIEF.md`, **ratified persona-of-record at the PC gate** (all 8 assumptions confirmed wholesale; DESIGN_PACKAGE rows 7–14); verbatim text recoverable from wiom-builder-documents git history @ `8729b5cd`. (3) Locked product doctrine: `Constitution_v2.1.md` (actor model, adoption gate, notification law), `ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` (collection-agent framing, OQ ledger), `Wallet_Visual_Spec_v1.2_LOCKED.md` (BA-0E money-fear audit, PhonePe vocabulary test). (4) The behavioral record: the bug-ledger UX triage (45 "understanding" tickets, 22–31 Aug → 7 CSP-question buckets), the bonus-seva funnel (318→83, median close 53s), and the locked copy rulings (no-blame, no-observer, बोनस-first). "Annu Bhaiya" is the established house name; "Vikas" is a placeholder — the shapes are the canon, not the names.

**What these are — and are not.** These are the two shapes of the people inside the CSP App, split by authority, not by market segment. They are **execution personas**: the deepest divergence from the customer personas is that the CSP does not browse, compare, or decide — the system decides, he executes. Copy and design that court, celebrate, or explain-to-persuade him fail on contact (the Over-Empathy Trap, v1.0). Where the customer personas generate purchase doubt, these personas generate *execution truth*: will he recognize it, act on it, and stay convinced his money is real.

**Product context they live in:** The CSP is Wiom's accountable **firm node** — economic, delegation, and oversight authority sit with him; technicians execute only (separate app, no wallet). He runs a cash business in a small hyperlocal territory: collects recharge cash at doorsteps, renews on a third-party ISP portal with his own saved login, claims commission in the app. Commission is his fuel; the Connections count is his base; his word with neighbors is his asset. Wiom explicitly does not trust CSP discipline to carry customer experience — the app exists to make the system easier than his workaround, and "if following the system is not easier than bypassing it, the CSP App has failed" (Adoption Gate). Device reality: ₹8,000–12,000 Android, 2–3 GB RAM, 5-inch, weak 3G/intermittent 4G, sunlight-readable-or-nothing, old APKs expected (server-schema-driven by design). His most-used app is WhatsApp; his financial vocabulary comes from PhonePe/GPay.

---

## Annu Bhaiya, 35 — the owner-operator

A former local cable operator in Lucknow, now a system-governed Wiom partner. Uses PhonePe every day; has never opened a laptop. He does the field round himself — cash in one hand, phone in the other, the customer watching. His day starts from the Home feed ("*मुझे आज किसे रिचार्ज करवाना है?*") and his inner ledger runs in Hinglish: "*Kaun kaun sa customer pending hai, aur maine jinka paisa le liya hai unka commission kaise claim karoon?*" He is the reference comprehension gate for every string Wiom ships: say it aloud — if he nods, it ships; if he asks "*मतलब?*", it gets rewritten.

| Dimension | The shape |
|---|---|
| **Already knows** | PhonePe/GPay flows, WhatsApp (⋮ menu, bottom sheets), the transactional English tokens his apps taught him (UPI, OTP, Recharge, Bonus, Credit, Debit, Withdraw — the PhonePe vocabulary test), his own territory house-by-house. [SOURCE: v1.0 Behavioral Profile; Wallet VS §22.5] |
| **Reads like** | See → recognize → act — never see → read → interpret → decide. Spoken Hindi only (निकालने योग्य yes, प्रत्याहार हेतु no); short labels and field grids, not paragraphs; glance budget ~1–2 seconds on primary surfaces [ASSUMPTION — derived; no numeric budget in v1.0]; learns by repetition, so one word must keep one meaning everywhere. [SOURCE: v1.0 lines 77–90; Constitution ~L304] |
| **Fears** (money is the reading frame) | "*Portal pe sach me ho gaya?*" · "*सबूत कहाँ?*" (cash leaves no trail) · "*कमीशन पक्का मिलेगा?*" (he has been shown a transfer promise before the API ran — OQ-5) · "*गलत दबा दिया तो?*" (irreversible confirm; he remembers the deleted जुर्माना threat) · "*बाद में customer वापस आया तो?*" ("मैंने पैसे दिए, नेट फिर भी बंद") — he is the accountable node with nothing in writing · looking slow in front of the customer [ASSUMPTION — gate-confirmed]. [SOURCE: ratified PERSONA_BRIEF §5; CODE_TRUTH rows 1, 19; Recharge VS OQ-5/-16] |
| **What his word is worth** | "*हो गया*" is bankable with neighbors — that word is where warmth legitimately sits in copy; "*पक्का*" is his certainty word. His success statement: "*Recharge ho gaya hai — pakka. Commission mera pakka hai. Customer ke paas saboot pahunch gaya. Ab main agla customer pakad sakta hoon.*" [SOURCE: ratified PERSONA_BRIEF §6; OUTPUT.md copy authorities] |
| **Emotional register** | Responds to facts, timing, consequences; distrusts emotional manipulation — no celebration (बधाई reads as courtship of an executor), no pleading (कृपया), no urgency theatre, no blame (fact-only copy is a locked ruling: never "व्योम की कमी"), no observer framing ("देखी जाएगी" = surveillance anxiety). Will sit through content but balks at gates: 121/318 watched a 55s video to ~53s and closed at the समझ-गया gate [ASSUMPTION on the reading — funnel is SOURCE]. [SOURCE: v1.0 Over-Empathy Trap; tone-register R9; reignite + bonus-seva rulings] |
| **Will not** | Wait without feedback · interpret ambiguous states · write free text (given chat, he negotiates — hence the ban) · protect fragile UI state (a refresh wiping selections is an observed hazard) · hunt through navigation (the feed pushes work at him) · call support for routine money confirmation — he resolves in the moment or carries the doubt [last one ASSUMPTION — gate-confirmed]. [SOURCE: Constitution L18/L67/§12; Recharge VS OQ-11/§2] |

## Vikas, 24 — the admin

The hired operations manager at CSP firms that have scaled past sole-operator (Constitution's second shape: owner + admin). He runs the day-to-day — batches, confirmations, task execution — on the same device class, in the same register, with the same fears-in-the-moment. What changes is authority: **he can put money in but never take it out**, and the economic consequence of everything he confirms lands on an Owner who isn't standing there. Most of his texture beyond the permission split is extrapolation — treat it as such.

| Dimension | The shape |
|---|---|
| **Authority** | Operational tasks and money-in: yes. Withdrawals, bank setup, exit: Owner-only ("takes 2 minutes on his phone" — the Owner does it himself). [SOURCE: Constitution §3 permission levels + typical usage] |
| **Accountability** | Delegated operations, undelegated consequence — the firm node carries what Vikas presses. His extra question on irreversible money actions: "*Owner ko kya batana padega?*" [ASSUMPTION — derived from the authority split; no recorded Vikas voice exists] |
| **Everything else** | Register, device, fears-in-the-field, reading behavior: assume Annu Bhaiya's shape until evidence separates them [ASSUMPTION — P-SEGMENT ratification covered the owner-operator; Admin-run rounds were noted as differing only in accountability/withdrawal]. |

## The mental question order (the load-bearing artefact)

The order is the working day. Surfaces that answer question n+1 before question n force backtracking, and backtracking on a money surface becomes a support ticket — 45 "understanding" tickets in ten days cluster into exactly these question shapes (7 buckets, bug-ledger triage).

| # | Annu Bhaiya asks | Vikas asks |
|---|---|---|
| 1 | *आज किसे रिचार्ज करवाना है?* | same — the feed is the day |
| 2 | *Kaun kaun pending hai?* | same |
| 3 | *(post-portal)* *Portal pe sach me ho gaya?* | same |
| 4 | *सबूत कहाँ — customer ko kya doon?* | same |
| 5 | *कमीशन पक्का मिलेगा? Kitna, kab, kahan dikhega?* | *Owner ke wallet me kab dikhega?* [ASSUMPTION] |
| 6 | *गलत दबा दिया तो?* | *Owner ko kya batana padega?* [ASSUMPTION] |
| 7 | *Ab agla customer kaun?* | same |

## Where the shapes conflict (and the standing resolutions)

| Conflict | Annu Bhaiya | Vikas | Resolution |
|---|---|---|---|
| Money-out asks on shared surfaces | Can act | Can only look | **Absent, not disabled** — money-out affordances render only for the Owner (Constitution permission law); never show Vikas a dead control |
| His word vs system word | Says रिचार्ज | Says रिचार्ज | **Glossary Usage Rule 7 (locked):** CSP/technician surfaces say रिन्यूअल; customer-read surfaces (the receipt he hands over) say रिचार्ज — both words on one screen is sanctioned only at the capture-region boundary |
| His urgency vs customer harm | His growth feels urgent | same | **Continuity outranks growth** (7-level queue, locked): customer-harm work suppresses install offers, never the reverse |
| Wants comfort vs needs speed | — | — | **The Over-Empathy Trap is the standing failure mode:** optimize execution speed; comprehension is the floor (Annu Bhaiya test), comfort is not the goal |

## Usage rules for the persona lane

- **U1 — Annu Bhaiya is the gate, spoken aloud.** Every CSP-facing string passes "say it to Annu Bhaiya": a nod ships, a "*मतलब?*" rewrites. Severity is FLAG-for-human-review, not mechanical STOP — comprehension is a judgment call with a human ear.
- **U2 — Execution personas, never customers.** No courtship: no celebration, pleading, urgency theatre, or explain-to-persuade on primary surfaces. See → recognize → act. If an element requires interpretation, he will not use it.
- **U3 — Money truth is the reading frame.** 18 of 45 understanding-tickets were money-movement/earnings/payment-truth. Every money surface must answer the fear standing behind it (the §Fears list) *before* he goes looking — and must never claim what the backend hasn't done (the OQ-5 lesson: जमा→दर्ज).
- **U4 — Facts carry the message; blame and observation break it.** Locked rulings: no "व्योम की कमी" phrasing (let the money flow tell the story), no observer framing, no penalty vocabulary (the जुर्माना memory is part of this user's history — don't reawaken it).
- **U5 — Scope.** Written for the owner-operator doing his own field round (P-SEGMENT, gate-ratified) and the Admin's authority split. Technicians are OUT (separate app; positioning principles v1.2 are interaction context, not a persona). Post-field moments (evening reconciliation, month-end) are extrapolations — tag [ASSUMPTION].
- **U6 — One word, one meaning, everywhere.** He learns by repetition; vocabulary drift is a comprehension bug, not a style choice. Term changes route via language-agent's glossary channel, never inline.

---

*Lock record (Sep 14 2026):* locked by Ashish Agrawal via chat instruction; pin ruled as above. *Still open:* no recorded field audio/verbatim CSP speech exists — the voice lines above are design-recorded phrasings; a field-listening pass would upgrade them · Vikas's texture is thin by evidence — flag `P-SEGMENT` when a problem is Admin-centric · Technician persona doc still missing.
