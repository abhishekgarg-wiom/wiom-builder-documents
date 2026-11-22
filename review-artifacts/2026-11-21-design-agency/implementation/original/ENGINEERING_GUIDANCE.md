# Engineering guidance — proposal, not an APK handoff

Endpoint explicitly selected by Satya: “Interactive prototype + guidance”. No app code changed. No production/Android verification. Final design acceptance pending.

## Current baseline and verified change points
# Code Truth — final rating completion

Evidence class: **CODE-DERIVED / CODE ONLY**. Read-only baseline `master` @ `1f4e642c386470c9febd0cb378f1312c0f473739`, commit 18 November 2026 18:30:54 +05:30; inspected 21 November 2026. This is the supplied baseline, not proof of the deployed build. Every abbreviated citation below resolves through the source index and is at this SHA. No network, app execution, APK or screenshots.

## Verdict

The final Home-labelled button submits rating before leaving. The client treats non-throwing POST completion as success, emits rating/completion analytics, clears resume cache and exits. The running wizard has a rating route; Home's RATING_PENDING action handler is not a reachable primary action because explicit suppression wins even with completed progress. Existing help opens a user-confirmed dialer. No inspected client contract establishes the proposed durable same-attempt result protocol. Backend behavior remains UNVERIFIED.

## Evidence

| Claim | Status | Evidence at baseline SHA |
|---|---|---|
| Selected action is rating, separate from happy-code verification | CONFIRMED | F:1331–1333; V:3280–3283; R:297–306 |
| Rating body contains rating only; POST returns Unit | CONFIRMED | A:126–128,341–345; R:303–319 |
| Rating success emits rating submitted and INSTALLATION_COMPLETED, clears cache, then callback | CONFIRMED | V:3285–3301. Event name is not independent proof of activation, access or payout |
| Rating failure routes parsed exception message to global toast | CONFIRMED | R:315–319; V:3303–3306,1265–1271 |
| submitRating has no in-flight guard; button has no loading/disable binding | CONFIRMED scoped absence | Complete function V:3272–3310 only guards ratingStars==0; complete button F:1329–1336. Search/read `isSubmitting`, `enabled`, `loading` in these ranges: no guard/binding. Concurrent calls are possible in this code; backend duplicate effects are not established |
| Selected stars are initially remember(0), separately copied into VM on tap | CONFIRMED | F:1281,1320,1332; V:3265–3269. No rememberSaveable or durable rating write appears in these ranges |
| Existing completed-step restore can select s33 | CONFIRMED | V:1000–1016,1197; graph-scoped VM and preference initialization N:759–777 |
| Home RATING_PENDING handler opens wizard, but primary eligibility suppresses it | CONFIRMED | H:97–104; C:181–217,318–333. Handler presence alone cannot establish reachability |
| Close saves current screen, not a rating operation receipt | CONFIRMED limited claim | V:1201–1204; N:692–704. Exact mutation recovery after process death is UNVERIFIED |
| Help callback tracks call event AND header opens Trustline dialer | CONFIRMED | F:1292; V:915–924; T:86–89; D:27–39. ACTION_DIAL asks user to place call; no resolver assignment or call completion is established |
| Rating completion does not directly trigger incentive popup | CONFIRMED client routing | N:667–675; comment assigns credit popup to credit-issued push, whose end-to-end path was not inspected |
| Authoritative receipt/result identity, freshness, safe replay and deduplicated side effects | UNVERIFIED | Current rating DTO/method A:126–128,341–345 carries neither identity nor typed result; R:312–319 reduces result to Unit or failure. No backend supplied |

Absence scope: inspected entire RateCustomerScreen and submitRating plus rating DTO/endpoint/repository branch; searched `rating|idempot|operationId|receipt` in InstallationViewModelNew and rating API references in core/network. No operation identity/receipt protocol appears in those exact rating paths. This is not a repository-wide or server absence claim. Shared interceptors/server implementation were not examined for deduplication.

## Current capability versus proposed dependency — routed, not designed

