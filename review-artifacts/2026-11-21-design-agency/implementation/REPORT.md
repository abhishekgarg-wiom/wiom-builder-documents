# Implementation comparison

Both approaches made the rating action clearer. Both first submissions had recovery defects. The new approach reached a prototype sooner; independent review was essential for both.

## Quality

|Dimension (1–10)|Original first review|New first review|Original after repair|New after repair|
|---|---|---|---|---|
|Solves the agreed problem|7|7|8|8|
|Interaction and copy clarity|7|8|8|8|
|Uses code and Wiom context correctly|8|8|8|8|
|Protects boundaries|6|6|8|8|
|Handles edge cases|5|5|8|8|
|Useful engineering handoff and evidence|8|8|8|8|
|Decision|HOLD|HOLD|Prior HOLD cleared for local prototype|Prior HOLD cleared for local prototype|

## Time and estimated tokens

|Observed effort|Original|Four-pillar|
|---|---|---|
|First interactive prototype|About 28 minutes (18:33:58 IST)|About 5 minutes (18:11:11 IST)|
|First complete passing author checks|About 31 minutes (18:37:11 IST)|About 13 minutes (18:18:43 IST checkpoint)|
|Independent review + repair endpoint|About 72 minutes from launch; final targeted review finished about 19:18 IST|About 38 minutes from launch; recheck completed 18:44:27 IST|
|Estimated visible source/tool input — author work|Lead 150k–190k + repair 8k–15k; measured specialists 206k–240k; other lanes unmetered|Lead 100k–140k; repair 4k–7k|
|Independent comparison review input|First review 18k–25k; final recheck 6k–8k|First review 20k–26k; recheck 10k–13k|
|Extra author questions to user|0; shared endpoint clarification supplied by coordinator|0; shared endpoint clarification supplied by coordinator|

## Defects and repairs

|Finding|Original|Four-pillar|
|---|---|---|
|Saved attempt cannot be read/written|Write failure blocked initially, but read failure reopened a fresh operation. Repaired fail-closed recovery; independently verified actual read-error and malformed-record reloads.|Initial write failure allowed a send then forgot it on reload. Repaired persistence before send and blocked unreadable recovery; independently rechecked.|
|Reopen and reconnection|Own QA repaired rejection outcomes becoming unknown and reconnect recovery. Final independent checks verified terminal/correctable/empty outcomes and an actionable never-sent state.|Own check repaired full-page reload retention; external review added an explicit offline-before-send fixture.|
|Freshness after confirmation|Added visible stale/unavailable qualification while preserving historical confirmation; independently rechecked.|Repaired unavailable notice and fictional last-projection timestamp; independently rechecked.|
|Keyboard and narrow layout|Repaired star focus, radio-key behavior and page overflow at 360px; independently rechecked.|Repaired star focus and tested narrow layout; independently rechecked.|
|Copy and scope|Values review refined exit language and repetitive benefit copy.|Removed unnecessary happy-code entry redesign; kept the neighbour as a read-only safety illustration.|

Independent AI-review judgments, not CSP research or production results. The same six criteria were used. Material recovery defects triggered HOLD regardless of average score. The reviewer saw the new approach first, so the comparison was not fully blinded or counterbalanced.

Launch was approximately 18:06 IST, not captured to the second. Times include overlapping source preparation, waits, review, repair and approval delays; they are not pure model-compute benchmarks. The shared clone arrived during preparation. Scope was narrowed to final rating after code inspection; original journey work needed an early revision. Both encountered local-browser approval timeouts and succeeded on retries. Token figures estimate visible text, not billed totals: hidden reasoning, cached/resubmitted context and unmetered lanes remain unknown. Embedded fonts, copied binary/base64 assets and duplicated snapshots are excluded. Do not infer exact cost or savings. An optional duplicate report-image capture hit an approval-review deadline; the report uses existing independently inspected final captures instead. Report assembly is separate from approach timings.

Use the four-pillar approach as the default for the next pilot, with independent behavioral review and selective use of the original’s state-contract, copy and QA expertise. Both repaired prototypes scored 8/10; the new approach reached the draft sooner and required less recorded reading/document production. This single adapted trial supports a simpler starting workflow, not a universal superiority claim.

One synthetic case, one model/runtime family and adapted file-based agents. Both received the same accepted concept and app revision; procedural approvals were reused with permission. Original APK/static-board procedures were adapted to the user’s explicit interactive-prototype endpoint. The original’s extra values/QA work and a warmed shared reviewer affect timing. Local simulator tests demonstrate only the prototype; they do not certify the real backend, Android app, cross-device uniqueness or business impact. Shared source repositories were not modified or deployed.

## Remaining work

- Choose the final design and resolve the specific product decision about reopened rating access.
- Verify or implement the real task/operation identity, authorized result lookup, safe replay and duplicate-effect protection with the backend owner.
- Name the owner and actual route for unresolved attempts; a help label is not a functioning recovery service.
- Implement and test the selected design in the app, including real process death, account changes, offline behavior, old-client compatibility and neighbouring flows.
- Check comprehension with CSPs and agree a baseline and success measure. No participant study or customer outcome was measured in this trial.
- Polish residual copy: the new storage warning can imply an earlier send even in a never-sent case; original connected/terminal benefit lines remain slightly generic. Neither remaining wording issue authorizes an unsafe write in the tested final versions.

## Evidence

- [Common trial input](shared/TRIAL.md)
- [Original first review](review-Y/REVIEW.md)
- [Original repair recheck](review-Y/RECHECK.md)
- [New first review](review-X/REVIEW.md)
- [New repair recheck](review-X/RECHECK.md)
- [Original timing/token notes](original/ACCOUNTING.md)
- [New timing/token notes](new/RUN.md)
