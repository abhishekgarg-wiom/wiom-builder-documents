DRAFT — NOT LOCKED

# Slot → key map

One row per original Hierarchy slot, including decorative no-text exception. Full slot prefix is `install-execution-wizard-rating.`. All key variants are registry members; state conditions are SC §4.

| Slot-id | SC/VS label key(s) |
|---|---|
| `install-execution-wizard-rating.close` | `install.rating.close` |
| `install-execution-wizard-rating.help` | `install.rating.help` |
| `install-execution-wizard-rating.headline` | `install.rating.headline` |
| `install-execution-wizard-rating.scale` | `install.rating.scale` |
| `install-execution-wizard-rating.benefit` | `install.rating.benefit.default`, `install.rating.benefit.loading`, `install.rating.benefit.empty`, `install.rating.benefit.receipt-pending`, `install.rating.benefit.unknown`, `install.rating.benefit.offline`, `install.rating.benefit.stale`, `install.rating.benefit.unavailable`, `install.rating.benefit.error`, `install.rating.benefit.blocked`, `install.rating.benefit.partial`, `install.rating.benefit.success` |
| `install-execution-wizard-rating.rating` | `install.rating.rating.accessibility` |
| `install-execution-wizard-rating.result` | `install.rating.result.loading.submit`, `install.rating.result.loading.lookup`, `install.rating.result.empty`, `install.rating.result.receipt-pending`, `install.rating.result.unknown`, `install.rating.result.offline.not-sent`, `install.rating.result.offline.uncertain`, `install.rating.result.stale`, `install.rating.result.unavailable`, `install.rating.result.error.correctable`, `install.rating.result.error.terminal`, `install.rating.result.blocked.permission`, `install.rating.result.blocked.reassigned`, `install.rating.result.blocked.cancelled`, `install.rating.result.blocked.prerequisite`, `install.rating.result.blocked.unsupported`, `install.rating.result.partial`, `install.rating.result.success`, `install.rating.result.blocked.storage-read`, `install.rating.result.blocked.storage-write`, `install.rating.result.not-sent` |
| `install-execution-wizard-rating.remaining` | `install.rating.remaining.on-site` |
| `install-execution-wizard-rating.primary` | `install.rating.action.submit`, `install.rating.action.check`, `install.rating.action.refresh`, `install.rating.action.correct`, `install.rating.action.safe-replay`, `install.rating.action.required-step`, `install.rating.action.recovery`, `install.rating.action.work` |
| `install-execution-wizard-rating.exit-warning` | None: existing decorative icon; no copy |
| `install-execution-wizard-rating.exit-heading` | `install.rating.exit.heading` |
| `install-execution-wizard-rating.exit-body` | `install.rating.exit.body` |
| `install-execution-wizard-rating.exit-stay` | `install.rating.exit.stay` |
| `install-execution-wizard-rating.exit-confirm` | `install.rating.exit.confirm` |

Scoped revision 2: coordinator-authorized external-review repair, no lock. Three added result keys preserve the existing slot. Confirmed rating with degraded freshness composes existing `install.rating.result.success` and `install.rating.result.stale` or `install.rating.result.unavailable` as two keyed text parts in that same flat result slot; no timestamp or container added. See SC_DRAFT scoped repair note. Prior map preserved as SLOT_KEY_MAP.v1.md.
