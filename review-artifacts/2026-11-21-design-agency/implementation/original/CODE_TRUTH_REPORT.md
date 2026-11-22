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
