# Interface reading follow-up: netbox-recovery, csp-app-7

This batch's candidates (`inventory/parts/netbox-recovery-csp-app-7.md`) are four CSP-app label
files, not screens. Per the orchestrator's follow-up note at the end of the reader prompt, this
read's job is different from the other `csp-app-N` batches: for every message-label key that the
sibling rows in `csp-app-1.md` … `csp-app-5.md` cite, give the English text and the label file's
`path:line`, as one table per sibling row, titled with that row's heading. No `csp-app-6.md` exists
under `_maintainer/interfaces/`, so only five sibling files were read. Sibling files were read only
to extract cited keys and were not edited.

Label files opened to resolve keys: this batch's own candidates —
`app/src/main/assets/netbox_recovery_labels_hi_en.json`, `pickup_labels_v1.0_hi_en.json`,
`netbox_labels_v1.2_hi_en.json` — plus, for keys the siblings themselves flagged as "not opened in
this pass" or "label-file path:line not opened," the other label files those keys actually live in:
`home_labels_hi_en.json`, `wallet_labels_v1.2_hi_en.json`, `custody_labels_hi_en.json`,
`assurance_strip_labels_v1.0_hi_en.json`, `restore_labels_v1.0_hi_en.json`,
`install_labels_v1.4_hi_en.json` (all under the same `app/src/main/assets/` directory in the
read-only snapshot). `WiomLabels.init` merges every `*_hi_en.json` file it finds into one flat
key→value map (`core/common/.../labels/WiomLabels.kt:43-62`), so a key's home file is not
load-bearing for which screen can use it — this is also why a handful of keys below turn out to be
declared, with different English text, in more than one file (flagged at the end).

## Not this workflow

- All four of this batch's own candidates (`netbox_recovery_labels_hi_en.json`,
  `pickup_labels_v1.0_hi_en.json`, `netbox_labels_v1.2_hi_en.json`, and the home/wallet label files)
  are label-resource JSON, not a screen, dialog, sheet or tab. None owns a screen of its own, so none
  gets an "Interface:" row — the whole of this file's substantive work is the key-resolution tables
  below, per the follow-up note.

## csp-app-1.md

### Interface: CSP app — Connections drilldown (closing-connection pickup row)

| Key | English text | path:line |
|---|---|---|
| `chip.connections.label` | Connections | `app/src/main/assets/home_labels_hi_en.json:598` |
| `connections.subtitle.status.pending_deactivation` | Closing down — their net-box needs to be picked up. | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:22` |
| `connections.pickup_pending` | Net-box pickup | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:6` |
| `empty.no_connections` | No connections yet | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:98` |
| `connections.summary.total` | Your total connections {count} | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:1186` |

- **Ends as:** action: CSP app: open the Connections list

### Interface: CSP app — NetBox batch return ("Surface 4 — Batch Selection")

| Key | English text | path:line |
|---|---|---|
| `return.batch.selectTitle` | Select to return | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:322` |
| `return.batch.minRequired` | Select at least 3 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1002` |
| `device.action.batchReturn` | Return selected NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:330` |
| `device.batch.selected` | {n} selected | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:334` |
| `device.carryFee.daily` | ₹{rate}/day | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:78` |
| `return.batch.confirm.subtitle` | Return these {n} Net Boxes to Wiom? | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:994` |
| `return.batch.success.detail` | Pickup will be completed in 3 days | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:998` |
| `return.success.done` | OK | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:290` |
| `return.action.send` | Return to Wiom | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:990` |
| `return.batch.sectionSent` | Sent | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1006` |
| `return.batch.sectionFailed` | Not sent | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1010` |
| `return.batch.partial.stats` | {success} sent · {failed} failed | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1014` |
| `return.batch.partial.toastRetry` | {failed} failed | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1018` |
| `return.retry` | Retry | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:286` |
| `return.result.failure` | Return failed | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:302` |
| `return.result.success` | Request sent to Wiom | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:298` |
| `return.batch.success` | {n} returns started | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:310` |
| `return.batch.partialSuccess` | {n} returns started | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:314` |
| `return.batch.error` | *(not found in any label file read)* | — |

- **Ends as:** not design-level: no live entry: the Netbox home's batch-return button is commented out, the older home screen has no caller, and TAS never sends the task family whose group card opens it; a single return is CSP app: return this Netbox

### Interface: CSP app — Report device condition ("Surface 5 — Condition Report")

| Key | English text | path:line |
|---|---|---|
| `device.action.reportCondition` | Report condition | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:174` |
| `device.action.markLost` | Mark as Lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:178` |
| `condition.title` | Report condition | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:338` |
| `condition.damaged` | Damaged | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:342` |
| `condition.lost` | Lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:346` |
| `condition.confirm.template` | {device} marked {condition} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:350` |
| `device.action.confirm` | Confirm | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:694` |
| `condition.result.success` | Report submitted | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:354` |
| `condition.error` | *(not found in any label file read)* | — |

- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — Confirm Device Custody: scan

| Key | English text | path:line |
|---|---|---|
| `custody.scanner.hint` | Place the device ID inside the scanner frame | `app/src/main/assets/custody_labels_hi_en.json:10` |
| `custody.scanner.resolving` | Checking device ID | `app/src/main/assets/custody_labels_hi_en.json:18` |
| `custody.scanError.title` | Couldn't read the device | `app/src/main/assets/custody_labels_hi_en.json:22` |
| `custody.exhausted.scanNote` | Scan failed all {max} times — talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:42` |
| `custody.exhausted.supportCta` | Talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:46` |
| `custody.scanner.startCta` | Start scan | `app/src/main/assets/custody_labels_hi_en.json:14` |
| `custody.error.generic` | Something went wrong, please try again | `app/src/main/assets/custody_labels_hi_en.json:174` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: confirm sheet

| Key | English text | path:line |
|---|---|---|
| `custody.confirm.title.endService` | The customer's connection will be closed. | `app/src/main/assets/custody_labels_hi_en.json:234` |
| `custody.confirm.title.closePickup` | The pickup will be completed. | `app/src/main/assets/custody_labels_hi_en.json:238` |
| `custody.confirm.title` | Is this device really with you? | `app/src/main/assets/custody_labels_hi_en.json:50` |
| `custody.confirm.noteLabel` | Where did you find it? | `app/src/main/assets/custody_labels_hi_en.json:54` |
| `custody.confirm.notePlaceholder` | e.g. found in the shop store room | `app/src/main/assets/custody_labels_hi_en.json:58` |
| `custody.confirm.noteError` | Please tell us where you found it | `app/src/main/assets/custody_labels_hi_en.json:62` |
| `custody.confirm.cancelCta` | Go back | `app/src/main/assets/custody_labels_hi_en.json:66` |
| `custody.confirm.confirmCta` | Yes, confirm | `app/src/main/assets/custody_labels_hi_en.json:70` |
| `custody.consequence.default` | Confirming returns this NetBox to your stock. | `app/src/main/assets/custody_labels_hi_en.json:78` |
| `custody.reversal.default` | Penalty reversal | `app/src/main/assets/custody_labels_hi_en.json:86` |
| `custody.bonus.default` | Recovery bonus | `app/src/main/assets/custody_labels_hi_en.json:110` |
| `custody.error.generic` | Something went wrong, please try again | `app/src/main/assets/custody_labels_hi_en.json:174` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: success

| Key | English text | path:line |
|---|---|---|
| `custody.success.body` | You can now use this device on a connection | `app/src/main/assets/custody_labels_hi_en.json:126` |
| `custody.success.verifyNote` | Wiom will verify {id} and return the deducted amount if it checks out | `app/src/main/assets/custody_labels_hi_en.json:130` |
| `custody.success.deviceLine` | {id} is {state} in your inventory | `app/src/main/assets/custody_labels_hi_en.json:134` |
| `custody.success.cta` | OK | `app/src/main/assets/custody_labels_hi_en.json:146` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: blocked (cross-CSP device)

