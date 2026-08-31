# Persona Brief — renewal-success-share

Stage: persona (WHO). Scope: facts about the user and their moment only — no product decisions.
Scenario per problem statement + CODE_TRUTH_REPORT.md: the CSP has just completed a CUSTOMER's plan
renewal on the third-party ISP portal (manual STANDARD_FLOW) and returns to the Wiom CSP App.

---

## 1. Primary user

The **CSP (Channel Service Partner)** — a small local internet entrepreneur who runs Wiom
connections in their area as a firm, and who in this flow acts as a **collection agent**: they
collect the customer's monthly recharge cash in the field, perform the renewal on their
third-party ISP portal, and claim commission in the Wiom CSP App [SOURCE: ISP_Recharge_VS_v1.1 §1;
CODE_TRUTH row 1]. Inside the CSP App this person is either the **Owner** or an **Admin** — both may
put money in / perform operational tasks; only the Owner can take money out [SOURCE:
Constitution_v2.1 ~L135–142]. For the small "sole operator" CSP archetype (the most common shape
at the low end), the Owner personally does this field round [SOURCE: Constitution_v2.1 ~L166–168;
segment choice — see P-SEGMENT]. Technicians are excluded: they use a separate app with no wallet
or earnings [SOURCE: Constitution_v2.1 ~L160]. A **secondary human in the moment** is the paying
customer — a Bharat household decision-maker whose cash the CSP is holding [SOURCE: wiom-design-ux
core philosophy, segment-general; ISP_Recharge_VS_v1.1 §1].

## 2. The moment

**Trigger.** A RENEWAL_DUE / RENEWAL_OVERDUE batch surfaced on the CSP's Home feed — renewal is
Level-3 "continuity maintenance," never suppressed, so it is standing daily work [SOURCE:
Constitution_v2.1 L183, L317–318; CODE_TRUTH row 8]. The CSP's own framing of the day is
"मुझे आज किसे रिचार्ज करवाना है?" — a collection round across multiple customers, often a dozen
rows in one batch [SOURCE: ISP_Recharge_VS_v1.1 §1; Constitution_v2.1 L69].

**The sequence they are inside.** They met the customer (doorstep or their shop), took cash in
hand, switched away from the CSP App to the third-party ISP portal (browser or other app), logged
in with their own portal credentials, executed the renewal there, and are now switching back to
the CSP App [SOURCE: CODE_TRUTH rows 1–2 (portal credentials exist because the agentic flow uses
the CSP's saved login); problem statement]. The renewal itself happened **outside anything Wiom
controls** — in this instant, the only records of it are the portal's own confirmation screen and
the CSP's memory; the Wiom side has surfaced no ticket or reference to them ever [SOURCE:
CODE_TRUTH rows 1, 19].

**Who else is present.** The customer is standing in front of them or on the phone, waiting to
hear that their internet will not stop — and often a family member is nearby, since the household
decides together [SOURCE: problem statement; wiom-design-ux family-brand principle,
segment-general]. The CSP is performing competence in front of an audience while juggling two
apps and cash [ASSUMPTION — field-context inference].

**Time pressure.** More customers are pending in the batch (the flow itself loops on
pendingCount) and the customer's patience is short; the app-switch gap is dead time in front of a
watching customer [SOURCE: ISP_Recharge_VS_v1.1 §6.3–6.4 (pendingCount loop); ASSUMPTION on
felt urgency]. When they finish in-app, the app always lands them back on Home — their working
rhythm is Home → batch → field → portal → app, repeated [SOURCE: ISP_Recharge_VS_v1.1 §2].

## 3. Device & network reality

- **Handset:** budget Android, Tier-3 India target; the codebase carries explicit GPU-budget
  constraints ("no shadows — GPU budget," "target low-end Bharat device") [SOURCE:
  android-offline-sync skill description; ISP_Recharge_VS_v1.1 §11 OQ-21].
- **Display context:** outdoor / bright-light use is a named platform concern ("sunlight-safe"
  token variant) — this person works in the field, not at a desk [SOURCE: ISP_Recharge_VS_v1.1
  §11 OQ-18].
- **Fonts as-shipped:** Hindi renders in the Android system Devanagari, not the brand font —
  their daily reading surface is plainer than design intends [SOURCE: ISP_Recharge_VS_v1.1 §11
  OQ-19].
- **Network:** intermittent enough that the platform mandates offline-first architecture with
  background sync [SOURCE: android-offline-sync skill description]. During the portal round-trip
  they are on mobile data in the field [ASSUMPTION].
- **App-switching reality:** on a low-RAM device, jumping to a portal (browser/app) and back can
  evict the CSP App from memory — the return may be a cold re-entry, not a resume [ASSUMPTION —
  inference from budget-device class].
- **Version lag:** the app is deliberately schema-driven so behavior can change without app
  releases — the org expects CSP handsets to run old APKs [SOURCE: android-rendering skill
  description; docs/CLAUDE.md "state-driven renderer"].
- **WhatsApp:** installed and habitual; the CSP already sends customers things over WhatsApp in
  other flows (installation, pathshala) [SOURCE: CODE_TRUTH row 17].

## 4. Language & literacy

- **Hindi-first, Hinglish-thinking.** All CSP App strings resolve from a hi/en bundle with Hindi
  primary; the spec writes the CSP's own inner questions in Hinglish ("Kaun kaun sa customer
  pending hai, aur maine jinka paisa le liya hai unka commission kaise claim karoon?") [SOURCE:
  ISP_Recharge_VS_v1.1 §0, §1, §4].
