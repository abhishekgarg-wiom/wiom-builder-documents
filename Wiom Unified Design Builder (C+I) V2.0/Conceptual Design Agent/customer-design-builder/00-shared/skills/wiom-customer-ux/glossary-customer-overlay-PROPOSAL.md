# Glossary Change Proposal — Customer-Register Overlay (नेट / नेट सेटअप · लगाना / नेट बॉक्स)

**GLOSSARY_CHANGE_PROPOSAL — DRAFT, awaiting the glossary owner (Ashish Agrawal). Proposer: Rukmum (Design), standing terminology rule in force on their customer design work since early 2026. Until locked: advisory — copy runs carry a PC on affected keys.**

**Format authority:** the language lane's `GLOSSARY_CHANGE_PROPOSAL.md` contract — entry, meaning, scope, authority trail, affected shipped strings and locked modules, and the exact skill-text diff (CSP builder `agents/customer-language-agent.md`, "Glossary Change Proposal" mode, @ bbca195). The language lane authors both content and diff; ds-steward never drafts glossary diffs. **Humans lock the glossary; this file only proposes.**

**Target file:** the shared glossary at its SoT home — `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/00-shared/skills/wiom-design-ux/glossary.md` (owner: Ashish Agrawal). The copy vendored in this builder at `skills/wiom-customer-ux/glossary.md` is byte-identical (verified against bbca195, Oct 6 2026) and re-vendors after lock — it is never edited here (DECISIONS.md, Provenance).

**Mechanism precedent:** Usage Rule 7 (रिचार्ज/रिन्यूअल, lock ruling 2026-08-27; per-region granularity lock ruling 2026-08-31, PC-COPY-7) already establishes audience-scoped vocabulary with a per-region — not per-screen — grain and a code-identifier carve-out. This proposal adds three concepts to that same mechanism as a new Usage Rule 8. Nothing structurally new is being invented.

