# Backend Contract — Notifications & Attention System

**Last updated:** 2026-04-27
**Purpose:** Backend contract for the Unified Attention Framework — bell, belief breaks, push notifications.
**Governing spec:** Unified Attention Framework v1.3
**Companion to:** `BACKEND_SUPPORT_NEEDED.md` (home feed, banner, CI, wallet contracts)

---

## How to read this document

- **Wire names** are `snake_case` — JSON field names the backend sends
- **`[SERVER-COMPOSED]`** — backend must generate the Hindi display string. Frontend renders as-is.
- **Label keys** are `dot.separated` — frontend resolves from bundled JSON. Backend sends the key.
- This document covers ONLY the attention/notification system. All other contracts (home feed, banner, CI, wallet) are in `BACKEND_SUPPORT_NEEDED.md`.

---

## §1. Bell — Cross-Surface Attention Inbox

The bell is a routing layer. Every item deep-links to its owning surface. Bell never duplicates content — it says "something happened" and links to where the full truth lives.

### §1.1 Bell items endpoint

```
GET /bell/items?csp_id={csp_id}&limit=50&after_cursor={cursor}
```

Response:

```json
{
  "items": [
    {
      "id": "bell-001",
      "source_class": "REFERENCE_CHANGE",
      "event_type": "POLICY_UPDATE",
      "title_display": "नई नीति प्रकाशित हुई",
      "subtitle_display": "कैरी शुल्क दर बदली — देखें",
      "deep_link": "policies_graph",
      "created_at": "2026-04-27T10:00:00Z",
      "is_read": false,
      "grouped_count": 1,
      "group_key": "POLICY_UPDATE_2026-04-27T10"
    },
    {
      "id": "bell-002",
      "source_class": "HUMAN_CONVERSATION",
      "event_type": "OPS_MESSAGE",
      "title_display": "Wiom ऑफ़िस से संदेश",
      "subtitle_display": "आपका payout KYC issue से रुका है",
      "deep_link": "wallet_graph",
      "created_at": "2026-04-27T09:30:00Z",
      "is_read": true,
      "grouped_count": 1,
      "group_key": null
    }
  ],
  "unread_count": 3,
  "has_more": false,
  "next_cursor": null
}
```

**Field definitions:**

| Wire name | Type | Required | Notes |
|---|---|---|---|
| `id` | String | Yes | Unique bell item ID |
| `source_class` | Enum | Yes | `TASK_EVENT`, `SYSTEM_STATE`, `HUMAN_CONVERSATION`, `PROGRAM_STATE`, `REFERENCE_CHANGE` |
| `event_type` | String | Yes | Specific event (e.g. `POLICY_UPDATE`, `OPS_MESSAGE`, `PAYOUT_RULE_CHANGE`) |
| `title_display` | String `[SERVER-COMPOSED]` | Yes | Hindi title — one line |
| `subtitle_display` | String `[SERVER-COMPOSED]` | Yes | Hindi subtitle — one line, context |
| `deep_link` | String | Yes | Route string for navigation (e.g. `wallet_graph`, `policies_graph`, `task_drilldown/{id}/INSTALL/{state}`) |
| `created_at` | String (ISO-8601) | Yes | Timestamp for ordering (latest first) |
| `is_read` | Boolean | Yes | Read/unread state |
| `grouped_count` | Int | Yes | 1 = single item. >1 = grouped (e.g. "5 नए रिचार्ज"). Backend groups same `event_type` within 1 hour. |
| `group_key` | String? | No | Grouping identifier. Same `group_key` = same group. Null = ungrouped. |

### §1.2 Mark item read

```
POST /bell/items/{item_id}/read

Response: 200 OK
```

Frontend calls this when CSP taps a bell item. Backend decrements unread count and marks the item read.

### §1.3 Bell badge count (in home feed)

Instead of a separate endpoint, include in the `/home/feed` response:

```json
{
  "bell_unread_count": 3
}
```

Frontend renders badge on the bell icon in the header. Updated on every feed load.

### §1.4 Bell admission rules (backend enforces)

**What enters bell:**

