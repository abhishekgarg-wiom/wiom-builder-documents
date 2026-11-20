---
name: wiom-csp-build-review-handoff
description: Turn a CSP app design into a built mock APK, Maestro captures, a review board and a dev-agent hand-off without the user running a terminal, avoiding the pitfalls hit on CSP Availability R1.
---

# Build, capture, review and hand off a CSP app feature (lessons from R1)

Use after the design is settled (see `wiom-csp-design-learnings` and `wiom-csp-app-screen-patterns`).

## Order of work that worked

1. The Figma change, carried to every flow.
2. Record the decisions (V-n, Figma node ids, counts).
3. Code in a worktree.
4. Build and capture with one click.
5. Look at every capture; fix and re-capture.
6. The spec MD.
7. The review board, made by a builder subagent; verify every tab.
8. Publish (ask first if the artifact is public).
9. The dev hand-off MD, zip and APK.
10. Linear and Slack drafts.

## 1. Environment (Vikash's set-up)

- **Repo.** The repo is `/Users/vikash/wiom-csp-app-apr09`. Work in a git worktree (R1: `csp-availability-build`, branch `csp-availability`), never the main checkout. In the worktree, git needs `--git-dir=<repo>/.git/worktrees/<name> --work-tree=.`.
- **`device_bash`.** A Linux VM with the folder at `~/mnt/<folder>`. It cannot run Gradle or the emulator for the Mac. Deleting is blocked, so move files into `_old/` instead. Files more than 7 folders deep cannot be staged: copy them to a shallow folder first. Don't retry downloading a Kotlin compiler (blocked).
- **Builds.** Vikash runs no terminal commands. A build is a temporary Gradle task appended to the root `build.gradle.kts`, plus one click on Android Studio's Run button.
  - Computer use is "click" tier: use coordinates; `element_index` is refused when the window is on another Space. Grants expire after about 30 idle minutes: resolve and request again.
  - Back up `build.gradle.kts` before the change and restore it after; check with `git diff --stat`.
  - The task R1 used, with the run configuration "csp-availability-build [r1Walkthrough]" selected:

```kotlin
tasks.register<Exec>("r1Walkthrough") {
    dependsOn(":app:assembleMockDebug")
    workingDir = rootDir
    val override = file("build/r1v2-flows.override")   // e.g. "A,N,P"; empty = all flows
    val flows = if (override.exists()) override.readText().trim() else ""
    commandLine(listOf("bash", "tools/r1v2_capture.sh", "--after-build") +
        (if (flows.isNotEmpty()) listOf("--flows", flows) else emptyList()))
    isIgnoreExitValue = true
}
```

- **Capture script.** It logs to `build/<feature>-build.log`; poll it with `grep -a` for PASS, FAIL and the final result line. It copies the APK into `build/`, not Downloads (macOS asks permission there). It cold-boots the emulator (`-no-snapshot-load`) on every run, because Mac sleep breaks adb and the emulator mid-run.
- **APK identity.** MD5 the APKs: unchanged code gives byte-identical APKs. Say so when captures come from several builds.

## 2. Maestro capture pitfalls

- **Transitions.** Use `extendedWaitUntil` on the transition id with `optional: true` and a timeout longer than any mock delay, then `waitForAnimationToEnd` (timeout 300), then `takeScreenshot`. R1's sending flow waited 6 s for a 6 s mock send and missed it (N01t).
- **Drawer.** Back on the open drawer can leave the app. Close it by tapping the scrim.
- **Mock debug state.** It survives runs, because `install -r` keeps app data.
  - A flow that sets a debug state must reset it at its end.
  - A failed run leaves the state set, so the next run's captures are wrong while its flows still pass. R1: a leftover "Frozen (Quality)" spoiled A07, P01 and P06.
  - Start every run from a known state.
- **A passing flow does not prove the picture.** Flows assert what they need, not what must be absent. Look at every capture (contact sheets) before publishing.
- **Byte-identical captures are information.** A "bottom" equal to its "top" means the screen did not scroll; before = after means the change did nothing (R1: I05 = I01).
- **One state flow.** Keep transient UI state (the transition) in the single state flow the screen reads. Two flows raced in R1 and the काम की स्थिति transition never showed.
- **Names.** `<Case><nn>[t]_<what>` (t = transition). Keep names stable across rounds so boards can pair them.

## 3. Figma (`use_figma`)

- Call `create_session` first. Run `search_design_system` before building; use DS components and Material Symbols Rounded, never emoji.
- Call `setCurrentPageAsync` at the start of every script.
- `findAll` on a fresh clone does not descend into instances: walk `.children`.
- Cloning a flow-start frame duplicates its `flowStartingPoint`: rename or reorder it.
- "।" and mixed Devanagari/Latin text need Noto Sans Devanagari per run (a setMixed helper).
- Keep rows at a fixed pitch (R1: 480). Label taps ("after 1.2 s" on transitions). When a section grows, shift the ones below and update the read-me.
- Recount rows and screens after every change and copy the count everywhere. R1's MD kept 177 screens after the page reached 182.

## 4. Review board (the format Vikash approved)

- One artifact made by the builder's visual-render lane (a subagent), with the v2 board's ten tabs: Overview · Open questions · Cases · Flow board · App screens · App prototype · Wiom Hub · Findings · Test log · What changed from the previous round.
- **Cases tab (Vikash: "perfect").** A sticky case bar; groups by entry point (☰ menu, chip, edge cases). One card per case: letter, title, Figma rows and link, screen count, then a horizontal strip of every capture in order (170 px) with a caption under each; tap to enlarge.
- Write captions from what each capture shows; mark byte-identical captures "same as". Say which run and build each capture came from.
- Republishing a public artifact needs the user's explicit OK: the permission check blocks it otherwise.

## 5. Dev hand-off

- **One MD for their coding agent.**
  - A read-first section: build steps, how the reference screens were taken, a definition of done (screen-by-screen match with the reference screens).
  - The spec.
  - The complete reference source, verbatim.
  - Every shipped-file change as a diff against `origin/master` (the feature branch is not pushed).
  - Both string bundles.
  - The Maestro flows.
  - The reference-screen list.
- **Package.** Zip the MD with the reference screens (PNG 1080 × 2400). Send the reference APK beside it.
- **Carried sections.** Re-check every table carried from the previous round's MD against the new decisions. In R1 the state matrix's Available row, the regression line and the Figma count went stale.

## 6. Sharing

- **Linear.** Posts go out as the user's account. Tag the people they name; show the draft first; post only on "post". File uploads fail from here: `storage.googleapis.com` is not on the allowlist, and the browser tool uploads at most 3.8 MB. Give the user the text and let them drop the files in.
- **Slack.** The connected account may be someone else's (R1: Saad's). Draft the message for the user to paste.