**Non-collision note:** the CSP builder carries ONE standing reconciliation GCP (glossary keeps WiFi/GST/ISP/ID English vs customer-copy-agent's CSP whitelist — `agents/customer-language-agent.md` authority-order §2 @ bbca195). This overlay is a separate proposal touching the *customer* register only; the lock sitting should sequence the two so the WiFi row is not edited twice divergently.

---

## Proposal P1 — नेट (the service/connection concept)

| Field | Content |
|---|---|
| **Entry** | नेट — new row; audience-scoping amendments to the existing `Internet → इंटरनेट` and `WiFi → WiFi (Keep English)` rows. Both current terms STAY, re-scoped to CSP/technician surfaces. |
| **Meaning** | The home-internet service/connection as the customer names it — the thing that is working, down, recharged, or getting set up ("घर का नेट", "नेट चल रहा है"). One concept the current glossary splits across इंटरनेट and WiFi. |
| **Scope** | Customer-audience and customer-co-audience surfaces only (customer app screens, chat bubbles, pinned context, customer-read artifacts, customer-read regions inside partner apps — same region definition as Usage Rule 7 / PC-COPY-7). CSP and technician surfaces keep इंटरनेट / WiFi unchanged. Code identifiers, key namespaces, schema enums: never rename (same carve-out as Usage Rule 7). |
| **Rationale** | The adoption doctrine's language philosophy is explicit: avoid telecom vocabulary, speak the user's mental model — "घर का नेट" is the doctrine's own example. इंटरनेट is the category word of bills and telecom shops; नेट is the word of the household. On a customer surface whose whole job is removing Risk/Effort (doctrine §1), the category word is friction. |
| **Status of sources** | See Authority trail. |

**Authority trail (per-source Status, cited verbatim):**

| # | Source | Status | Citation |
|---|---|---|---|
| 1 | Customer Adoption Doctrine §6: "Avoid telecom vocabulary (broadband, Mbps, FUP, latency). Speak the user's mental model: घर का नेट, recharge, पढ़ाई, काम, TV, phone. (Feeds the glossary's audience-scoped rules — customer surfaces speak the customer's words.)" | **LOCKED** | `skills/wiom-customer-ux/customer-adoption-doctrine.md` §6 (canon capture of Ashish's SoT doc, Aug 31 2026; file LOCKED per DECISIONS.md #3) |
| 2 | Audience-scoping mechanism: Usage Rule 7 — "Any surface the customer reads — even when rendered inside a partner app … follows the customer term … Granularity is per-region, not per-screen" | **LOCKED** | `skills/wiom-customer-ux/glossary.md` Usage Rule 7 (lock rulings 2026-08-27 and 2026-08-31 PC-COPY-7) |
| 3 | Proposer's standing terminology rule: never Wi-Fi/internet/installation in Wiom customer copy → नेट, नेट सेटअप, लगाना — in force on Rukmum's customer design work since early 2026 | **PRECEDENT** (practice, not a lock) | Maintainer's standing rule; applied across the customer design-stage corpus (DECISIONS.md Provenance: "DESIGN-STAGE (not verified against code)") |
| 4 | Google Trends validation (नेट vs इंटरनेट on customer intent queries) | **TODO** → flag `L-UNVALIDATED` | Glossary Usage Rule 6; customer-language-agent authority order §3 |

**Collision check (what was searched):** full sweep of `glossary.md` @ bbca195 — no existing entry uses नेट in either direction. Nearest neighbours: इंटरनेट (Internet — re-scoped, not removed), कनेक्शन (Connection — UNTOUCHED by this proposal; see OQ-1), डाटा (Data — untouched). No money-context "net" entry exists (Total is कुल). No other word currently owns the customer-mental-model service concept.

**Affected shipped strings:** **AUDIT TODO — precondition for lock** (see §Audit below). No code-verified customer-surface इंटरनेट/WiFi string is citable today: the CSP inventory's profiles carry no Devanagari इंटरनेट string (checked @ bbca195), and every other claim about current customer-app copy is [ASSUMPTION — verify via customer-code-truth-agent].

---

## Proposal P2 — नेट सेटअप (noun) / लगाना (verb) — the installation concept

| Field | Content |
|---|---|
| **Entry** | नेट सेटअप + लगाना — two new rows; audience-scoping amendment to the existing `Installation → इंस्टॉलेशन` row. इंस्टॉलेशन STAYS for CSP/technician surfaces. |
| **Meaning** | नेट सेटअप: the setup event as a noun the customer schedules and awaits ("नेट सेटअप कल होगा"). लगाना (and its causative लगवाना): the installation verb in connection context ("नेट लगाना", "नेट लगवाएं"). Together they replace the concept the current glossary renders only as इंस्टॉलेशन. |
| **Scope** | Customer-audience and co-audience surfaces only, per-region per Usage Rule 8 (proposed). CSP and technician surfaces keep इंस्टॉलेशन — it is their professional register, and it is live in shipped partner copy ("जब NetBox इंस्टॉल हो जाएगा" — csp backend support notifications) [per CSP inventory @ bbca195, `doctrines/csp-app-repo-docs/BACKEND_SUPPORT_NOTIFICATIONS.md:151-155`]. Code identifiers/enums (INSTALL task types, `installation_*` states): never rename. |
| **Rationale** | इंस्टॉलेशन is a process word about Wiom's work; लगाना is an outcome word about the customer's home. Doctrine margin note: "not about how our install process works — those are secondary" (adoption doctrine, pivot notes). The Effort barrier ("how difficult is this going to be?") is lowered by the household verb, not the operations noun. Wiom's own terminology feedback rule (source 3 above) has enforced this on every customer design since early 2026. |

**Authority trail:** identical sources 1–4 as P1 (doctrine §6 LOCKED; Usage Rule 7 mechanism LOCKED; proposer's standing rule PRECEDENT; Trends validation TODO → `L-UNVALIDATED` — specifically सेटअप vs इंस्टॉलेशन, and लगाना/लगवाना regional preference).

**Collision check (what was searched):** `glossary.md` @ bbca195 — no सेटअप entry exists; सेटिंग (Setting) is a distinct concept and untouched. लगाना is a high-frequency generic verb: the entry is scope-limited to the connection context so generic uses (शुल्क लगता है, etc.) are unaffected — the entry row says so explicitly. No action-table verb (शुरू, कनेक्ट, बुक) currently owns the install-verb meaning.

**Affected shipped strings:** **AUDIT TODO — precondition for lock.** Known code-verified adjacency: the install-security-fee-payment ↻ profile (confidence high) shows the customer-side install-fee strings live in `customer:context/modules/M3_PAYMENTS.md`'s purpose→Hindi string table (incl. "सिक्योरिटी डिपॉज़िट / ₹300 जमा करें") [per CSP inventory @ bbca195] — whether इंस्टॉलेशन itself appears on customer surfaces is exactly what the grep must establish.

---

## Proposal P3 — नेट बॉक्स (the device term on customer surfaces)

| Field | Content |
|---|---|
| **Entry** | नेट बॉक्स — new row. The glossary currently has NO NetBox/device-name entry at all; English "NetBox" lives only on customer-copy-agent's CSP whitelist ({NetBox, UPI, OTP, Recharge} — CSP builder `agents/customer-language-agent.md` authority-order §2 @ bbca195). |
| **Meaning** | Wiom's device, as a product name, on customer-read surfaces — the box that is installed, deposited against (₹300), returned, or swapped. Devanagari, spaced: नेट बॉक्स. |
| **Scope** | Customer-audience and co-audience surfaces say नेट बॉक्स; CSP/technician surfaces keep English NetBox per the customer-copy-agent whitelist (unchanged by this proposal). Product name only — राऊटर remains the generic category word, डिवाइस the generic hardware word. Code identifiers (`NETBOX_PICKUP`, `netbox-recovery` routes, `NetBoxSwapViewModel`): never rename. |
| **Rationale** | The device name reaches customers at the highest-risk money moments — the ₹300 refundable deposit, return-at-closure, pickup — exactly where the Risk barrier ("will I lose my money?") lives. A Devanagari household name supports the doctrine §6 register; an English product label inside a Hindi money sentence reads as fine print. |

**Authority trail:** sources 1–3 as P1, plus:

| # | Source | Status | Citation |
|---|---|---|---|
| 5 | Devanagari नेट बॉक्स is ALREADY SHIPPED — on CSP/technician surfaces: `device.action.swapBox` "नेट बॉक्स बदलें" (label shipped, call-site DEAD), "मैंने नेट बॉक्स बदल दिया है" (netbox-swap step ack), `reason.NETBOX_RETURN_OVERDUE` "नेट बॉक्स वापसी बाकी" (`home_labels_hi_en.json:642-649`) | **PRECEDENT** (shipped usage, partner-side) | [per CSP inventory @ bbca195, `workflow-inventory-profiles.json` netbox-swap / overdue-reason entries] |
| 6 | Customer-surface device-term usage today | **AUDIT TODO** | The install-security-fee-payment ↻ customer profile verifies the ₹300 deposit strings exist ("सिक्योरिटी डिपॉज़िट / ₹300 जमा करें", `customer:context/modules/M3_PAYMENTS.md` string table) [per CSP inventory @ bbca195] — but which device term (NetBox / नेट बॉक्स / none) the customer app ships is NOT code-verified. [ASSUMPTION — verify via customer-code-truth-agent] |
| 7 | Spelling variant नेट बॉक्स vs नेटबॉक्स | **TODO** → `L-UNVALIDATED` | Usage Rule 6 Trends check; shipped CSP strings use the spaced form (source 5) — presumption, not validation |

**Collision check (what was searched):** `glossary.md` @ bbca195 — no entry uses बॉक्स; डिवाइस, राऊटर, ID rows untouched and semantically distinct. Observed drift OUT OF SCOPE here: CSP surfaces today mix English "NetBox" and Devanagari "नेट बॉक्स" (sources 5 vs the carry-fee notification strings) — that is a CSP-register term-audit finding and routes to the **CSP builder's language lane**, not this proposal (lane map: a customer run never writes CSP surfaces).

**Affected shipped strings:** **AUDIT TODO — precondition for lock** (customer repo grep, §Audit). Design-stage corpus already uses नेट बॉक्स throughout (₹300 "नेट बॉक्स ज़मानत" booking screen; netbox-return and closure prototypes) — DESIGN-STAGE, not verified against code (DECISIONS.md Provenance).

---

## Exact skill-text diff (the rows the glossary would gain)

Applied to `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/00-shared/skills/wiom-design-ux/glossary.md` at its SoT home; vendored copy re-syncs after lock.

```diff
 ## Core Product Terms

 | English | Hindi | Usage Rule |
 |---------|-------|-----------|
-| Internet | इंटरनेट | |
+| Internet | इंटरनेट | CSP and technician surfaces only. Customer-audience and co-audience surfaces use नेट (see Net entry). See Usage Rule 8. |
+| Net | नेट | Customer-audience and co-audience surfaces only — the home-internet service as the customer names it (घर का नेट). Never on CSP/technician-only surfaces (theirs: इंटरनेट, WiFi). Per-region, not per-screen; code identifiers, key namespaces, and schema enums never rename. See Usage Rule 8. |
 | Data | डाटा | |
 | Unlimited | अनलिमिटेड | |
-| WiFi | WiFi | Keep English |
+| WiFi | WiFi | Keep English — CSP and technician surfaces. On customer-audience surfaces the service concept is नेट (Usage Rule 8); WiFi appears only where the customer must visually match a device/SSID label. |
```

```diff
 ## Service & Support

 | English | Hindi | Usage Rule |
 |---------|-------|-----------|
-| Installation | इंस्टॉलेशन | |
+| Installation | इंस्टॉलेशन | CSP and technician surfaces only. Customer-audience surfaces: नेट सेटअप (noun) / लगाना (verb). See Usage Rule 8. |
+| Net setup | नेट सेटअप | Customer-audience and co-audience surfaces only — the setup event as the customer awaits it ("नेट सेटअप कल होगा"). See Usage Rule 8. |
+| Install (verb) | लगाना / लगवाना | Customer-audience surfaces only — the installation verb in connection context ("नेट लगाना", "नेट लगवाएं"). Generic uses of लगाना outside the connection context are unaffected. See Usage Rule 8. |
```

```diff
 ## Core Product Terms
 (addition, after Router)
+| NetBox | नेट बॉक्स | Audience-scoped (Usage Rule 8): customer-audience and co-audience surfaces — Devanagari नेट बॉक्स; CSP and technician surfaces keep English NetBox (customer-copy-agent whitelist). Product name only — राऊटर stays the generic category word, डिवाइस the generic hardware word. Code identifiers (NETBOX_*, routes) never rename. |
```

```diff
 ## Usage Rules
 7. **Renewal vs Recharge is audience-scoped** (lock ruling 2026-08-27): …
+8. **Service / install / device vocabulary is audience-scoped** (lock ruling <DATE> — <RULING-ID>): customer-audience surfaces say नेट / नेट सेटअप / लगाना / नेट बॉक्स; CSP and technician surfaces keep इंटरनेट / WiFi / इंस्टॉलेशन / NetBox. Any surface the customer reads — even when rendered inside a partner app (shared artifacts, customer-co-audience cards) — follows the customer term. Granularity is per-region, not per-screen, exactly as Usage Rule 7 (PC-COPY-7). Code identifiers, key namespaces, and schema enums are not surfaces and never rename under this rule.
```

`<DATE>` / `<RULING-ID>` are filled by the lock sitting — this file never self-locks.

---

## Affected shipped strings — the audit is a LOCK PRECONDITION

No row above locks until the customer-app string audit lands. Scope:

1. **Grep `wiom-tech/customer-app-kotlin` string resources** (and server-driven copy sources: chat templates, `customer:context/renewal_workflow_templates.csv`, `customer:context/modules/M3_PAYMENTS.md` string table, backend event-registry on_entry copy) for: `इंटरनेट`, `WiFi`, `Wi-Fi`, `वाईफाई`, `इंस्टॉलेशन`, `इंस्टॉल`, `NetBox`, `नेट बॉक्स`, `नेटबॉक्स`, `नेट`.
2. Output: per-hit table — key → surface → audience (per-region, Usage Rule 7 grain) → current term → term under this proposal → re-run owner. This is a language-lane **TERM_AUDIT** deliverable; execution of the repo read is **customer-code-truth-agent** territory (read-only, file:line citations).
3. Every affected key list feeds §Lock protocol's re-run set. Until then, "affected shipped strings" is formally **unknown**, and any customer copy authored under this proposal carries a **PC** on the affected keys (per the status header).

**Affected locked modules:** none — no customer-builder module has a locked SC/VS yet (every doctrine here is v0.1 DRAFT per DECISIONS.md #3). On the CSP side this proposal touches no CSP-register key by construction; the one co-audience object already governed (the shared रसीद, Usage Rule 7 / Receipt row) keeps रिचार्ज रसीद unchanged.

---

## Lock protocol

**Who approves:** Ashish Agrawal — glossary owner and lock authority (DECISIONS.md #3, #8). Route: this proposal (customer builder language lane) → lock sitting at the glossary's SoT home in the CSP builder → Usage Rule 8 + rows entered there with ruling date/ID → `skills/wiom-customer-ux/glossary.md` re-vendored here byte-identical. Edits never land in the vendored copy first.

**Lock preconditions (all three):**
1. The shipped-strings TERM_AUDIT above (customer-code-truth-agent grep complete, affected-keys table attached).
2. Google Trends validation per Usage Rule 6: नेट vs इंटरनेट, सेटअप vs इंस्टॉलेशन, लगाना/लगवाना, नेट बॉक्स vs नेटबॉक्स (clears `L-UNVALIDATED`).
3. Sequencing against the CSP builder's standing WiFi/GST/ISP/ID reconciliation GCP so the WiFi row carries one merged ruling, not two.

**What re-runs after lock:**
- **customer-copy-agent** re-runs on every key in the audit's affected-keys table (language lane lists them; never touches the strings itself — customer-language-agent R4).
- **TERM_AUDIT** sweep of customer-app surfaces for residual drift (one-word-one-meaning both directions, incl. the कनेक्शन boundary of OQ-1).
- **spec-author** check: no SC §2 register-hint may carry these terms (spec-author R2 — term-carrying register-hints are drift).
- PC flags on customer copy runs lift; the walkthrough artifact's string examples re-render; DECISIONS.md convention 3's "never stated as locked fact" caveat retires.
- CSP builder is notified (shared-canon change): its term audits begin enforcing Usage Rule 8's co-audience regions inside partner apps.

**Open questions for the lock sitting:**
- **OQ-1:** does नेट also absorb कनेक्शन on customer surfaces (the account/line object vs the service), or does कनेक्शन survive as the object word? This proposal deliberately leaves कनेक्शन untouched.
- **OQ-2:** the WiFi exception ("customer must visually match a device/SSID label") — exact boundary wording, pending what the audit finds on the device-label screens.
- **OQ-3:** CSP-side NetBox/नेट बॉक्स mixing (P3 collision check) — accept as sanctioned whitelist usage or open a CSP-lane term audit?

---

## Sitting record

*(empty — no sitting has reviewed this proposal)*