| Source class | Enters bell? | Example |
|---|---|---|
| `TASK_EVENT` | Only if persistence/retrieval helps | Urgent service task (feed + bell backup) |
| `SYSTEM_STATE` | Only if no dedicated banner | Payout rule change (no banner for this) |
| `HUMAN_CONVERSATION` | Only if material-change test passes (§15 of framework) | "आपका payout KYC issue से रुका है" |
| `PROGRAM_STATE` | **No** — CI has its own banner | CI activation does NOT enter bell |
| `REFERENCE_CHANGE` | Yes | Policy update, payout schedule change |

**Material-change test for HUMAN_CONVERSATION (§15):**
> "Does this message change what the CSP does, what consequence they face, or what they need to know to operate?"
> If no → do not create bell item.

### §1.5 Bell item lifecycle

| Rule | Value |
|---|---|
| Max items | 50. Oldest auto-archived by backend. |
| Read item persistence | Stays in list (greyed) until state resolves or 7 days, whichever first |
| Ordering | Latest first. Always. No priority reordering within bell. |
| Grouping | Same `event_type` within 1 hour → single item with `grouped_count > 1` |

### §1.6 What does NOT enter bell

| Item | Why | Where it lives instead |
|---|---|---|
| CI activation | Banner IS the attention mechanism | Home banner → CI surface |
| Task work (new install, service ticket) | That's Home feed | Task card in feed |
| Permanent guidance (quality state, carry fee ongoing) | Lives in owning surface | Assurance strip, wallet |
| Generic/motivational messages | Fails material-change test | Nowhere — not shown |

---

## §2. Belief Breaks — One-Time Inform + Quiz

5 rule-based beliefs, each fires once per CSP. Backend tracks occurrence and completion.

### §2.1 Pending belief breaks (in home feed)

Include in `/home/feed` response when a belief break is pending:

```json
{
  "pending_belief_break": {
    "event_type": "FIRST_NETBOX_ASSIGNED",
    "inform_title": "कैरी शुल्क क्या है?",
    "inform_body": "जब तक NetBox इंस्टॉल नहीं होता, हर दिन ₹20 कैरी शुल्क लगता है। इंस्टॉल होते ही शुल्क रुक जाता है।",
    "inform_consequence": "जितनी जल्दी इंस्टॉल, उतना कम शुल्क।",
    "quiz_question": "कैरी शुल्क कब रुकेगा?",
    "quiz_options": [
      "जब NetBox इंस्टॉल हो जाएगा",
      "जब महीना खत्म होगा",
      "कभी नहीं रुकेगा"
    ],
    "correct_option_index": 0
  }
}
```

When `pending_belief_break` is non-null, frontend MUST show the inform → quiz flow before anything else. Mandatory. No skip.

**When null → no belief break pending.** Normal app flow.

### §2.2 All display strings are `[SERVER-COMPOSED]`

Backend sends all inform text, quiz question, and quiz options in Hindi. Frontend renders verbatim. No label key resolution for belief break content — it's fully server-composed.

### §2.3 Quiz completion

```
POST /belief-break/complete
Content-Type: application/json

{
  "event_type": "FIRST_NETBOX_ASSIGNED",
  "answered": true,
  "correct": true
}

Response: 200 OK
```

Backend marks this belief break complete for this CSP. Never resurfaces. Next `/home/feed` call will have `pending_belief_break: null`.

### §2.4 Wrong answer flow

Frontend shows correction inline (highlights correct answer). CSP taps "ठीक है". Then frontend calls `POST /belief-break/complete` with `correct: false`. Backend still marks it complete — wrong answer doesn't retry.

### §2.5 `is_first_occurrence` trigger

Backend must track per CSP per event type. When the triggering event happens for the first time:

| # | Event type | Fires when | Triggering OS/system |
|---|---|---|---|
| 1 | `FIRST_NETBOX_ASSIGNED` | First NetBox assigned to this CSP | Asset Custody OS |
| 2 | `FIRST_EARNINGS_CREDITED` | First earnings credited | Compensation OS |
| 3 | `FIRST_CONNECTION_ACTIVATED` | First connection activated | Connection Lifecycle OS |
| 4 | `FIRST_PICKUP_ASSIGNED` | First pickup task assigned | D&A OS / TAS |
| 5 | `FIRST_QUALITY_EVALUATION` | Onboarding or first quality evaluation | Quality OS |

