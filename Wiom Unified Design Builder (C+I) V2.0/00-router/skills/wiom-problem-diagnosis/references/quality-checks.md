# Quality checks — run after each section (Step 3) and in full at the end (Step 5)

Each check has a severity:
- **error**: blocks Proven, and blocks Not proven if structural.
- **warning**: fix it, or record why not.
Put each failure to the PM as one question with the reason. Don't fix facts yourself.

## 1. Quality — is the input good enough?

| ID | Check | Severity |
|---|---|---|
| Q1 | Every claim of fact cites an `[E#]` or a `[U#]`. Symptoms, trend, shares, quotes, emotions, behaviours, workarounds, cause evidence, current metric values and Wiom benchmarks all count as claims. | error |
| Q2 | Each E row names a source someone else could find: the query or dashboard name, or who was called, how many and when. "Internal data" or "we spoke to users" fails. | error |
| Q3 | The §1 symptom is observed, not interpreted. It has a number, a date and a source. | error |
| Q4 | Quotes are verbatim, attributed to an E row of type Call, and kept apart from "Our reading". | error |
| Q5 | No vague quantities ("many", "often", "most", "significant", "a lot") where a number is possible. | warning |
| Q6 | Each §3 level has a real rival cause. "Other", "none" or "random" does not count. | error |
| Q7 | The evidence cited for the chosen cause would look different if the rival were true. Evidence that fits both causes equally does not justify the choice. | warning |
| Q8 | Nothing the AI proposed is in the file unless the PM accepted it. No number, quote or share that the PM did not give or confirm. | error |
| Q9 | Industry best benchmarks carry a link, and say where the comparison is loose. | warning |

## 2. Logic — does it hang together?

| ID | Check | Severity |
|---|---|---|
| L1 | Whose problem: the §1 issue belongs to a canonical actor. It is not an efficiency problem for a Wiom internal team. | error |
| L2 | No solution in §1 to §5. No cause reads "lack of feature X" or "no system for Y". Ideas go under Parked solution ideas. | error |
| L3 | Trend needs two or more time points on the same definition. | error |
| L4 | §2 shares state their base and date. Shares that should be exclusive add up to no more than 100%. | error |
| L5 | Chain continuity: each level's "why" asks about the cause chosen at the level above, and read upward every chosen cause explains the one above it. | error |
| L6 | Stop rule: fewer than six levels (0 to 5) only with a real "beyond our control" reason. | error |
| L7 | Causes are systemic. No person or team blamed as the cause. | error |
| L8 | Root cause line = the chosen cause at the last level. | error |
| L9 | Each reframe summary slot matches its source: actor ↔ §2 group, observable issue ↔ §1 symptom, core reason ↔ §3 root cause, upstream breakdown ↔ the level above it, impact ↔ §2 emotions and behaviours. | error |
| L10 | §5 outcome (b) follows from the root cause. If the root cause were fixed, the §1 symptom should move. | error |
| L11 | Each impact metric connects to the §1 symptom, and moves when the job is done better. | error |
| L12 | Arithmetic: "If solved" values, shares and benchmarks recompute from their inputs. Dates agree across sections. | error |
| L13 | The chosen benchmark is one of the three, and the reason is not just that it's easiest to beat. | warning |

## 3. Clarity — can a stranger read it one way only?

| ID | Check | Severity |
|---|---|---|
| C1 | Canonical terms from the Operational and System Terminology. No banned or deprecated words in prose, and collision terms qualified per the collision register. Identifiers are quoted verbatim. | error |
| C2 | Writing rules: common words; short over long; no cuttable words; active voice; no foreign, scientific or jargon terms with an everyday equivalent. Quotes are exempt. | warning |
| C3 | One idea per cell. No cell needs another section to make sense. | warning |
| C4 | The outsider explanation uses no Wiom-only terms it could do without. | warning |
| C5 | Job statements pass every test in `jtbd-guide.md`. | error |

## 4. Judgement checks at lint time (the script cannot do these)

Walk the finished file once, top to bottom, and run:
- **L1, L2, L5, L7, L9, L10, L11, L13**: they need reading, not pattern matching.
- **Q4, Q6, Q7, Q8**: check each against the conversation.
- **C1**: on words the script cannot judge, such as collision terms like "renewal", "entitlement", "exposure" and "plan".
- **C3, C4, C5**.

Report every finding in the table given in SKILL.md Step 5.

**Last test: the sceptic.** Read §1 and §3 as a sceptical director would. Where would they say "you haven't shown that"? Each such place is either an untested belief not yet marked, or a finding.