| Key | English text | path:line |
|---|---|---|
| `custody.blocked.title` | This NetBox is not yours | `app/src/main/assets/custody_labels_hi_en.json:150` |
| `custody.blocked.body` | This NetBox belongs to another CSP. Set it aside and talk to Wiom support. | `app/src/main/assets/custody_labels_hi_en.json:154` |
| `custody.blocked.supportCta` | Talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:158` |
| `custody.blocked.deviceLabel` | Device ID | `app/src/main/assets/custody_labels_hi_en.json:162` |
| `custody.blocked.referenceLabel` | Support reference | `app/src/main/assets/custody_labels_hi_en.json:166` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — "गुम हुए नेटबॉक्स" (Missing/Lost NetBoxes) cohort list

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.lost.title` | Missing netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2678` |
| `netbox.cohort.error.title` | Could not load this list | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3150` |
| `netbox.cohort.error.subtitle` | Please try again in a moment | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3154` |
| `netbox.missing.empty.aboutToMark.title` | No netbox is about to be marked lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:774` |
| `netbox.missing.empty.aboutToMark.subtitle` | No money is about to be deducted from any netbox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:778` |
| `netbox.missing.empty.lost.title` | No netbox is lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:782` |
| `netbox.missing.empty.lost.subtitle` | No money has been deducted from any netbox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:786` |
| `netbox.missing.row.upcoming` | {amt} upcoming | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:766` |
| `netbox.missing.row.charged` | {amt} charged so far | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:770` |
| `device.carryFee.detailBack` | Back | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:738` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — "नेटबॉक्स पिकअप" (NetBox Pickup) cohort list

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.pickup.title` | Netbox pickup | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2686` |
| `netbox.cohort.error.title` | Could not load this list | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3150` |
| `netbox.cohort.error.subtitle` | Please try again in a moment | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3154` |
| `netbox.missing.row.upcoming` | {amt} upcoming | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:766` |
| `netbox.missing.row.charged` | {amt} charged so far | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:770` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — NBREC pickup group list ("{n} पिकअप")

| Key | English text | path:line |
|---|---|---|
| `nbrec.group.title` | {count} pickups | `app/src/main/assets/netbox_recovery_labels_hi_en.json:422` |
| `nbrec.search.hint` | Search NetBox ID | `app/src/main/assets/netbox_recovery_labels_hi_en.json:426` |
| `nbrec.search.empty` | No pickups found | `app/src/main/assets/netbox_recovery_labels_hi_en.json:430` |
| `batch.netbox_pickup.title` | {n} pickups pending | `app/src/main/assets/home_labels_hi_en.json:802` |
| `batch.nbrec.unassigned_today` | Assign {count} pickups today | `app/src/main/assets/home_labels_hi_en.json:1862` |

- **Ends as:** action: CSP app: open the pickup list

### Interface: CSP app — NetBox pickup / return task drilldown (live)

| Key | English text | path:line |
|---|---|---|
| `drilldown.title.netbox_pickup` | Net Box Recovery | `app/src/main/assets/netbox_recovery_labels_hi_en.json:374` |
| `drilldown.title.netbox_pickup` | Net Box Pickup | `app/src/main/assets/home_labels_hi_en.json:290` |
| `drilldown.title.netbox` | Net Box Pickup | `app/src/main/assets/home_labels_hi_en.json:286` |
| `action.nbrec.acknowledge` | Acknowledge pickup | `app/src/main/assets/netbox_recovery_labels_hi_en.json:118` |
| `nbrec.banner.pending_pickup.title` | Device pickup pending | `app/src/main/assets/netbox_recovery_labels_hi_en.json:2` |
| `nbrec.banner.pending_pickup.subtitle` | Start the pickup on time | `app/src/main/assets/netbox_recovery_labels_hi_en.json:6` |
| `nbrec.banner.dns_self.title` | Pickup pending | `app/src/main/assets/netbox_recovery_labels_hi_en.json:10` |
| `nbrec.banner.dns_self.subtitle` | Start recovering the device | `app/src/main/assets/netbox_recovery_labels_hi_en.json:14` |
| `nbrec.banner.delegated.title` | Assigned to team | `app/src/main/assets/netbox_recovery_labels_hi_en.json:378` |
| `nbrec.banner.delegated.subtitle` | {name} is working on this pickup | `app/src/main/assets/netbox_recovery_labels_hi_en.json:382` |
| `nbrec.banner.delegated_overdue.title` | Overdue | `app/src/main/assets/netbox_recovery_labels_hi_en.json:386` |
| `nbrec.banner.delegated_overdue.subtitle` | Recover the device as soon as possible | `app/src/main/assets/netbox_recovery_labels_hi_en.json:390` |
| `nbrec.banner.final.title` | Photo verification failed | `app/src/main/assets/netbox_recovery_labels_hi_en.json:34` |
| `nbrec.drilldown.retry_reason_prefix` | Reason: | `app/src/main/assets/netbox_recovery_labels_hi_en.json:138` |
| `nbrec.banner.reason_unavailable` | Reason unavailable — contact Wiom support | `app/src/main/assets/netbox_recovery_labels_hi_en.json:42` |
| `nbrec.banner.retry.title` | Photo rejected | `app/src/main/assets/netbox_recovery_labels_hi_en.json:26` |
| `nbrec.banner.in_progress.title` | You assigned yourself | `app/src/main/assets/netbox_recovery_labels_hi_en.json:18` |
| `nbrec.banner.in_progress.subtitle` | Complete the work on time | `app/src/main/assets/netbox_recovery_labels_hi_en.json:22` |
| `nbrec.banner.delegated_in_progress_team.title` | Team member is working | `app/src/main/assets/netbox_recovery_labels_hi_en.json:534` |
| `nbrec.banner.delegated_in_progress_team.subtitle` | {name} is recovering the device | `app/src/main/assets/netbox_recovery_labels_hi_en.json:538` |
| `nbrec.banner.verified.title` | Device verified | `app/src/main/assets/netbox_recovery_labels_hi_en.json:526` |
| `nbrec.banner.verified.subtitle` | Team has completed verification | `app/src/main/assets/netbox_recovery_labels_hi_en.json:530` |
| `nbrec.banner.resolved.title` | Recovery complete | `app/src/main/assets/netbox_recovery_labels_hi_en.json:394` |
| `nbrec.banner.resolved.title_with_amount` | Recovery complete — {amount} earned | `app/src/main/assets/netbox_recovery_labels_hi_en.json:398` |
| `nbrec.banner.resolved.subtitle` | Device has been recovered | `app/src/main/assets/netbox_recovery_labels_hi_en.json:402` |
| `nbrec.banner.cancelled.title` | Pickup cancelled | `app/src/main/assets/netbox_recovery_labels_hi_en.json:542` |
| `nbrec.banner.cancelled.subtitle` | This task has been closed | `app/src/main/assets/netbox_recovery_labels_hi_en.json:546` |
| `nbrec.banner.unknown.title` | Unknown status | `app/src/main/assets/netbox_recovery_labels_hi_en.json:54` |
| `pickup.banner.subtitle` | Device needs to be picked up | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:6` |
| `action.nbrec.resubmit` | Resubmit photos | `app/src/main/assets/netbox_recovery_labels_hi_en.json:126` |
| `nbrec.cta.assign_team` | Choose team member | `app/src/main/assets/netbox_recovery_labels_hi_en.json:406` |
| `pickup.cta.startPickup` | Start pickup | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:18` |
| `pickup.legacy.ticket.confirmReturn` | Did you bring back the Net Box? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:490` |
| `pickup.confirm.yes` | Yes | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:38` |
| `nbrec.executor.title` | Who will do the NetBox pickup? | `app/src/main/assets/netbox_recovery_labels_hi_en.json:410` |
| `nbrec.toast.assign_failed` | Assignment failed, try again | `app/src/main/assets/netbox_recovery_labels_hi_en.json:418` |
| `nbrec.resolved.close_cta` | OK | `app/src/main/assets/netbox_recovery_labels_hi_en.json:582` |
| `nbrec.resolved.autoclose_note` | This ticket will close automatically in {hours} hours. | `app/src/main/assets/netbox_recovery_labels_hi_en.json:586` |

- **Ends as:** action: CSP app: open the pickup

### Interface: CSP app — Earnings drilldown: pickup-fee / carry-fee blocks

| Key | English text | path:line |
|---|---|---|
| `earnings.row.pickup` | Net-box pickup ({count}) | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:590` |
| `earnings.row.carryFee` | Carry fee | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:598` |
| `earnings.pickup.title` | Net-box pickup | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:506` |
| `earnings.pickup.detail` | {count} pickups × {rate} = {total} | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:510` |
| `earnings.pickup.howEarn` | You earn {rate} for every empty net-box you pick up for Wiom. | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:630` |
| `earnings.carryFee.title` | Carry fee | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:518` |
| `earnings.carryFee.loadMore` | Show more | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:642` |
| `earnings.carryFee.viewDetails` | View Carry Fee Details | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:214` |
| `earnings.carryFee.kabLagta.title` | When does carry fee apply? | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:634` |
| `earnings.carryFee.kabLagta.point1` | If you don't return the net-box to Wiom within 7 days of picking it up from the customer | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:646` |
| `earnings.carryFee.kabLagta.point2` | a carry fee of {rate} per box applies every day | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:650` |
| `earnings.carryFee.kabLagta.point3` | the carry fee stops as soon as you raise a return request | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:654` |
| `earnings.lastEntry.viewAll.pickup` | View pickup transactions | `app/src/main/assets/home_labels_hi_en.json:958` |