- **Known loanwords:** रिचार्ज, कमीशन, कनेक्शन, पेंडिंग, स्पीड, डिवाइस ID — all live in the shipped
  label bundle they use daily [SOURCE: ISP_Recharge_VS_v1.1 §4–§6, §9].
- **What they call this job:** "recharge" (रिचार्ज करवाना) — while the server schema and registry
  call it "renewal / रिन्यूअल." The user's word and the system's word differ [SOURCE:
  ISP_Recharge_VS_v1.1 §1 vs Constitution_v2.1 L317–318 + CODE_TRUTH row 18; see P-TERM].
- **English capability above household baseline:** they operate a third-party ISP portal with
  their own saved login — functional navigation of an (likely English) admin portal is part of
  the job [SOURCE: CODE_TRUTH rows 1–2; ASSUMPTION that the portal UI is English].
- **Numeracy:** high and practical — daily cash handling, whole-rupee commission amounts, batch
  counts [SOURCE: ISP_Recharge_VS_v1.1 §6.3, §11 OQ-15; ASSUMPTION on fluency].
- **Reading behavior:** short labels and field grids, not paragraphs — the app's own governance
  caps cards at 5 field slots because attention is the scarce resource [SOURCE: Constitution_v2.1
  ~L304].
- **The customer receiving any shared acknowledgement** reads at the Bharat-household baseline:
  simple Hindi a 10-year-old understands, ~10 seconds of patience [SOURCE: wiom-design-ux core
  philosophy — segment-general for the customer, not the CSP].

## 5. Emotional state & fears

**Entering state:** mid-batch momentum plus heightened accountability — they are physically
holding the customer's cash, having just acted on a system Wiom doesn't control, with the payer
watching [SOURCE: ISP_Recharge_VS_v1.1 §1; CODE_TRUTH row 1; ASSUMPTION on felt state].

Fears, one per line:

- **"Portal pe sach me ho gaya?"** — Did the renewal actually register on the third-party portal?
  Nothing on the Wiom side has ever shown them a ticket or reference; the record lives only on the
  portal and in their memory [SOURCE: CODE_TRUTH rows 1, 19].
- **"सबूत कहाँ?"** — I took this household's cash; what do I put in their hand as proof? Cash
  leaves no trail, and no acknowledgement artifact exists anywhere in the app today [SOURCE:
  wiom-design-ux trust table (segment-general fear, here landing on the CSP to answer);
  CODE_TRUTH row 19].
- **"कमीशन पक्का मिलेगा?"** — Will the commission actually be credited? The amount and release
  are entirely backend-decided, and the current experience even promises "कुछ घंटों में ट्रांसफर"
  before the release call has run — a known truth gap the CSP may have already been burned by
  [SOURCE: ISP_Recharge_VS_v1.1 §0 logic discipline, §11 OQ-5].
