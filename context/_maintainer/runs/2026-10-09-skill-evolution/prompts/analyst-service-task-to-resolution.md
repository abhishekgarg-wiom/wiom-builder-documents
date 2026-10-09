# Diagnosis analyst: service-task-to-resolution

Read `analyst-common.md` in this folder first and follow it. Your folder is `service-task-to-resolution`. It PASSED at round 3 (rounds 0/3/5, 1/1/4, 0/1/3; checker 1/3/8). It is your contrast: find what went differently here, as well as what still failed.

## Your task
Write `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/diagnosis/service-task-to-resolution.md`
with these sections, in this order:

1. **Lead table.** Every critical and major lead for this folder: from the checker (`RUN/leads/service-task-to-resolution-checker.md`),
   every test round (`RUN/rounds/service-task-to-resolution/rN-grade.md`) and the cross-folder check (`RUN/leads/cross-folder-checker.md`,
   this folder's leads only). Columns: `Lead id (source-number) | Severity | The claim in one line | Surface (customer
   app, CSP app, Technician app, Wiom Hub, server, seam) | Primary tag | Secondary tag | Evidence (agent id + digest
   time, run file, or repo/path:line) | Would the skill as it now stands (S1–S11, current files) have prevented it? |`.
   Fill the table first, then the sections below.
2. **Root-cause counts** by tag, and by source (checker, round 1…, cross-folder).
3. **Scouting:** what the scout (`agents.tsv`, role scout) and `RUN/scout-service-task-to-resolution.md` told the author; which of
   those facts were wrong or missing, and what that cost later.
4. **Authoring:** how the author split its work (what it read itself, what it gave to helpers and with what
   prompts, whether it opened the code behind helper claims before writing); the order it wrote files; how its
   context grew per pass; whether quality fell in later passes (for example a fix that broke something else or
   re-wrote a fact wrongly). Name the agent ids.
5. **Checking and fixing:** what the checker read and missed (apps vs server); how the orchestrator's fix prompts
   (`RUN/prompts/fixN-service-task-to-resolution.md`) relayed leads; whether each fix pass re-derived from code or patched text; any
   lead that came back.
6. **Hypotheses H1–H7:** verdict and evidence for each, and any new mechanism you found.
7. **What worked:** practices that produced facts that held up through every round.
8. **Candidate skill changes:** each tied to rows in your lead table. Include instructions to REMOVE or relax if
   your evidence shows they cost effort without effect, and any change of agent type, model or role.
