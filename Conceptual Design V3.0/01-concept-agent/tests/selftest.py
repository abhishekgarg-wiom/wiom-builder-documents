#!/usr/bin/env python3
"""Self-test: the checker catches what it must, the page builds and its script is valid."""
import copy, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "01-concept-agent", "checks"))
import conceptcheck as cc  # noqa: E402

EX = os.path.join(ROOT, "examples", "netbox-return")
good = json.load(open(os.path.join(EX, "concept.json"), encoding="utf-8"))
failed = 0


def check(name, errs, want_errors):
    global failed
    ok = bool(errs) == want_errors
    failed += not ok
    print(("ok" if ok else "WRONG") + f": {name}" + (f" -> {errs[0]}" if errs and want_errors else ""))


check("the example page passes", cc.validate_page(good, EX), False)
bad = {
    "one concept, no reason": lambda c: c["concepts"].pop(),
    "two concepts the same": lambda c: c["concepts"][1].update(name=c["concepts"][0]["name"], idea=c["concepts"][0]["idea"]),
    "a change on a screen not in today": lambda c: c["concepts"][0]["changes"][0].update(screen="nope"),
    "a box outside the screen": lambda c: c["concepts"][0]["changes"][0].update(box=[0, 0, 900, 100]),
    "no bet": lambda c: c["concepts"][0].pop("bet"),
    "no riskiest assumption": lambda c: c["concepts"][1].pop("riskiest"),
    "no out of scope": lambda c: c["problem"].pop("out_of_scope"),
    "no directions considered": lambda c: c.pop("considered"),
    "a long sentence": lambda c: c["problem"].update(who=" ".join(["word"] * 30) + "."),
    "no problem statement": lambda c: c["problem"].pop("statement"),
    "only two of the three jobs": lambda c: c["problem"]["jobs"].pop("social"),
    "no today flow": lambda c: c.pop("today_flow"),
    "today flow with no pain marked": lambda c: [st.pop("pain", None) for st in c["today_flow"]],
    "a concept with no 'what if it goes wrong' branches": lambda c: [st.pop("branches", None) for st in c["concepts"][0]["steps"]],
    "a branch that is too long": lambda c: c["today_flow"][2]["branches"][0].update(then=" ".join(["word"] * 14)),
    "no solution in words": lambda c: c["concepts"][0].pop("solution_words"),
    "no proposed design drafts": lambda c: c["concepts"][1].update(drafts=[]),
    "a draft image missing": lambda c: c["concepts"][0]["drafts"][0].update(draft="drafts/none.png"),
    "an alignment with no owner words": lambda c: c["alignments"][0].update(words=""),
    "an alignment that does not say what the conflict was": lambda c: c["alignments"][0].update(conflict=""),
    "a page with no prototype": lambda c: c.update(prototype_url=""),
    "a challenge with no next step": lambda c: c["challenges"][0].update(next=""),
    "decided against the critic with no reason": lambda c: c["challenges"][0].update(status="decided_against", reason=""),
    "an internal code in the text": lambda c: c["concepts"][0].update(idea="Per Gate C and DIAGNOSIS.md the code is sent."),
    "an em dash": lambda c: c.update(why="It removes the cause — at the door."),
    "an insider word not explained": lambda c: c.update(terms=[t for t in c["terms"] if "Carry" not in t["term"]]),
    "a check with no result": lambda c: c["concepts"][0]["checks"]["job"].update(result="maybe"),
    "a question with no suggestion": lambda c: c["questions"][0].update(suggested="Z"),
    "a question option missing team effort": lambda c: c["questions"][0]["options"][0].pop("team_effort"),
    "agreed with no decider words": lambda c: c.update(status="agreed", decision={"pick": "A"}),
}
for name, mut in bad.items():
    c = copy.deepcopy(good); mut(c)
    check(f"caught: {name}", cc.validate_page(c, EX), True)

def light(c):
    c["mode"] = "light"; c["concepts"] = c["concepts"][:1]; c["suggested"] = "A"
    c["compare"] = {k: v[:1] for k, v in c["compare"].items()}
    return c
check("a Light mode page (one concept) passes", cc.validate_page(light(copy.deepcopy(good)), EX), False)
lc = light(copy.deepcopy(good)); lc["concepts"].append(copy.deepcopy(good["concepts"][1]))
check("caught: Light mode with two concepts", cc.validate_page(lc, EX), True)
lc = light(copy.deepcopy(good)); lc["considered"] = lc["considered"][:1]
check("caught: Light mode with fewer than 2 directions dropped", cc.validate_page(lc, EX), True)
wc = copy.deepcopy(good); wc["today_source"] = "words"
for t in wc["today"]:
    t["img"] = None
check("a page with no screenshots (screens in words) passes", cc.validate_page(wc, EX), False)
fc = copy.deepcopy(good); fc["today"][0]["img"] = "today/missing.png"
check("caught: a screenshot missing when screenshots are the source", cc.validate_page(fc, EX), True)

