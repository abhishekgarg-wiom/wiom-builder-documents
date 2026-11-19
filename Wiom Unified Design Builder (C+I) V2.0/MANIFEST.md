# MANIFEST — Wiom Unified Design Builder (C+I) V2.0

503 files outside the two generated packages (counted 2026-11-13): 13 new (the router layer and this folder's own documents), 193 in the CSP builder (moved here on 2026-10-15 and edited here since; its 18-file org-context snapshot was removed on 2026-10-21, see `csp-design-builder/00-shared/rulebook/ORG-CONTEXT.md`), 297 copied byte-identical (the Customer builder, 291, and Dhruv's skill, 6). The two builders' own `MANIFEST.md` files list every file inside them.

## Sources

| Part | Source | Commit | Files | Check |
|---|---|---|---|---|
| `csp-design-builder/` | **Home, not a copy.** The former top level of this same folder, moved down one level as a pure rename (2026-10-15), so `git log --follow` reaches its history | from `4d765e6` | 181 | 181 renames at 100% similarity |
| `customer-design-builder/` | `rukmumvatsalya/wiom-customer-design-builder` · `Wiom Customer Design Builder V1.0 (C+I)/` | `98c4cf1` (2026-10-14) + its open PRs #1 and #2 | 291 | byte-identical to that repo's branch `implementation/apk-handoff` @ `b6c12a6` (PR #2, which contains PR #1). Ahead of its `main` by the two-concept change and the leading-metric proof (2026-10-26), the build and handoff stages I11 and I12 (2026-11-03) and their app-repo and review-file change (2026-11-13); see "Recorded exceptions" below |
| `00-router/skills/wiom-problem-diagnosis/` | `wiom-tech/wiom-builder-documents` · `skills/product/wiom-agents/wiom-problem-diagnosis/wiom-problem-diagnosis/` (Dhruv Mathur; the unpacked `.skill`) | `4d765e6` (folder last changed `acc1366`, 2026-09-25) | 6 | byte-identical (`diff -r`) |

Re-check any time with `00-router/sync-builders.sh` (exit 0 = both copies identical). Re-sync with `--sync`, then update this table and `CHANGELOG.md`, then rebuild the packages (`python3 00-router/split-packages.py --build`).

**Never edit a copied file here.** A fix to `customer-design-builder/` goes to Rukmum's repo, and a fix to Dhruv's skill goes to `skills/product/wiom-agents/`; then it is synced in. `csp-design-builder/` is edited here directly, under its own rules.

**Recorded exceptions.** The customer copy is ahead of `rukmumvatsalya/wiom-customer-design-builder` `main` in two ways, each open there as a PR with the identical change.

1. **2026-10-26.** Ashish Agrawal ruled that both builders share one conceptual architecture, and that the customer side of it lands in this repo first. So `customer-design-builder/` carries the two-concept change and the leading-metric proof (its own `CHANGELOG.md`, both 2026-10-26). In the source they are [PR #1](https://github.com/rukmumvatsalya/wiom-customer-design-builder/pull/1).
2. **2026-11-13.** Ashish Agrawal asked that every implementation run, on either side, builds its APK from the app's own repo and makes the handoff page and its review file from that APK. The customer side of that (stages I11 and I12, `customer-ui-builder`, `customer-apk-handoff`) existed only as [PR #2](https://github.com/rukmumvatsalya/wiom-customer-design-builder/pull/2) in the source, open since 2026-11-03 and stacked on PR #1. So it is copied here ahead of the source too, with the 2026-11-13 change added to that PR.

`CUSTOMER_REF=origin/implementation/apk-handoff 00-router/sync-builders.sh` prints `ok` for both copies. Until both PRs merge, `sync-builders.sh` against `origin/main` reports `DRIFT customer-design-builder` — expected, not a defect — and `--sync` must **not** be run against `origin/main`, or it would erase these changes. Once they merge, run `sync-builders.sh` (it should print `ok` with no `--sync` needed), then update this table's commit and file count. While the default check stops at that first DRIFT, check the router's copy by hand: `diff -rq -x .DS_Store skills/product/wiom-agents/wiom-problem-diagnosis/wiom-problem-diagnosis "Wiom Unified Design Builder (C+I) V2.0/00-router/skills/wiom-problem-diagnosis"` from the repo root.

## New files

| File | Why |
|---|---|
| `README.md` | What the Design Builder is, the flow, how the side is decided, decisions awaiting a ruling, known gaps. |
| `RUN_PROMPT.md` | The paste-in prompt that starts a run. |
| `MANIFEST.md` | This file. |
| `CHANGELOG.md` | Every change to the router layer and every re-sync. |
| `00-router/skills/design-builder-router/SKILL.md` | The Router Agent: R0 intake (asks for the product team's diagnosis file first), R1 diagnosis (review of that file, or interview), R2 side, Gate R, R3 hand-off, R4 return. |
| `00-router/skills/design-builder-router/routing-format.md` | Format of `ROUTING.md` (including where the problem comes from and whether its diagnosis was brought or made in the run) and the `RT-` flag codes. |
| `00-router/agents/routing-critic-agent.md` | Independent cold read of the routing decision before Gate R. |
| `00-router/sync-builders.sh` | Verify or re-sync the two copied parts. |
| `00-router/split-packages.py` | Build (`--build`) or verify the two shareable packages: which folders each takes, the reference copies from the other half with their reasons, the `../../context/` → `../../../context/` rewrite, and the check that every path a package's agents cite resolves inside it. |
| `00-router/packages/Conceptual Design Agent/README.md`, `RUN_PROMPT.md` | The conceptual package's own guide and paste-in prompt, including the hand-over at C5. |
| `00-router/packages/Implementation Design Agent/README.md`, `RUN_PROMPT.md` | The implementation package's own guide and paste-in prompt, starting at I0 from a handed-over run directory. |
| `Conceptual Design Agent/`, `Implementation Design Agent/` | **Generated** by `split-packages.py`; never edited by hand. Each has a `MANIFEST.md` listing every file and its role. |

## Who calls what

| Caller | Calls |
|---|---|
| Router Agent (R1) | `00-router/skills/wiom-problem-diagnosis/` |
| Router Agent (R2) | `00-router/agents/routing-critic-agent.md` |
| Router Agent (R3, CSP side) | `csp-design-builder/RUN_PROMPT.md` → `csp-design-builder/01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` |
| Router Agent (R3, Customer side) | `customer-design-builder/RUN_PROMPT.md` → `customer-design-builder/01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` |
| Either builder's Conceptual Design Agent (C5) | its own Implementation Design Agent, inside its own folder |
| Either builder (on work for the other side) | Router Agent R4 |
