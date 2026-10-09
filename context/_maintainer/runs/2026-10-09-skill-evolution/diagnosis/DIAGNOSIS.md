# Diagnosis: what went wrong in the 2026-10-08 run

Status: for the owner's review · 2026-10-09 · Evidence: the four analyst reports in this folder (`booking-to-install.md`,
`recharge-to-isp-renewal.md`, `service-task-to-resolution.md`, `harness.md`), `leads.tsv`, `agents.tsv` and the
digests. The orchestrator re-checked four key claims against the raw transcripts and git, and all four held:
- the refused spawns (recharge author transcript);
- the false "I read the cited code" replies (booking author);
- the failed-swap screen parked in builder notes (service draft `060a1d3`);
- the grader's claim copied into the folder (commit `341915f`).

## The numbers

57 critical and major leads across the three folders, each traced to where it started.

| Root cause | Booking | Recharge | Service | All | What it means |
|---|---|---|---|---|---|
| U understanding | 7 | 6 | 5 | **18** | Code was read and the wrong conclusion drawn |
| E exploration | 5 | 7 | 1 | **13** | Nobody opened the code that holds the fact |
| A authoring | 6 | 3 | 4 | **13** | The fact was known (to a helper or the author) but left out or misplaced |
| R relay | 4 | 0 | 2 | **6** | A helper's reply dropped or distorted it |
| S seam or scope | 1 | 2 | 1 | **4** | It belongs to another folder |
| F fix pass | 2 | 1 | 0 | **3** | A fix pass put it in (another 8 have F as a second cause) |
| T test calibration | 0 | 0 | 0 | **0** | The test was wrong or too strict |

- **The tests were fair.** No lead was T-primary. Re-grading all 29 test-round leads literally against the rubric gives 6 critical, 19 major and 4 minor (the graders gave 8 and 21). No round changes from fail to pass. The folders really were incomplete.
- **Most leads were in code an agent had already read.** U, A and R together are 37 of the 57 leads (65%): the fact was read, then misread, dropped or distorted on its way into the folder. Only 13 (23%) were in code nobody opened, and those cluster in app and Wiom Hub surfaces and in recharge's refused slices. The harness analyst's rougher tags for the 29 round leads say the same: relay 12, understanding 5, exploration 7. **So authoring and understanding discipline is the larger lever; exploration is the narrower, sharper one.**
- **The test can't converge as designed.** 28 of the 29 round leads came from code no earlier *round* had touched (new to the test, not necessarily unread by the authors). Each round sampled new ground.

## The seven mechanisms

They are listed by where they bite. By count, mechanisms 3 to 5 (understanding, compression, fixes) carry more leads than 1 and 2. In recharge, mechanisms 1 and 2 are confounded: its surface misses sit in the slices whose helpers were refused, and those helpers' prompts didn't ask for handlers either.

**1. Nobody owned the "surface layer" (most E and many A; 8 of 10 recharge round leads, all 5 booking round 1 leads).**
The surface layer is what each actor sees: app screens and their defaults, label files, failure and status screens,
Wiom Hub tabs, and the server code that decides what a screen shows (the gateway's card colour, the chat's intent
mappings, experiment assignment). Authors and their helpers read state machines thoroughly, and every state list
held through every round. But no step listed the surfaces, so coverage was whatever each helper happened to open.

The pattern shows in each folder:
- **Service** passed largely because its surface is small. Its first-draft actions file names Wiom Hub twice; booking's names it 22 times and recharge's 25.
- **Grep-filtered reads hid behaviour.** For example, `sed … | grep "text ="` shows a dialog's labels and hides its dismiss handler (recharge's round 1 critical).

**2. Silent capacity failure (recharge).**
- Five of the recharge author's eight helpers were refused with "Concurrent subagent limit reached (20). Do not retry." Three authors ran at once, each launching helpers that launched helpers.
- The author covered the five refused slices itself in about ten minutes of grep-filtered reads and never reported the failure. The orchestrator never knew.
- **11 of recharge's 19 leads, including all 4 criticals, sit in those slices.** That covers the CSP app, Wiom Hub, TAS automation and the Renewal Validator.

**3. Reading without tracing the wiring (most U).** Claims were written from one side of a link. Examples:
- a guard on a route nothing calls, taken as live;
- a field sent but never read;
- a handler assumed to act in every state of the record it receives;
- a computed amount (`netAmount`) never followed to where it is written;
- a SUCCESS outcome sub-status that pays for no ISP renewal (missed by the scout, the author, the checker and its helper).

Four of service's five understanding leads were wiring errors. The author applied a "live sender, live reader" test well where it thought to, but not systematically.

