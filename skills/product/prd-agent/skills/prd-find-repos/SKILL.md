---
name: prd-find-repos
description: Finds which Wiom code repos hold the code for a problem or a change, from a copy of the company repo index. Use when the PRD agent needs to know which repos to clone and read, at the start of a run or when the map needs another repo.
---

# Find repos

**Files in this skill:** `repo-index.md` (each repo: what it owns, search words, what it works with, status), `word-index.md` (business words and short forms to repos, and words with more than one meaning), `flows.md` (journeys across repos), `gaps.md` (what the index does not cover, and names that mislead). Index date: 27 Nov 2026. Code wins over the index.

## Steps
1. Write one line: what the problem or change touches, and which side (CSP, customer, staff tools, router, data).
2. List the business words in it: screens, states, money terms, tasks, devices, outside tools.
3. Look each word up in `word-index.md`, then search "Owns" and "Search words" in `repo-index.md`. Where `word-index.md` lists a word with more than one meaning, keep every meaning the input leaves open.
4. If it is a journey (booking, install, recharge, refund, device swap or return, complaint, calls), open `flows.md`. The step where the change lands gives the main repo; the steps before and after are repos to read for what else moves.
5. Check `gaps.md` for aliases, old and new copies, and areas the index does not cover.
6. **Pick the main repo**: the one that owns the rule or state the change touches, not an app that only shows it. Prefer the newer of an old and new pair only if it owns the thing today.
7. Record in the ledger: main repo, other repos and why each, and any repo the index names as `legacy` or `being replaced`.

Then clone each repo you need into the work folder's `repos/` and record the commit you read. If a clone is refused, write the repo as "not reachable" in the map and add it to Decide before build with its owner.
