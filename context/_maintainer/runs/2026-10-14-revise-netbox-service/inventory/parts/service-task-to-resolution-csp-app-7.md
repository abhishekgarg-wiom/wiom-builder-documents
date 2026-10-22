# Candidates for csp-app-7 (service-task-to-resolution): follow-up for items the first readers left under "Not read"

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| — | **CSP app (`wiom-csp-app`): follow-up** | | |
| label | restore labels | restore | `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label | netbox swap labels | swap | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| viewmodel | NetBoxSwapViewModel (every on* handler the swap screens call) | swap | `wiom-csp-app/feature/netbox/` (find `NetBoxSwapViewModel.kt`) |
| screen | RestoreDrilldownContent sections (ConnectionDetailsSection, ScheduleSection, ExecutorSection, ContactSection) | restore | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt` |
| viewmodel | RestoreViewModel (is it reachable? the only caller of diagnose-fault) | restore, diagnos | `wiom-csp-app/feature/home/` (find `RestoreViewModel.kt`) |
