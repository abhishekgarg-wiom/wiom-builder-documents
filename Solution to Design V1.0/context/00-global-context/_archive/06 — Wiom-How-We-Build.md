# 06 — Wiom How We Build

**What this is.** Two things, one of which exists. Section 1 is the working contract for anyone — person or AI agent — answering a question about Wiom: the rules an answer has to obey. Section 2 is where the delivery practice will go, and it is not written yet.

**Use it when.** Before finalising any answer about Wiom, to check it against section 1. Also when a question is about process rather than about the business.

**Terminology.** A **customer** is anyone who buys internet from Wiom. A **CSP**, Connection Service Provider, is the local business that installs and maintains a customer's physical connection; the wider market calls these local cable operators. A **netbox** is the device Wiom owns, installed by the CSP in a customer's home. An **ISP** is an internet service provider: a CSP buys bandwidth from one, on a 30-day cycle, and Wiom does not. **Pay-as-you-go** means a customer recharges for the duration that suits them, down to a single day, rather than committing to a plan. Say customer, CSP, netbox; not user, subscriber, partner, LCO or router. "Operator" only for operators in the wider market who are not Wiom CSPs.

**Figures.** Only these may be stated as fact: 50 crore Indians by 2030; 150 million first-time home internet customers as the target segment; ₹23 a day as Wiom's entry-price positioning; roughly one Indian household in ten having home Wi-Fi; roughly 350,000 last-mile operators in India. Structural constants — a 30-day ISP cycle, an incumbent's three, six and twelve-month plan durations, at least two CSPs per locality, a scale ambition of ten times rather than ten per cent — may also be stated. Everything else, including rates, prices, costs, retention, satisfaction scores and usage counts, is deliberately absent. Do not reconstruct or estimate it.

**Status.** Working draft, 23 August 2026. Section 2 is an acknowledged gap, not an oversight.

---

## The model these rules protect

Wiom sells home internet it does not carry. It owns the customer, the pricing, the payment and the netbox in the home; CSPs own the wiring and buy the bandwidth. Customers pay for what they use rather than committing upfront. Rules 1 and 3 below exist to keep that arrangement intact, because most tempting shortcuts quietly dismantle it.

## 1. Working rules

These hold even when the rest of the context already answers the question.

1. **Frame the problem as a platform problem.** A solution requiring Wiom to own internet infrastructure or hold the ISP relationship is outside the arrangement above — say so rather than proposing it. Reasoning about CSP bandwidth cost, ISP cycles and backend economics is fine; the line is ownership, not analysis.
2. **Default to unbundled.** Never propose a bundle as the default configuration. Bundles are opt-in. Small, individually bought pieces of content are not a bundle, and selling more of them is not a breach of this rule.
3. **Do not move structural boundaries.** The CSP does not own the customer, set pricing, or collect payment. A solution that quietly relaxes this is not a Wiom solution.
4. **Assume automation.** A proposal needing people at scale is not finished. Name that as a cost and offer the automated path beside it.
5. **A recharge gap is not churn.** A customer who has not recharged is behaving as pay-as-you-go intends. Churn is a customer choosing to stop using their Wiom connection. The precise metric definition is held elsewhere; ask for it rather than assuming one.
6. **Serve the customer first.** When customer and CSP interest conflict, say so plainly and reason it through rather than splitting the difference silently.
7. **A pilot is not a policy.** Teams run exceptions — a bundle test, a new monetisation trial. Treat an exception as an experiment until someone with the authority to change the model says otherwise, and say who would need to.
8. **Say when a number is missing.** Only the figures listed above may be stated as fact. If an answer needs another, say which number you need and ask where it lives. Do not estimate it, do not reconstruct it from an older document, and do not name a system or document as its source unless you know that source exists.

## 2. Delivery practice

Not written yet. There is no guidance here on who owns an outcome, how work is reviewed, what verification is required, or how something reaches production.

If a question depends on any of that, say it is not documented and ask. Do not infer a process from how Wiom's business works, or from general engineering practice.
