# Gate-log lines: every line format
> **In plain words** · The exact shape of every line the agent writes in the run diary's log.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the solution-notebook skill (`01-solution-to-design-agent/skills/solution-notebook/SKILL.md` §4). Look up a line here when you write one; you need not read it all.

One line per entry, never edited: `- <YYYY-MM-DD HH:MM> · <entry>`. Write it with `python3 01-solution-to-design-agent/checks/s2dcheck.py logline <run>/MISSION_NOTEBOOK.md "<entry>"`, which takes the stamp from the clock, puts the line at the end of §5, and refuses a line out of order or a time in the entry ahead of the clock (a `CORRECTION` line may name the line it corrects). A time inside an entry is when the person acted. For an event that happened earlier (a send), add `--at HH:MM`: the line carries that time plus "(logged HH:MM)". A bare time quoted after an earlier day's date in the same entry is taken as that day's; otherwise write every time from an earlier day with its date.

From zsh, or from a variable or a loop, call `01-solution-to-design-agent/checks/log.sh <run>/MISSION_NOTEBOOK.md "<entry>"` (or set `S2D_NOTEBOOK` and give the entry only): zsh does not split an unquoted variable into words, so a stored `python3 … logline` command or a `set -- $p` loop breaks there. Write loops in bash (`bash -c '…'`) or with arrays. `logline` refuses a RULING line whose option is an empty `()` or whose `DD-<n>` is followed by anything but `(<letter>)`, `by` or ` — `: the mark of a loop that did not split.

