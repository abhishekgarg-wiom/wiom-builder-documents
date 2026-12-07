# Customer starting flow — homepage to the number page (3 Nov 2026)

The customer app's setup on a fresh AVD, then the first screens a new customer sees, in Hindi and English. It is where a customer flow starts; a run adds its own steps after `number`. Run on 3 Nov 2026 against `wiom-qa-debug-2026_11_03-qa-3116.apk` (com.i2e1.wiom_gold, versionName 2026_11_03-qa, versionCode 3116), built from `wiom-tech/customer-app-kotlin` @ `be7d3d6` with `./gradlew assembleQaDebug -PwiomEnvGate=false`, on the read-only `Wiom_Test` AVD (1080 × 2400, 420 dpi). `build_handoff.py` built a page from the captures, and parity was **PASS**. It creates nothing: no number is typed, no OTP is requested.

| File | What it is |
|---|---|
| `flow-input.json` | The flow that was run: setup, homepage, number page, the language toggle both ways, Back |
| `flow.json` | What `capture.py` recorded: 3 screens (`home`, `number`, `number_en`), 4 links |

The screenshots and UI dumps are not kept here, because they are large and specific to the run. Re-run the flow to regenerate them.

**Continuing past `number`.** Login needs a phone number and an OTP. Type the number with `{"shell": "input text <number>"}` after tapping `{"resource_id": "login_phone_input"}`, then tap `login_phone_get_otp`. Use only a number from the app team's QA pool, with the person's say-so (`../../SKILL.md`, "Test data"). Never a real customer's number, and never the hint sheet's offer, which is the device's own number.

What this run taught, now in `../../SKILL.md`:
- **`monkey … LAUNCHER` can open the wrong app.** Debug builds include LeakCanary, which adds a second launcher activity ("Leaks") to the same package, and the first run opened it. Start the app with `am start -n com.i2e1.wiom_gold/com.wiom.app.MainActivity`.
- **A qaDebug build made with `-PwiomEnvGate=false` has no environment picker.** The first screen is the notification prompt, answered here with "Don’t allow", the narrowest answer.
- **Google's phone-number hint sheet opens over the number page** on a Play Store AVD and offers the device's number. The flow presses its Cancel, so no number is shared.
- **The homepage is drawn from an SDUI asset** (`assets/sdui_location_home.json`), so its ids and strings are in that JSON, not in the decompile. `apk_truth.py --grep new_connection_btn` found nothing; `unzip -p APK assets/sdui_location_home.json` does.
- **`maestroId` tags come through as bare resource ids** (`new_connection_btn`, `app_bar_lang`), so `resource_id` selectors work in both languages.
- **`apk_truth.py` on this app**: `label_keys` 0 and an empty token block, as `../../SKILL.md` says. The theme is decompiled at `com/wiom/core/common/theme/WiomTextStyle.java` and `ColorKt.java`.
- **The capture caught a test that disagrees with the build.** The number page's consent line reads "…नियम और शर्तों और गोपनीयता नीति से सहमत होते हैं" in the APK and in `BookingStrings.kt`, while the app's own Maestro flows `consent_shown_on_empty_number_page.yaml` and `consent_switches_to_english.yaml` assert "नियम एवं शर्तों". That is a finding for the app team, of the kind this skill exists to surface: the capture shows what the build does, whatever a spec or a test says.