- **Ends as:** action: CSP app: check the wallet and dues

## csp-app-2.md

### Interface: CSP app — NetBox pickup: scan-failed help (step 1)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.help.scanFailTitle` | Scan didn't work? No worries | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:410` |
| `pickup.legacy.help.takePhotoForVerify` | Take a clear photo of the Net Box so we can verify the ID | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:414` |
| `pickup.legacy.help.instruction1` | Sticker ID on top of the Net Box must be clearly visible | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:418` |
| `pickup.legacy.help.instruction2` | The full Net Box should be in the photo | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:422` |
| `pickup.legacy.help.instruction3` | Photo should not be blurry or taken in the dark | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:426` |
| `pickup.legacy.help.takeClearPhoto` | Take a clear photo of the Net Box | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:430` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — NetBox pickup: sticker-ID help (step 2)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.help.photoSaved` | Net Box photo saved | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:434` |
| `pickup.legacy.help.stickerCloseup` | Now take a\nclose-up photo of the sticker ID | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:438` |
| `pickup.legacy.help.zoomSticker` | Zoom in on the sticker ID on the Net Box and take a clear photo | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:442` |
| `pickup.legacy.help.stickerCorrect` | Sticker ID number must be clearly visible | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:446` |
| `pickup.legacy.help.stickerIncorrect` | Sticker ID should not be blurry or cut | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:450` |
| `pickup.legacy.help.takeStickerPhoto` | Take a photo of the sticker ID | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:454` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — NetBox: deposit history (custody/SD ledger)

| Key | English text | path:line |
|---|---|---|
| `deposit.history.title` | Deposit history | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:686` |
| `deposit.empty.subtitle` | Will appear when NetBox is issued | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:110` |

- **Ends as:** action: CSP app: check the wallet and dues

### Interface: CSP app — NetBox: deposit transaction detail

| Key | English text | path:line |
|---|---|---|
| `deposit.txn.detail.title` | Transaction detail | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:694` |
| `deposit.txn.status.success` | Success | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:698` |
| `deposit.txn.status.pending` | Pending | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:702` |
| `deposit.txn.status.failed` | Failed | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:706` |
| `deposit.txn.note.success` | This transaction is complete. | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:710` |
| `deposit.txn.note.pending` | This transaction is processing. It will complete within 24 hours. | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:714` |
| `deposit.txn.note.failed` | This transaction failed. No money was deducted. | `app/src/main/assets/wallet_labels_v1.2_hi_en.json:718` |

- **Ends as:** action: CSP app: check the wallet and dues

### Interface: CSP app — NetBox device detail: depreciation-rate explainer (sheet)

| Key | English text | path:line |
|---|---|---|
| `device.depreciation.sheet.title` | Deduction based on netbox age | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3098` |
| `device.depreciation.sheet.body` | Whether you marked the netbox as lost yourself or Wiom did not receive it back — in both cases, the amount will be deducted based on the netbox age. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3102` |
| `device.depreciation.sheet.howMuch` | How much will be deducted? | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3106` |
| `device.depreciation.group` | {type} (MRP {mrp}) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3110` |
| `device.depreciation.col.age` | Age | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3114` |
| `device.depreciation.col.deduction` | Deduction | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3118` |
| `device.depreciation.band.0_1` | 0–1 year | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3122` |
| `device.depreciation.band.1_2` | 1–2 years | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3126` |
| `device.depreciation.band.2_3` | 2–3 years | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3130` |
| `device.depreciation.band.3plus` | 3+ years | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3134` |

- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — NetBox: raise a dispute (dispute form)

| Key | English text | path:line |
|---|---|---|
| `dispute.form.title` | Raise a dispute | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1970` |
| `dispute.form.targetTitle` | What you're disputing | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1974` |
| `dispute.form.targetExample` | NB-00891 · Not recovered from customer · ₹200 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1978` |
| `dispute.form.reasonTitle` | Why | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1982` |
| `dispute.form.reason1` | NetBox was recovered — wrong entry | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1986` |
| `dispute.form.reason2` | Wrong NetBox ID | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1990` |
| `dispute.form.reason3` | Wrong condition classification | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1994` |
| `dispute.form.reason4` | Other (describe) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1998` |
| `dispute.form.notice` | Dispute will be recorded. Excluded from settlement. Decision in 7 days. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2010` |
| `dispute.form.cta` | Submit dispute | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2014` |

- **Ends as:** not design-level: reachable only from the debug panel and from screens that are themselves reachable only from it; it sends nothing to any server and shows a fixed example charge

### Interface: CSP app — NetBox: dispute under review

| Key | English text | path:line |
|---|---|---|
| `dispute.pending.title` | Dispute · under review | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2018` |
| `dispute.pending.bannerTitle` | Under review | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2022` |
| `dispute.pending.deviceLabel` | NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2026` |
| `dispute.pending.amountLabel` | Due (held) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2030` |
| `dispute.pending.reasonValue` | NetBox was recovered | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2038` |
| `dispute.pending.filedValue` | 15 May 2026 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2046` |
| `dispute.pending.statement` | Will not be included in settlement until review completes. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2050` |
| `dispute.pending.deadlineNote` | Decision in 7 days. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2054` |
| `dispute.pending.step1Time` | 15 May · 11:20 AM | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2066` |
| `dispute.pending.step2Time` | 15 May · 2:00 PM | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2074` |
| `dispute.pending.step3Title` | Decision · by 22 May at latest | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2078` |

- **Ends as:** not design-level: reached only after the debug-only dispute form; every value on it is fixed text

### Interface: CSP app — NetBox: risk-triggered escalation notice (F7 · W7)

| Key | English text | path:line |
|---|---|---|
| `escalation.title` | Notice | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1918` |
| `escalation.bannerTitle` | Capacity expansion paused | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1922` |
| `escalation.bannerSub` | Outstanding dues exceed the threshold | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1926` |
| `escalation.whatHappenedBody` | Over the last 30 days your outstanding dues hit ₹{n}, above the safety threshold. New NetBoxes can't be sent right now. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1934` |
| `escalation.row1` | All existing connections continue | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1942` |
| `escalation.row2` | Commission and payouts continue | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1946` |
| `escalation.row3` | New NetBox orders are paused | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1950` |
| `escalation.nextBody` | Top up within 15 days or run early settlement to clear dues. SD may be touched at settlement. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1958` |

- **Ends as:** not design-level: reachable only from the debug panel; its figures are fixed text

### Interface: CSP app — NetBox: missing netboxes (गुम हुए नेटबॉक्स cohort list)

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.lost.title` | Missing netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2678` |
| `netbox.cohort.error.title` | Could not load this list | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3150` |
| `netbox.cohort.error.subtitle` | Please try again in a moment | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3154` |

- **Ends as:** action: CSP app: open the Netbox tab

## csp-app-3.md

### Interface: CSP app — Netbox pickup, OTP screen

| Key | English text | path:line |
|---|---|---|
| `pickup.title` | Net Box Pickup | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:10` |
| `pickup.legacy.otp.shareInstruction` | Share this OTP and ask the customer to enter it in the app | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:390` |
| `pickup.legacy.otp.refundInfo` | Once OTP is verified, customer will get NetBox security refund information | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:394` |
| `pickup.legacy.otp.customerEntered` | Customer has entered the OTP | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:398` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Verification pending screen

| Key | English text | path:line |
|---|---|---|
| `pickup.verification.pendingInfo` | Net Box pickup completed | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:578` |
| `pickup.verification.close` | See other work | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:582` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Success screen (no-photo / mock path)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.success.title` | Net Box pickup\ncompleted | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:402` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Reward screen

| Key | English text | path:line |
|---|---|---|
| `pickup.reward.subtitle` | For successful pickup | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:566` |
| `pickup.reward.ok` | OK | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:570` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

## csp-app-4.md

### Interface: CSP app — NetBox Home (V2)

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.heroLabel` | Total NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2630` |
| `netbox.v2.seeAll` | See all NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2646` |
| `netbox.v2.sectionAttention` | Needs attention now | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2650` |
| `netbox.v2.carryFee.title` | Return netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2662` |
| `netbox.v2.carryFee.sub` | {rate}/day carry fee running on {n} netboxes \| About to start on {soon} netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2666` |
| `netbox.v2.carryFee.sub.activeOnly` | {rate}/day carry fee running on {n} netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2670` |
| `netbox.v2.carryFee.sub.pendingOnly` | Carry fee will be deducted on {soon} netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2674` |
| `netbox.v2.lost.title` | Missing netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2678` |
| `netbox.v2.lost.sub` | {amt} about to be deducted for {count} missing netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2682` |
| `netbox.v2.pickup.title` | Netbox pickup | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2686` |
| `netbox.v2.pickup.sub` | {amt} about to be deducted for {count} netbox pickups not done | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2690` |
| `netbox.v2.attention.badge.upcomingDeduction` | Upcoming Deduction | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3158` |
| `netbox.v2.agentVisit.overline` | In return | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3162` |
| `netbox.v2.agentVisit.strip` | Hand these {n} Netboxes to Wiom agent | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3166` |
| `menu.netbox` | Net Box | `app/src/main/assets/home_labels_hi_en.json:530` |
| `custody.scan.a11y` | Confirm custody | `app/src/main/assets/custody_labels_hi_en.json:2` |
| `return.retry` | Retry | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:286` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — Confirm Device Custody (scan step)

