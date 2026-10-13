# Cross-folder fix pass (2026-10-10): shared instructions

Leads file: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/leads/cross-folder-checker.md` (read your folder's group, and the "Seeds" section for context).
Rules: same write scope as before (your folder only); for each lead state the claim, re-derive it from code on both
sides, fix every sentence carrying it (in its one home, links elsewhere), or reject it with the reason. Never edit
another folder. Run the lint to 0. No helper agents.

Naming decisions for every folder (apply where the lead names them):
- the staff who handle refunds and customer calls are the **Wiom CX team** (not "Wiom CX user" or "Staff user"; where
  the team really is unknown, say "Wiom staff (team UNKNOWN)");
- the owner-ruled **extra internet days**, never "free days";
- the old booking folder is now two: **booking-fee-to-address** (to the connection request; owns the booking fee and its
  refund on any cancel) and **address-to-install** (from the connection request to install done or failed);
- issue ids: ISS-BOOKING-NN that moved are now ISS-INSTALL-NN (address-to-install's register maps each as "formerly
  ISS-BOOKING-NN"); ISS-BOOKING-54 and -16 are retired into ISS-RECHARGE-12 and -48.
- where two folders rate the same defect differently, re-derive which rating fits WRITING-RULES' severity table and say
  in your reply which you chose; the other folder's author gets the same lead.
Reply in under 250 words: per lead fixed / rejected (why) / partly, the files changed, and the final lint line.
