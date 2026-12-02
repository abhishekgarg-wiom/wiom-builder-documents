# PRD workflow agents: Revora set-up

Version 3.4 · 2 Dec 2026 · Owner: Dhruv

Five agents turn a problem owner's idea into a PRD (or, for a small change, a change request) that engineering can build. Each agent has its own folder. Common files sit in `shared/`. Nothing names a local path: context files are named by file name, repos by repo name.

## How the agents work together

```mermaid
flowchart TD
    O[Owner message in Revora chat] --> G1[Guide: understand, read code, size, options]
    G1 -->|review:options| OS1[CSP OS Review and/or Customer OS Review: quick options check]
    OS1 -->|guide:reviewed| G2{Guide: small change?}
    G2 -->|small| CR[Guide: change request]
    CR -->|review:change| V1[PRD Validator X0 + OS reviews]
    V1 -->|guide:reviewed| SO[Guide: Linear post, sign-off by code owner, plus OS owner for an in-range OS parameter]
    SO --> AS[approved-small: change request to coding agent]
    G2 -->|full| C[Guide: concept]
    C -->|review:concept| CRV[Concept Reviewer + OS reviews]
    CRV -->|guide:reviewed| G3[Guide: fix, at most 1 loop]
    G3 --> GT1[Gate 1 on Linear]
    GT1 -->|guide:specify| P[Guide: PRD + design brief]
    P -->|review:prd| V2[PRD Validator one run + OS reviews]
    V2 -->|guide:reviewed| P2[Guide: fix]
    P2 -->|review:prd-final| V3[PRD Validator runs a and b + OS reviews, at most 3 rounds]
    V3 -->|guide:reviewed| GT2[Guide: last cheap fixes, then Gate 2 on Linear]
    GT2 -->|problem owner approves| AP[approved: PRD to engineering, design brief to design agent]
```

In words:
1. The owner writes to the **Guide** in Revora chat. The Guide reads code and data, sizes the problem and lists options from the smallest change up.
2. The **OS review agents** check the options against the OS rules before the owner picks. Which side runs depends on who the idea touches: CSP OS Review for CSPs, Customer OS Review for customers, both if both or unsure.
3. **Small change:** the Guide writes a change request. The PRD Validator (check X0) and the OS reviews check it. The Guide posts once on Linear. The code owner signs off; if the change moves an OS parameter inside its allowed range, the OS owner signs off too. An OS conflict moves the change to the full path. Then the change goes to the coding agent.
4. **Full path:** the Guide writes a concept. The **Concept Reviewer** and the OS reviews check it. The Guide fixes findings, then posts to Gate 1 on Linear.
5. After Gate 1 the Guide writes the PRD and design brief. The **PRD Validator** and the OS reviews check it, first once, then in up to three final rounds of two Validator runs each. Then Gate 2 on Linear, where the problem owner is the only approver.
6. Only the Guide talks to people (chat before Gate 1, Linear from Gate 1 on). Reviewing agents only read and write files.

### What Revora does with each `Next:` value

Every agent ends its main output with one line `Next: <value>`. Revora reads it and starts the next step with the listed files. The full table is in `shared/contract.md#next-values`; this is the short form.

| Next value | Revora starts | Files to pass |
| --- | --- | --- |
| `guide:start` | Guide | the owner's first message |
| `review:options` | OS review agent(s) in scope, stage `options` | latest options, code facts, run state |
| `review:change` | PRD Validator task `change` + OS review(s), stage `change` | latest change request, code facts, run state, its earlier validations and OS reviews, latest options OS reviews |
| `review:concept` | Concept Reviewer + OS review(s), stage `concept` | latest concept, code facts, run state, earlier concept and OS reviews, latest options OS reviews, gate files |
| `review:prd` | PRD Validator task `prd` (one run) + OS review(s), stage `prd` | latest PRD and design brief, approved concept, latest gate-1 file, code facts, run state, latest concept OS reviews |
| `review:prd-final` | PRD Validator twice (`run: a`, `run: b`, separate fresh runs) + OS review(s), stage `prd-changes` | as `review:prd`, plus previous PRD version and every validation and OS review since the latest gate |
| `guide:reviewed` | Hold until every expected review is in, then the Guide | the document, every review of it since the latest gate, gate files, code facts, run state |
| `wait` | Nothing. On the owner's next chat message or Linear comment: Guide with `guide:input` | the message, run state, latest documents and reviews, gate files, code facts |
| `guide:specify`, `guide:revise`, `guide:switch-full` | Guide | see the contract table |
| `approved` | End. PRD + code facts to engineering; PRD + design brief to design agent | |
| `approved-small` | End. Change request + code facts to coding agent | |
| `closed` | End | |
| `blocked: <reason>` | Pause; show the reason on the Linear issue (or chat) | |