| Key | English text | path:line |
|---|---|---|
| `custody.scanner.hint` | Place the device ID inside the scanner frame | `app/src/main/assets/custody_labels_hi_en.json:10` |
| `custody.scanner.startCta` | Start scan | `app/src/main/assets/custody_labels_hi_en.json:14` |
| `custody.scanner.resolving` | Checking device ID | `app/src/main/assets/custody_labels_hi_en.json:18` |
| `custody.scanError.title` | Couldn't read the device | `app/src/main/assets/custody_labels_hi_en.json:22` |
| `custody.exhausted.scanNote` | Scan failed all {max} times — talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:42` |
| `custody.exhausted.supportCta` | Talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:46` |
| `custody.error.generic` | Something went wrong, please try again | `app/src/main/assets/custody_labels_hi_en.json:174` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody (confirm sheet / blocked / outcomes)

| Key | English text | path:line |
|---|---|---|
| `custody.device.confirmCustodyCta` | This NetBox is with me | `app/src/main/assets/custody_labels_hi_en.json:170` |
| `custody.error.noteRequired` | Please tell us where you found it | `app/src/main/assets/custody_labels_hi_en.json:178` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Device Detail (NetBox, recovery-relevant states)

| Key | English text | path:line |
|---|---|---|
| `device.action.markLost` | Mark as Lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:178` |
| `device.action.broughtBack` | I have collected this NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:182` |
| `device.action.foundIt` | I found it | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:186` |
| `device.action.returnNetbox` | Return Netbox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:190` |
| `detail.guidance.recoveryPending` | Return the NetBox on time and get {amount} instantly | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1182` |
| `detail.guidance.recoveryPending.consequence` | If not returned, {amount} will be deducted from the security deposit. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1186` |
| `detail.guidance.lost` | If the netbox is found, share its details with us. Once verified, your money will be refunded | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1246` |
| `detail.guidance.lost.settled` | The full recovery amount has been deducted. If you find the Netbox, return it to Wiom — the deducted amount will be refunded. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1250` |
| `detail.guidance.lost.pickupFailed` | Nothing for you to do now. If you bring this NetBox, you can scan it to get back the deducted Security Deposit. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1270` |
| `detail.lost.pickupFailed.footerNote` | If you find the NetBox, return it — the full deducted amount comes back. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1274` |
| `detail.guidance.lost.noWindow` | Recovery amount will be deducted from your wallet. If found, return the NetBox to Wiom to get the amount back. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1254` |
| `detail.lost.footerNote` | If you find the NetBox, return it — recovery stops and no money is deducted. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1258` |
| `device.markLost.row.deductionAmount` | ₹{amt} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3138` |
| `netbox.error.deviceLoadFailed` | NetBox details could not be loaded. Try again. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:978` |
| `netbox.error.retry` | Try again | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:982` |
| `overflow.cancelReturn` | Cancel Return | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3010` |
| `overflow.support` | Support | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1394` |
| `overflow.support` | Help | `app/src/main/assets/home_labels_hi_en.json:2` |
| `overflow.moreOptions` | More options | `app/src/main/assets/home_labels_hi_en.json:10` |
| `device.carryFee.detailBack` | Back | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:738` |

- **Ends as:** action: CSP app: open a Netbox's detail

### Interface: CSP app — NBREC OCR Device Scan (S11)

| Key | English text | path:line |
|---|---|---|
| `nbrec.ocr.scan.pillReady` | Ready to scan | `app/src/main/assets/netbox_recovery_labels_hi_en.json:522` |
| `nbrec.ocr.scan.pillScanning` | Scanning... | `app/src/main/assets/netbox_recovery_labels_hi_en.json:518` |
| `action.nbrec.ocr.startScan` | Start scan | `app/src/main/assets/netbox_recovery_labels_hi_en.json:446` |
| `nbrec.ocr.fail.title` | Scan didn't complete, try again | `app/src/main/assets/netbox_recovery_labels_hi_en.json:450` |
| `nbrec.ocr.fail.tip1` | NetBox ID barcode must be clearly visible | `app/src/main/assets/netbox_recovery_labels_hi_en.json:454` |
| `nbrec.ocr.fail.tip2` | Scan in good lighting | `app/src/main/assets/netbox_recovery_labels_hi_en.json:458` |
| `action.nbrec.ocr.scanAgain` | Scan again | `app/src/main/assets/netbox_recovery_labels_hi_en.json:462` |
| `action.nbrec.ocr.needMoreHelp` | Upload NetBox photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:466` |
| `nbrec.ocr.toast.authError` | Not authorized — try again | `app/src/main/assets/netbox_recovery_labels_hi_en.json:602` |

- **Ends as:** action: CSP app: scan the Netbox

### Interface: CSP app — NBREC Manual-Photo Primer (S12)

| Key | English text | path:line |
|---|---|---|
| `nbrec.ocr.primer.title` | How to take the NetBox photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:486` |
| `nbrec.ocr.primer.goodTipCaption` | ID clear and fully visible | `app/src/main/assets/netbox_recovery_labels_hi_en.json:490` |
| `nbrec.ocr.primer.badTipCaption` | Blurry or cropped ID | `app/src/main/assets/netbox_recovery_labels_hi_en.json:494` |
| `action.nbrec.ocr.takePhoto` | Take photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:498` |

- **Ends as:** action: CSP app: send photos

### Interface: CSP app — NBREC Photo Capture (S06 front / S07 back)

| Key | English text | path:line |
|---|---|---|
| `nbrec.camera.front.title` | Front photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:286` |
| `nbrec.camera.back.title` | Back photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:294` |
| `nbrec.camera.front.hint` | Tip: Show the front label of the device | `app/src/main/assets/netbox_recovery_labels_hi_en.json:290` |
| `nbrec.camera.back.hint` | Tip: Show the back of the device | `app/src/main/assets/netbox_recovery_labels_hi_en.json:298` |
| `nbrec.camera.permission_required` | Camera permission required | `app/src/main/assets/netbox_recovery_labels_hi_en.json:306` |
| `nbrec.camera.close_confirm.title` | Close this screen? | `app/src/main/assets/netbox_recovery_labels_hi_en.json:310` |
| `nbrec.camera.close_confirm.body` | Closing this screen will discard the photo you took | `app/src/main/assets/netbox_recovery_labels_hi_en.json:314` |
| `nbrec.camera.close_confirm.confirm` | Yes | `app/src/main/assets/netbox_recovery_labels_hi_en.json:318` |
| `nbrec.camera.close_confirm.cancel` | No | `app/src/main/assets/netbox_recovery_labels_hi_en.json:322` |
| `action.nbrec.photo.saveAndNext` | Save and take back photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:502` |
| `action.nbrec.photo.save` | Save | `app/src/main/assets/netbox_recovery_labels_hi_en.json:506` |
| `action.nbrec.photo.retake` | Retake | `app/src/main/assets/netbox_recovery_labels_hi_en.json:510` |
| `nbrec.drilldown.retry_reason_prefix` | Reason: | `app/src/main/assets/netbox_recovery_labels_hi_en.json:138` |

- **Ends as:** action: CSP app: send photos

### Interface: CSP app — NBREC Review & Submit (S08)

| Key | English text | path:line |
|---|---|---|
| `nbrec.review.title` | Review | `app/src/main/assets/netbox_recovery_labels_hi_en.json:266` |
| `nbrec.review.prompt` | Are both photos correct? | `app/src/main/assets/netbox_recovery_labels_hi_en.json:270` |
| `nbrec.submit.cta` | Send for verification | `app/src/main/assets/netbox_recovery_labels_hi_en.json:246` |
| `nbrec.submit.uploading` | Submitting... | `app/src/main/assets/netbox_recovery_labels_hi_en.json:250` |
| `nbrec.submit.error` | Failed to submit | `app/src/main/assets/netbox_recovery_labels_hi_en.json:254` |
| `nbrec.submit.retry` | Try again | `app/src/main/assets/netbox_recovery_labels_hi_en.json:258` |
| `nbrec.submit.back_to_task` | Back to task | `app/src/main/assets/netbox_recovery_labels_hi_en.json:262` |
| `nbrec.submit.attempts_exhausted` | Attempts over — Wiom will follow up | `app/src/main/assets/netbox_recovery_labels_hi_en.json:82` |
| `action.nbrec.review.retake` | Retake photo | `app/src/main/assets/netbox_recovery_labels_hi_en.json:514` |

