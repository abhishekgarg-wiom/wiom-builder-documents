I wrote `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/00-core.md`. It is 4,375 words by `wc -w`, under the 5,000 budget. The header says DRAFT, not LOCKED, as of 2026-10-01, and tells the reader to read it with `USING-WORKFLOW-CONTEXT.md`.

- **Sections:** it has all nine sections from the template, in order.
- **Journey table:** one row per stage, eight in all, each linking to its card with a relative link (`stages/01-01-start.md` through `stages/08-08-after-recovery.md`). The table also gives who acts and which system owns the truth. The states that matter across stages appear once, each with its identifier in backticks.
- **Driving mechanics:** 14 mechanics, each labelled deliberate, accidental or intent unknown, with the code signal in plain words and a link to its stage.
- **Problem map:** it covers every stage and flags all 61 requested landmines with **LANDMINE** (62 occurrences, counting the one in the legend). A check found every one present.
- **Issue ids:** every ISS id in the core exists in `issues.md`. The core also lists every S1 issue that is not a landmine (01, 07, 23–28) under its stage.
- **No code references:** no repos, file paths, routes or SHAs. Four parameter identifiers each appear once, where they are defined: `AWS_SCHEDULER_ENABLED`, `recovery-max-window-seconds`, `recovery-payout-amount-paise` and `IVR_USER_CONNECTION_ENABLED`.
- **Vocabulary:** follows the terminology file: "Wiom Finance team", "Wiom Ops team", "Wiom CX user", and no "ticket" or "complaint". Nothing is called "fixed" or "required".

Decisions for whoever reviews this:
1. **Four landmines conflict with `issues.md`.** I flagged ISS-NBREC-111, 115, 123 and 125 as landmines because the task asked for it. In `issues.md` they are S3 rows with no LANDMINE marker. The template checklist wants landmines flagged in both files, so either `issues.md` gets these four marked or the core drops the flag.
2. **Four issues are mentioned but not flagged.** ISS-NBREC-136, 144, 146 and 149 appear in the problem map as "S3, trust/integrity-adjacent", not as landmines. The task's own note says to flag them only if they are promoted, and they have not been.
3. **One label disagrees between sources.** I labelled the recovered connection staying open (mechanic 12, ISS-NBREC-07) as accidental, following stage card 8: the removed timer's named replacement signal has no producer. The ISS-NBREC-07 entry in `issues.md` calls it intent unknown, so the two files disagree.
4. **The task text contained stray script output.** One line read "None of the 25 assigned issues are S1 or S2…". It was not an instruction, so I ignored it.