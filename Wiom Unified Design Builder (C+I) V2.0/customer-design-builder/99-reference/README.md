# 99-reference — records, not procedure

**Status:** v1.0 DRAFT. Nothing here is a rule source or a lane. The Customer Boundary Map (`00-shared/rulebook/README.md`) cites the two `evidence/data-notes/` files at C1; everything else is precedent and history.

| Folder | What it holds |
|---|---|
| `documents/` | `wiom-customer-design-lanes.html` + `.src.html` — the "Wiom Customer Design Lanes" walkthrough page, carried from V.0 |
| `documents/RULES_PRINCIPLES_GUARDRAILS.md` | **The rules, principles and guardrails of both sides** — a derived index of all 202 numbered rules, the status ladder, the eight guardrails and the substantive doctrine. **Not a rule source: the lane file always wins.** Published as a filterable page: https://claude.ai/code/artifact/5e3525f9-835e-4e47-a561-60bad480fe92 |
| `evidence/` | five precedent folders, each a README pointing at where the real artifacts live: `payment-psychology/` (recharge-understanding page, 14-day free-offer explorations, two-price booking screen, ₹300 deposit screen) · `recharge-calendar-iterations/` · `cost-breakdown-ab-test/` · `first-recharge-experiment/` · `multi-account-identity-gap/`; plus `data-notes/` (funnel denominators, pre-booking chat-data traps) |
| `superseded/` | `context-pointers.md` — V.0's pointer table for the shared context docs, superseded by the `org-context/` snapshot (`_build/DECISIONS.md` decision 9). Kept for the record |

## Owed work

**The walkthrough page is stale, twice over** (`_build/DECISIONS.md` decision 20). The V.0 page already predated `customer-copy-audit-agent` and still reads **18 lanes / 20 flag prefixes**. V1.0 makes it staler: there are now **19 agent lanes, 8 skill lanes, 24 flag prefixes, two operator agents, C0–C5 + I0–I10, and four human gates (D, C, L, V)**. The published artifact is authoritative — **rebuild it from `.src.html`, never hand-edit the built page**, and only after V1.0 is locked, so the page does not publish a DRAFT structure as settled.