- **Ends as:** action: CSP app: send photos

### Interface: CSP app — NBREC Drilldown (dead code, not reachable)

| Key | English text | path:line |
|---|---|---|
| `error.load_failed` | Failed to load details | `app/src/main/assets/netbox_recovery_labels_hi_en.json:90` |
| `error.retry` | Retry | `app/src/main/assets/netbox_recovery_labels_hi_en.json:94` |

- **Ends as:** not design-level: removed in code: its only call site is commented out; the live pickup detail is CSP app: open the pickup

### Interface: CSP app — Pickup Task Drilldown (NBREC recovery task)

| Key | English text | path:line |
|---|---|---|
| `nbrec.banner.pending_pickup.title` | Device pickup pending | `app/src/main/assets/netbox_recovery_labels_hi_en.json:2` |
| `nbrec.banner.in_progress.title` | You assigned yourself | `app/src/main/assets/netbox_recovery_labels_hi_en.json:18` |
| `nbrec.banner.delegated.title` | Assigned to team | `app/src/main/assets/netbox_recovery_labels_hi_en.json:378` |
| `nbrec.banner.dns_self.title` | Pickup pending | `app/src/main/assets/netbox_recovery_labels_hi_en.json:10` |
| `nbrec.banner.final.title` | Photo verification failed | `app/src/main/assets/netbox_recovery_labels_hi_en.json:34` |
| `nbrec.banner.retry.title` | Photo rejected | `app/src/main/assets/netbox_recovery_labels_hi_en.json:26` |
| `nbrec.banner.delegated_overdue.title` | Overdue | `app/src/main/assets/netbox_recovery_labels_hi_en.json:386` |
| `nbrec.banner.submitted.title` | Photos submitted | `app/src/main/assets/netbox_recovery_labels_hi_en.json:46` |
| `nbrec.banner.verified.title` | Device verified | `app/src/main/assets/netbox_recovery_labels_hi_en.json:526` |
| `nbrec.banner.resolved.title` | Recovery complete | `app/src/main/assets/netbox_recovery_labels_hi_en.json:394` |
| `nbrec.banner.resolved.title_with_amount` | Recovery complete — {amount} earned | `app/src/main/assets/netbox_recovery_labels_hi_en.json:398` |
| `nbrec.banner.cancelled.title` | Pickup cancelled | `app/src/main/assets/netbox_recovery_labels_hi_en.json:542` |
| `nbrec.banner.unknown.title` | Unknown status | `app/src/main/assets/netbox_recovery_labels_hi_en.json:54` |
| `nbrec.banner.reason_unavailable` | Reason unavailable — contact Wiom support | `app/src/main/assets/netbox_recovery_labels_hi_en.json:42` |
| `action.nbrec.resubmit` | Resubmit photos | `app/src/main/assets/netbox_recovery_labels_hi_en.json:126` |
| `nbrec.cta.assign_team` | Choose team member | `app/src/main/assets/netbox_recovery_labels_hi_en.json:406` |
| `nbrec.resolved.autoclose_note` | This ticket will close automatically in {hours} hours. | `app/src/main/assets/netbox_recovery_labels_hi_en.json:586` |
| `nbrec.resolved.close_cta` | OK | `app/src/main/assets/netbox_recovery_labels_hi_en.json:582` |
| `nbrec.drilldown.attempts` | Attempt {n} of {max} | `app/src/main/assets/netbox_recovery_labels_hi_en.json:142` |
| `nbrec.banner.final.followup` | No attempts left — Wiom will follow up | `app/src/main/assets/netbox_recovery_labels_hi_en.json:38` |
| `pickup.cta.startPickup` | Start pickup | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:18` |
| `pickup.legacy.ticket.confirmReturn` | Did you bring back the Net Box? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:490` |
| `pickup.confirm.no` | No | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:42` |
| `pickup.confirm.yes` | Yes | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:38` |

- **Ends as:** action: CSP app: open the pickup

### Interface: CSP app — NBREC Report Unable (S09)

| Key | English text | path:line |
|---|---|---|
| `nbrec.action.returnToWiom` | Return to wiom | `app/src/main/assets/netbox_recovery_labels_hi_en.json:622` |
| `nbrec.report_unable.heading` | Select reason for not picking up | `app/src/main/assets/netbox_recovery_labels_hi_en.json:630` |
| `nbrec.report_unable.title` | {amount} will be deducted from security deposit if Netbox is not picked up | `app/src/main/assets/netbox_recovery_labels_hi_en.json:190` |
| `nbrec.report_unable.customer_unreachable` | Customer unreachable | `app/src/main/assets/netbox_recovery_labels_hi_en.json:194` |
| `nbrec.report_unable.customer_refused` | Customer refused | `app/src/main/assets/netbox_recovery_labels_hi_en.json:198` |
| `nbrec.report_unable.address_not_found` | Address not found | `app/src/main/assets/netbox_recovery_labels_hi_en.json:202` |
| `nbrec.report_unable.device_damaged` | Device damaged / broken | `app/src/main/assets/netbox_recovery_labels_hi_en.json:206` |
| `nbrec.report_unable.other` | Other | `app/src/main/assets/netbox_recovery_labels_hi_en.json:210` |
| `nbrec.report_unable.other_label` | Tell us more | `app/src/main/assets/netbox_recovery_labels_hi_en.json:214` |
| `nbrec.report_unable.warning` | Pickup ticket will be removed from you and Wiom will handle it | `app/src/main/assets/netbox_recovery_labels_hi_en.json:218` |
| `nbrec.report_unable.cancel` | Cancel | `app/src/main/assets/netbox_recovery_labels_hi_en.json:222` |
| `nbrec.report_unable.confirm` | Submit reason | `app/src/main/assets/netbox_recovery_labels_hi_en.json:226` |
| `nbrec.toast.reported_unable` | Information sent — this task has been closed | `app/src/main/assets/netbox_recovery_labels_hi_en.json:66` |

- **Ends as:** action: CSP app: report unable

### Interface: CSP app — NBREC Group Card (Home feed)

| Key | English text | path:line |
|---|---|---|
| `nbrec.group.title` | {count} pickups | `app/src/main/assets/netbox_recovery_labels_hi_en.json:422` |
| `nbrec.group.nearing` | {n} tickets nearing deadline | `app/src/main/assets/netbox_recovery_labels_hi_en.json:438` |
| `nbrec.group.unassigned` | and {n} yet to assign | `app/src/main/assets/netbox_recovery_labels_hi_en.json:442` |

- **Ends as:** action: CSP app: open the home screen

### Interface: CSP app — NBREC Task List (all pickups)

| Key | English text | path:line |
|---|---|---|
| `nbrec.group.title` | {count} pickups | `app/src/main/assets/netbox_recovery_labels_hi_en.json:422` |
| `nbrec.search.hint` | Search NetBox ID | `app/src/main/assets/netbox_recovery_labels_hi_en.json:426` |
| `nbrec.search.empty` | No pickups found | `app/src/main/assets/netbox_recovery_labels_hi_en.json:430` |

- **Ends as:** action: CSP app: open the pickup list

### Interface: CSP app — Batch Block Card (Archive, NETBOX_PICKUP groups)

No label keys cited by this row.
- **Ends as:** action: CSP app: open the home screen

### Interface: CSP app — Deduction Breakdown ("कटौती का हिसाब")

