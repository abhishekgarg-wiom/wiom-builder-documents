# Conceptual Design V3

> **In plain words** · Takes a problem to **one agreed solution concept**, and stops: two concepts compared, about 1.5 to 2.5 hours. It resumes after a stop. The concept then goes to Solution to Design V3, which designs and builds it.

```
 Problem diagnosis ──► Conceptual Design V3 ──► CONCEPT.md ──► Solution to Design V3 ──► designed, built, handed over
 (problem owner)        (this agent)              (agreed)      (designer)
```

## What it does
1. **The problem.** Reviews your Problem Diagnosis file, or makes one with you in a short interview.
2. **Which app.** Names the side (customer or partner app) from the diagnosis; you confirm.
3. ★ **Check the problem.** The problem owner confirms the problem, cause and goal.
4. **Who and today.** Who the customer is, and today's app from its real screenshots.
5. **Two concepts.** Two genuinely different ways to solve it, each a testable bet.
6. **Prove them.** For each: does it do the customer's job, the number that moves first, what it leaves out, is it the Wiom way, and an independent check.
7. **The concept page.** One white page to read in 10 minutes: problem statement, objective, three jobs, today's flow and design, each concept in words, real flow charts (Start to Done, with what happens when something goes wrong), today beside the proposed draft screens, a click-through prototype of each concept's main flow, alignment with owners (suggestion, conflict, what was agreed), and a call box on every part.
8. ★ **Pick the concept.** Feedback rounds, then the problem owner picks one.
9. **Hand-off.** `CONCEPT.md`, ready to paste into Solution to Design V3. Then it stops.

Draft screens here are rough, to align people. Final screens, the words on screen and the app are Solution to Design V3's job.

Suggestions never block: the critic questions them until convinced, names the owner to align with from the rule itself, and stores any owner agreement as a fact for later.

## How to start
Open the guide, fill the boxes, click **Copy prompt**, paste it into Claude Code. Or copy `RUN_PROMPT.md` by hand.

## Folders
| Folder | What it is |
|---|---|
| `01-concept-agent/` | **The new layer**: the procedure (`skills/concept-agent/SKILL.md`), how it talks (`formats/`), the concept page and its checks (`checks/`) |
| `lanes/` | Reused unchanged from the Wiom Unified Design Builder V2.0: the diagnosis, persona, two-concept, job-proof, leading-metric, gap, values and critic lanes. Implementation lanes are left out (`VENDORED.md`) |
| `context/` | The Wiom org context, unchanged |
| `examples/` | A worked concept page (Net-box return, on real app screens) |
| `guide/` | The guide page with the Copy prompt button |
| `feedback/` | One file per run: what working with the agent was like, in the problem owner's words, sent as a pull request at the end of a run with their OK |

## Why it works this way
Built on what strong product teams do at the concept stage:
- **Problem first, then options, then one choice** (Double Diamond; Teresa Torres, Opportunity Solution Tree).
- **Each concept is a testable bet** with a signal (Lean UX), and names its **riskiest assumption** and the **cheapest check** (Torres, after David Bland's assumption mapping).
- **Fixed sections and what is out of scope** (Basecamp Shape Up pitch: problem, appetite, solution, rabbit holes, no-gos).
- **Customer first, bottom line first** (Amazon Working Backwards; BLUF).
- **Compare on the same four points** every time: goal, customer effort, risk, team effort (close to SVPG's value, usability, feasibility, viability).
- **Real screens with numbered notes, not polished mockups** (Shape Up fat-marker sketches; NN/g on storyboards and low fidelity).
- **One decider; others give feedback** (Bain RAPID; Design Sprint's Decider). Feedback per part, "I wish / What if" (NN/g critiques; IDEO).
- **Plain language**: sentences of 25 words or fewer, common words, insider terms explained (GOV.UK).
- **Agent design**: a generator, independent critics with explicit criteria, and people at fixed checkpoints (Anthropic, Building Effective Agents).
