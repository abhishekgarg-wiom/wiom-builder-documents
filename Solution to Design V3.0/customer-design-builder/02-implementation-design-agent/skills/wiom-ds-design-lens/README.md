# wiom-ds-design-lens — POINTER to the DS copy in this V2.0 folder, not a copy

**This folder deliberately contains no DS files.** The Wiom Design System is ONE system shared by the CSP app and the customer app. It is vendored once, in the CSP builder, inside this same V2.0 folder:

> `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`
> (from this file: `../../../../csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`)

That copy is synced from the DS source repo `github.com/abhishekgarg-wiom/wiom-design-system` (owner: **Abhishek Garg**) and is **never edited in place** (PODS-1). If the copy and the source ever disagree, the source wins; re-sync. The path resolves both in the full V2.0 folder and in the `Implementation Design Agent/` package, so a V2.0 run needs no link to `Wiom Design Builder V.0`.

The code-free lens (`Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/90-later-versions/on-hold/skills/wiom-ds-design-lens/`, built by `build_lens.py` from the same copy) carries the same rules with the Compose/Kotlin half removed. It is optional: read it if it is at hand, otherwise read the copy above.

## Why we do not fork it here

Forking the DS into this builder would create a second, silently-stale truth the moment the DS syncs on the CSP side — the one failure mode a design system cannot have. Per DECISIONS.md ("Shared canon NOT forked") the DS stays single-homed; this README is a pointer, never a copy. [DECISIONS.md, Provenance; CSP source @ bbca195 (2026-09-30)]

## How THIS system's lanes read it

- **customer-ui-elements-agent** (stage 4), **customer-design-qa-agent** and **customer-visual-render** read the copy above, **design sections only** (Compose API, Kotlin and screen-recipe code are the build side's). If it is missing a file or looks stale, they fall back to the DS repo at **`origin/main` via `git show`** — never a stale working tree. Either way, the output states **which source it read and at which commit**.
- **GAPs** (component/variant/token missing for a slot) and **amendment proposals** route through **customer-ds-steward-agent** to Abhishek Garg — proposals only, never unilateral changes. Changes start in the source repo; builder copies are re-synced from it. [LANE_MAP_CANON.md, ds-steward row; PODS-1]
- **customer-ds-steward-agent** reads the FULL DS source, because its amendments are drafted against the source.

## What the DS carries

**Foundations** (one skill): `wiom-design-foundations` — color, typography, spacing, radius, stroke, shadow, iconography rules.

**15 component skills** (`skills/components/`):

| | | |
|---|---|---|
| wiom-badge | wiom-bottomsheet | wiom-cta |
| wiom-dialog | wiom-icon-badge | wiom-input-fields |
| wiom-list-item | wiom-loader | wiom-navigation-bar |
| wiom-pagination | wiom-progress-indicator | wiom-selection-controls |
| wiom-tabs-filters | wiom-toast | wiom-top-bar |

Per component skill the lens keeps the design half only: frontmatter · Figma instancing + node IDs · code-enum ↔ Figma variant map · anatomy · types/variants · tokens per type × state · surface contract · pairing · universal rules · decision logic · Figma traceability. Removed: all Compose/Kotlin API, token resolvers, implementation skeletons, code recipes (each removed section leaves a one-line marker). [per the lens's own README + BUILD_REPORT.md in its CSP home]

## Local machine note

`wiom-*` component skills a machine may carry as locally installed runtime conveniences (wiom-cta, wiom-input-fields, wiom-badge, wiom-top-bar, etc. — local only, not available in ROS) are **the same canon** — handy for ad-hoc authoring, but not a citation source for pipeline outputs. Pipeline lanes cite the copy in this V2.0 folder (or DS source `origin/main`) so every reference is commit-pinned.

## Chat-surface reminder

Even inside the lens's component vocabulary, chat renders as **basic native bubbles** (plain text + optional hero image + text-link CTA) — never gradient/animated promo cards. [LANE_MAP_CANON.md, ui-elements row; chat-copy-guidelines.md]
