# CHANGELOG — Wiom Unified Design Builder (C+I) V2.0

## 2026-10-15 — v1.0 DRAFT, built

- Created the folder: one home for the CSP and Customer design builders.
- Copied `Wiom Design Builder V1.0 (C+I)/` (this repo @ `4d765e6`) to `csp-design-builder/`, byte-identical, 181 files. The original stays in place.
- Copied `Wiom Customer Design Builder V1.0 (C+I)/` (`rukmumvatsalya/wiom-customer-design-builder` @ `98c4cf1`) to `customer-design-builder/`, byte-identical, 266 files.
- Vendored Dhruv's `wiom-problem-diagnosis` skill (this repo @ `4d765e6`) to `00-router/skills/wiom-problem-diagnosis/`, byte-identical, 6 files.
- New: the Router Agent (`design-builder-router`), its `ROUTING.md` format, `routing-critic-agent`, `sync-builders.sh`, and this folder's README, RUN_PROMPT and MANIFEST.
- No file inside either builder was changed.
- Cold review applied before first use (same day): the hand-off passes only the verbatim request; the diagnosis enters C1 through the builders' own problem-diagnosis §5 (the owner's answers, or evidence); the D1–D5 mapping is stated as partial, with D3.4 named; side rules reduced to two signals with an ordered table; carry-over duties (§3.1) added so returns and two-sided runs still fire after hand-off; critic checks K1, K4–K9 aligned.

## 2026-10-15 — moved into its home

- This folder now lives at `Wiom Design Builder V1.0 (C+I)/` and replaces that folder's old top-level contents, so the builders are not duplicated in the repo.
- The CSP builder moved from the folder's top level into `csp-design-builder/` as a pure rename (181 files, 100% similarity), so its git history follows it. Its contents did not change. It is no longer a copy; `sync-builders.sh` now checks only the Customer builder and Dhruv's skill.
- Wording: "Unified folder" became "this folder" throughout; README decision 1 recorded as ruled.
- Outside this folder: `skills/product/workflow-context/SKILL.md` now names both builders' `org-context` snapshots as derived copies.

## 2026-10-15 — renamed to V2.0

- The folder `Wiom Design Builder V1.0 (C+I)/` is renamed `Wiom Unified Design Builder (C+I) V2.0/` (a pure rename; contents and history unchanged). The two builders inside keep their own V1.0 names.
- Titles, the router's and critic's status lines (now v2.0 DRAFT), and folder-name references updated; entries above keep the name in use at the time.
- README: a note that this folder's V2.0 is not the builders' "V2 = Figma".
- Outside this folder: `skills/product/workflow-context/SKILL.md` points at the new name.