| Key | English text | path:line |
|---|---|---|
| `deduction.breakdown.title` | Deduction breakdown | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2214` |
| `deduction.breakdown.empty.title` | No deductions yet | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2250` |
| `deduction.breakdown.empty.subtitle` | Nothing has been deducted from your wallet for lost NetBoxes yet. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2254` |
| `deduction.breakdown.viewAllLost` | View all lost Netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2238` |
| `deduction.breakdown.viewAllPickup` | View all Netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2242` |
| `deduction.breakdown.total` | Total deduction | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2258` |
| `deduction.breakdown.learnMore` | Learn more | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2246` |

- **Ends as:** action: CSP app: open a deduction breakdown

### Interface: CSP app — Daily Deduction Notice

| Key | English text | path:line |
|---|---|---|
| `netbox.deduction.title` | Money will be deducted on {date} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3170` |
| `netbox.deduction.title.noDate` | Money will be deducted soon | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3174` |
| `netbox.deduction.total` | Total deduction | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3178` |
| `netbox.deduction.banner` | Return the netboxes to Wiom today and save this money | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3182` |
| `netbox.deduction.cta` | See all netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3186` |
| `netbox.deduction.line.carryFee` | Carry fee | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3190` |
| `netbox.deduction.line.lostNetbox` | Lost netbox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3194` |
| `netbox.deduction.line.pickupFailed` | Pickup failed | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3198` |

- **Ends as:** action: CSP app: see the daily deduction notice

### Interface: CSP app — Pickup Executor Assignment sheet (NetBox device, CUSTOMER_RECOVERY_PENDING)

| Key | English text | path:line |
|---|---|---|
| `recovery.executor.title` | Who will pick up? | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1342` |
| `executor.self` | I'll do it myself | `app/src/main/assets/restore_labels_v1.0_hi_en.json:206` |
| `executor.self` | I'll do it myself | `app/src/main/assets/install_labels_v1.4_hi_en.json:738` |
| `cta.assign` | Send to team | `app/src/main/assets/restore_labels_v1.0_hi_en.json:222` |
| `cta.assign` | Send to team | `app/src/main/assets/install_labels_v1.4_hi_en.json:302` |

- **Ends as:** not design-level: no button opens it (the Netbox detail never calls its opener), and its member list is fixed sample data

### Interface: CSP app — NetBox State Banner (embedded component, recovery-relevant states)

| Key | English text | path:line |
|---|---|---|
| `detail.banner.recoveryPending.title` | Need to recover from customer | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1174` |
| `detail.banner.recoveryPending.subtitle` | Recover by {deadline} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1178` |
| `detail.banner.retrievalPending.title` | Return in process | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1098` |
| `detail.banner.retrievalPending.subtitle` | Hand over to Wiom agent | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1102` |
| `detail.banner.retrievalPending.maxFee.title` | Max carry fee reached — auto-return started | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1106` |
| `detail.banner.retrievalPending.maxHold.title` | Max keeping limit reached — auto-return started | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1114` |
| `detail.banner.lost.title` | Netbox has been marked lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1146` |
| `detail.banner.lost.settled.title` | Netbox Found to Be Lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1158` |
| `detail.banner.lost.settled.subtitle` | Recovery has been deducted from your wallet. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1162` |
| `detail.banner.lost.pickupFailed.title` | Couldn't pick up the NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1262` |
| `detail.banner.lost.pickupFailed.subtitle` | {amount} deducted from Security Deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1266` |
| `detail.banner.recoveryHold.title` | Recovery on hold | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1302` |
| `detail.banner.recoveryHold.subtitle` | Wiom team handling recovery | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1306` |
| `device.markLost.sheet.deductionDate` | Money will be deducted from your wallet on {date} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3094` |

- **Ends as:** action: CSP app: open a Netbox's detail

### Interface: CSP app — NetBox Home (V1, dead code)

| Key | English text | path:line |
|---|---|---|
| `device.nav.acceptReturn` | Accept NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:890` |

- **Ends as:** not design-level: no caller; the Netbox tab opens the newer home (CSP app: open the Netbox tab)

### Interface: CSP app — Recovery List (CUSTOMER_RECOVERY_PENDING devices, deep-link only)

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.recovery.title` | In recovery | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2694` |
| `netbox.v2.recovery.sub` | Recover from customer, else loss | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2698` |
| `netbox.v2.recovery.listSubtitle` | {n} NetBoxes to recover from customers | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2702` |
| `netbox.v2.recovery.empty` | Nothing to recover right now | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2706` |

- **Ends as:** not design-level: no in-app caller and no deep link reaches it; its rows do nothing on tap

### Interface: CSP app — Earnings Drilldown (NetBox pickup-fee and carry-fee sections only)

| Key | English text | path:line |
|---|---|---|
| `earnings.row.pickup` | Net-box pickup ({count}) | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:590` |
| `earnings.row.carryFee` | Carry fee | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:598` |
| `earnings.pickup.title` | Net-box pickup | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:506` |
| `earnings.pickup.detail` | {count} pickups × {rate} = {total} | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:510` |
| `earnings.pickup.howEarn` | You earn {rate} for every empty net-box you pick up for Wiom. | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:630` |
| `earnings.lastEntry.viewAll.pickup` | View pickup transactions | `app/src/main/assets/home_labels_hi_en.json:958` |
| `earnings.carryFee.title` | Carry fee | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:518` |
| `earnings.carryFee.entry.formula` | {days} days × {rate} | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:638` |
| `earnings.carryFee.kabLagta.title` | When does carry fee apply? | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:634` |
| `earnings.carryFee.kabLagta.point1` | If you don't return the net-box to Wiom within 7 days of picking it up from the customer | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:646` |
| `earnings.carryFee.kabLagta.point2` | a carry fee of {rate} per box applies every day | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:650` |
| `earnings.carryFee.kabLagta.point3` | the carry fee stops as soon as you raise a return request | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:654` |
| `earnings.carryFee.loadMore` | Show more | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:642` |
| `earnings.carryFee.viewDetails` | View Carry Fee Details | `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:214` |

- **Ends as:** action: CSP app: check the wallet and dues

### Interface: CSP app — Home feed (NETBOX_PICKUP grouping logic only)

No label keys cited by this row.
- **Ends as:** action: CSP app: open the home screen

### Interface: CSP app — Archive (NETBOX_PICKUP tasks/batches only)

No label keys cited by this row.
- **Ends as:** not design-level: the CSP gateway never puts pickups in the archive, so its pickup branches never fill

### Interface: CSP app — Home Debug panel (NBREC sections only)

No label keys cited by this row.
- **Ends as:** not design-level: debug builds only

### Interface: CSP app — NetBox Debug panel (recovery/pickup/carry-fee sections only)

No label keys cited by this row.
- **Ends as:** not design-level: debug builds only

### Interface: CSP app — Task Drilldown shell (NBREC/pickup wiring)

| Key | English text | path:line |
|---|---|---|
| `pickup.overflow.resolve` | Resolve ticket | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:558` |

- **Ends as:** action: CSP app: open the pickup; action: CSP app: start

## csp-app-5.md

### Interface: CSP app — Home, Task feed (NETBOX_PICKUP card)

No label keys cited by this row.
- **Ends as:** action: CSP app: open the pickup list

### Interface: CSP app — NetBox action sheet

| Key | English text | path:line |
|---|---|---|
| `device.nav.acceptReturn` | Accept NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:890` |
| `sheet.acceptSub` | Customer returned | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:842` |
| `device.action.batchSelect` | Return multiple | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:326` |
| `sheet.batchSub` | Return multiple at once | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:850` |

- **Ends as:** not design-level: its only host, the older Netbox home, has no caller, and both its call sites hard-code the return entry off

### Interface: CSP app — Accept Return (no ticket)