Revora puts the task line first in each agent's task, for example `run: a · task: prd` or `stage: options`.

## Folder layout

```
guide/                 AGENTS.md, CHANGELOG.md, skills/ (8 skills; prd-read-code holds the 4 repo index files)
concept-reviewer/      AGENTS.md, CHANGELOG.md, skills/ (prd-review + 6 dimension skills)
prd-validator/         AGENTS.md, CHANGELOG.md, skills/prd-validate (with code-reading.md)
csp-os-review/         AGENTS.md, CHANGELOG.md, README.md, skills/ (prd-os-review-core, prd-csp-os-sources)
customer-os-review/    AGENTS.md, CHANGELOG.md, README.md, skills/ (prd-os-review-core, prd-customer-os-sources)
shared/                contract.md, CHANGELOG.md, writing-rules.md, os-owners.md, check_output.py, standards/, formats/
scripts/               check_agents.py (lint, run in CI)
```

Agents read `shared/`, their own `AGENTS.md` and the context files from repo `wiom-builder-documents` on branch `main`, at the full paths listed in each `AGENTS.md#what-you-can-reach`. They never browse the repo; they open only those paths. The check script runs from the repo root as `python3 skills/product/revora-agents/shared/check_output.py <doc> <file> --agent <agent>` and reads the agent's reading list from `skills/product/revora-agents/<agent>/AGENTS.md`. Nothing needs uploading as a file.

You can edit one agent's folder without touching the others. Edit `shared/` only for changes that apply to all agents, and log them in `shared/CHANGELOG.md`. Some text is copied on purpose so each prompt stands alone: the two OS reviewers' `prd-os-review-core` skill, the shared sections of their `AGENTS.md`, and the repo-path paragraph in all five `AGENTS.md`. `scripts/check_agents.py` keeps those copies the same; it runs in CI (`.github/workflows/revora-agents.yml`) on every pull request that touches this folder. Run it from the repo root: `python3 skills/product/revora-agents/scripts/check_agents.py`.

## Set-up per agent

For every agent: paste `AGENTS.md` into **Prompts**, upload each folder under `skills/` as a skill (with the files inside it), and connect repo `wiom-builder-documents` (read, branch `main`). Do not attach context files or `shared/` as files: the agent reads them from the repo. The lists below say which context files each agent reads; the 'must not read' lines are declared in its reading list and checked against what the agent reports in `## Files read`, not blocked by access, because the whole repo is connected.

