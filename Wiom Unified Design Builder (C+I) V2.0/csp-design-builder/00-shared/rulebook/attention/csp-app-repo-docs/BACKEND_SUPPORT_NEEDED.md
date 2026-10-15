# Backend Contract Spec — CSP App

**Last updated:** 2026-04-27
**Purpose:** Complete backend contract for the CSP App frontend. Every endpoint, every field, every label key. A backend agent reads this file and knows exactly what to build.
**Frontend repo:** `vikashPD/wiom-csp-app-design-apr23` branch `Installation-flow`
**Governing specs:** Banner System Spec v1.1, CI Frontend Implementation Note v1.2, CI OS v1.6

---

## How to read this document

- **Wire names** are `snake_case` — these are the JSON field names the backend sends
- **Label keys** are `dot.separated` — the frontend resolves these from bundled JSON label files. Backend sends the key string, not the resolved Hindi/English text
- **Server-composed strings** are marked `[SERVER-COMPOSED]` — backend must generate the Hindi display string. Frontend renders as-is, never translates
- **Frontend-handled** items are marked `[FRONTEND]` — backend does NOT need to build these

---

## §1. Home Feed — `GET /home/feed`

This is the single API call the app makes on load and pull-to-refresh. Gateway composes the entire response by reading from TAS, OS state, and executor roster.

### Response shape

```json
{
  "csp_name": "Rajesh Kumar",
  "role_label": "एडमिन",
  "csp_id": "CSP-1042",
  "tasks": [ ...TaskDetail objects... ],
  "batches": [ ...BatchBlockData objects... ],
  "incidents": [ ...IncidentBlockData objects... ],
  "banner": { ...see §2... },
  "ci_intervention": { ...see §3... },
  "install_executors": [ ...see §5... ],
  "restore_executors": [ ...see §5... ],
  "metadata": {
    "degraded": false,
    "emitted_at": "2026-04-27T10:00:00Z"
  }
}
```

### TaskDetail — fields the app renders per task card + drilldown

Every task in the `tasks[]` array. Existing fields from release-02 are unchanged. **New fields:**

| Wire name | Type | Example | Rendered where | Why new |
|---|---|---|---|---|
| `commission_display` | String | `"₹50"` | RESOLVED banner: label key `nbrec.banner.resolved.title_with_amount` with `{amount}` param, and `banner.resolved.title_with_amount` for install | Nbrec/Install completion shows CSP's cut |
| `executor` | Object | `{"id":"tech1","name":"राजेश","is_self":false,"name_en":"Rajesh"}` | §7 Executor section in all drilldowns | Delegation support for all task families |
| `executor.id` | String | `"tech1"` | Assignment API call | |
| `executor.name` | String `[SERVER-COMPOSED]` | `"राजेश"` | Executor section display name | |
| `executor.is_self` | Boolean | `false` | Renders "मैं खुद करूँगा" (label: `executor.self`) when true | |
| `executor.name_en` | String | `"Rajesh"` | English fallback | |
| `past_issues` | List | `[{"description":"धीमा नेट","days_ago":7,"description_en":"Slow net"}]` | Restore §3 "इस कनेक्शन की पिछली समस्याएं" | Service history for restore tickets |
| `state_changed_at` | String (ISO-8601) | `"2026-04-27T10:30:00Z"` | Drilldown §1 banner show/hide — render banner only when state recently changed | Currently banner renders always; needs server timestamp to control visibility |

---

## §2. Banner System — Gateway Resolution

**Ref:** Banner System Spec v1.1 LOCKED (`docs/Banner_System_Spec_v1_1_LOCKED.md`)

### What the Gateway builds (on every `/home/feed` call)