| Key | English text | path:line |
|---|---|---|
| `acceptReturn.title` | Select returned NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:662` |
| `acceptReturn.confirm` | Accepting {device} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:666` |
| `inventory.search` | Search NetBox ID | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:902` |
| `inventory.search.empty` | No NetBox found | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:986` |
| `device.action.acceptReturn` | Take back NetBox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:222` |

- **Ends as:** not design-level: no live entry: the older Netbox home has no caller and the newer home's return button is commented out; the live self-drop runs through CSP app: accept a self-drop

### Interface: CSP app — Pickup Ticket (legacy TICKET_DETAILS step)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.ticket.returnNetbox` | Net Box needs to be returned | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:458` |
| `pickup.legacy.ticket.billDueDate` | Last bill due date: 18 June 2024 | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:462` |
| `pickup.legacy.ticket.youAreWorking` | You are working on this | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:466` |
| `pickup.legacy.ticket.dateStart` | 7 Aug | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:470` |
| `pickup.legacy.ticket.dateEnd` | 15 Aug | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:474` |
| `pickup.legacy.ticket.completeBy` |  complete work by | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:478` |
| `pickup.legacy.ticket.closeTicket` | Close Ticket | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:482` |
| `pickup.legacy.ticket.customerRecharge` | Customer needs to recharge | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:486` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Confirm return (dialog)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.ticket.confirmReturn` | Did you bring back the Net Box? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:490` |
| `pickup.confirm.no` | No | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:42` |
| `pickup.confirm.yes` | Yes | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:38` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Recharge info (overlay)

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.recharge.help` | Help | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:494` |
| `pickup.legacy.recharge.wiomQr` | Wiom\nQR | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:498` |
| `pickup.legacy.recharge.title` | Net recharge happens only through the customer's Wiom app. | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:502` |
| `pickup.legacy.recharge.noUpi` | If no UPI/card | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:506` |
| `pickup.legacy.recharge.customerPrefix` | Customer  | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:510` |
| `pickup.legacy.recharge.wiomAppQr` | QR in the Wiom app | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:514` |
| `pickup.legacy.recharge.cashPayment` | can be scanned with help of a friend, family or shopkeeper to pay by cash | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:518` |
| `pickup.legacy.recharge.ok` | OK | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:522` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Pickup, Device condition step

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.condition.title` | What condition is the NetBox in? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:354` |
| `pickup.legacy.condition.subtitle` | This information will be verified | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:358` |
| `pickup.legacy.condition.good` | NetBox is in good condition, no damage | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:362` |
| `pickup.legacy.condition.minorDamage` | Minor damage, but can be reused | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:366` |
| `pickup.legacy.condition.broken` | NetBox is broken, cannot be reused | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:370` |
| `pickup.legacy.condition.adapterTitle` | Was the adapter returned? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:374` |
| `pickup.legacy.condition.adapterYes` | Yes, received | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:378` |
| `pickup.legacy.condition.adapterNo` | Not received | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:382` |
| `pickup.legacy.common.proceed` | Proceed | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:386` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Pickup, Device scanner

| Key | English text | path:line |
|---|---|---|
| `pickup.legacy.scanner.title` | Net Box Scan | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:526` |
| `pickup.legacy.scanner.scanning` | Scanning... | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:530` |
| `pickup.legacy.scanner.placeInCenter` | Place NetBox ID in the center of the scanner | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:538` |
| `pickup.legacy.scanner.scanFailed` | Scan failed | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:534` |
| `pickup.legacy.scanner.ensureCorrect` | Make sure you are scanning the correct NetBox | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:542` |
| `pickup.legacy.scanner.idMustBeVisible` | NetBox ID must be clearly visible in the scanner | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:546` |
| `pickup.legacy.scanner.rescan` | Scan Again | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:550` |
| `pickup.legacy.scanner.needMoreHelp` | Need more help? | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:554` |
| `pickup.scan.cameraPermissionRequired` | Camera permission is required to scan | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:574` |
| `pickup.scan.grantPermission` | Grant Permission | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:298` |
| `pickup.scan.scanAgain` | Scan Again | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:94` |
| `pickup.scan.startScanning` | Start Scanning | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:78` |
| `pickup.scan.failTitle` | Net Box ID didn't scan | `app/src/main/assets/pickup_labels_v1.0_hi_en.json:90` |

- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Executor assignment sheet (NBREC pickup/return)

| Key | English text | path:line |
|---|---|---|
| `nbrec.executor.title` | Who will do the NetBox pickup? | `app/src/main/assets/netbox_recovery_labels_hi_en.json:410` |
| `executor.self` | I'll do it myself | `app/src/main/assets/restore_labels_v1.0_hi_en.json:206` |
| `executor.self` | I'll do it myself | `app/src/main/assets/install_labels_v1.4_hi_en.json:738` |
| `executor.add_new` | + Add new member | `app/src/main/assets/home_labels_hi_en.json:462` |
| `cta.assign` | Send to team | `app/src/main/assets/restore_labels_v1.0_hi_en.json:222` |
| `cta.assign` | Send to team | `app/src/main/assets/install_labels_v1.4_hi_en.json:302` |

- **Ends as:** action: CSP app: name a member

### Interface: CSP app — Pickup Cohort list (नेटबॉक्स पिकअप)

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.pickup.title` | Netbox pickup | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2686` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — Agent Visit sheet (एजेंट विज़िट)

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.agentVisit.sheet.title` | Hand these {n} Netboxes to Wiom agent | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2782` |
| `netbox.v2.agentVisit.sheet.subtitle` | If not returned to the agent, they will be marked as lost and the amount will be deducted. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2786` |
| `netbox.v2.agentVisit.sheet.cta` | OK | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2794` |
| `netbox.error.deviceLoadFailed` | NetBox details could not be loaded. Try again. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:978` |
| `netbox.error.retry` | Try again | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:982` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — Mark Lost confirm sheet

| Key | English text | path:line |
|---|---|---|
| `device.markLost.sheet.title` | Do you want to mark netbox as lost? | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:194` |
| `device.markLost.sheet.subtitle` | Money will be deducted when the netbox is marked lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3070` |
| `device.markLost.sheet.confirm` | Yes, mark as lost | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:210` |
| `device.markLost.sheet.cancel` | Wait | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:214` |

- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — Deduction details card (shared component)

| Key | English text | path:line |
|---|---|---|
| `device.markLost.sheet.detailTitle` | Deduction details | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:202` |
| `device.markLost.row.type` | Netbox type | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3074` |
| `device.markLost.row.id` | Netbox ID | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3078` |
| `device.markLost.row.age` | Netbox age | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3082` |
| `device.markLost.row.ageMonths` | {n} months | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3086` |
| `device.markLost.row.deduction` | Deduction based on netbox age | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3090` |
| `device.markLost.sheet.deductionDate` | Money will be deducted from your wallet on {date} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:3094` |

- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — Confirm Device Custody (confirm sheet)

| Key | English text | path:line |
|---|---|---|
| `custody.confirm.noteLabel` | Where did you find it? | `app/src/main/assets/custody_labels_hi_en.json:54` |
| `custody.confirm.notePlaceholder` | e.g. found in the shop store room | `app/src/main/assets/custody_labels_hi_en.json:58` |
| `custody.confirm.noteError` | Please tell us where you found it | `app/src/main/assets/custody_labels_hi_en.json:62` |
| `custody.confirm.cancelCta` | Go back | `app/src/main/assets/custody_labels_hi_en.json:66` |
| `custody.confirm.confirmCta` | Yes, confirm | `app/src/main/assets/custody_labels_hi_en.json:70` |
| `custody.consequence.default` | Confirming returns this NetBox to your stock. | `app/src/main/assets/custody_labels_hi_en.json:78` |
| `custody.reversal.default` | Penalty reversal | `app/src/main/assets/custody_labels_hi_en.json:86` |
| `custody.bonus.default` | Recovery bonus | `app/src/main/assets/custody_labels_hi_en.json:110` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody (route host / scan-step dispatch)

No label keys cited by this row.
- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody, blocked (cross-CSP device)

| Key | English text | path:line |
|---|---|---|
| `custody.blocked.title` | This NetBox is not yours | `app/src/main/assets/custody_labels_hi_en.json:150` |
| `custody.blocked.body` | This NetBox belongs to another CSP. Set it aside and talk to Wiom support. | `app/src/main/assets/custody_labels_hi_en.json:154` |
| `custody.blocked.supportCta` | Talk to Wiom support | `app/src/main/assets/custody_labels_hi_en.json:158` |
| `custody.blocked.deviceLabel` | Device ID | `app/src/main/assets/custody_labels_hi_en.json:162` |
| `custody.blocked.referenceLabel` | Support reference | `app/src/main/assets/custody_labels_hi_en.json:166` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody, success

| Key | English text | path:line |
|---|---|---|
| `custody.success.cta` | OK | `app/src/main/assets/custody_labels_hi_en.json:146` |
| `custody.success.body` | You can now use this device on a connection | `app/src/main/assets/custody_labels_hi_en.json:126` |
| `custody.success.verifyNote` | Wiom will verify {id} and return the deducted amount if it checks out | `app/src/main/assets/custody_labels_hi_en.json:130` |
| `custody.success.deviceLine` | {id} is {state} in your inventory | `app/src/main/assets/custody_labels_hi_en.json:134` |

- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Settlement Detail

| Key | English text | path:line |
|---|---|---|
| `settlement.title` | Settlement · {period} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1802` |
| `settlement.disputeCta` | Raise a dispute | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1866` |
| `settlement.successEyebrow` | Settlement complete | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1806` |
| `settlement.successBody` | Reconciled on {date}. No impact to your security deposit. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1810` |
| `settlement.successBodySdTouched` | Reconciled on {date}. ₹{n} adjusted from your security deposit. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1814` |
| `settlement.duesTitle` | Dues | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1818` |
| `settlement.duesRowNotRecovered` | Not recovered (×{n}) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1822` |
| `settlement.duesRowDamage` | Damage claim (×{n}) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1830` |
| `settlement.duesRowDamageMeta` | {deviceId} · {age} months · age-band | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1834` |
| `settlement.duesTotal` | Total adjusted | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1838` |
| `settlement.sourceTitle` | From where | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1842` |
| `settlement.sourceWallet` | From wallet | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1846` |
| `settlement.sourceWalletCustody` | From wallet · custody loss/damage | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2386` |
| `settlement.sourceSd` | From security deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1850` |
| `settlement.sourceSdNonRecovery` | From security deposit · non-recovery | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2390` |
| `settlement.sourceSdUnchanged` | SD unchanged | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1854` |
| `settlement.sourceSdAfter` | Current security deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1858` |
| `settlement.splitNote` | Wallet absorbed custody loss. Non-recovery adjusted directly from SD — no wallet impact. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2394` |
| `settlement.nonRecoveryOnlyNote` | Non-recovery never touches wallet. Adjusted directly from SD. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2398` |
| `settlement.disputeWindow` | Looks wrong? Raise a dispute within 7 days. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1862` |

