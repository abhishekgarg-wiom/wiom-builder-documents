# Small changes after a gate
> **In plain words** · The quick ways to make a small change a person has already ruled: copying their ruling into a spec row, a small change by the operator's own hand, and a words-only change by script.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of phase 2 (`01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-2-main-journeys.md`), moved here; it holds in phases 2, 3 and 4. Section and rule numbers point into the core file.

**Every change retests only what moved** (R15): the narrowest rebuild, a recapture of only the screens the change can touch (`capture_run.py diff`, or `words` for a words change), and each check lane re-run only if its inputs changed, on the changed screens and lines. A full end-to-end capture or check round runs once per pass, at its first build, or when a person asks.

**A row that only copies a builder's ruling.** A spec cell whose new value is a number or word the builder ruled (a size limit, a length), with no new key, check or screen, may be written by the operator without launching spec-author; log it `REPAIRED <file> <row> — copies RULING <ts>`. It is locked by the builder's words like any carried-out change.

**A small ruled change, by the operator's pen** (in phases 2, 3 and 4; about 3 minutes instead of 12). A change of look or words that a person has ruled, touching at most about two spec rows and one app file, may be made by the operator holding the lanes' pens (§3: `LAUNCHED <lane> (<stage>) — pen held by the operator`) instead of relaunching them. Their rules bind; the words are copy-agent's or the builder's own (never copy's pen, §3); the file's checks, the words checks and the narrowed rebuild and recapture run as for any change. Anything wider goes to the lanes.

**A change of words only takes no build lane.** When a change asked at a gate touches only the words (copy re-resolves keys that already exist in the app; no spec row other than the words or a size limit changes), the operator does it by script: copy writes `OUTPUT.md` (the old one kept under its timestamped name), then `python3 01-solution-to-design-agent/checks/words_sync.py apply --old <old OUTPUT> --output <app>/OUTPUT.md --repo <clone> --base <base commit>`, commit on the run branch, build (override 13), `emu.sh fresh`, and F9 recaptures only the screens that show those keys. Anything the script reports `FOR UI-BUILDER` (a new key, a string found zero or several times) goes to ui-builder scoped to just those keys. Log `REPAIRED <app> words — words_sync, <n> keys` .
