# Shipped Baseline — final installation rating

Evidence class: **CODE-DERIVED / CODE ONLY**. Read-only baseline `master` @ `1f4e642c386470c9febd0cb378f1312c0f473739`, commit 18 November 2026 18:30:54 +05:30; inspected 21 November 2026. This is the supplied baseline, not proof of the deployed build. Every abbreviated citation below resolves through the source index and is at this SHA. No network, app execution, APK or screenshots.

## install-execution-wizard-rating — RateCustomerScreen, F:1276

Renderer selection: running wizard OTP success navigates to Rating (N:648–654); Rating route invokes this composable (N:658–678). No feature flag in this route. Captured build value: N/A, not run. `completed_step=7` maps to s33 (V:1197), but Home suppresses the RATING_PENDING primary action (C:191–217).

Frame: full-screen flat Column with bgScreen; light header, body weighted to fill remaining space, bottom CTA (F:1283–1339). Body horizontal gutter `lg=16dp`; vertical arrangement `md=12dp` with an additional md spacer between explanation and stars (F:1295–1316; K:430–432). No card container is present in this function.

| # | Element | Component / citation | Title key | Visibility / contents |
|---|---|---|---|---|
| 1 | Close and Help | LightTopBarWithTitle T:42–98 | Inline bilingual Close / Help | Close 48dp box with 24dp icon; Help 48dp box; system Back invokes same close handler |
| 2 | Heading | Text inside header T:102–117; F:1287–1290 | Inline `WiomLabels.pick`, no named key | “अब आप भी अपना अनुभव रेट करें”; headingLg |
| 3 | Scale explanation | Text F:1302–1309 | Inline pick | “5 यानी अच्छा, 1 यानी बुरा”; bodyLg / textSecondary |
| 4 | Five stars | Row + StarOption F:1313–1324,1343–1364 | None | 1–5; 64dp tap boxes, 56dp icons; selected through local rating, warning tint versus strokeSecondary |
| 5 | Conditional bottom bar | AnimatedVisibility + WizardCtaBar F:1327–1337 | Inline pick | Appears with fadeIn only after rating > 0 |

Bottom bar: one full-width Primary Standard WiomButton, “होम पेज पर जाएँ”, calls updateRating then submitRating before navigation (F:1329–1335; W:77–85). Standard height 52dp (W:104; K:523). WizardCtaBar applies navigation insets and lg/md/lg/xl padding, values 16/12/16/16dp (B:31–42; K:430–432). It passes neither loading nor enabled override; defaults are loading=false, enabled=true (W:83–85). Current function has no dedicated receipt/uncertainty/result region (F:1276–1340).

Captures: **none — CD-NO-CAPTURE**. No visual-parity, accessibility, layout-fit or live behavior verdict.

## Existing exit sheet — ExitDialog, E:41

CODE ONLY at same SHA. X/system Back sets showExitDialog, RenderDialogs opens ExitDialog (N:677,688–705; T:48). ModalBottomSheet, fully expanded, dialogBg and dialog top corners; xxl gutters, xl spacing (E:45–57).

| # | Element | Component / citation | Key / content |
|---|---|---|---|
| 1 | Warning | Box + WarningAmber E:59–71 | 56dp circle / 28dp icon |
| 2 | Heading and body | centered Text E:74–89 | exit_dialog.title, exit_dialog.body |
| 3 | Stay | full-width Primary WiomButton E:99–104 | exit_dialog.stay; dismisses sheet |
| 4 | Exit | full-width Tertiary WiomButton E:106–111 | exit_dialog.confirm; invokes exitSetup and pops wizard |

Exit persists current route and releases router config resources (V:1201–1213); this is route continuity, not demonstrated durable rating-command continuity. No new sheet is established by the proposal baseline. Help launches an external phone dialer (D:27–39), whose UI is outside this app baseline. Captures: none, CD-NO-CAPTURE.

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