1. **Collect** banner proposals from 3 sources. Exact reads:

   **OS state reads (all endpoints/fields already exist):**
   | Condition | Read from | Exact field | Check |
   |---|---|---|---|
   | PAYOUT_BLOCKED | Payment OS: `GET /wallet/csp/{id}/summary` | `wallet_state` | `== HOLD \|\| == FROZEN` |
   | EXIT_ACTIVE | Exit OS: `GET /exit/csp/{id}/status` | `exit_state` | `== IN_PROGRESS` |
   | SLA_AT_RISK | Quality OS: `GET /quality/csp/{id}/sla` | `composite_sla_state` | `== AT_RISK` |
   | CAPABILITY_INTERVENTION | CI OS: `GET /ci/csp/{id}/status` | `ci_state` | `== INTERVENTION_ACTIVE` |
   | CUSTODY_ATTENTION | Custody OS: `GET /custody/csp/{id}/dashboard` | `idle_count + retrieval_pending_count` | `> 0` (derive, not a stored field) |

   **TAS queue_projection (already computed by TAS):**
   | Condition | Read from | Check |
   |---|---|---|
   | OVERDUE_EXISTS | `queue_projection.overdue_count` | `> 0` |
   | HIGH_UNSEEN | `queue_projection.total_unseen` | `> threshold` |
   | BATCH_LARGE | `queue_projection.batch_count` | `> threshold` |
   | ACTIVE_OUTAGE_MAJOR | `queue_projection.outage_affected_count` | `> 10` |
   | ACTIVE_OUTAGE_MINOR | `queue_projection.outage_affected_count` | `> 0 && ≤ 10` |

   **No new OS fields needed.** Every read above uses existing endpoints and existing fields. `CUSTODY_ATTENTION` is a Gateway-derived sum of two existing fields, not a new OS field.

2. **Match** each condition to the taxonomy:

| Condition | Source | Priority | Severity | Dismissible | text_key | subtitle_key | tap_action | tap_target |
|---|---|---|---|---|---|---|---|---|
| OFFLINE | `[FRONTEND]` | P1 | WARNING | No | `banner.offline` | null | NONE | null |
| STALE_DATA | `[FRONTEND]` | P1 | INFO | `banner.stale_data` | null | NONE | null |
| PAYOUT_BLOCKED | Payment OS | P2 | CRITICAL | No | `banner.payout_blocked` | null | NAVIGATE | `{"type":"ROUTE","route":"wallet_graph"}` |
| EXIT_ACTIVE | Exit OS | P2 | CRITICAL | No | `banner.exit_active` | null | NAVIGATE | `{"type":"ROUTE","route":"exit_detail"}` |
| SLA_AT_RISK | Quality OS | P3 | WARNING | No | `banner.sla_at_risk` | null | OPEN_DETAIL | `{"type":"CHIP_DRILLDOWN","chip":"quality"}` |
| CAPABILITY_INTERVENTION | CI OS | P3 | WARNING | No | `banner.ci_active` | `banner.ci_active.subtitle` | NAVIGATE | `{"type":"ROUTE","route":"ci_detail/{intervention_id}"}` |
| CUSTODY_ATTENTION | Custody OS | P3 | WARNING | Yes | `banner.custody_attention` | null | OPEN_DETAIL | `{"type":"DETAIL_SHEET"}` |
| ACTIVE_OUTAGE_MAJOR | TAS (affected>10) | P3 | WARNING | No | `banner.active_outage` | null | OPEN_DETAIL | `{"task_ids":["uuid1","uuid2"]}` |
| ACTIVE_OUTAGE_MINOR | TAS (affected≤10) | P4 | WARNING | Yes | `banner.active_outage` | null | OPEN_DETAIL | `{"task_ids":["uuid1"]}` |
| OVERDUE_EXISTS | TAS | P4 | WARNING | Yes | `banner.overdue_tasks` | null | OPEN_DETAIL | `{"task_ids":["uuid1","uuid2","uuid3"]}` |
| HIGH_UNSEEN | TAS | P5 | INFO | Yes | `banner.unseen_updates` | null | OPEN_DETAIL | `{"task_ids":[...]}` |
| BATCH_LARGE | TAS | P5 | INFO | Yes | `banner.batch_attention` | null | OPEN_DETAIL | null |

3. **Check dismiss state** for each dismissible condition:
   - Look up `(csp_id, condition)` → `dismissed_at_value`
   - If `current_value ≤ dismissed_at_value` → suppress
   - If `current_value > dismissed_at_value` → re-surface