```
STARTED by solution-to-design-agent — run dir <path> — builder <name> — PRD owner <name>
SOURCE <file> <version> SHA-256 <first 12> — from <who>, <how received>
APP <CSP|Customer|CSP + Customer> — from PRD <ids or sections>[; asked: "<question>" → "<answer>"]
REPO <owner/repo> @ <commit> (base, <CSP|Customer>) — branches: <the clone's branch list>   (the app repo; S0, or a move ruled by the builder)
REPO <owner/repo> @ <commit> (read only) | REPO <owner/repo> — cannot read: <why>
REPO <owner/repo> @ <commit> (base, <CSP|Customer>) — clone given by the operator — branches: <list>   (S0 step 4, when the operator made the clone)
SCREENSHOTS <owner/repo> @ <commit> (<CSP|Customer>) — <n> flows, latest run <date> | SCREENSHOTS <owner/repo> — cannot read: <why>   (S0, or again on a base move; override 16)
CONTEXT context/ @ <commit> (content hash <hash>, from VENDORED.md) — CSP and Customer   (S0; override 9)
RULING CONTEXT by <name>, <ts> — "<words>" — <the rule, the two files, what the run reads>
ENV-PATCH <app> <file> SHA-256 <first 12> — <why>; carried as the run branch's first commit at F8a
REPO MOVED <owner/repo> <branch> <base 12> → <tip 12> — <n> commits; changed files the run read: <paths | none> — check before <F8a|E8|X1> | at RESUMED
RULING REPO-BASE <CSP|Customer> by <name>, <ts> — "<words>" — keep <base 12> | move to <commit 12>
LAUNCHED <lane> (<stage>) from `<file>` — in: <files> — out: <file> — scope: <happy flows | whole solution | n/a>
LAUNCHED <lane> + <lane> (<stage> + <stage>) as one agent — from `<file>`, `<file>` — out: <files> — scope: <…>   (§6, two pens)
LAUNCHED <lane> (<stage>) — pen held by the operator — from `<file>` — out: <file> — scope: <the small scope>   (§3)
APPLIED <skill> (<stage>) — out: <file> <version>
CHECK <trace|workflow|corners|coverage|context> — PASS | FAIL (<n> lines) — s2dcheck.py
CHECK baseline <app> — PASS | FAIL (<n> lines) — s2dcheck.py; screens <n>: captured <n>, CODE ONLY <n>, MAY DIFFER FROM BASE <n>   (S2, F1b, E1b)
CHECK amends <app> — <n> pass-F lines changed or removed in <k> files → <ids raised as -AMENDS-F | none> — s2dcheck.py
CHECK <lane> first writing <file> — <S1 / HOLD / BLOCK ids | none>   (a check's file read before its marker; the hold path may start on it)
<stage> DONE — <file> present; <n> flags → §6   (S4 DONE only after S4b passes or its last round is answered)
CRITIC <PRD|WORKFLOW|COVERAGE> mode on <file> v<n> — PASS | PUSHBACK (<k>) | BLOCK [— CANNOT TELL (<c>): <what would settle each>] [— IN-SESSION, not independent]
WORKFLOW PAGE PUBLISHED <url>, <ts> — SOLUTION_WORKFLOW.md v<n>
CHECK storyboard — PASS | FAIL (<n> lines) — s2dcheck.py; BUILD storyboard — BUILT | FAIL — build_storyboard.py
STORYBOARD PUBLISHED v<m> <url>, <ts> — workflow v<n>.r<k>; flows <n>; screen steps <n>; boards <n>; drawn without a capture <n>
STORYBOARD REVIEW READ v<m>, <ts> — OK <n>, changes <n>, not reviewed <n>; picks <DD-n (x), … | none>; page lock <yes, by …, at … | no> — STORYBOARD_REVIEW.md
STORYBOARD CHANGED v<m> → v<m+1> — <the notes or rulings it answers> — steps <ids>
REVIEW PROTOTYPE BUILT v<n> — REVIEW1_PROTOTYPE.html — selftest <PASS|FAIL> — flows <n>, cases <n>, channels <list>   (S4f; workflow v<n>.r<k>, storyboard v<m>; CHECK reviewproto — PASS | FAIL (<n> lines) — s2dcheck.py)
REVIEW PROTOTYPE PUBLISHED v<n> <url>, <ts> — workflow v<n>.r<k>; storyboard v<m>; options <DD-n (x), …>; switches <n>; channels <list>
RULING DD-<n> by <name>, <ts> — "<words>"
RULING DD-<n> (<letter>) by <name>, <ts> — "<words>" — picked on the page <ts>
RULING <id> (<option>) …; <id> (<option>) … — per item: restores <row> | changes <row>   (a RULING that bundles items says, per item, whether it restores a locked row or changes it)
WORKFLOW CONFIRMED v<n> by <name>, <ts> — "<words>"
STORYBOARD LOCKED v<m> by <name>, <ts> — workflow v<n> — picks <DD-n (x), …> — prototype v<p> REVIEW1_PROTOTYPE.html sha <first 12> — page <url> — PNGs <n | SP-PNG-SKIPPED>   (the builder's words lock the prototype they reviewed too; Review 1 is signed off on it)
SKIPPED F6 — the locked storyboard stands in its place (override 4)
EXEMPTION (c) — PRD of record <file> <version> (SHA-256 <first 12>); workflow of record SOLUTION_WORKFLOW.md v<n>, confirmed <ts>
CHECKPOINTS — payment-flows: <REQUIRED | N/A — "<workflow §5 rows quoted>"> · recharge-understanding: <REQUIRED | N/A — "<rows quoted>">   (customer side; the customer builder's format)
BELIEF GATE — chat keys <present: <n> | none>; BELIEF_REVIEW.md <path | not required>   (customer side)
LOCK AUTHORITY <CSP|Customer|iOS> owners <names> — builder <is | is not> an owner — per sign-offs.md §1   (S0; any one owner signs)
REVIEW TICKET DRAFTED <ts> — MSG_review1_ticket.md — <app>   (Review 1; shown to the builder before anything goes to Linear)
REVIEW TICKET CREATED <id> for <owner> — OK by <builder>, <ts> "<words>" — PRD <id> | REVIEW TICKET CREATED — not created: <why>
OWNER YES <Review 1 | Sign-off F | Sign-off E | Review 3> by <owner>, <ts> — "<words>" — via <chat | Linear <id> comment <url> | relayed by <name>, quoted>   (then the gate line, on the same words)
ORG ALIGNMENT by Ashish Agrawal, <ts> — "<words>" — <the system or business call>   (the organisation's alignment: the run goes on, never asked again)
APP ORDER <first app>, then <second app> — by <name>, <ts> — "<words>"
SoT LOCKED (pass <F|E>) by <name>, <ts> — "<words>" — <files + versions>
SoT LOCKED (pass <F|E>, by exception) by <name> — standing lock <ts> "<words>" — exceptions <n>: <id → answer, ts | none> — <files + versions> — settled without asking: <files and rows>, shown to <name> at <ts>
   (line 1 of a locked amendment file, stamped as phase 2 stamps a locked file: `LOCKED v1.1 (Amendment <n>) by <name>, <ts> — per gate log <ts>`; its name keeps `_DRAFT`)
   (optional on SoT LOCKED and STORYBOARD LOCKED: name a locked file with its hash as `<file> sha <first 12>`, taken with `s2dcheck.py sha <file>` (the body from line 2 when line 1 is a stamp, so stamping does not change it); `s2dcheck.py ready` fails with CHANGED AFTER APPROVAL if the file later differs)
PAUSED AT <F7|E7> — operator runs copy-agent
COPY: PENDING SoT LOCK
SKIPPED <F7|E7> — O-NO-COPY-LANE (<app>)
BUILT APK (pass <F|E>) <file> (<package> <versionName>, SHA-256 <first 12>) from <repo> branch s2d/<slug> @ <commit>, cut from the base commit <commit 12> (<base branch>) — BUILD_REPORT.<F|E>.md
PAUSED AT E8 — no Android build environment: <what is missing>
SKIPPED F8 — the 2026-12-10 update: one build, at E8   (every run from the 2026-12-10 update; pass F builds no app)
REVIEW CANVAS PUBLISHED <url> (version <id>), <n> boards[; changed: <boards>]   (F9 and each Review 2 change round)
PROTOTYPE PUBLISHED (pass <F|E>) <url>, <ts> — from APK <SHA-256 first 12>; parity <PASS|FAIL>; screens <n>; tap targets <n>; flows walkable <ids>; blocked <ids or none>
HAPPY FLOWS ALIGNED by <name>, <ts> — "<words>" — <app> — canvas <version> — <HF ids>   (the 2026-12-10 update; a run started before the 2026-12-10 update names `APK <SHA-256 first 12>`)
SOLUTION ACCEPTED by <name>, <ts> — "<words>" — <app> — APK <SHA-256 first 12>
SOLUTION ACCEPTED (COPY PENDING) by <name>, <ts> — "<words>" — <app> — APK <SHA-256 first 12>   (log.sh refuses any other SOLUTION ACCEPTED form; text after the hash is allowed)
LOCKED ROW CHANGED <file> <row> — <locked value> → <new value> — by RULING <ts> after Gate <F|E> — listed for <lock authority> in SOLUTION_PACKAGE.md   (phase 4)
CANVAS SYNCED to APK <SHA-256 first 12> <canvas version>; changed: <boards>   (phase 4: the review canvas brought in line with the accepted APK before the hand-over)
HANDOFF PUBLISHED everyone <url> · canvas <url> · built app <url> · md <ticket>_tech_handoff.md · from APK <SHA-256 first 12>; parity <PASS|FAIL>; blocked <ids or none>   (phase 4: three linked pages and the .md on the ticket; never a link to handoff.html, prototype.html or a tech page, the grade fails it)
EVERYONE PROTOTYPE PUBLISHED <url>, <ts> — from APK <SHA-256 first 12>; <n> journeys, <m> situations, <k> screens; plaincheck PASS; shots PASS   (phase 4: the plain prototype for the requester, designers and QA, its own link)
PRD QUESTION PRD-<n> to <owner>, <ts> — "<question>" — blocks <flow ids or nothing>
BUILT first idea — first_idea.json v<n> — <c> cases, <q> open questions — build_storyboard.py --trace PASS
FIRST IDEA SHARED <ts> — <FIRST_IDEA.html url | local file, not published> — optional, the run goes on   (S1c)
DIRECTION by <name>, <ts> — "<words>" — on <what it steers: FIRST_IDEA.md | the PM questions | …>   (a builder's steer, never a ruling: the S1c reply steers S4 and S4d)
PRD ANSWER PRD-<n> by <name>, <ts> — "<words>"
PRD CHANGED <file> <old version> → <new version> — builder: "<words>" — STALE <stages>
WORKFLOW AMENDED v<n> → v<n+1> — <reason> — STALE <stages>
RULING <flag, CC id, screen id or PRD item> by <name>, <ts> — "<words>"
   (every RULING line on an item that had a suggestion ends `— as suggested` or `— not as suggested: suggested (<letter>)`; the scorecard counts them)
PROCEDURE UPDATED <commit> — <what changed, in a few words> — applies from <the next stage started>; files already written stay valid unless the change alters their contract (then STALE)
LOCK SUMMARY SENT to <name>, <ts> — <a confirmation of the lock, or the question that asks for it>
STANDING OFFERS SENT <ts> — delegation to <builder> (with the Review 1 message) | standing lock to <owner> (beside the delegation, or on the Review 1 ticket)
REVIEW ASKED <Gate> to <name>, <ts> — <page path or url> [— map: <message letter>=<workflow letter>, …]
QUESTION ASKED <ids> to <name>, <ts> — <message file> (questions outside a gate, written by the stretch runner; the operator adds the send time)
AMENDS-F QUESTION — not sent: <why>   (after E3, nothing to ask: for example each item is a ruling the builder already gave)
<STAGE or LANE> DONE — <output file> <hash12> (any lane run on demand: LANGUAGE DONE, DS-STEWARD DONE, F7 DRAFT DONE)
LAUNCHED <lane> (<stage>, speculative) — on <the suggested options / the APK sent> — out: _speculative/<stage>/
PROMOTED <stage> — inputs unchanged (<hashes compared>) — into <files>
DISCARDED <stage> — <what changed> — redo: <the flows or screens touched> [— reused as a starting draft]
PROMOTED <stage> — <n> rows redone — <what changed>
CRITIC PRD mode on answers <ts> — CLEAR <ids> · CONFLICT <ids> · AMBIGUOUS <ids>
CRITIC PRD mode on suggestions <ts> — CLEAR <ids> · CHANGED <ids: the rule kept> · NAMED <ids: the rule named in the question>   (before a note to the PM)
CHECK names <file> — <n> new names → <flags raised | none> — s2dcheck.py
CHECK same <app> — <n> same-meaning groups, <k> with different words → <back to copy | none> — words_sync.py
DESIGN FOLLOWS <ids> (clear) — keeps the guess for <ids>
FEEDBACK by <name>, <ts> — "<words>"   (anything a person says about the agent itself: confusing, slow, too long, helpful; word for word, never a ruling; when nothing was said, write no line)
FEEDBACK UPDATED <Review 1 | Sign-off F | Review 2 | Sign-off E | Review 3 | hand-over | stopped> — FEEDBACK.md   (after each sign-off; reference/feedback.md)
FEEDBACK PR <url> — OK by <builder>, <ts> "<words>" | FEEDBACK PR — not sent: <why or "<words>">   (end of task, one per task)
WATCHING <ledger rows, in a few words>   (S0: what the learning ledger asks this run to show)
RUN SCORED <ts> — RUN_SCORE.md   (X2)
RUN GRADED <PASS|FAIL> — RUN_GRADE.md — <failed dimensions | none>   (X2; s2dcheck.py grade)
LEARNED <n> learnings, <k> proposals — LEARNINGS.md — ledger updated   (X2)
DELEGATION by <name>, <ts> — "<words>" — covers <scope | the routine items of every lane in passes F and E (design and build)>   (R10; never a gate, a DD-, copy JUDGMENT/PC, an item with no recommendation, -AMENDS-F, -DEPARTS-SB, a shipped-section departure, a term or glossary ruling, an item from a file whose pen the operator held, a case removed, REPO-BASE, CONTEXT)
DELEGATION WITHDRAWN by <name>, <ts> — "<words>"
RULING <id> (<option>) — under DELEGATION <ts> — recommended by <lane>: "<the recommendation, quoted>"
RULING <flag class> ×<n> (<option>) — under DELEGATION <ts> — recommended by <lane>: "<…>"   (one line for n items of one class; `s2dcheck.py delegated` counts n)
STANDING LOCK by <name>, <ts> — "<words>" — <CSP|Customer> — pass <F | E | F and E>
STANDING LOCK WITHDRAWN by <name>, <ts> — "<words>"
STALE <stages> — cause: <entry time, or file + version>   (A STALE line for a message names the message file; a later REVIEW ASKED or RECONCILED line quoting its time closes it.)
SKIPPED <stage> — <reason>
DEVIATION — <what differs from which contract> — authorised by <name>: "<words>" | operator-recorded   (not for a launch by path, a skill applied by a subagent holding its pen, an ENV-PATCH, a delegation or a standing lock: those have lines of their own)
DEVIATION — standing confirmation of <gates> — authorised by <name>: "<words>"   (phase 1; each later gate line then ends "— on standing confirmation <ts>")
RECONCILED — <what disagreed> → <how settled>; files changed: <none | list>   (the notebook against a stage file, as in the copied mission notebook)
LANES RECONCILED <flag> — <what disagreed between which lanes> → <how settled> — files: <file r<n> → r<n+1>, rows> — rule: <the lane rule followed> — checks: <re-run, result>   (R4)
REPAIRED <finding> — <what was wrong> → <the change> — files: <file r<n> → r<n+1>, rows> — rule: <the lane rule followed> — checks: <re-run, result>   (R4)
REPAIRED v<n>.r<k+1> — picks only — <the DD- picks applied> — files: <file r<n> → r<n+1>>   (a picks-only repair before the lock lines; never WORKFLOW AMENDED)
PAUSED AT <stage> — <reason>
RESUMED at <stage> — last entry read: <time>
```

A human gate passes only on its line carrying the words of the person who holds it (solution-to-design-agent §2): Gate F the builder; Gates W·V, L·F, L·E and E an owner of the app, the builder's own words when they are one, the line then ending `— builder is a <app> owner` (Gate W·V on both its lines, `WORKFLOW CONFIRMED` and `STORYBOARD LOCKED`, written in the same minute on the same words). An owner's words reach the log as their chat words, their Linear comment, or quoted in a relay (`OWNER YES … relayed by <name>`). A lock by exception carries two sets of the lock authority's words: the `STANDING LOCK` line it cites, and the answer to each item on its exception list. A `RULING … under DELEGATION` line rests on the builder's words in the `DELEGATION` line it cites. `v<n>` in `WORKFLOW CONFIRMED` is the workflow's own version; the F and E lines name the APK they were asked on instead, so a rebuild asked again is a new line on a new APK.
