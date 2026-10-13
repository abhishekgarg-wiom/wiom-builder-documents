# org-context — snapshot record

**Status of this record:** v1.0 DRAFT — awaiting Ashish Agrawal's lock. It says where the files came from and grades none of them. Short paths below are relative to this folder, `00-shared/rulebook/org-context/`.

## Provenance

- **Source:** repo `wiom-tech/wiom-builder-documents`, folder `context/`, commit `df0c678ad9811aa448bb27044e854511df5f6182` (2026-09-28).
- **Excluded:** every path containing `/_archive/`. Nothing else.
- **Verified 2026-09-28 21:25:** `git hash-object` of each file equals its blob SHA-1 in that commit's tree (not truncated). 17 of 17 match; the tree has no other non-archive file under `context/`.

| Files | Bytes (`wc -c`) |
|---|---|
| `context-index.md` | 5786 |
| `organisation/`: `WIOM_ORG_CONTEXT.md` · `SOURCES_AND_DECISIONS.md` · `GETTING_STARTED_CHECKLIST.md` | 44722 · 18528 · 15230 |
| `00-global-context/`: `00-Wiom-Company-Context.md` · `01-Wiom-Market-Context.md` · `02-Wiom-Strategic-Tradeoffs.md` · `03-Wiom-Platform-Overview.md` | 12035 · 6278 · 5868 · 10703 |
| `00-global-context/`: `Wiom-Operational-Terminology.md` · `Wiom-System-Terminology.md` | 27164 · 12449 |
| `01-solution-context/`: `10-Wiom-Systems-Thinking.md` · `11-Wiom-Customer-OS-Principles-WIP.md` · `12-Wiom-CSP-OS-Principles-WIP.md` | 20750 · 15266 · 17357 |
| `01-solution-context/`: `13-CSP-Persona.md` · `14-Customer-Persona.md` · `15-Wiom-Evidence-Principles-WIP.md` | 8998 · 9386 · 7030 |
| `02-workflow-context/netbox-recovery.md` | 124795 |

## Ownership

Not ours to edit: governed external canon. The builder-documents context owners change it in the repo (named ownership is still a setup item: `organisation/SOURCES_AND_DECISIONS.md`, "Maintaining authority"). `context-index.md` sets load order and "When two files disagree" for this set; cite it, never restate it. A run that finds a fault proposes it in notebook §10 Learning.

## Status

Each file's own status line governs; copying it here upgrades nothing. None says LOCKED. Ten say "Working draft" or "DRAFT"; the terminology pair say "v0.5, 23 August 2026"; the tradeoffs file says "Reviewed 23 August 2026."; `WIOM_ORG_CONTEXT.md` says "source-grounded working synthesis". The index, the sources register and the checklist have no status line. The Boundary Map (`00-shared/rulebook/README.md`) quotes each by row.

## How to re-sync

1. Take the **whole** folder at one new commit; never single files.
2. `gh api "repos/wiom-tech/wiom-builder-documents/git/trees/<commit>?recursive=1"`: check `truncated` is false; keep blobs under `context/` with no `/_archive/`.
3. Fetch each: `gh api repos/wiom-tech/wiom-builder-documents/git/blobs/<sha> -H "Accept: application/vnd.github.raw"`. Remove files the tree dropped. Keep this file.
4. Verify `git hash-object` = tree SHA for every file, and the counts match.
5. Update this record and the changed Boundary Map rows. Log it in the root `CHANGELOG.md` (`date "+%F %H:%M"`): old and new commit, and which runs used which.

A run in progress keeps its commit (`00-shared/README.md`, "How to change a shared item", step 5).

## What a mission records

Each mission records in its `MISSION_NOTEBOOK.md` the snapshot commit it read (now `df0c678a`); the sources register asks a mission to record the exact sources it read.