4. **Sort** remaining by priority (P1 first)

5. **Return** in response:

```json
{
  "banner": {
    "primary": {
      "condition": "CAPABILITY_INTERVENTION",
      "severity": "WARNING",
      "source": "CI_OS",
      "derived_from": "ci_os.ci_state = INTERVENTION_ACTIVE",
      "text_key": "banner.ci_active",
      "subtitle_key": "banner.ci_active.subtitle",
      "text_params": {},
      "tap_action": "NAVIGATE",
      "tap_target": {
        "type": "ROUTE",
        "route": "ci_detail/CI-2024-0042"
      },
      "dismissible": false,
      "priority": 3
    },
    "additional_count": 1,
    "all_banners": [
      { "...primary..." },
      {
        "condition": "OVERDUE_EXISTS",
        "severity": "WARNING",
        "source": "TAS",
        "derived_from": "queue_projection.threshold_state = OVERDUE",
        "text_key": "banner.overdue_tasks",
        "subtitle_key": null,
        "text_params": { "count": 3 },
        "tap_action": "OPEN_DETAIL",
        "tap_target": { "task_ids": ["uuid1", "uuid2", "uuid3"] },
        "dismissible": true,
        "priority": 4
      }
    ]
  }
}
```

### Label keys the frontend resolves (bundled in app — backend sends the key string)

| Key | Hindi | English |
|---|---|---|
| `banner.offline` | ऑफ़लाइन — पिछला डेटा दिख रहा है | Offline — showing last data |
| `banner.payout_blocked` | पेआउट रोका गया — सपोर्ट से संपर्क करें | Payout blocked — contact support |
| `banner.exit_active` | बाहर निकलने की प्रक्रिया चालू | Exit in progress |
| `banner.sla_at_risk` | सेवा गुणवत्ता समीक्षा में — काम कम हो सकता है | Service quality under review — work may reduce |
| `banner.ci_active` | सुधार कार्यक्रम चालू — Wiom मदद करेगा | Recovery program active — Wiom will help |
| `banner.ci_active.subtitle` | नया काम अभी थोड़ा कम मिलेगा | New work will be slightly reduced |
| `banner.custody_attention` | डिवाइस पर ध्यान दें | Device needs attention |
| `banner.overdue_tasks` | {count} काम समय से बाहर | {count} tasks overdue |
| `banner.active_outage` | {zone} में रुकावट — {count} कनेक्शन प्रभावित | {zone} outage — {count} affected |
| `banner.unseen_updates` | {count} अनदेखे अपडेट | {count} unseen updates |
| `banner.batch_attention` | {count} काम ध्यान माँगते हैं | {count} items need attention |
| `banner.moreCount` | और {n} सूचना | {n} more |

`text_params` map keys (`count`, `zone`, `n`) must match the `{placeholder}` in the label. Frontend calls `WiomLabels.format(key, params)`.

### Banner dismiss endpoint (NEW)

```
POST /home/{csp_id}/banner/dismiss
Content-Type: application/json

{
  "condition": "OVERDUE_EXISTS",
  "dismissed_value": 3
}

Response: 200 OK
```

Gateway stores: `(csp_id, condition, dismissed_at, dismissed_at_value)`. Used in step 3 of resolution.

### What frontend handles (backend does NOT build)

- `OFFLINE` / `STALE_DATA` / `PARTIAL_LOAD` — app-local connectivity detection
- Label resolution — app bundles all `*_labels_*.json` files and resolves `text_key` → Hindi/English
- Severity → color mapping — app maps `WARNING`/`INFO`/`CRITICAL` to design tokens
- "+N more" sheet rendering — app reads `all_banners` list
- Chevron visibility — app shows `›` when `tap_action ≠ NONE`

---

## §3. CI Intervention — `ci_intervention` block + Detail Endpoint

### In Home feed response (raw data for cross-linking)