### Guide
- **Skills:** prd-understand, prd-read-code (with repo-index.md, word-index.md, flows.md, gaps.md), prd-options, prd-concept, prd-specify, prd-resolve-findings, prd-gate-intake, prd-post-to-linear.
- **Context files it reads:** Wiom-Operational-Terminology.md, Wiom-System-Terminology.md, 03-Wiom-Platform-Overview.md, 00-Wiom-Company-Context.md, 02-Wiom-Strategic-Tradeoffs.md, 15-Wiom-Evidence-Principles-WIP.md, 10-Wiom-Systems-Thinking.md, 13-CSP-Persona.md, 14-Customer-Persona.md, HANDOFFS.md, SHARED-RECORDS.md, and the 04-workflow-context folder (it reads one workflow's 00-core.md).
- **Must not read:** 02-os-context folder, 11-Wiom-Customer-OS-Principles-WIP.md, 12-Wiom-CSP-OS-Principles-WIP.md, repo customers-os. (OS judgement belongs to the OS agents.)
- **Repos:** the code repos (read only). The repo index names them.
- **Tools:** Metabase (read), Wiom Analytics MCP (read), Linear (read; write only through prd-post-to-linear), sub-agent tool (one per repo read), shell (check script).
- **People:** the owner in chat; gate members, code owners and OS owners on Linear.

### Concept Reviewer
- **Skills:** prd-review (with dimension-rules.md), prd-dim-strategy, prd-dim-evidence-measure-size, prd-dim-simpler-option, prd-dim-risk-check-metrics, prd-dim-what-else-could-break, prd-dim-completeness.
- **Context files it reads:** Wiom-Operational-Terminology.md, Wiom-System-Terminology.md, 00-Wiom-Company-Context.md, 01-Wiom-Market-Context.md, 02-Wiom-Strategic-Tradeoffs.md, 10-Wiom-Systems-Thinking.md, 13-CSP-Persona.md, 14-Customer-Persona.md, 15-Wiom-Evidence-Principles-WIP.md, HANDOFFS.md, SHARED-RECORDS.md, 04-workflow-context folder.
- **Must not read:** 02-os-context folder, repo customers-os.
- **Repos:** the code repos (read only).
- **Tools:** Metabase, Wiom Analytics MCP, **sub-agent tool (required: each dimension runs in its own fresh context; without it the agent stops)**, shell.

### PRD Validator
- **Skills:** prd-validate (with code-reading.md).
- **Context files it reads:** Wiom-Operational-Terminology.md, Wiom-System-Terminology.md, HANDOFFS.md, SHARED-RECORDS.md, 04-workflow-context folder.
- **Must not read:** 02-os-context folder; the OS spec folders in customers-os (os-specs, proposals) and csp-os-yaml (os/). OS checks belong to the OS agents.
- **Repos:** the code repos, including service code in csp-os-yaml; customers-os only for consumer-feedback/.
- **Tools:** Metabase, Wiom Analytics MCP, shell. No Linear, no sub-agents.

### CSP OS Review
- **Skills:** prd-os-review-core (with checks.md), prd-csp-os-sources (with csp-sources.md).
- **Context files it reads:** Wiom-Operational-Terminology.md, Wiom-System-Terminology.md, 12-Wiom-CSP-OS-Principles-WIP.md, the 13 CSP OS files in 02-os-context/01-csp-os/.
- **Must not read:** 02-os-context/02-customer-os/, 11-Wiom-Customer-OS-Principles-WIP.md, repo customers-os.
- **Repos:** csp-os-yaml (SPR files under os/, only when a number is touched).
- **Tools:** shell only.

### Customer OS Review
- **Skills:** prd-os-review-core (with checks.md), prd-customer-os-sources (with customer-sources.md).
- **Context files it reads:** Wiom-Operational-Terminology.md, Wiom-System-Terminology.md, 11-Wiom-Customer-OS-Principles-WIP.md.
- **Must not read:** the 02-os-context folder (its customer OS files are an older version engineering does not use), 12-Wiom-CSP-OS-Principles-WIP.md.
- **Repos:** customers-os (os-specs/ and proposals/ only).
- **Tools:** shell only.

## Before the first live run

- **OS owners** are named in `shared/os-owners.md` (one owner for every CSP OS, one for every Customer OS). They answer every OS question; no one else does. Small changes that move an OS parameter inside its range need their written sign-off, and Gate 1 asks them OS questions.
- **Gate 2:** the problem owner is the only approver. Engineering and design receive the PRD after approval.
- **Sub-agent tool:** the Guide and the Concept Reviewer need it. Check Revora gives it to them.
- **Repo index date:** the Guide's repo index copy is dated 27 Nov 2026. Update the four files in `guide/skills/prd-read-code/` when the Repo Finder index changes.
- **Linear:** only the Guide writes to Linear. It asks the owner in chat which team to post in, before the first post. Status: PRD while in review, Todo when the PRD and design brief are ready to hand off, or the small change is signed off. Give the Guide Linear write access to those teams.

## Known limits (from the 1 Dec checks)

These are open after phase 2 (2 Dec):
- With both OS sides in scope, three final PRD rounds cost about 21 agent runs after Gate 1, against a target of 20.
- OS-owner findings may go to Gate 2 open; engineering counts a pending OS change as Critical/High.