- **"गलत दबा दिया तो?"** — If I confirm the wrong rows, it cannot be undone, and I may be blamed
  or penalized. The confirm is explicitly irreversible ("यह कार्रवाई वापस नहीं हो सकती"), and an
  earlier shipped version literally threatened जुर्माना (penalty) for wrong confirmation — that
  memory of consequence is part of this user's history with this exact flow [SOURCE:
  ISP_Recharge_VS_v1.1 §11 OQ-16, §6.1].
- **"बाद में customer वापस आया तो?"** — The customer returns next week saying "मैंने पैसे दिए, नेट
  फिर भी बंद हो गया" — and the CSP is the accountable node with nothing in writing [SOURCE:
  Constitution_v2.1 ~L146–150 (CSP is the accountable structural node); CODE_TRUTH row 19].
- **Looking slow or incompetent in front of the customer** while juggling two apps and cash —
  their local reputation is the business [ASSUMPTION — field inference; wiom-design-ux trust
  framing, segment-general].
- **Mirror fears from the watching customer** press on the CSP in real time: "पैसे कट गए?"
  "सही जगह गए?" "धोखा तो नहीं?" — the CSP is the human face who must absorb and answer these on
  the spot [SOURCE: wiom-design-ux trust table — segment-general for the customer].

## 6. Motivations & success

- **Commission per completed renewal** — this flow exists to convert field cash collection into
  their deterministic earning [SOURCE: ISP_Recharge_VS_v1.1 §1; Constitution_v2.1 vision L461
  "every earning is deterministic"].
- **Clearing today's batch** — pending count to zero is the day's finish line; the flow itself
  loops them back while customers remain [SOURCE: ISP_Recharge_VS_v1.1 §6.3–6.4].
- **Protecting their base** — every customer who lapses shrinks the Connections count that is
  their operational base and feeds their standing/exposure [SOURCE: Constitution_v2.1 ~L106–109].
- **Being the trusted local guy** — their word "हो गया" being bankable with neighbors is the asset
  the whole business runs on [ASSUMPTION — role inference; wiom-design-ux trust philosophy,
  segment-general].

**"This worked," in their words (intent, not copy):** "Recharge ho gaya hai — pakka. Commission
mera pakka hai. Customer ke paas saboot pahunch gaya. Ab main agla customer pakad sakta hoon."

## 7. Capability constraints

- **Will not wait without feedback or interpret ambiguous states** — the app's own constitution
  demands execution feel "simple, predictable, and calm — without … requiring interpretation,"
  and warns that if following the system isn't easier than bypassing it, the system loses
  [SOURCE: Constitution_v2.1 L18, L22].
- **Will not write free text** — the system is built on structured actions precisely because
  free-text negotiation fails with this user [SOURCE: Constitution_v2.1 L67, L286].
- **Will not read dense blocks** — governance caps cards at 5 fields; attention decays fast
  [SOURCE: Constitution_v2.1 ~L304].
- **Will not carefully protect fragile UI state** — e.g., a refresh silently wiping their
  selections is a real hazard already observed in this flow [SOURCE: ISP_Recharge_VS_v1.1 §11
  OQ-11].
- **Will not hunt through navigation** — this module has no drawer entry, tab, or deep link;
  they only ever arrive via the Home feed pushing it at them [SOURCE: ISP_Recharge_VS_v1.1 §2].
- **Will not call support for routine money confirmation** — they resolve in the moment or carry
  the doubt [ASSUMPTION].
- **May delegate operations but not accountability** — an Admin can run this flow, but the firm
  node (Owner) carries the economic consequence either way [SOURCE: Constitution_v2.1 ~L135–150].

## 8. Sources & assumptions

**Persona doc: P-MISSING-DOC.** The pinned reference ("CSP Persona — UX Visual Spec Agent Shared
Context") was not found at `/Users/wiom/wiom-agents-marketplace/agent-builder/` (directory exists;
contents are agent-builder skill files only) nor anywhere under the working repo (globs
`**/*[Pp]ersona*` over `/Users/wiom/csp app for review (14th Apr)/` and its `docs/` trees returned
nothing). No substitute persona doc was invented. Sources actually used, in the order relied upon:

1. `/Users/wiom/csp app for review (14th Apr)/design-runs/renewal-success-share/CODE_TRUTH_REPORT.md` (stage-0, Aug 27 2026) — "CODE_TRUTH row n"
2. `/Users/wiom/csp app for review (14th Apr)/wiom-csp-app-jul28/docs/features/recharge-batch-flow/ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` (LOCKED, 2026-04-14) — "ISP_Recharge_VS_v1.1 §n"
3. `/Users/wiom/csp app for review (14th Apr)/wiom-csp-app-jul28/docs/features/foundation/Constitution_v2.1.md` (v2.1) — "Constitution_v2.1 Ln"
4. wiom-design-ux skill (loaded from `/Users/wiom/.claude/skills/wiom-design-ux`) — Bharat-household trust model; **scope caution:** written for the customer segment, applied here segment-general or via the customer-present-in-the-moment, never silently re-attributed to the CSP
5. Project skill descriptions (android-offline-sync, android-rendering) and `wiom-csp-app-jul28/docs/CLAUDE.md` — device/network/version-lag platform facts
6. The problem statement itself

**Assumptions first (need human confirmation):**

| Claim | Tag |
|---|---|
| CSP performs competence in front of a watching customer; app-switch gap is felt as dead time / reputational pressure (§2, §5) | [ASSUMPTION] |
| Field use is on mobile data during the round (§3) | [ASSUMPTION] |
| Low-RAM app-switching can make the return to the CSP App a cold re-entry (§3) | [ASSUMPTION — inference from budget-device class] |
| The ISP portal UI is English (§4) | [ASSUMPTION] |
| Numeracy is high/practical from daily cash work (§4) | [ASSUMPTION — role inference] |
| Entering emotional state is mid-batch momentum + accountability alertness (§5) | [ASSUMPTION — inference] |
| Local reputation ("trusted local guy," word is bankable) is a core motivation and fear axis (§5, §6) | [ASSUMPTION — role inference] |
| Will not call support for routine money confirmation (§7) | [ASSUMPTION] |

**Sourced claims:**

