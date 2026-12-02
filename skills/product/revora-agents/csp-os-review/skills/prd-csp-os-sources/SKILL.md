---
name: prd-csp-os-sources
description: Maps the CSP OS sources for an OS review, covering where each file lives, who owns what, which sections serve which check, which text wins, unsettled text and the SPR parameter list. Use when CSP OS Review needs to find the owning OS of a part, the clause for a check, or the parameter behind a number.
---

# CSP OS sources

The map lives in `csp-sources.md` beside this file. Open it at the start of `parts` and keep it open through `stage-checks`. It never adds a rule; it tells you where the rule is.

Use it with `prd-os-review-core` (the method). Where `prd-os-review-core` says "your sources file", it means `csp-sources.md`.

Its sections, cited by id from `AGENTS.md`:
- `#where-to-read`: the repos and the only files you may open.
- `#source-files`: each file and what it owns, and the section numbers inside each OS file.
- `#who-owns-what`: the owning OS of a fact or decision.
- `#which-sections-for-which-check`: what to read and what to look for, check by check.
- `#parameters`: the SPR, tiers, and who answers a value change.
- `#precedence`: which text wins inside the CSP side, and across sides.
- `#unsettled-text`: text that is not a rule yet.
- `#language-lock`: the CSP words to use and avoid.
- `#known-problems`: gaps in the sources to name only when a verdict depends on one.
