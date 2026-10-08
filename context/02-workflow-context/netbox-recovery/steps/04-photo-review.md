# Step 4 · Photo review

Workflow step 4 of 8 · Status: DRAFT · As of: 2026-10-07

## 1. Boundary

**Entry.** The CSP or a delegated Technician takes CSP app: send photos after a missed scan
([step 3](03-field-recovery.md)). TAS makes Pickup task: IN_PROGRESS → VERIFICATION_PENDING and Photo check: NONE,
REJECTED → PENDING. Netbox custody stays CUSTOMER_RECOVERY_PENDING.

| Exit | Who acts | Pickup task (TAS) | Next |
|---|---|---|---|
| Wiom Ops approves | Wiom Ops user, in Wiom Hub | Pickup task: VERIFICATION_PENDING → COMPLETED; recovery runs as after a scan | steps 6, 8 |
| Verifier approves | external photo verifier | stays VERIFICATION_PENDING; Photo check: PENDING → APPROVED | waits for an outside event |
| Rejected, tries left | verifier, Wiom Ops user or verdict timer | Pickup task: VERIFICATION_PENDING → IN_PROGRESS | step 3 |
| Rejected at the cap | same | Pickup task: VERIFICATION_PENDING → IN_PROGRESS, not actionable by the CSP | no receiver in code |
| Outside event | Asset Custody OS | CANCELLED (called off), FAILED (loss deadline), or COMPLETED (custody scan, warehouse return) | steps 5, 6, 8 |

TAS refuses report unable while the task is VERIFICATION_PENDING.