msg_good = """📍 Pick the concept
Running now: nothing, waiting for you
You need to: read the concept page and answer 1 question
Next: I write the hand-off for Solution to Design

We suggest Concept A: code at the door. It removes the reason to scan late.
Concept page: https://example

**1. How should a customer with no mobile data get the code?**
**A.** Remind them to keep data on (suggested).
Goal: covers most customers · Customer effort: turn data on · Risk: no-data customers miss it · Team effort: one line
**B.** Send it by SMS too.
Goal: works with no data · Customer effort: none · Risk: SMS cost · Team effort: SMS setup
*Why A:* one line covers the common case.
Reply **1A** or **1B**."""
check("a good message passes", cc.validate_message(msg_good), False)
check("caught: no status lines", cc.validate_message(msg_good.split("\n", 4)[4]), True)
check("caught: question without suggestion", cc.validate_message(msg_good.replace(" (suggested)", "")), True)
check("caught: options not compared on risk", cc.validate_message(msg_good.replace("Risk:", "Danger:")), True)
check("caught: a vague question", cc.validate_message(msg_good + "\nThoughts?"), True)

ho = open(os.path.join(EX, "CONCEPT.md"), encoding="utf-8").read()
check("the example hand-off passes", cc.validate_handoff(ho), False)
check("caught: hand-off missing a section", cc.validate_handoff(ho.replace("## 7. The number that moves first", "## 7. Metric")), True)
check("caught: hand-off without the alignments section", cc.validate_handoff(ho.replace("## 11. Alignments (facts)", "## 11. Notes")), True)
check("caught: hand-off with no agreed words", cc.validate_handoff(ho.replace('"Go with A, code at the door"', "")), True)

td = tempfile.mkdtemp()
shutil.copytree(EX, os.path.join(td, "ex"))
p = os.path.join(td, "ex", "concept.json")
fb = """# Feedback on the agent: netbox-return
Run: netbox-return-20261209 · App: customer app · Agent: v3.5.0 · Started: 2026-12-09
## ★ Check the problem
- **Rounds:** 1. Why: the diagnosis was clear
- **In the problem owner's words:** none
## ★ Pick
- **Rounds:** 2. Why: the flow chart was too small
## Overall
- **In the problem owner's words:** "Clear page, the flow charts helped"
- **Pull request:** not sent: test
"""
check("the feedback file passes", cc.validate_feedback(fb), False)
check("caught: a phone number in the feedback file", cc.validate_feedback(fb + "customer 9876543210 called"), True)
check("caught: feedback with no problem owner words", cc.validate_feedback(fb.replace("In the problem owner's words", "Words")), True)

r = subprocess.run([sys.executable, os.path.join(ROOT, "01-concept-agent", "checks", "conceptcheck.py"), "reply", p,
                    "From: Bhavin\nPick: Concept A\nProblem: Agree\nConcept B: Change: make the tap a WhatsApp reply\nQ1 B\nAligned with Nishit: partner app adds code entry. Suggestion: engineer types the code in the partner app. Conflict: partner app changes need Nishit's OK. Words: \"ok from partner side\" Link: https://slack.example/x\nSuggestion: send the code by SMS as well\nPrototype: the engineer visit, concept A", "x"], capture_output=True, text=True)
c = json.load(open(p))
ok = r.returncode == 0 and c["calls"]["B"][0]["who"] == "Bhavin" and c["questions"][0]["answer"].startswith("B") and c["pick_said"]["pick"] == "A"
failed += not ok; print(("ok" if ok else "WRONG") + ": a pasted reply is recorded, with who said it")
al = c["alignments"][-1]
ok = al["owner"] == "Nishit" and al["conflict"].startswith("partner app changes") and al["suggestion"].startswith("engineer types") and al["what"] == "partner app adds code entry" and al["reported_by"] == "Bhavin" and al["link"].startswith("https") and c["challenges"][-1]["status"] == "new" and c["prototype_request"]["flows"].startswith("the engineer")
failed += not ok; print(("ok" if ok else "WRONG") + ": an owner alignment is stored as a fact; a suggestion goes to the critic")
r = subprocess.run([sys.executable, os.path.join(ROOT, "01-concept-agent", "checks", "conceptcheck.py"), "reply", p, "Concept A: Change: no", "x"], capture_output=True, text=True)
failed += r.returncode == 0; print(("ok" if r.returncode else "WRONG") + ": caught: a Change with no reason")

out = os.path.join(td, "page.html")
subprocess.run([sys.executable, os.path.join(ROOT, "01-concept-agent", "checks", "build_concept_page.py"), p, out], check=True, stdout=subprocess.DEVNULL)
html_ = open(out, encoding="utf-8").read()
if shutil.which("node"):
    js = os.path.join(td, "p.js"); open(js, "w").write(html_[html_.rindex("<script>") + 8:html_.rindex("</script>")])
    r = subprocess.run(["node", "--check", js], capture_output=True, text=True)
    failed += r.returncode != 0; print(("ok" if r.returncode == 0 else "WRONG") + ": the page script is valid")
r = subprocess.run([sys.executable, os.path.join(ROOT, "01-concept-agent", "checks", "build_prototype.py"), os.path.join(td, "ex", "prototype.json"), os.path.join(td, "pr.html")], capture_output=True, text=True)
failed += r.returncode != 0; print(("ok" if r.returncode == 0 else "WRONG") + ": the click-through prototype builds")
print("FAILED" if failed else "ALL PASS")
sys.exit(1 if failed else 0)
