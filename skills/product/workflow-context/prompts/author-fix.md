# Author: fix pass

Usually sent to the same author with SendMessage (load it with ToolSearch `select:SendMessage` if it is deferred).
Put the full leads in a scratch file and point to it; paste a short summary of the critical and major leads into
the message.

**Fresh author instead:** a resumed author pays for its whole context on every pass (late in a run, 0.7–0.8M
tokens even for a few minor leads). For a small pass once the author's context is large, launch a new Opus agent
with `author.md` filled in (mode line: "The folder exists and is current; you are fixing leads on it") followed by
this message. It reads the folder and the cited code afresh.

---

Pass {{N}}: {{SOURCE}} leads on the folder. <!-- "an independent checker's" / "test round K's grader's" -->

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`{{SLUG_UPPER}}-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `{{FOLDER}}`{{EXTRA_SCOPE}}; nothing else anywhere). Code
comes only from `{{SRC}}`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `{{LEADS_FILE}}`.
Summary of the critical and major leads:
{{SUMMARY}}

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.