- **Ends as:** not design-level: reachable only from the debug panel and the debug-only Security Deposit and escalation screens; its figures are fixed examples

### Interface: CSP app — Carry Fee Detail

| Key | English text | path:line |
|---|---|---|
| `netbox.v2.carryFee.title` | Return netboxes | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2662` |
| `device.carryFee.empty.startingSoon.title` | Carry fee is not going to start | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:834` |
| `device.carryFee.empty.startingSoon.subtitle` | No carry fee is about to start on any netbox | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:838` |
| `device.carryFee.empty.running.title` | No carry fee running | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:826` |
| `device.carryFee.empty.running.subtitle` | No carry fee is running on any netbox right now | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:830` |
| `device.carryFee.daily` | ₹{rate}/day | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:78` |

- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — Security Deposit (CSP SD) Profile

| Key | English text | path:line |
|---|---|---|
| `sd.profile.title` | Security Deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1654` |
| `sd.profile.topupCta` | Top up security deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1722` |
| `sd.profile.topupCtaWithAmount` | Top up ₹{n} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1726` |
| `sd.profile.heroEyebrow` | Partnership protection | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1658` |
| `sd.profile.minRequired` | Required minimum: ₹{n} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1662` |
| `sd.profile.minRequiredShortfall` | Required minimum: ₹{n} · short ₹{s} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1666` |
| `sd.profile.cushionAbove` | Cushion: ₹{n} above | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1670` |
| `sd.profile.devicesInCustody` | {n} NetBoxes in custody | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1674` |
| `sd.profile.duesTitle` | Outstanding dues | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1678` |
| `sd.profile.duesNextSettlement` | Next settlement · {date} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1682` |
| `sd.profile.duesRowNotRecovered` | Not recovered from customer (×{n}) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1686` |
| `sd.profile.duesRowDamage` | Damage claim (×{n}) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1690` |
| `sd.profile.duesTotalLabel` | Total | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1694` |
| `sd.profile.duesFootnote.split` | Custody/damage → from wallet. Non-recovery → directly from SD. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2406` |
| `sd.profile.legacyBelow.needed` | Top-up needed to grow capacity | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1738` |
| `sd.profile.legacyBelow.noPanic` | No impact on existing NetBoxes or connections. Top-up only needed for new capacity. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1742` |
| `sd.profile.deviceStatusTitle` | NetBox status | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1702` |
| `sd.profile.deviceStatusWithYou` | With you | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1706` |
| `sd.profile.deviceStatusReturned` | Returned to Wiom | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1710` |
| `sd.profile.whatIsTitle` | What this is | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1714` |
| `sd.profile.whatIsBody` | This security deposit covers Wiom's NetBox custody risk with you. Settlement happens on a scheduled cycle (every 3 months) or at partnership end. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1718` |

- **Ends as:** not design-level: reachable only from the debug panel; its figures are illustrative

### Interface: CSP app — Security Deposit (CSP SD) Top-up

| Key | English text | path:line |
|---|---|---|
| `sdTopup.title` | Top up Security Deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1870` |
| `sdTopup.cta` | Top up ₹{n} | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1914` |
| `sdTopup.bannerTitle` | ₹{n} top-up needed to increase capacity | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1874` |
| `sdTopup.bannerSub` | No impact on existing NetBoxes or connections | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1878` |
| `sdTopup.whatHappens` | What happens | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1882` |
| `sdTopup.whatHappensBody` | After top-up, the capacity increase will proceed. System will send the required NetBoxes. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1886` |
| `sdTopup.currentLabel` | Current security deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1890` |
| `sdTopup.minRequiredLabel` | Required minimum | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1894` |
| `sdTopup.deficitLabel` | Needed for new capacity | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1898` |
| `sdTopup.topupLabel` | Top-up amount | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1902` |
| `sdTopup.whyTitle` | Why this amount | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1906` |
| `sdTopup.whyBody` | Each new NetBox entering your custody carries a custody risk linked to the security deposit. After top-up, the capacity increase will proceed. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1910` |

- **Ends as:** not design-level: reached here only from the debug-only profile and escalation screens; its other entry is Netbox ordering (netbox-stock-order)

### Interface: CSP app — Exit Settlement

| Key | English text | path:line |
|---|---|---|
| `exit.title` | Partnership exit · final reconciliation | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2082` |
| `exit.title` | Exit task? | `app/src/main/assets/home_labels_hi_en.json:1154` |
| `exit.title` | Why can't you do this? | `app/src/main/assets/install_labels_v1.4_hi_en.json:330` |
| `exit.cta` | Confirm | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2142` |
| `exit.heroEyebrow` | Final settlement | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2086` |
| `exit.heroBody` | Will be sent to your bank account | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2090` |
| `exit.heroAmount` | ₹22,200 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2094` |
| `exit.breakdownTitle` | How it's computed | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2098` |
| `exit.depositLabel` | Security deposit | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2102` |
| `exit.depositValue` | ₹24,000 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2106` |
| `exit.lossLabel` | Custody loss (NB-00567 · 28 mo) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2110` |
| `exit.lossValue` | −₹600 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2114` |
| `exit.nonRecoveryLabel` | Non-recovery (×6) | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2118` |
| `exit.nonRecoveryValue` | −₹1,200 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2122` |
| `exit.refundLabel` | Refund amount | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2126` |
| `exit.refundValue` | ₹22,200 | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2130` |
| `exit.nextTitle` | What happens | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2134` |
| `exit.nextBody` | Funds reach your registered bank within 5 days. This is the only time money flows back during the partnership. | `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2138` |

- **Ends as:** not design-level: reachable only from the debug panel; fixed figures and no call

## Key collisions found while resolving these keys

`WiomLabels` flattens every `*_hi_en.json` file into one global key→value map (see header). A key
declared with *different* English text in two files is therefore a real resolution ambiguity, not
just a documentation gap — this pass did not open `WiomLabels.init`'s file-iteration order, so it
cannot say which definition a running app actually shows. Three keys cited by the siblings collide:

- `drilldown.title.netbox_pickup` — "Net Box Recovery" (`netbox_recovery_labels_hi_en.json:374`) vs.
  "Net Box Pickup" (`home_labels_hi_en.json:290`). Cited in csp-app-1's "NetBox pickup / return task
  drilldown (live)" row, as the header title for the `NETBOX_PICKUP` task-family branch.
- `overflow.support` — "Support" (`netbox_labels_v1.2_hi_en.json:1394`) vs. "Help"
  (`home_labels_hi_en.json:2`). Cited in csp-app-4's "Device Detail (NetBox, recovery-relevant
  states)" row, as the overflow-menu "contact support" item's label.
- `exit.title` — "Partnership exit · final reconciliation" (`netbox_labels_v1.2_hi_en.json:2082`)
  vs. "Exit task?" (`home_labels_hi_en.json:1154`, an unrelated install-task exit-link title) vs.
  "Why can't you do this?" (`install_labels_v1.4_hi_en.json:330`, an unrelated install-decline-reason
  title). Cited in csp-app-5's "Exit Settlement" row. The `netbox_labels_v1.2_hi_en.json` definition
  is almost certainly the one `ExitSettlementScreen` intends (it is the only one with exit-settlement
  wording), but this was not verified against `WiomLabels`' actual merge order.

Two further duplicates were found but are not true collisions — both files define the *same* text,
so there is no resolution ambiguity: `executor.self` ("I'll do it myself") and `cta.assign` ("Send to
team") each appear once in `restore_labels_v1.0_hi_en.json` and once in `install_labels_v1.4_hi_en.json`.

## Keys cited with no entry in any label file read

Two keys the siblings already flagged as missing remain missing after this pass's wider search
(across all ten label files listed above, not just this batch's three candidates):
- `return.batch.error` — the literal failure-state key `NetBoxViewModel.kt` sets on a thrown
  exception during batch return (csp-app-1, "NetBox batch return" row).
- `condition.error` — the literal failure-state key `NetBoxViewModel.kt` sets on a condition-report
  submit failure (csp-app-1, "Report device condition" row).

## Not read

No sibling row was skipped; all message keys cited by every row in `csp-app-1.md` through
`csp-app-5.md` were looked up. `csp-app-6.md` does not exist in this interfaces folder, so there was
a fifth sibling, not six.

## Experiment arms and remote config

Not applicable to this batch — the job here was message-key resolution across label files, not
identifying which screen a case sees.