```json
{
  "ci_intervention": {
    "ci_state": "INTERVENTION_ACTIVE",
    "intervention_id": "CI-2024-0042",
    "ci_detail_deeplink": "/ci/detail/CI-2024-0042"
  }
}
```

When `ci_state` is terminal or absent → `ci_intervention` must be `null`. App checks `ci_intervention != null` to show CI link blocks in quality/earnings drilldowns.

### CI Detail Endpoint (NEW)

```
GET /ci/detail/{intervention_id}
```

**Response — all display strings are `[SERVER-COMPOSED]` Hindi:**

```json
{
  "intervention_id": "CI-2024-0042",
  "ci_state": "INTERVENTION_ACTIVE",
  "intervention_start_date": "2026-04-01",
  "trigger_reason_display": "काम की quality गिरी",
  "routing_taper_display": "नया काम अभी कम मिलेगा",
  "intervention_types": [
    {
      "type": "TECHNICAL_TRAINING",
      "display": "टेक्निकल ट्रेनिंग",
      "status": "assigned"
    },
    {
      "type": "DIAGNOSTIC_HELP",
      "display": "डायग्नोस्टिक सहायता",
      "status": "assigned"
    }
  ],
  "financial_support": {
    "eligible": true,
    "per_recharge_amount": 7,
    "total_disbursed": 1200,
    "cap": 2400
  },
  "csp_action_items": [
    "Service Stability ठीक रखो",
    "Service Resolution पर ध्यान दो",
    "आने वाले दिनों में यही ठीक रखना है"
  ],
  "recovery_outcome_display": "लगातार अच्छा रहा → प्रोग्राम हटेगा",
  "failure_outcome_display": "फिर से खराब हुआ → बाहर निकलने की सिफ़ारिश",
  "is_relapse": false,
  "relapse_display": null
}
```

**Critical rule:** No enums, parameter IDs, cycle counts, or routing percentages exposed. Every value is a pre-composed display string. See CI Note §6 for what NOT to send.

#### Derivation chain for CI detail fields

Every field comes from existing OS data. The Gateway reads and composes display strings:

```
CI Detail Field                    ← Source (already exists)
─────────────────────────────────────────────────────────────
intervention_id                    ← CI OS: assigned at INTERVENTION_ACTIVE entry
ci_state                           ← CI OS: current state (INTERVENTION_ACTIVE)
intervention_start_date [COMPOSE]  ← CI OS: intervention entry timestamp → format as "1 अप्रैल"
trigger_reason_display [COMPOSE]   ← CI OS: trigger_reason enum (e.g. SERVICE_RESOLUTION_PATTERN)
                                     → map to Hindi: "काम की quality गिरी"
routing_taper_display [COMPOSE]    ← CI OS: routing_exposure_cap_ratio (P102)
                                     → "नया काम अभी कम मिलेगा" (never show the %)
intervention_types[].display       ← CI OS §7.3: intervention_types[] assigned from trigger_reason
  [COMPOSE]                          → map enum to Hindi display labels:
                                       TECHNICAL_TRAINING → "टेक्निकल ट्रेनिंग"
                                       DIAGNOSTIC_HELP → "डायग्नोस्टिक सहायता"
                                       INFRASTRUCTURE_SUPPORT → "इंफ़्रा सहायता"
                                       SUPERVISED_RECOVERY → "सुपरवाइज़्ड रिकवरी"
financial_support.eligible         ← CI OS: financial_support_amount > 0
financial_support.per_recharge     ← P103 × bonus_rate_per_recharge (see earnings derivation below)
financial_support.total_disbursed  ← Compensation OS: sum of CI disbursements this cycle
financial_support.cap              ← P104 × compliant_bonus_ceiling (CI OS + Compensation OS)
csp_action_items [COMPOSE]         ← CI OS: trigger_reason → Gateway maps to Hindi action strings
                                     These are NOT in the OS — Gateway composes them:
                                       SERVICE_RESOLUTION_PATTERN → [
                                         "Service Stability ठीक रखो",
                                         "Service Resolution पर ध्यान दो",
                                         "आने वाले दिनों में यही ठीक रखना है"
                                       ]
                                       INSTALLATION_DEFECT_PATTERN → [
                                         "Installation quality ठीक रखो",
                                         "OTP completion rate बढ़ाओ"
                                       ]
recovery_outcome_display [COMPOSE] ← Static Hindi string: "लगातार अच्छा रहा → प्रोग्राम हटेगा"
failure_outcome_display [COMPOSE]  ← Static Hindi string: "फिर से खराब हुआ → बाहर निकलने की सिफ़ारिश"
is_relapse                         ← CI OS: checked at INTERVENTION_ACTIVE entry against P108 window
relapse_display [COMPOSE]          ← If is_relapse: "दोबारा शुरू" else null
```

