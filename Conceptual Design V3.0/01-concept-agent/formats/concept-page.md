# The concept page data: concept.json
> **In plain words** · What the agent writes so the concept page can be built. A view of the stage files, never a new source.

`python3 01-concept-agent/checks/conceptcheck.py page <run>/concept.json` must PASS, then `build_concept_page.py` makes `CONCEPT_PAGE.html`. Word limits keep it easy to grab; detail stays in the stage files.

```jsonc
{
  "title": "Net-box return",                 // the problem, never the fix
  "app": "customer app",                     // customer app | CSP app | both
  "decider": "Bhavin (problem owner)",
  "mode": "full",                            // light: 1 concept, 1 to 2 drafts, 2+ directions dropped | full: 2 concepts, 2 to 4 drafts each
  "today_source": "screenshots",             // or "words" when no screenshot repo and no phone screenshots (today items then have img null)
  "status": "draft",                         // draft | agreed
  "round": 1,                                // feedback rounds so far
  "terms": [{"term": "Carry fee", "means": "at most 15 words"}],   // 3 to 12 words a newcomer may not know
  "problem": {
    "statement": "at most 45 words: the problem statement",
    "who": "at most 35 words: who has it, in what moment",
    "what_goes_wrong": "at most 45 words",
    "why": "at most 45 words: the root cause",
    "goal": {"metric": "failed pickups", "today": "64%", "target": "40% or less", "by": "no date yet"},
    "jobs": {"functional": "at most 25 words", "emotional": "...", "social": "... or 'Not written in the sources'"},
    "numbers": [{"value": "64%", "label": "at most 12 words"}],     // 0 to 4
    "unknowns": [{"what": "at most 20 words", "owner": "who can answer"}],
    "out_of_scope": ["at most 12 words"]       // 1 to 5: what this concept work will NOT do (Shape Up "no-gos")
  },
  "today_flow": [{"who": "customer", "step": "at most 12 words", "screen": "<today id or null>", "pain": "at most 12 words, where it breaks (at least one)",
                  "branches": [{"if": "at most 8 words", "then": "at most 12 words", "kind": "alt | error"}]}],   // 3 to 10: today's flow chart; branches feed the detailed Flow charts section
  "today": [                                  // real screens, copied unchanged from the screenshot repo
    {"id": "pickup-chat", "img": "today/pickup-chat.png", "caption": "at most 6 words", "what": "at most 20 words"}
  ],
  "concepts": [                               // exactly 2 (1 only with "single_reason")
    {
      "key": "A",
      "name": "at most 6 words",
      "idea": "at most 40 words: how it works, for the customer and in the system",
      "helps_goal": "at most 25 words",
      "for_customer": "at most 25 words",
      "solution_words": "at most 150 words: the solution in words",
      "drafts": [{"draft": "drafts/A-1.png", "today": "<today id or null>", "caption": "at most 6 words", "note": "at most 15 words"}],   // 2 to 4: proposed design
      // each step may carry "branches": [{"if", "then", "kind"}]; at least one step per concept must (what happens when it goes wrong)
      "steps": [{"who": "customer | partner | engineer | Wiom | system", "step": "at most 12 words", "new": true}],   // 3 to 8
      "changes": [                            // optional: numbered notes on today's screens
        {"screen": "pickup-chat", "kind": "change | add | remove", "note": "at most 15 words", "box": [x1, y1, x2, y2]}
      ],
      "outside_app": [{"what": "at most 15 words", "owner": "repo, OS or team"}],
      "checks": {                              // one plain line each; the files hold the proof
        "job":    {"result": "proven | partly | not proven", "line": "at most 20 words"},
        "metric": {"result": "shown | weak | cannot show", "line": "at most 20 words: the number that moves first"},
        "gaps":   {"result": "none | minor | major", "line": "at most 20 words"},
        "values": {"result": "pass | concerns", "line": "at most 20 words"},
        "critic": {"result": "pass | concerns", "line": "at most 20 words"}
      },
      "bet": {"believe": "at most 25 words: we believe <change> will <effect> for <who>",
              "know_when": "at most 25 words: we will know we are right when <signal> (the number that moves first)"},
      "riskiest": {"assumption": "at most 20 words: important to success, least evidence",
                   "test": "at most 20 words: the cheapest way to check it before building"},
      "good": ["at most 15 words"], "bad": ["at most 15 words"],     // 1 to 3 each
      "files": ["SOLUTION_CONCEPT_A.md", "JTBD_PROOF_A.md"]           // shown folded, small
    }
  ],
  "compare": {"goal": ["A cell", "B cell"], "customer_effort": [], "risk": [], "team_effort": []},   // at most 18 words a cell
  "considered": [{"name": "at most 6 words", "why_not": "at most 15 words"}],   // 1 to 5 other directions looked at and dropped
  "suggested": "A",
  "why": "at most 30 words",
  "questions": [ /* other open choices, HARD RULE shape: id, text (<=28 words, one ?), options A/B(/C) with label (<=12 words) and goal, customer_effort, risk, team_effort (<=18 words each), suggested, why (<=30 words) */ ],
  "alignments": [],                          // facts, each with suggestion, conflict, what was agreed: formats/guardrails-alignment.md
  "challenges": [],                          // suggestions the critic is questioning; never blocking
  "prototype_url": "",                       // required: the click-through of each concept's main flow (section 5 of the page)
  "calls": {},                                // recorded by conceptcheck.py reply
  "decision": null,                           // {"pick": "A", "who": "...", "when": "...", "words": "..."} after the pick
  "sources": [{"name": "Diagnosis", "ref": "Netbox_Return_Diagnosis.md"}]
}
```

**Why these parts (industry practice):** the recommendation comes first (BLUF); each concept is a testable bet (Lean UX: "we believe ... we will know when ..."); its riskiest assumption and the cheapest test (Torres, Bland's assumption mapping); out of scope (Shape Up no-gos); directions considered (diverge, then converge: Double Diamond, Torres); one decider, others give feedback (RAPID); plain language, sentences of 25 words or fewer (GOV.UK).

**Rules the check enforces:** every word limit above; no em dash; no stage codes, flag ids or file names in the readable text; every `changes[].screen` is a `today` id whose image exists; a box sits inside its image; two concepts with different names and ideas; `suggested` is a concept key; every question in the HARD RULE shape; every insider word used is in `terms`; every concept has a bet and a riskiest assumption with a test; 1 to 5 out-of-scope lines and 1 to 5 directions considered; no sentence over 25 words.
