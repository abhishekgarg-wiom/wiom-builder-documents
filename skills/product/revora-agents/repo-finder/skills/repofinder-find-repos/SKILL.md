---
name: repofinder-find-repos
description: Names the main code repo and the other repos to explore for a Linear ticket, a document or a question about Wiom. Use when an agent or person needs to know which repo holds the code for the area an input is about.
---

# Find repos

**Input:** one of: a Linear ticket (id or link), a document, or a question.
**Output:** `repo-pointer.md` in the shape of `formats/repo-pointer.md`.
**Files in this skill:** `repo-index.md`, `word-index.md`, `flows.md`, `gaps.md`, `formats/repo-pointer.md`, `check_output.py`.

## Steps

1. **Read the input.**
   - Linear ticket: read the title, description and comments with the Linear tool. If the tool is down or the ticket cannot be read, go to "When you cannot go on" in AGENTS.md.
   - Document or question: read all of it.
2. **Write the Ask line.** One plain line: what the input wants to change or know. Note which side it is on: CSP (partner), customer, staff tools, router, public WiFi, data, or more than one.
3. **Pull out the words.** List the nouns and short forms that name a thing in the business: screens, money terms, states, tasks, devices, outside tools, service or repo names.
4. **Match words to repos.**
   1. Look up each short form in `word-index.md` section 1.
   2. Look up each word in `word-index.md` section 2.
   3. Search `repo-index.md` for the word in "Search words" and "Owns".
   4. If a word is in `word-index.md` section 3 (more than one meaning), check whether the input settles it (for example "customer" deposit, "CSP app" login). Keep only the meanings the input leaves open, as `other meaning` rows.
   5. If the input names a service or repo, check `gaps.md` sections 2 and 4 for aliases and traps before matching.
5. **Check flows.** If the input is about a journey (booking, install, recharge, refund, device swap or return, complaint), open `flows.md`. The step where the change lands gives the main repo. Other steps that the change would affect become "same flow", "upstream" or "downstream" rows. If the input reports a problem across the journey and does not say which step fails ("paid but no internet"), the main repo is the one that owns the end state the problem describes (here, customer access), with confidence `medium`; the steps before it are `same flow` rows. When you use `flows.md`, add the warning `- flows.md: last checked 17 Oct 2026, may be out of date`.
6. **Pick the main repo.** The repo that owns the thing the input wants to change or know about. When two repos could own it:
   - prefer the repo that owns the rule or state the input changes over an app or gateway that only shows it;
   - prefer the newer of an old and new pair (`gaps.md` section 3) only if the newer repo owns the thing today; otherwise name the older as main and the newer as `new copy`;
   - if two repos still both claim it, pick the one closest to the action the input names (for example "confirm swap" is the swap owner, not the complaint owner), and list the other as `same flow` with confidence `medium`;
   - for a `csp-os-yaml` service, name the folder.
   If no word matches anything, write the `none` row.
7. **Pick the other repos.** Up to 8, most useful first. Fewer is better: add a repo only if the caller would need to open it for this input, not because a word happens to match. Draw from:
   - the other matches from step 4, including the "Also look at" column of `word-index.md`;
   - flow steps from step 5;
   - the main repo's "Works with" list, only where the input gives a reason (for example a screen means the app; a payment means the payment repo);
   - the app or gateway the user goes through, as `entry point`, when the input is about something a user sees;
   - the other side of an old and new pair, as `old copy` or `new copy`;
   - `dbt-transformations` as `data` only when the input asks about a metric, report or success measure. When it is the main repo, the repos whose data the report reads are `upstream` rows.
   Give each a role and a confidence from `formats/repo-pointer.md`.
8. **Fill the rest.**
   - Not in index: services or areas in the input with no repo here (`gaps.md` sections 1 and 2).
   - Open question: one question when a word in section 3 of `word-index.md` is unresolved or the input is too vague to pick with more than low confidence. Otherwise `- none`.
   - Index warnings: one line for each named repo whose status says legacy, replacing, being replaced, being built to replace it, or early build, and for each named repo last checked before 28 Sep 2026. When the main repo is a `csp-os-yaml` folder, add `- csp-os-yaml: code is generated from the specs in os/ and yaml-prd/; a rule change usually starts in the spec`. Keep this note out of the Why column.
9. **Write `repo-pointer.md`** in the exact shape of `formats/repo-pointer.md`.
10. **Run the check** from this skill's folder (`skills/repofinder-find-repos/`): `python3 check_output.py <path to repo-pointer.md>`. Fix every problem it lists and run it again until it prints `OK`. If the script cannot run, check the shape by eye against the format file and add `- shape not checked: script did not run` to Index warnings.

## Self-check

- [ ] Exactly one main repo row, and it owns the thing the input is about, not just shows it.
- [ ] Every repo named is in `repo-index.md`; none is on the `gaps.md` section 5 list.
- [ ] Every `csp-os-yaml` row names a folder.
- [ ] Each Why names the matched word or flow step and nothing else: no answer, no fix, no opinion on the idea.
- [ ] A word with more than one meaning that the input leaves open gave an open question and `other meaning` rows. Meanings the input rules out are not listed.
- [ ] Every other repo is one the caller would need to open for this input.
- [ ] `check_output.py` printed `OK`.
