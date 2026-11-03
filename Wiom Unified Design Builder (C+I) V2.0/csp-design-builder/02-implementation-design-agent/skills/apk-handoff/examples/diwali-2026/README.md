# Worked example — Diwali ₹200 banner (3 Nov 2026)

Vikash's mock build `wiom-csp-mock-diwali.apk` (com.wiom.csp.mock 1.1.69-mock, versionCode 91), checked against Mukul Yadav's *Installation Ability Support Engine* PRD v0.7.1. Published page: https://claude.ai/artifact/L62ATCKPFtB7G6fnZnxjNi

| File | What it is |
|---|---|
| `flow-input.json` | The flow that was run: setup to get past login, then FPN → banner → Chrome → Back |
| `flow.json` | What `capture.py` recorded, plus the three blocked screens added by hand |
| `handoff.json` | The written content: sources, APK-vs-spec rows, copy checks, PRD gaps, checklist, questions |

The screenshots and UI dumps are not kept here, because they are large and specific to the run. Re-run the flow to regenerate them.

What this run taught, now in `SKILL.md`:
- **A stale UI dump looks like a real one.** `uiautomator dump` fails on screens that never go idle and leaves the previous file behind. `capture.py` deletes the file first and checks the "dumped" reply.
- **The mock build's login only returns home when home is under it on the back stack.** On a fresh AVD that happened only on the path permission prompts → battery gate → relaunch → 🐛 debug login. Pre-granting every permission skipped the gate and broke it.
- **A mock build can still call live services.** Opening the install drilldown fetched an IVR PIN from a live endpoint, got HTTP 401 and logged out. That blocked the drilldown and both sheets, and the page lists them as blocked with the log line. Offline, the build stopped taking input after its PayG sheet.
- **Builder screenshots can come from another build.** Here the FPN mock data (24 m, Sharma dairy) and the banner position differed from the APK (250 m, Hanuman Mandir, banner below the card). The compare overlay shows both.
