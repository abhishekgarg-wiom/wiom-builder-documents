# org-context — where the layer lives

**Ruled 2026-10-21 (Ashish Agrawal):** the org-context layer (Wiom's company, strategy, OS and workflow context, the "OS of Wiom") is **not copied into this builder**. It is the `context/` folder of this repo, `wiom-tech/wiom-builder-documents`, read at `../../../context/` (relative to the V1.0 root, `csp-design-builder/`).

- **In the repo:** `csp-design-builder/` sits inside `Wiom Unified Design Builder (C+I) V2.0/`, so `../../../context/` is the repo's `context/`.
- **Through the Wiom Builder:** the plugin checks out this folder and the repo's `context/` side by side, at one pinned commit, under `wiom-builder-agents/` in the builder's working directory. The same `../../../context/` path resolves there.
- **Never read:** any path containing `/_archive/`.

## What a mission records

The commit it reads, in the notebook's `Org context:` line: the commit named in the Wiom Builder case block, or `git rev-parse HEAD` of the checkout. It never changes mid-run; a run in progress keeps its commit (`00-shared/README.md`, "How to change a shared item", step 5).

## Ownership and precedence

Not ours to edit: governed external canon, changed by the context owners in the repo. `context/context-index.md` sets the load order and "When two files disagree" for the set; cite it, never restate it. A run that finds a fault proposes it in notebook §10 Learning. Each file's own status line governs; the Boundary Map (`README.md` here) quotes statuses as read at `df0c678a` (2026-09-28) and the file wins where they differ.

## History

Until 2026-10-21 this folder held a verified 17-file snapshot of `context/` at `df0c678a` (`org-context/`, with a `SNAPSHOT.md` record). It was removed when the layer went live; `CHANGELOG.md` has the entry.