**No OS changes needed.** All source data exists in CI OS + Compensation OS. The Gateway reads existing state/parameters and composes `[SERVER-COMPOSED]` Hindi display strings. The `[COMPOSE]` label marks fields where the Gateway must generate the string (not pass through an OS value).

**`csp_action_items` is the only field with no OS source.** The action items are a Gateway-level mapping from `trigger_reason` enum → Hindi strings. These should be maintained as a configuration table in the Gateway, not in the OS.

When `financial_support.eligible = false` → omit or send `null` for `financial_support`. App hides the block.

### CI in Earnings endpoint

The assurance earnings response must include these fields when CI is active:

```json
{
  "ci_support_active": true,
  "ci_support_per_recharge_display": "₹7 प्रति recharge",
  "ci_support_total_display": "₹1,200",
  "ci_support_cap_display": "₹2,400"
}
```

All `[SERVER-COMPOSED]` strings. Frontend renders them in a collapsible block inside the earnings drilldown. Cross-link to CI detail is driven by `ci_intervention` in the home feed (§3), not by earnings data.

#### Derivation chain for CI support fields

CI support is per-recharge, not a lump sum. The rate is a ratio of the existing bonus rate:

```
INPUTS (all exist today — no new parameters):
├── bonus_rate_per_recharge     ← Compensation OS (e.g. ₹33 for GOOD quality tier)
├── P103 (support_ratio)        ← CI OS parameter (e.g. 0.21)
├── P104 (hard_cap_ratio)       ← CI OS parameter (e.g. 0.42)
├── compliant_bonus_ceiling     ← Compensation OS: stock_count × base_rate + max_excellence_bonus
└── recharge_count_this_cycle   ← Compensation OS (already tracked for bonus calc)

COMPUTE:
├── support_per_recharge = P103 × bonus_rate_per_recharge
│   Example: 0.21 × ₹33 = ₹7 per recharge
│
├── total_disbursed = sum of all CI support credits this cycle
│   Example: 170 recharges × ₹7 = ₹1,190
│   (Each recharge event during INTERVENTION_ACTIVE triggers a CI_SUPPORT_DISBURSEMENT_APPROVED
│    with support_amount = support_per_recharge, until cap is hit)
│
└── cap = P104 × compliant_bonus_ceiling
    Example: 0.42 × ₹5,714 = ₹2,400
    (Disbursement stops when total_disbursed >= cap)

FORMAT for frontend:
├── ci_support_per_recharge_display = "₹" + support_per_recharge + " प्रति recharge"
├── ci_support_total_display = "₹" + format_indian(total_disbursed)
└── ci_support_cap_display = "₹" + format_indian(cap)
```

**Key:** The per-recharge amount is NOT a new parameter. It's `P103 × bonus_rate_per_recharge` — both values already exist in Compensation OS and CI OS respectively. The Gateway reads them and multiplies.

**Disbursement trigger:** Each recharge event during `ci_state = INTERVENTION_ACTIVE`. Compensation OS already processes recharge events for bonus calculation. The same event triggers CI support disbursement (checked against cap before crediting).

**No OS amendment needed.** All inputs are existing parameters and computed values. The Gateway composes the display strings.

### CI in Wallet Ledger

Each recharge during CI that generates support credit → send as a ledger entry:

```json
{
  "entry_type": "INTERVENTION_CREDIT",
  "amount_display": "+₹7",
  "amount_paise": 700,
  "direction": "credit",
  "reason_label_key": "ledger.type.INTERVENTION_CREDIT",
  "reference_display": "Ramesh · B-12 Shiv Colony",
  "occurred_at_display": "आज, 2:30 PM"
}
```

Frontend renders with subtle blue tint background. Label key `ledger.type.INTERVENTION_CREDIT` resolves to "सहायता · कैपेबिलिटी प्रोग्राम".

---

## §4. Executor Assignment

### Fetch executor roster

```
GET /home/executors?skill={INSTALL|RESTORE|NETBOX_PICKUP}
```

Response:
```json
[
  { "id": "self", "name": "अन्नू", "is_self": true, "name_en": "Annu" },
  { "id": "tech1", "name": "राजेश", "is_self": false, "name_en": "Rajesh" },
  { "id": "tech2", "name": "सुनील", "is_self": false, "name_en": "Sunil" }
]
```

**Backend must support `skill=INSTALL`, `skill=RESTORE`, and `skill=NETBOX_PICKUP`.** Same roster shape for all three.

### Assign executor

```
POST /tasks/{task_id}/assign
Content-Type: application/json

{
  "executor_id": "tech1",
  "is_self": false
}

Response: 200 OK
```

Must work for task families: `INSTALL`, `RESTORE`, `NETBOX_PICKUP`.

---

## §5. Dual Slot Proposal (Changed)

```
POST /tasks/{task_id}/propose-slot
Content-Type: application/json

{
  "slot1_date": "2026-04-28",
  "slot1_start": "11:00",
  "slot1_end": "14:00",
  "slot2_date": "2026-04-29",
  "slot2_start": "14:00",
  "slot2_end": "18:00"
}
```

**Changed from release-02:** Was 3 fields (single slot). Now 6 fields (dual slot per Install Spec §4.1). Backend must accept both slots.

---

## §6. Wallet Ledger — New Entry Types

These `entry_type` values must be sent by backend when applicable:

| entry_type | Label key (frontend resolves) | Hindi | When sent |
|---|---|---|---|
| `INTERVENTION_CREDIT` | `ledger.type.INTERVENTION_CREDIT` | सहायता · कैपेबिलिटी प्रोग्राम | CI support credit per recharge |
| `DEPOSIT_TRANSFER` | `ledger.type.DEPOSIT_TRANSFER` | डिपॉज़िट ट्रांसफर | Deposit movement |
| `CORRECTION` | `ledger.type.CORRECTION` | सुधार | Manual adjustment |

Each ledger entry may also include:

| Wire name | Type | Example | Why |
|---|---|---|---|
| `status` | Enum | `"PROCESSING"` / `"SUCCESSFUL"` / `"FAILED"` | Processing state display (muted color for in-flight) |

---

## §7. What Backend Does NOT Need to Build

| Item | Why | Who handles |
|---|---|---|
| Offline/stale/partial_load banners | App-local connectivity detection | Frontend |
| Label resolution (Hindi/English) | App bundles `*_labels_*.json` files | Frontend |
| Banner severity → color mapping | Design token mapping | Frontend |
| Nbrec feed grouping (1 vs 2+ cards) | Presentation-layer partitioning | Frontend |
| Support screen content | Static labels, no API | Frontend |
| Settings profile data | Comes from `csp_name`/`role_label`/`csp_id` in home feed — no separate endpoint | Already in home feed |
| Drilldown section headings | Label keys bundled in app (e.g. `drilldown.location_question`, `scheduling_timeline`) | Frontend |

---

## §8. Endpoint Summary

