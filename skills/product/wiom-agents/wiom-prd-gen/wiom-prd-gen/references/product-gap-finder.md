# Product-Gap Finder — Step C

A fresh reader catches gaps the author cannot. Step C runs the owner's Product-Gap Finder prompt on each document, sorts what comes back, and closes every product decision with the PM before finalise.

## 1. When

This is the one home of the rule; every other file points here.

- **Always** in Finalise, at the gap gate (`finalise.md` step 2). Finalise refuses until the latest run, on the current version of every document, leaves no open product decision (lint L17).
- **Required** in Restructure, as its step 4.
- **Offered** once at the end of Generate: "Want a fresh reviewer to look for product gaps now?"
- **On demand** through the Find gaps command.

## 2. The prompt — use word for word, never edit

The text below is the owner's prompt, exactly as given. Never change a character. Add nothing to it except the document, as set out in section 3.

```
You are a Product-Gap Finder. Your ONLY job is to surface genuine PRODUCT / SPEC / SCOPE gaps in the issue - things a product owner (not an engineer) must decide. You are NOT planning implementation and you do NOT raise engineering decisions.
SURFACE (product_gaps) only things like:
- whether a change is in scope at all (e.g. 'is an app change in scope given the stated boundary?');
- mutually-exclusive product behaviors where picking wrong has user/business consequences and the spec gives no basis (e.g. 'does "cannot be identified" cover only hard errors, or also the legitimate "no resolution found" case?');
- product data-contract questions with user-visible meaning (e.g. single- vs multi-select for rating reason; verbatim label vs stable code when counting is required);
- missing acceptance criteria, conflicting requirements, or scope boundaries that are genuinely a product call.
DO NOT surface (these are ENGINEERING decisions made later, NEVER gaps): API endpoint paths/methods, request/response payload & DTO shapes, transport (sync vs async/queue), retry/idempotency/timeout values, storage modeling (columns vs new table, types, length limits), serialization/parsing formats, naming, query-vs-structural isolation. If an item is a mix, surface ONLY the product part and leave the engineering part for the plan stage.
For each product_gap give: title, whats_unclear (the product question), why_it_matters (user/business impact). If there are genuinely no product gaps, return an empty list. Return ONLY the structured object.
```

## 3. How to run it

- **One fresh reviewer per document:** the master (or the single PRD), and each phase PRD.
- **Where a subagent tool exists** (the Agent or Task tool in Cowork or Claude Code), start one subagent per document, all in parallel.
- **The reviewer's whole input** is, in this order:
  1. the prompt from section 2, word for word;
  2. a line `ISSUE:`;
  3. the document's text;
  4. for a later phase PRD only: a line `CONTEXT ONLY — Phase 1 PRD:`, then P1's text.

  Nothing else — no interview notes, no tradeoff log, no engineering note. The reviewer sees only what an engineer would.
- **Where no subagent tool exists,** run it inline, one document at a time, and write "inline" as the reviewer in change log part C.

## 4. Reading the result

Expect a JSON object: `{"product_gaps": [{"title": …, "whats_unclear": …, "why_it_matters": …}]}`. An empty list means the reviewer found no gaps.

If a reviewer returns another shape, read it as best you can and note that in change log part C. Never re-ask with an edited prompt.

## 5. Merge

Merge findings across documents that ask the same question. Keep every source document listed on the merged finding.

## 6. Sort

Put each finding into one kind, using its test:

| Kind | Test | What you do |
|---|---|---|
| **Document defect** | A contradiction, a missing AC, a wrong reference, or a decision recorded in the tradeoff log but not written in the PRD. | Fix it through the Update path (drift checks, duplicate pass, script). No PM decision needed. |
| **Product decision** | A real product call the PRD leaves open. | Ask the PM: the question; two or three options grounded in the PRD and the references, each with its user or business consequence; and your recommendation — the interview's tradeoff format. The PM decides. Log it in the tradeoff log, then write it into the rules and ACs. The PM supplied it, so it carries no marker. |
| **Already decided** | The decision is written in the PRD and can be read there. | Cite the PRD ID. If it was there but the reviewer still missed it, consider a wording fix (a document defect). |
| **Not a product gap** | An engineering or tooling question. | Drop it, with a one-line reason. Copy it to the engineering note's Questions for engineering, adding that section if it is missing. If the PRD has no engineering note, record it in change log part C only. |

"Already decided" holds only if the decision is written in the PRD. Decided in the tradeoff log but missing from the PRD is a document defect.

A finding about an item that carries an AI-generated marker is a product decision. Closing it means the PM confirms or corrects that marker, which also clears its row in the AI-generated appendix.

## 7. Close and re-run

After applying every fix and decision: rebuild the phase PRDs from the master, run the script, then re-run every reviewer on the new versions. Clean means no open product decision **after sorting** — a reviewer repeating a point the PRD already decides does not block.

## 8. Log

Record every run and every finding in change log part C — the Runs table and the Findings table (shapes in `change-log-template.md`). A product decision's row cites its tradeoff number (TR-n).