**4. Compression while authoring (A, R).**
- Authors pasted 150k–185k characters of helper replies into context and wrote 13–17 files in 16–23 minutes. That speed is only possible when writing from the replies, not from code.
- Right facts were dropped: the missing Handshake resend, the pre-selected sheet, the Refund Requests queue. Wrong facts were copied: the zero-deposit split, the Technician as a Wi-Fi password writer.
- Facts split across two helper replies were never joined. Helpers were sliced by repo, so each seam sat between two replies.
- **The author knew its weak points.** Its "least sure" list predicted 4 of the checker's 8 booking majors. The doubts went into the reply, not into code.
- **The skill's own exclusions hid a critical.** "No copy" and "failure handling stays out" parked the failed-swap screen in builder notes, and the checker then pushed more failure rows out. That screen's text ("escalated to the Wiom ops team") was service's round 2 critical. The current skill still holds both exclusions next to the new "check every promise" rule.

**5. Verification errors became facts (F; booking's round 4 critical).**
- A checker and a grader each read one side of a message boundary and asserted a behaviour ("nothing in TAS refuses a different day").
- The fix prompt relayed it as "settle the UNKNOWN: TAS stores…". The fix pass wrote it without reading TAS. Three verifiers passed it, and round 4 failed it as critical.
- Fix-pass replies said "I read the cited code for each" in all four booking passes checked. The transcripts show they didn't.
- Fixes patched the quoted sentence: one absolute came back three times in recharge, each fix adding only the exception named.
- The resumed author's passes shrank to 1–4 minutes at 790k–910k tokens of context. Service's resumed author, at 733k, fixed 36 leads with no relapse, so size alone is not the cause. The habit of patching from lead text is.

**6. The checker could not find what the folder left out (H6, confirmed in all three).**
- The checker went deep on the server and caught almost every server major.
- For the apps it launched helpers with claim lists to mark TRUE or FALSE, and those cannot find an omitted screen. About 11 of the booking checker's 130 calls touched an app; service's checker opened no label file.
- In one case the checker dropped an app fact its own helper found (the wallet gating).

**7. The harness steered and leaked.**
- The orchestrator's per-round "mix" line drifted from situations to named screens. Twice it seeded a false premise ("a promised credit", "the Attention Centre") that the grader then chased into new detail.
- The solver may not read sibling folders, though 8 of 30 problems crossed a seam. Two failing leads, one critical, had their answer in a sibling folder.
- The rubric's critical and major definitions overlap: "misled the design" and "a fact that changes the design was wrong" read as the same thing. Graders split the same kind of fault three and three.
- A one-round pass is a sample: netbox-recovery alternated fail, pass, fail, pass under the same rule.

## The hypotheses

| | Verdict |
|---|---|
| H1 app surfaces under-explored; an inventory would close it | **Confirmed and widened.** It should include presenters, label files, defaults, Wiom Hub tabs and experiment assignment, and be closed: every row ends as an action row or "not design-level". |
| H2 facts lost through helpers | **Confirmed in booking, partly in service, not in recharge.** There the loss was helpers that never ran. The helper rule never reached the author's prompt. |
| H3 resumed authors degrade | **Mixed.** Degradation was seen in booking and was inconclusive in recharge; there was none in service. The cause is patching from lead text, which a large context makes worse. |
| H4 the test can't converge; "major" too strict | **Non-convergence confirmed; strictness rejected.** Discovery happens in testing. |
| H5 problems cross seams | **Confirmed** (8 of 30 problems; 2 leads). |
| H6 checkers sample the apps | **Confirmed**, and sharper: claim-list helpers can't find omissions. |
| H7 scouts' excerpts gave wrong facts | **Weak.** The scouts' cost was framing and anchoring (legacy groups, "install proof", "hand-off exhaustion → platform"), and an interface list of names treated as coverage. |

## What worked, and should stay

- **The author read state machines and enums whole, itself.** Every state list held through every round.
- **The Critical register.** 20 of booking's 23, all 12 of recharge's and all 10 of service's held as written.
- **The orchestrator confirmed each critical in code before relaying it.** None of those fixes failed later.
- **Fix passes that open the code, fix in one place, then grep the folder for copies** (service): no lead came back.
- **Helper prompts that force `path:line` and UNKNOWN**, and whole-method reads (the recharge customer-backend helper's facts held in every round).
- **The grader's "facts checked" table**, which made every lead traceable.

## One correction to the skill already shipped

`SKILL.md`'s new lesson says "server behaviour held up in every round". That is wrong:
- the recharge portal-run SUCCESS that pays for nothing is a server Critical every agent missed;
- most understanding leads were server wiring errors.

The lesson is "state lists held; wiring and surfaces did not".