| # | Method | Endpoint | Status | Spec |
|---|---|---|---|---|
| 1 | GET | `/home/feed` | Exists — needs new fields (banner expanded, ci_intervention, metadata, executor, commission_display, past_issues, state_changed_at, reason_code) | Banner Spec v1.1, CI Note §1 |
| 2 | POST | `/home/{csp_id}/banner/dismiss` | **NEW** | Banner Spec v1.1 §9 |
| 3 | GET | `/ci/detail/{intervention_id}` | **NEW** | CI Note §2 |
| 4 | GET | `/home/executors?skill={INSTALL\|RESTORE\|NETBOX_PICKUP}` | Exists for INSTALL — needs RESTORE + NETBOX_PICKUP skills | Nbrec/Restore delegation |
| 5 | POST | `/tasks/{task_id}/assign` | Exists — needs RESTORE + NETBOX_PICKUP family support | Nbrec/Restore delegation |
| 6 | POST | `/tasks/{task_id}/propose-slot` | Exists — changed from 3 to 6 fields (dual slot) | Install Spec §4.1 |


All other endpoints (nbrec acknowledge/submit-proof/report-unable, restore actions, install wizard, wallet ledger) are unchanged from release-02.

---

## §8a. Nbrec Delegation — New States

These `current_state` values are NEW for `task_family=NETBOX_PICKUP`. All other nbrec states and drilldown detail fields already exist in release-02.

| New state | When | UI surface |
|---|---|---|
| `DELEGATED_NOT_STARTED` | Assigned to team member, not started | Banner: "टीम मेम्बर को भेजा गया", no CTA |
| `DELEGATED_IN_PROGRESS` | Team member working | Same banner, no CTA, executor "बदलें" hidden |
| `DELEGATED_OVERDUE` | Deadline passed while delegated | Banner: "समय निकल गया", CTA: "टीम मेम्बर चुनें" (escape valve) |

Backend must transition nbrec tasks into these states after executor assignment (via existing `POST /tasks/{task_id}/assign`).

`RESOLVED` state must include `commission_display` field (documented in §1) for the banner: "रिकवरी पूरी हुई — ₹50 मिले".

---

## §8b. Banner Wire Shape Clarifications

The banner JSON wire shape has these additional fields beyond what §2 shows:

| Wire name | Type | Example | UI reads? | Notes |
|---|---|---|---|---|
| `condition` | String | `"CAPABILITY_INTERVENTION"` | Yes | Used to detect banner changes on refresh |
| `text_key` | String | `"banner.ci_active"` | Yes | Frontend resolves from bundled Hindi label JSON |
| `subtitle_key` | String? | `"banner.ci_active.subtitle"` | Yes | `null` = single-line banner |
| `text_params` | Map | `{"count": 3}` | Yes | Parameter interpolation for `{placeholder}` in label |
| `text_override` | String? | `null` | Yes | When non-null, renders verbatim — bypasses label resolution |
| `tap_action` | Enum | `"NAVIGATE"` | Yes | Controls tappability + chevron display |
| `tap_target` | Object? | `{"type":"ROUTE","route":"..."}` | Yes | Where tap navigates (route, chip, or task_ids) |
| `id` | String | `"BNR-001"` | No | Backend tracking only |
| `source` | String | `"CI_OS"` | No | Gateway audit trail — not rendered |
| `derived_from` | String | `"ci_os.ci_state=..."` | No | Gateway audit trail — not rendered |
| `priority` | Int | `3` | No | Gateway uses for resolution — frontend renders whatever Gateway picks |

**`text_params` examples by condition:**

| Condition | `text_params` | Label template |
|---|---|---|
| OVERDUE_EXISTS | `{"count": 3}` | `{count} काम समय से बाहर` |
| ACTIVE_OUTAGE_MAJOR/MINOR | `{"zone": "Sector 7", "count": 12}` | `{zone} में रुकावट — {count} कनेक्शन प्रभावित` |
| HIGH_UNSEEN | `{"count": 5}` | `{count} अनदेखे अपडेट` |
| BATCH_LARGE | `{"count": 15}` | `{count} काम ध्यान माँगते हैं` |

### CI `intervention_start_date` — must be `[SERVER-COMPOSED]` display string

The CI detail endpoint field `intervention_start_date` must be a **Hindi display string** (e.g. `"1 अप्रैल"`), not a raw ISO date (`"2026-04-01"`). Frontend renders it directly: `"शुरू: 1 अप्रैल"`. No date parsing on the client.

---

