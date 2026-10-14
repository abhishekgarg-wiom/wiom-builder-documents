# Sweep conflicts (2026-10-14)

Authors list, never decide. Owner questions are written in the SKILL.md owner-question format before sending.

## service-task-to-resolution (258659a)
- SV1. An unknown Kapture title: Support Resolution OS either redirects the service task or refuses it, by a
  shadow-mode switch with no config fallback and no written value (the Java field defaults to false, which means
  refuse). Under D6 (code default = fallback, else the source literal) and D7 (the code default's path is main),
  refusal is the main path; the folder now makes redirect the main path. Orchestrator: settled by D6/D7; apply in the
  service revise (changes step 2, 02-lifecycles, ISS-SERVICE-26). Not blocking.
- SV2. recharge-to-isp-renewal's rows for AWS_SCHEDULER_ENABLED and RECHARGE_EXPIRED should name this folder back
  (recharge author).
