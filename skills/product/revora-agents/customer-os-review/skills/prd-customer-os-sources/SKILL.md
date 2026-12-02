---
name: prd-customer-os-sources
description: Maps the Customer OS sources for an OS review, covering where each file lives, who owns what, which sections serve which check, which text wins, unsettled text, exception records and the accepted parameter list. Use when Customer OS Review needs to find the owning OS of a part, the clause for a check, or the ruling behind a number.
---

# Customer OS sources

The map lives in `customer-sources.md` beside this file. Open it at the start of `parts` and keep it open through `stage-checks`. It never adds a rule; it tells you where the rule is.

Use it with `prd-os-review-core` (the method). Where `prd-os-review-core` says "your sources file", it means `customer-sources.md`.

Its sections, cited by id from `AGENTS.md`:
- `#where-to-read`: the repos and the only files you may open.
- `#source-files`: each file and what it owns.
- `#who-owns-what`: the owning OS of an entity or fact.
- `#which-sections-for-which-check`: what to read and what to look for, check by check.
- `#parameters`: accepted parameter values and who answers a value change.
- `#precedence`: which text wins inside the customer side, and across sides.
- `#unsettled-text`: text that is not a rule yet, and when an exception record excuses a break.
- `#language-lock`: the customer-side words to use and avoid.
- `#known-problems`: gaps in the sources to name only when a verdict depends on one.