Each OS must check: "has this CSP seen this belief break before?" If no → include `pending_belief_break` in the next `/home/feed` response.

### §2.6 Belief break content (v1 locked — all `[SERVER-COMPOSED]` Hindi)

| # | event_type | inform_title | quiz_question | correct_answer |
|---|---|---|---|---|
| 1 | `FIRST_NETBOX_ASSIGNED` | कैरी शुल्क क्या है? | कैरी शुल्क कब रुकेगा? | जब NetBox इंस्टॉल हो जाएग�� |
| 2 | `FIRST_EARNINGS_CREDITED` | पैसे कब निकाल सकते हैं? | पैसे कब निकाल सकते हैं? | हफ़्ते में 2 बार, तय दिनों पर |
| 3 | `FIRST_CONNECTION_ACTIVATED` | रिचार्ज से कितना मिलता है? | रिचार्ज होने पर कितना मिलेगा? | ₹300 हर रिचार्ज पर |
| 4 | `FIRST_PICKUP_ASSIGNED` | पिकअप से कितना मिलता है? | पिकअप करने पर कितना मिलेगा? | ₹50 हर पिकअप ��र |
| 5 | `FIRST_QUALITY_EVALUATION` | Quality का असर क्या है? | Quality का बोनस और काम पर क्या असर है? | अच्छी quality = ज़्यादा बोनस + ज़्यादा काम |

---

## §3. Push Notifications — Delivery Bridge

Push is a transport mechanism, not a logic layer. Backend decides what to send. FCM delivers. Frontend routes to the correct surface.

### §3.1 FCM token registration

```
POST /push/register
Content-Type: application/json

{
  "csp_id": "CSP-1042",
  "fcm_token": "dFj8kL...",
  "device_id": "RZCY82NYNMA",
  "platform": "android"
}

Response: 200 OK
```

Called on app launch and token refresh.

### §3.2 Push payload structure

Backend sends via FCM data message (not notification message — app controls display):

```json
{
  "data": {
    "attention_level": "2",
    "source_class": "TASK_EVENT",
    "event_type": "NEW_INSTALL_TASK",
    "title": "नया इंस्टॉलेशन",
    "body": "Sector 7 · #4089 · कल तक",
    "deep_link": "task_drilldown/INS-4089/INSTALL/AWAITING_SLOT_PROPOSAL",
    "belief_break": "false"
  }
}
```

**Field definitions:**

| Wire name | Type | Notes |
|---|---|---|
| `attention_level` | String ("1"/"2") | Level 1 = no push (feed only). Level 2 = push notification. Level 3 gated in v1. |
| `source_class` | String | Same enum as bell |
| `event_type` | String | Specific event type |
| `title` | String `[SERVER-COMPOSED]` | Notification title (Hindi) |
| `body` | String `[SERVER-COMPOSED]` | Notification body (Hindi) |
| `deep_link` | String | Route string — tap opens this surface |
| `belief_break` | String ("true"/"false") | If true, app opens belief break flow instead of deep_link |

### §3.3 Attention levels (backend decides)

| Level | Push? | Used for | v1 active? |
|---|---|---|---|
| 1 | No | Passive updates, history additions, low-stakes state changes | Yes |
| 2 | Yes (silent or light) | New task, slot accepted, reschedule, policy notice, belief break | Yes |
| 3 | Strong (sound + vibration + heads-up) | Dispatch-critical arrivals | **No — gated in v1** |

Backend sets `attention_level` per event. Frontend respects it. Level 3 requires explicit product activation per task family.

### §3.4 What frontend handles

- FCM token management (register on launch, refresh on change)
- Notification display (title + body from payload)
- Tap routing (parse `deep_link`, navigate to surface)
- Belief break intercept (if `belief_break = true`, open belief break flow instead of deep_link)
- Badge sync (update bell badge on notification receipt)

### §3.5 What frontend does NOT handle