**Owners of the truth here.** TAS owns the attempts, verdicts, reasons and the task. The external verifier holds
its own verdicts. Wiom Hub's Netbox Pickup Tickets screen shows TAS's records and owns none. Its older Pickup Tickets
screen approves a different record, the Legacy photo check, which never reaches TAS
([02-lifecycles.md](../02-lifecycles.md#legacy-pickup-record)). Asset Custody OS owns the Netbox; Compensation OS owns
the payout.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP or Technician
    participant APP as CSP app or Technician app
    participant TAS
    participant VER as External photo verifier
    participant OPS as Wiom Ops user
    participant HUB as Wiom Hub
    participant GW as CSP gateway
    participant ACO as Asset Custody OS
    participant COMP as Compensation OS
    CSP->>APP: CSP app: send photos, front and back
    APP->>TAS: photos sent, through the CSP gateway
    TAS->>TAS: Pickup task: IN_PROGRESS → VERIFICATION_PENDING, attempt counted
    TAS->>VER: both photos for checking
    TAS->>TAS: verdict timer set, only if the TAS scheduler runs
    alt verifier approves
        VER->>TAS: approved
        TAS->>TAS: Photo check: PENDING → APPROVED, task stays VERIFICATION_PENDING
    else Wiom Ops approves
        OPS->>HUB: Wiom Hub: approve photos
        HUB->>GW: approve, with no user identity
        GW->>TAS: approved
        TAS->>TAS: Pickup task: VERIFICATION_PENDING → COMPLETED
        TAS->>ACO: recovery confirmed, method CSP pickup
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE
        ACO->>COMP: recovery confirmed
        COMP->>COMP: recovery payout decision (step 6)
    else rejected with tries left
        VER->>TAS: rejected, or Wiom Hub: reject photos, or the verdict timer fires
        TAS->>TAS: Pickup task: VERIFICATION_PENDING → IN_PROGRESS, reason stored
    else rejected at the cap
        VER->>TAS: rejected, or Wiom Hub: reject photos, or the verdict timer fires
        TAS->>TAS: Pickup task: VERIFICATION_PENDING → IN_PROGRESS, not actionable by the CSP, final rejection emitted
    end
    opt outside event while VERIFICATION_PENDING
        ACO->>TAS: Netbox rescued, lost, or recovered by custody scan or warehouse return
        TAS->>TAS: Pickup task: VERIFICATION_PENDING → CANCELLED, FAILED or COMPLETED
    end
```

Actions:
1. The CSP or Technician takes CSP app: send photos ([01-actions.md](../01-actions.md#csp-owner)). The app uploads
   both, then sends them to TAS.
2. TAS counts the attempt, makes Pickup task: IN_PROGRESS → VERIFICATION_PENDING and marks it not actionable by
   the CSP.
3. TAS sends both photos to the external verifier and sets a verdict timer.
4. A verdict comes from the verifier, from Wiom Hub: approve photos or Wiom Hub: reject photos, or from the verdict
   timer, which files a rejection.
5. On a Wiom Ops approval, TAS makes Pickup task: VERIFICATION_PENDING → COMPLETED and emits *recovery confirmed*.
   From there the recovery runs as after a scan.

Business branches:
- **Wiom Ops approves** → Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE if it is still there; Compensation OS
  decides the payout → [step 6](06-csp-money.md), [step 8](08-after-recovery.md).
- **Verifier approves** → only Photo check: PENDING → APPROVED. The task waits in VERIFICATION_PENDING for an
  outside event, and Wiom Hub offers no decision on it.
- **Rejected with tries left** → Pickup task: VERIFICATION_PENDING → IN_PROGRESS. The CSP app sends the CSP back to
  photos, and the CSP can report unable again → step 3.
- **Rejected at the cap** → TAS emits a final rejection. The CSP app offers only report unable on the task. The
  Technician's app still offers its scan, which TAS accepts.
- **Approval on Wiom Hub's older Pickup Tickets screen** → only Legacy photo check: PENDING → APPROVED; the pickup task
  does not move ([01-actions.md](../01-actions.md#wiom-ops-user)).
- **Pickup called off, loss deadline, custody scan or warehouse return** → TAS cancels, fails or completes the task
  mid-review → [step 5](05-pickup-called-off.md), step 6, step 8.

## 3. Rules, timers and money

- **Attempts.** TAS counts an attempt when the photos arrive. A rejection is final when attempts reach the cap.
- **Verdict intake.** TAS drops any verdict on a task that has left VERIFICATION_PENDING. The rest of the verdict
  conditions sit on Pickup task: VERIFICATION_PENDING → IN_PROGRESS and Photo check: PENDING, APPROVED → REJECTED
  in [02-lifecycles.md](../02-lifecycles.md#pickup-task).
- **Who rejected.** TAS records the source as system only when it fills a blank verifier reason with stock text.
  Every other rejection, the timer's included, reads as Wiom Ops.
- **Wiom Ops decision.** When it is offered and what it records: [01-actions.md](../01-actions.md#wiom-ops-user).
- **Completion.** A verifier approval never completes the task; it only cancels the verdict timer. A Wiom Ops
  approval completes it at once through the same path as a scan, with no proof link.
- **Timer.** The verdict timer needs the TAS scheduler, which is off in prod config. When it fires, it files a
  rejection.
- **Photos.** TAS keeps the latest photo pair on the task and one record per attempt. Asset Custody OS never
  receives the photos.
- **Money.** None moves in this step. A Wiom Ops approval pays as a scan does; a task that ends here can still end
  in the ₹200 charge ([step 6](06-csp-money.md)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Attempt cap | set only by deploy setting, no config default; prod UNKNOWN | Deploy setting, TAS | Retry or final rejection |
| Verdict timeout | set only by deploy setting, no config default; prod UNKNOWN | Deploy setting, TAS | When an unanswered review turns into a rejection |
| TAS scheduler | off in prod config | Deploy setting, TAS | Whether verdict timers exist at all |
| Verifier address and key | local address and empty key (**code default**); prod UNKNOWN | Deploy setting, TAS | Whether a verifier receives photos |
| Verifier approval is advisory | rule in TAS | Code change | Approval never completes the task |
| Wiom Ops approval completes at once | rule in TAS | Code change | Completion with no scan or custody check first |
| Retry reopens photos, not the scan | rule in the CSP app | App release | The CSP's way back after a rejection |
| Start work blocked after a final rejection | rule in the CSP app | App release | The CSP's only exit is report unable |

## 5. Upstream, downstream and interfaces

- **Feeds it:** the photo path of step 3.
- **Why it exists** (`inferred`): proof for the payout when a scan can't match the Netbox.
- **Depends on** the external verifier, the TAS scheduler and Wiom Ops attention.
- **Depends on it:** step 6 (payout, or the ₹200 if the case ends in report unable or a loss), step 8 (a Netbox in
  IDLE), step 3 (retry). Step 5 can end the task mid-review.
- **Systems touched:** the CSP app, the Technician's app, TAS, the external photo verifier, Wiom Hub, the CSP
  gateway, Asset Custody OS, Compensation OS.
- **Other workflows:** the CSP app's older pickup flow sends photos on the same task. Full list: core §8.
- **Precedents.** Install verification review in Wiom Hub has fault reason codes, a pass-to-admin decision and a
  review window. Restore's verification callbacks move the restore task to completed or back to under way.

## 6. Design hazards

- ISS-NBREC-59 · Wiom Hub's verdict reaches TAS through the CSP gateway with no user check, and TAS records no
  approver · must not trust the recorded actor, or add money-moving actions here without an identity check.
- ISS-NBREC-136 · Wiom Hub hides the verdict buttons on screen only; neither its route nor the CSP gateway checks a
  permission · must not treat Wiom Hub's permission list as access control.
- ISS-NBREC-47 · a Wiom Ops approval pays with no payout cut-off ([step 6](06-csp-money.md)) · must not rely on it
  to cap photo-approved payouts.
- ISS-NBREC-18 · photo sends trust the path CSP id ([step 3](03-field-recovery.md)) · must not treat a photo attempt
  as sent by the task's CSP.
- ISS-NBREC-63 · any member can send photos on a pickup named to another; the member check written for this has no
  caller ([step 2](02-pickup-assignment.md)) · must not rely on naming to limit who submits proof.
- ISS-NBREC-19 · verdicts and photo sends pass any token ([step 2](02-pickup-assignment.md)) · must not count a
  named permission as access control.

## 7. Unknowns

- Is an external verifier set up in prod, and which verdicts does it send? A code comment reports that every
  provider rejection in prod and test carried a blank reason. Settles: TAS prod settings and its verification
  records.
- What are the prod attempt cap and verdict timeout, and does anything set verdict timers in prod while the
  scheduler is off? Settles: TAS prod settings.
- Does anything in front of Wiom Hub's backend check the user before the CSP gateway? Settles: network and gateway
  config.
- Is the legacy photo path still live? See core §9.
- Does any service receive the final rejection in prod? Subscriptions register at run time. Settles: the routing
  registry's prod data.
