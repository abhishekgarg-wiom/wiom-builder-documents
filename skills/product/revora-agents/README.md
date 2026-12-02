# Revora agents: PRD workflow

Five Revora agents take a problem owner's idea to a PRD and design brief that engineering can build, or a change request for a small change: Guide, Concept Reviewer, PRD Validator, CSP OS Review and Customer OS Review.

- **Set-up and how they work together:** `PRD-WORKFLOW-SETUP.md`.
- **Rules every agent follows:** `shared/contract.md`; shared changes are logged in `shared/CHANGELOG.md`.
- **Each agent:** its own folder (`AGENTS.md` for the Revora prompt, `skills/`, `CHANGELOG.md`).
- **Lint:** `python3 skills/product/revora-agents/scripts/check_agents.py` from the repo root; CI runs it on pull requests that touch this folder.

Edit an agent's folder directly, in a pull request. Text copied on purpose between agents must stay the same; the lint says where.

Not part of this workflow: `repo-finder/` (a separate agent; see its README) and `working/` (reference notes).