- Deciding what to push (backend decides)
- Deciding attention level (backend decides)
- Deciding whether something enters bell (backend decides)
- Grouping logic (backend groups before sending)
- Material-change test for human messages (backend applies)

---

## §4. Proof Moments — Highlighted Ledger Entries

Proof moments are NOT belief breaks. No quiz. No interrupt. Just a highlighted entry in the earnings ledger that confirms a rule the CSP already learned.

Backend responsibility: when a proof-moment event fires, include a `highlight` flag on the ledger entry:

```json
{
  "entry_type": "CARRY_FEE",
  "amount_display": "-₹20",
  "highlight": true,
  "highlight_label": "कैरी शुल्क — जब तक इंस्टॉल नहीं होता"
}
```

| Wire name | Type | Notes |
|---|---|---|
| `highlight` | Boolean | When true, frontend renders entry with subtle emphasis (brand tint background) |
| `highlight_label` | String? `[SERVER-COMPOSED]` | Optional explainer shown below the entry — connects to the belief that was already broken |

Frontend renders highlighted entries with the same subtle tint pattern used for `INTERVENTION_CREDIT`. No new component needed.

### Proof moment events (backend sends `highlight: true` on first occurrence)

| Event | Entry type | Highlight label |
|---|---|---|
| First carry fee debit | `CARRY_FEE` | कैरी शुल्क — जब तक इंस्टॉल नहीं ��ोता |
| First ₹300 recharge credit | `BASE_PAYOUT` | ₹300 रिचार्ज — हर रिचार्ज पर |
| First ₹50 pickup credit | `BASE_PAYOUT` | ₹50 पिकअप — हर पिकअप पर |
| First blocked withdrawal | N/A (wallet CTA disabled) | अगला दिन: बुधवार (shown on disabled CTA) |
| First bonus = 0 | `BONUS_CREDIT` with amount 0 | Normal earnings drilldown display — no extra highlight |

---

## §5. Endpoint Summary

| # | Method | Endpoint | Status |
|---|---|---|---|
| 1 | GET | `/bell/items?csp_id={id}&limit=50` | **NEW** |
| 2 | POST | `/bell/items/{item_id}/read` | **NEW** |
| 3 | POST | `/belief-break/complete` | **NEW** |
| 4 | POST | `/push/register` | **NEW** |
| 5 | GET | `/home/feed` | **CHANGED** — add `bell_unread_count` and `pending_belief_break` fields |

### New fields on `/home/feed` response

| Wire name | Type | Example | Why |
|---|---|---|---|
| `bell_unread_count` | Int | `3` | Badge count on bell icon |
| `pending_belief_break` | Object? | `{event_type, inform_title, ...}` | Triggers mandatory belief break flow when non-null |

### New fields on wallet ledger entries

| Wire name | Type | Example | Why |
|---|---|---|---|
| `highlight` | Boolean | `true` | Proof moment emphasis |
| `highlight_label` | String? | `"कैरी शुल्क — जब तक इंस्टॉल नहीं होता"` | Proof moment explainer |

---

## §6. What Backend Does NOT Need to Build for Notifications

| Item | Why | Who handles |
|---|---|---|
| Bell badge rendering | Design token + composable | Frontend |
| Bell read/unread visual state | UI state management | Frontend |
| Bell empty state text | Label key `bell.empty_state` = "कोई नई सूचना नहीं" | Frontend (bundled label) |
| Push notification display | Android NotificationManager | Frontend |
| Deep-link routing from push/bell | Navigation framework | Frontend |
| Belief break screen rendering | Composable templates | Frontend |
| Quiz answer validation UI | Frontend shows correct/wrong inline | Frontend |
| Level 3 heads-up display | Gated in v1 — not built | Nobody (deferred) |

---

*This document covers the attention/notification backend contract.*
*Companion: `BACKEND_SUPPORT_NEEDED.md` for home feed, banner, CI, wallet.*
*Governing spec: Unified Attention Framework v1.3.*
*4 new endpoints. 2 changed fields on /home/feed. 2 new fields on wallet ledger.*
*Backend owns truth, occurrence tracking, admission, grouping. Frontend owns rendering and routing.*