| Claim | Source |
|---|---|
| CSP = collection agent; confirms cash collected; renewal itself happens on the portal, out-of-band | [SOURCE: ISP_Recharge_VS_v1.1 §1, §11 OQ-1; CODE_TRUTH row 1] |
| STANDARD_FLOW (manual) vs AUTO_RECHARGE_FLOW routing; agentic flow uses CSP's saved portal login → CSP holds portal credentials | [SOURCE: CODE_TRUTH rows 2–3] |
| Owner vs Admin permission split (money in vs out); technician = separate app, no earnings | [SOURCE: Constitution_v2.1 ~L135–160] |
| CSP archetypes: sole operator / +Admin / +Admin+Technicians | [SOURCE: Constitution_v2.1 ~L166–168] |
| Customer = Bharat household decision-maker; family decides together; 10-sec patience; 10-year-old Hindi comprehension | [SOURCE: wiom-design-ux core philosophy — segment-general] |
| Renewal = Level-3 continuity maintenance, never suppressed; RENEWAL_DUE/OVERDUE states; batches of ~12 rows, each individually auditable | [SOURCE: Constitution_v2.1 L55, L69, L183, L317–318; CODE_TRUTH row 8] |
| Daily framing "मुझे आज किसे रिचार्ज करवाना है?"; user question in Hinglish | [SOURCE: ISP_Recharge_VS_v1.1 §1] |
| pendingCount loop (continue batch vs done); back always lands on Home | [SOURCE: ISP_Recharge_VS_v1.1 §2, §6.3–6.4] |
| No ticket/reference ever surfaced to the CSP; no acknowledgement/receipt artifact exists | [SOURCE: CODE_TRUTH row 19] |
| Budget Android / Tier-3 target; GPU-budget flat rendering; sunlight-safe concern; system Devanagari font as-shipped | [SOURCE: android-offline-sync skill description; ISP_Recharge_VS_v1.1 §11 OQ-18, OQ-19, OQ-21] |
| Intermittent network → offline-first mandate | [SOURCE: android-offline-sync skill description] |
| App-version lag expected → server-schema-driven rendering | [SOURCE: android-rendering skill description; wiom-csp-app-jul28/docs/CLAUDE.md] |
| WhatsApp habitual; existing CSP→customer WhatsApp share behavior in installation/pathshala | [SOURCE: CODE_TRUTH row 17] |
| Hindi-primary label bundle; loanwords रिचार्ज/कमीशन/कनेक्शन/पेंडिंग in daily use | [SOURCE: ISP_Recharge_VS_v1.1 §0, §4–§6, §9] |
| User's word "रिचार्ज" vs system's "renewal/रिन्यूअल" | [SOURCE: ISP_Recharge_VS_v1.1 §1; Constitution_v2.1 L317–318; CODE_TRUTH row 18] |
| Whole-rupee commission amounts (₹1500 shape) | [SOURCE: ISP_Recharge_VS_v1.1 §11 OQ-15] |
| "सबूत कहाँ?" and sibling money fears (पैसे कट गए / सही जगह गए / धोखा तो नहीं) | [SOURCE: wiom-design-ux trust table — segment-general, customer-side] |
| Commission promised in copy before release call runs (trust gap the CSP is exposed to) | [SOURCE: ISP_Recharge_VS_v1.1 §11 OQ-5] |
| Irreversible confirm; retired जुर्माना (penalty) copy previously shipped in this exact flow | [SOURCE: ISP_Recharge_VS_v1.1 §11 OQ-16] |
| CSP is the accountable structural node (disputes land on them) | [SOURCE: Constitution_v2.1 ~L146–150] |
| Connections count = CSP's operational base; earnings deterministic as system promise | [SOURCE: Constitution_v2.1 ~L106–109, L461] |
| Calm/legible/no-interpretation demand; bypass-wins failure rule; no free text; 5-field card ceiling | [SOURCE: Constitution_v2.1 L18, L22, L67, ~L286, ~L304] |
| Refresh silently wipes selections (fragile-state hazard) | [SOURCE: ISP_Recharge_VS_v1.1 §11 OQ-11] |
| Module reachable only via Home feed push (no drawer/tab/deep link) | [SOURCE: ISP_Recharge_VS_v1.1 §2] |

## 9. Open flags

- **P-MISSING-DOC** — The locked CSP Persona reference doc was not found at the pinned
  agent-builder path or anywhere in the working repo. This brief is built from the Constitution,
  the locked Recharge spec, CODE_TRUTH, and the wiom-design-ux skill. design-qa cannot cross-check
  a persona-doc version against copy-agent's LOG.md until the doc is located or re-issued.
- **P-SEGMENT** — The problem statement says "a CSP" but the CSP App has two permission personas
  (Owner, Admin) who can both run this flow. Brief written for the **Owner of a small/sole-operator
  CSP doing the field round personally** as the most likely segment; Admin-operated rounds differ
  only in that the accountability (and withdrawal authority) sits with an absent Owner. Also note
  the **customer** is a second human in the moment and the intended receiver of the shared
  acknowledgement — their literacy/trust profile (segment-general, wiom-design-ux) is recorded in
  §4/§5 but they are not the primary user of this surface.
- **P-TERM** — The user's own word for this job is "रिचार्ज"; the server schema and problem
  statement say "renewal/रिन्यूअल." A persona-level naming split exists in the field. Routing:
  language-agent (via orchestrator) owns the term ruling.
- **P-SCOPE-UX-SKILL** — The wiom-design-ux trust model is authored for the household customer,
  not the CSP partner. Every use of it here is either marked segment-general or applied through
  the customer who is present in the moment. If a CSP-specific persona doc surfaces (see
  P-MISSING-DOC), it outranks these extrapolations per source-authority order — re-check §3–§7.
- **(Inherited context, not mine to adjudicate)** CODE_TRUTH carries CD-STALE (probe on the jul28
  copy); persona claims that lean on code truth (portal credentials, no-receipt-artifact,
  WhatsApp precedents) inherit that staleness window.