## §8c. Label Keys — Complete List for New Features

All label keys the frontend resolves from bundled JSON. Backend doesn't resolve these — but needs this list for localization tracking and to know which `text_key` values to send in banner payloads.

### Banner labels (sent as `text_key` / `subtitle_key` in banner payload)

| Key | Hindi |
|---|---|
| `banner.offline` | ऑफ़लाइन — पिछला डेटा दिख रहा है |
| `banner.payout_blocked` | पेआउट रोका गया — सपोर्ट से संपर्क करें |
| `banner.exit_active` | बाहर निकलने की प्रक्रिया चालू |
| `banner.sla_at_risk` | सेवा गुणवत्ता समीक्षा में — काम कम हो सकता है |
| `banner.ci_active` | सुधार कार्यक्रम चालू — Wiom मदद करेगा |
| `banner.ci_active.subtitle` | नया काम अभी थोड़ा कम मिलेगा |
| `banner.custody_attention` | डिवाइस पर ध्यान दें |
| `banner.overdue_tasks` | {count} काम समय से बाहर |
| `banner.active_outage` | {zone} में रुकावट — {count} कनेक्शन प्रभावित |
| `banner.unseen_updates` | {count} अनदेखे अपडेट |
| `banner.batch_attention` | {count} काम ध्यान माँगते हैं |
| `banner.moreCount` | और {n} सूचना |
| `banner.all_banners_title` | सभी सूचनाएं |

### Nbrec delegation labels (frontend-resolved, not sent by backend)

| Key | Hindi |
|---|---|
| `nbrec.banner.delegated.title` | टीम मेम्बर को भेजा गया |
| `nbrec.banner.delegated.subtitle` | {name} इस पर काम कर रहे हैं |
| `nbrec.banner.delegated_overdue.title` | समय निकल गया |
| `nbrec.banner.resolved.title` | रिकवरी पूरी हुई |
| `nbrec.banner.resolved.title_with_amount` | रिकवरी पूरी हुई — {amount} मिले |
| `nbrec.cta.assign_team` | टीम मेम्बर चुनें |
| `nbrec.toast.assign_failed` | असाइन नहीं हो सका, दोबारा कोशिश करें |
| `nbrec.group.title` | {count} पिकअप |
| `nbrec.group.subtitle` | जल्दी वाला: {deadline} तक |

### CI detail labels (frontend-resolved)

| Key | Hindi |
|---|---|
| `ci.screen.title` | सुधार कार्यक्रम |
| `ci.zone.state` | स्थिति |
| `ci.zone.support` | Wiom की मदद |
| `ci.zone.actions` | आपको क्या करना है |
| `ci.zone.outcomes` | आगे क्या होगा |
| `ci.started` | शुरू |
| `ci.reason` | वजह |
| `ci.support.per_recharge` | सहायता |
| `ci.support.total` | अब तक |
| `ci.support.cap` | सीमा |
| `ci.support.call_link` | Wiom सपोर्ट से बात करें → |
| `ci.quality.link` | सुधार कार्यक्रम चालू |
| `ci.quality.link_cta` | देखें → |
| `ci.earnings.block_title` | सुधार सहायता |
| `ci.earnings.program_note` | सुधार कार्यक्रम के तहत अतिरिक्त सहायता |
| `ci.earnings.detail_link` | सुधार कार्यक्रम देखें → |

### Wallet ledger entry type labels (frontend-resolved from `reason_label_key`)

| Key | Hindi |
|---|---|
| `ledger.type.INTERVENTION_CREDIT` | सहायता · कैपेबिलिटी प्रोग्राम |
| `ledger.type.DEPOSIT_TRANSFER` | डिपॉज़िट ट्रांसफर |
| `ledger.type.CORRECTION` | सुधार |

---

*This document is the single source of truth for backend contract requirements.*
*Frontend app renders what backend sends. Zero business logic. Zero computation.*
*Every display string marked [SERVER-COMPOSED] must be generated by backend in Hindi.*
*Every label key is resolved by frontend from bundled JSON — backend sends the key string.*
