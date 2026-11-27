# Revora agents: problem-owner PRD workflow (v3)

Three Revora agents that take a problem owner's idea to a reviewed PRD, a coding spec and a design brief.

| Folder | What Revora loads directly | Reads from this repo at run time |
| --- | --- | --- |
| `guide/` | `AGENTS.md`, skills in `skills/` | `shared/contracts.md`, `shared/writing-rules.md`, context files |
| `reviewer/` | `AGENTS.md`, skills in `skills/` | `shared/contracts.md`, `shared/writing-rules.md`, context files |
| `spec-writer/` | `AGENTS.md`, skills in `skills/` | `shared/contracts.md`, `shared/writing-rules.md`, context files |

`repo-finder/` is a separate, stand-alone agent: it names the code repos to look at for a ticket, document or question, and any agent (such as the Guide) can call it. It works from its own index in `repo-finder/skills/find-repos/` and reads nothing from this repo at run time. See `repo-finder/README.md`.

Each skill folder holds its `SKILL.md`, the format files it writes (`formats/`) and its own copy of `check_output.py`.

Do not edit this folder by hand. The masters live with the workflow's working files; change them there, run `scripts/sync_copies.sh <path to this repo>`, then open a pull request. `shared/contracts.md` is the source of truth for every agent.
