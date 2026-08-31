# wiom-builder-documents

**All design documents live in one folder: [`Wiom Design Builder V.0/`](<Wiom Design Builder V.0/>)** — agents, skill lanes, doctrines, project documents, and the exemplar design run. Start with its [MANIFEST.md](<Wiom Design Builder V.0/MANIFEST.md>).

Consolidated Aug 31 2026 by Ashish Agrawal's ruling: the former top-level `agents/`, design-lane `skills/`, `context/`, and `builder-project-docs/` were folded into that single folder. When the system changes meaningfully, the folder is re-cut as V.1.

Everything else in this repo is infrastructure, not design documents:
- `plugin/` + `.claude-plugin/` — the installable **wiom-android** Claude plugin (generated symlink view; agents resolve into `Wiom Design Builder V.0/agents/`). Rebuild with `./scripts/build-plugin.sh`.
- `skills/` — non-design skill taxonomy (android/figma build skills under `code-generation/`, the design system under `design/`, plus analytics/product/testing placeholders).
- `runbooks/`, `scripts/` — operational helpers.