- Journey/renderer owner: running s33 and step-7 mapping exist; restored Home entry conflicts with explicit suppression (C:181–217). Prototype reopen is a proposed amendment, not shipped reachability. Workflow inventory's broad resume description cannot override this code.
- Platform/task/visibility owners: typed result, receipt distinction, durable identity, ordering/freshness, authorization changes, safe replay and downstream deduplication remain contract dependencies; Unit/error conversion does not provide them (A:341–345; R:312–319).
- Hierarchy/UI owners: the source is a flat rating surface and a separate existing exit sheet, not stacked bordered cards (F:1283–1339; E:45–111). Pending/unknown/partial/result surfaces are proposed additions.
- Help/resolution owner: a dialer route exists (D:27–39); task context transmission, offline call availability, completed-call outcome and terminal resolver are not proven. A help link alone cannot close J-RESOLVER.
- Measurement owner: existing completion event fires on rating API success (V:3290–3297); proposed ambiguity/recovery events and outcome measurements are not verified instrumentation.
- Architecture owner: docs/CLAUDE.md renderer and no-client-business-logic rules remain applicable; proposed schema-owned outcomes are not supplied by the inspected rating DTO.

## Documentation checked and limits

Read scoped docs/CLAUDE.md, install-flow/FEATURE_STATUS.md, relevant install Visual Spec v2.2.0 and foundation Component Registry v1.1. Status file describes older v3 drilldown/API-next history alongside later amendments; current API code takes precedence for this finding. Visual spec opening identifies a release-01 historical baseline; it is not runtime proof of this master SHA. Registry §§2.1/2.2 informed component lookup, not inference that the screen complies. Boundary Map and workflow inventory used as finding aids; actual source verified the rating/resume claims. No AGENTS.md was found in the scoped tracked file search. No broad deep-link/FPN/CT inventory undertaken; those routes remain J-ROUTES, outside this bounded final-rating proof.

## Open flags

- CD-NO-CAPTURE: no app/device run; CODE ONLY, no baseline PNGs.
- CD-SERVER: backend result/receipt/deduplication/authorization/freshness contracts unverified; backend source and approved contract evidence required.
- CD-REOPEN: code proves explicit Home suppression, not a working reopened route; owner amendment and later runtime verification required for proposal.
- CD-HELP: dialer exists; resolver and operational availability unverified.
- CD-DEPLOYED: supplied master dated November 18; deployed version and changes after this commit unverified. No remote fetch authorized.

## Milestones verified

Static evidence only: source chain from rating tap to POST and callback, Home suppression, step-7 mapping, dialer launch implementation established above. No observable runtime milestone verified.

## Failed / skipped

- Runtime/device/logcat, APK, screenshots: NOT RUN — endpoint explicitly interactive prototype + guidance, with no shared devices or production/network calls.
- Prebuild/compile/test gates: N/A — no app code changed and no build produced.
- Backend mutation/replay and downstream effects: NOT RUN / UNVERIFIED.

## Source index

- `F` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt`
- `V` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/viewmodel/InstallationViewModelNew.kt`
- `N` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationNavGraph.kt`
- `R` = `APP_BASELINE/core/data/src/main/java/com/wiom/csp/core/data/repository/RealInstallationRepository.kt`
- `A` = `APP_BASELINE/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt`
- `H` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/InstallDrilldownBody.kt`
- `C` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt`
- `T` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/LightTopBar.kt`
- `B` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/WizardCtaBar.kt`
- `E` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/ExitDialog.kt`
- `D` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/util/TrustlineDialer.kt`
- `W` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomButton.kt`
- `K` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/theme/WiomTokens.kt`


## Proposed contract and assertions (verbatim current I5 draft)
DRAFT — NOT LOCKED

# Surface Contract — final rating recovery

Version: trial proposal 1. Audience: CSP. Scope: interactive prototype + guidance. User-approved concept selection and procedural reuse are ADAPTED through MISSION_NOTEBOOK §5; final acceptance remains pending. This is a comparison deliverable, not new app canon. App docs/CLAUDE.md now routes new work through Figma + PRD, unlike original spec-author doctrine; SA-UPSTREAM-FORMAT remains recorded.

## §1 Response JSON — grouped by CSP question

| CSP question | Verified interface or dependency | Evidence |
|---|---|---|
| Can I record this rating? | Existing POST `/install/candidates/{id}/rating`, body `{"rating": 4.0}`, returns Unit | CODE_TRUTH A:126–128,341–345; R:303–319 |
| Was my precise action recorded? | SA-ENDPOINT-NEEDED: authorized typed result/receipt lookup and identity contract; no route invented | CODE_TRUTH current DTO/Unit limitation; Concept mechanisms 2–4 |
| What remains / may I act now? | SA-ENDPOINT-NEEDED: current assignment, eligibility, requirements, ordering/freshness and safe action schema | Journey §4–6; CD-SERVER |
| Can I recover after reopen or reassignment? | SA-ENDPOINT-NEEDED: durable authorized rediscovery and terminal resolver; Home resume amendment also needed | CD-REOPEN; J-RESOLVER |

The following JSON is **proposed simulator view data**, not an existing response, backend enum or promised route. All fields beyond verified rating request need owner contract approval. Local delivery observations are separate from business authority. Keys resolve through §2; no product string values here.

```json
{
  "task_ref": "fixture-task",
  "operation_ref": "fixture-same-attempt",
  "presentation": "unknown",
  "local_delivery": "uncertain",
  "inflight_kind": null,
  "authority": {
    "result": null,
    "version": null,
    "freshness": "UNAVAILABLE",
    "rating_editable": false,
    "remaining_step": null,
    "permitted_action": null
  },
  "labels": {
    "benefit": "install.rating.benefit.unknown",
    "result": "install.rating.result.unknown"
  }
}
```

Mapping decisions: presentation names mirror Journey's twelve states, not business states. Receipt is distinct from business result. Business eligibility/CTA visibility comes from authoritative schema; local transport may immediately withdraw duplicate activation, but cannot grant replay. Unknown/unsupported schema fails closed on writes while retaining escape. No direct OS-store projection, automatic polling, timing, callback or background-send commitment.

## §2 Label Key Registry

All keys below are proposed, not verified shipped label names. Copy-agent owns Hindi values. Placeholders are typed context: `position` one of the five rating positions, `selected` accessible selection state; `required_step` approved localized name of the actual authoritative on-site/customer requirement. No raw endpoint/schema identifiers enter product text.

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `install.rating.close` | Open inherited exit confirmation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `close`; Journey §4–6 |
| `install.rating.help` | Open existing user-initiated dialer | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `help`; Journey §4–6 |
| `install.rating.headline` | Existing customer-experience rating purpose | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `headline`; Journey §4–6 |
| `install.rating.scale` | Existing five-point rating direction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `scale`; Journey §4–6 |
| `install.rating.rating.accessibility` | Accessible rating position and selection | {position}, {selected} | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `rating`; Journey §4–6 |
| `install.rating.benefit.default` | Benefit of recording customer-experience rating | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.loading` | Retain selected work while its result is established | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.empty` | Locate authorized existing work without a replacement attempt | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.receipt-pending` | Obtain the existing result without repeating work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.unknown` | Recover existing result before repetition | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.offline` | Retain work; checking can resume when connectivity permits | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.stale` | Current confirmation is still needed | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.unavailable` | Keep unresolved work identifiable without resolution promises | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.error` | Understand permitted correction of the precise action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.blocked` | Understand current permitted action boundary | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.partial` | Distinguish recorded action from separately required work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.success` | Recognize the precisely recorded rating | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.result.loading.submit` | Local submission in flight; no server receipt claim | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.loading.lookup` | Read-only result lookup in flight; no mutation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.empty` | No usable authorized task/result; not rejection or completion | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.receipt-pending` | Receipt acknowledged; business result pending | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.unknown` | Outcome unknown, including lost response | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.offline.not-sent` | Known no-send while offline; no background-send promise | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.offline.uncertain` | Offline with uncertain earlier delivery; no rejection claim | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.stale` | Source-declared stale information; preserve newer confirmation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.unavailable` | Current result source unavailable; not rejection | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.error.correctable` | Authoritative rejection with permitted correction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.error.terminal` | Authoritative terminal rejection; no retry | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.permission` | Current permission prevents action; only authorized disposition | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.reassigned` | Assignment changed; no next-assignee details | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.cancelled` | Task cancellation observed; no claim about installation or payment reversal | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.prerequisite` | Required prerequisite prevents action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.unsupported` | Schema or supported route cannot establish permitted action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.partial` | Rating recorded; separate required work remains | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.success` | This rating authoritatively recorded; no wider success inference | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.remaining.on-site` | Name authoritative required customer/on-site step; screen exit does not grant departure | {required_step} | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `remaining`; Journey §4–6 |
| `install.rating.action.submit` | Submit chosen rating once | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.check` | Read-only check of existing result | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.refresh` | Read-only refresh of stale result | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.correct` | Return to authorized rating correction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.safe-replay` | Replay only under established safe contract | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.required-step` | Open supported authorized required step | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.recovery` | Open supported authorized prerequisite/permission recovery | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.work` | Navigate to existing work without a write | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.exit.heading` | Confirm leaving this screen | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-heading`; Journey §4–6 |
| `install.rating.exit.body` | Screen exit does not cancel operation, establish completion, or grant site departure; do not promise unverified durable recovery | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-body`; Journey §4–6 |
| `install.rating.exit.stay` | Dismiss sheet and retain same state | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-stay`; Journey §4–6 |
| `install.rating.exit.confirm` | Deliberately navigate to existing work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-confirm`; Journey §4–6 |

| `install.rating.result.blocked.storage-read` | Local prior-operation record unreadable or mismatched; block mutations, retain scoped help; never infer unsent | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |
| `install.rating.result.blocked.storage-write` | Durable local save failed before any send; explicitly unsent; block mutation and retain help | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |
| `install.rating.result.not-sent` | Online, known unsent; no authoritative rejection; reconcile before explicit same-attempt submit | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |

## §3 Invariants

| ID | Testable invariant | Authority |
|---|---|---|
| INV-1 | One logical rating attempt across repeated delivery/reopen; backend deduplicates all downstream effects | Concept 1–3; unverified CD-SERVER |
| INV-2 | Receipt/timeout/empty/offline never establishes business success or rejection | Journey §4 |
| INV-3 | Status check never invokes submit or happy-code validator and consumes zero happy-code attempts | Concept recovery paragraph; Journey §6 |
| INV-4 | Only current authorized schema permits writes; assignment/cancellation/permission updates withdraw stale actions | Journey §6 |
| INV-5 | Stale/late data cannot overwrite newer confirmed outcome; owning system resolves conflicts | Concept 4, boundaries |
| INV-6 | Recorded rating does not assert working internet, customer confirmation, activation, payout or whole-task closure | Journey success; Concept repository distinctions |
| INV-7 | Required on-site work remains visible when authorized; screen navigation is not site clearance or cancellation | Hierarchy remaining/exit; Journey §3 |
| INV-8 | One primary location; no retry under uncertainty or terminal rejection; no new attention/comms | Hierarchy; Component state matrix |
| INV-9 | Preserve baseline flat sections, rating context and existing exit sheet; no new result container | Component Spec |
| INV-10 | No silent loss of unresolved operation on escape/reopen; production continuity depends on verified contracts | Concept 7; J-RECOVERY/J-RESOLVER |

## §4 Behavioral Assertions

In each row, result suffix is under `install.rating.result.` and action suffix under `install.rating.`. Benefit uses `install.rating.benefit.<state>`. Every state retains close/help/headline/scale, five-star context and any authorized remaining requirement; no result in default. Selected rating is retained only if available and authorized. Only eligible default or specifically authorized correction permits editing.

| State | Result key suffix | Sole primary action |
|---|---|---|
| default | none | action.submit, valid selection and current eligibility only |
| loading | loading.submit OR loading.lookup | none |
| empty | empty | action.work if existing navigation available |
| receipt-pending | receipt-pending | action.check if supported/authorized/available |
| unknown | unknown | action.check if supported/authorized/available |
| offline | offline.not-sent OR offline.uncertain | none until supported authorized read-only lookup possible |
| stale | stale | action.refresh if authorized/supported |
| unavailable | unavailable | none until authorized supported check available |
| error | error.correctable OR error.terminal | action.correct OR action.safe-replay only if expressly authorized; terminal has no retry |
| blocked | blocked.permission / blocked.reassigned / blocked.cancelled / blocked.prerequisite / blocked.unsupported | action.required-step OR action.recovery only with supported authorized route; otherwise none |
| partial | partial | action.required-step if supported; else blocked |
| success | success | action.work; never submit |

BA-13: Every state Close/system Back opens existing exit boundary; Stay/dismiss returns to same state. Explicit exit navigates without submitting, cancelling or clearing unresolved work. Underlying screen is inert while sheet is open. A server result arriving during the sheet updates underlying truth without timed navigation.

BA-14: Lost response + reopen restores authorized same-attempt lookup before any mutation; simulated recovery is not proof of shipped Home reachability. Cancellation, reassignment and permission fixtures show distinct keys and never expose another assignee's data. No-send and ambiguous-send offline fixtures are distinguishable. Partial and all applicable states carry required-step meaning before navigation. Unsupported required-step route becomes blocked, not a dead CTA.

BA-15: Repeated taps during submit produce one simulator operation; app/server verification still required. Terminal rejection offers no retry. Correctable rejection permits only expressly authorized correction/safe replay. Result checking causes no financial, message, binding or happy-code side effects.

Conformance status: key/slot/state completeness mechanically checked; runtime, backend, Hindi fit and final acceptance PENDING. SA-ENDPOINT-NEEDED and SA-RENDERER-CONFLICT route to platform/renderer owners; no current payload supports this full schema. Carries H-OVERLOADED, H-EXIT-ID, U-SHIPPED-VS-DS, H-FOLD, CD-NO-CAPTURE, CD-REOPEN, J-HELP/J-RESOLVER and M-STEP-TIMING. App build gates N/A: documentation only, no device/network/app edits.

## Scoped external-review repair — proposal revision 2

Coordinator-authorized bounded repair; original draft retained as SC_DRAFT.v1.md. No lock or full-chain acceptance. The three registry additions above reuse `install-execution-wizard-rating.result` and match copy-owner OUTPUT.md. They are fixture presentation substates, not new backend enums, routes, containers or business states.

- Unreadable or mismatched local persisted operation record uses `install.rating.result.blocked.storage-read`, blocks all mutation and retains existing help/escape. Do not treat absent readable evidence as proof of no send.
- Storage-write failure known to occur before delivery uses `install.rating.result.blocked.storage-write`; it truthfully establishes unsent locally and blocks submission until persistence is safe. No server rejection is implied.
- Connectivity restored with known-unsent work uses `install.rating.result.not-sent`, retaining the same attempt. Perform authorized read-only reconciliation first; explicit same-attempt submit may then be enabled only with safe persistence, current authorization/eligibility and reconciliation establishing that submission is legal. No automatic replay, new attempt or happy-code invocation. This refines BA-14/BA-15 and INV-1–4, not their authority requirements.
- A confirmed rating remains a historical fact if freshness later degrades. The existing flat result slot may render two keyed text parts: `install.rating.result.success` plus `install.rating.result.stale` or `install.rating.result.unavailable`, with no fabricated timestamp. The qualifier states limits of current retrieval; it does not withdraw the confirmed rating or authorize replay. INV-5/6 apply. No new result slot or container.

Storage read/write wording exceeds the existing single-body 50-character review envelope per OUTPUT PC-COPY-STORAGE-FIT. This is a flagged fit review exception, not permission to truncate truth or a changed hard component limit. Hindi stays copy-owner controlled; render/large-text verification and final human acceptance remain pending.

## Integration boundary
Use this as requirements discussion with task/platform/visibility and app owners. Existing API returns Unit; prototype fixture outcomes cannot be wired as though current server responses. Keep screen-local submission guards separate from backend identity and side-effect deduplication. Read-only result lookup must be implemented and authorized before exposing it; do not reuse happy-code validation. Preserve existing Home ordering and explicitly review RATING_PENDING eligibility amendment. Android runtime capture, repository checks and backend tests remain required if this proposal proceeds to code. See MEASUREMENT_SPEC.md and evidence/check-results.json for proposed production checks versus executed simulator checks.


See EXTERNAL_REPAIRS.md for scoped local recovery refinements and executed evidence.
