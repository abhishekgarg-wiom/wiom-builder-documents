#!/usr/bin/env python3
"""Conceptual Design V3 checker.

Plain words: keeps every concept page, message and hand-off short, plain and honest,
and records the feedback people paste from the concept page.

Usage:
  conceptcheck.py page <concept.json>                     the concept page data (must PASS before building the page)
  conceptcheck.py message <MSG.md>                        a message to a person: status lines, HARD RULE questions, plain words
  conceptcheck.py reply <concept.json> <reply.txt|text> "<who>"   record feedback pasted from the concept page
  conceptcheck.py handoff <CONCEPT.md>                    the hand-off file for Solution to Design V3
"""
import datetime, json, os, re, struct, sys

POINTS = ["goal", "customer_effort", "risk", "team_effort"]
CHECKS = {"job": ("proven", "partly", "not proven"), "metric": ("shown", "weak", "cannot show"),
          "gaps": ("none", "minor", "major"), "values": ("pass", "concerns"), "critic": ("pass", "concerns")}
CODES = re.compile(r"\b(Gate [A-Z]|C[0-5]\b|R[0-4]\b|DX-|JP-|LM-|CG-|SD-|RT-|O-[A-Z]|W-\d|DIAGNOSIS\.md|SOLUTION_CONCEPT|JTBD_PROOF|LEADING_METRICS|CONCEPT_GAPS|\w+\.(md|json|py|html)\b)")
INSIDER = [r"\bJTBD\b", r"\bOTP\b", r"\bdp\b", r"\bguardrails?\b", r"\blapsed\b", r"\bleading metric\b", r"\bcounter-metric\b",
           r"\bdoctrine\b", r"\bCSP\b", r"\bOS rules?\b", r"\bpersona\b", r"\bfunnel\b", r"\bcarry fee\b", r"\bhandshake\b"]


def words(x):
    return len(str(x or "").split())


def fail(errs):
    for e in errs:
        print("FAIL:", e)
    print(f"{len(errs)} problem(s). Fix them and run again.")
    sys.exit(1)


def plain(text, where):
    errs = []
    if "—" in str(text):
        errs.append(f"{where}: has an em dash; use a colon, comma or full stop")
    m = CODES.search(str(text))
    if m:
        errs.append(f"{where}: '{m.group(0)}' is an internal code or file name; say it in plain words")
    return errs


def lim(obj, key, n, where, need=True):
    v = obj.get(key) if isinstance(obj, dict) else None
    if need and not str(v or "").strip():
        return [f"{where}.{key} is empty"]
    if words(v) > n:
        return [f"{where}.{key} is {words(v)} words; at most {n}"]
    return plain(v, f"{where}.{key}") if v else []


def png_size(path):
    try:
        with open(path, "rb") as f:
            head = f.read(24)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
    except OSError:
        pass
    return None


def check_question(q, where):
    errs = []
    qid = q.get("id", "?")
    w = f"{where} {qid}"
    errs += lim(q, "text", 28, w)
    if str(q.get("text", "")).count("?") != 1:
        errs.append(f"{w}: ask one thing, ending with one question mark")
    opts = q.get("options") or []
    if not 2 <= len(opts) <= 3 or [o.get("key") for o in opts] != ["A", "B", "C"][:len(opts)]:
        errs.append(f"{w}: needs options A, B (and C only if real), in order")
    for o in opts:
        errs += lim(o, "label", 12, f"{w} option {o.get('key')}")
        for p in POINTS:
            errs += lim(o, p, 18, f"{w} option {o.get('key')}")
    if q.get("suggested") not in [o.get("key") for o in opts]:
        errs.append(f"{w}: mark one option as suggested")
    errs += lim(q, "why", 30, w)
    return errs


def validate_page(c, base):
    errs = []
    for k in ("title", "app", "decider", "problem", "today", "concepts", "compare", "suggested", "why", "terms"):
        if k not in c:
            errs.append(f"missing {k}")
    if errs:
        return errs
    p = c["problem"]
    for k, n in (("statement", 45), ("who", 35), ("what_goes_wrong", 45), ("why", 45)):
        errs += lim(p, k, n, "problem")
    g = p.get("goal") or {}
    for k in ("metric", "today", "target", "by"):
        if not str(g.get(k, "")).strip():
            errs.append(f"problem.goal.{k} is empty (say 'no target yet' or 'no date yet' if so)")
    jobs = p.get("jobs") or {}
    for k in ("functional", "emotional", "social"):
        errs += lim(jobs, k, 25, "problem.jobs")  # all three; mark a guess "(assumption)"
    if len(p.get("numbers") or []) > 4:
        errs.append("problem.numbers: at most 4")
    for i, n in enumerate(p.get("numbers") or [], 1):
        errs += lim(n, "label", 12, f"problem.numbers {i}")
    oos = p.get("out_of_scope") or []
    if not 1 <= len(oos) <= 5:
        errs.append("problem.out_of_scope: say 1 to 5 things this work will not do")
    for i, s in enumerate(oos, 1):
        if words(s) > 12:
            errs.append(f"problem.out_of_scope {i} is {words(s)} words; at most 12")
    for i, u in enumerate(p.get("unknowns") or [], 1):
        errs += lim(u, "what", 20, f"problem.unknowns {i}")
        if not str(u.get("owner", "")).strip():
            errs.append(f"problem.unknowns {i}: name who can answer it")

    terms = c.get("terms") or []
    if not 3 <= len(terms) <= 12:
        errs.append(f"terms has {len(terms)}; list 3 to 12 words a newcomer may not know")
    for t in terms:
        if not str(t.get("term", "")).strip():
            errs.append("terms: each needs a term")
        errs += lim(t, "means", 15, f"terms '{t.get('term')}'")

    mode = c.get("mode", "full")
    if mode not in ("light", "full"):
        errs.append("mode must be light or full")
    words_only = c.get("today_source") == "words"
    ids = {}
    for s in c["today"]:
        sid = s.get("id")
        img = os.path.join(base, str(s.get("img", "")))
        size = png_size(img)
        if words_only and not s.get("img"):
            ids[sid] = None
            errs += lim(s, "caption", 6, f"today '{sid}'") + lim(s, "what", 20, f"today '{sid}'")
            continue
        if not sid or not os.path.exists(img):
            errs.append(f"today '{sid}': image {s.get('img')} not found (copy it from the screenshot repo into today/, or set today_source to words)")
        elif size and size[0] > size[1]:
            errs.append(f"today '{sid}': image is wider than tall; use a single phone screen")
        ids[sid] = size
        errs += lim(s, "caption", 6, f"today '{sid}'")
        errs += lim(s, "what", 20, f"today '{sid}'")

    tf = c.get("today_flow") or []
    if not 3 <= len(tf) <= 10:
        errs.append("today_flow: write today's journey as 3 to 10 steps (the flow chart of today)")
    for i, s in enumerate(tf, 1):
        errs += lim(s, "step", 12, f"today_flow {i}") + lim(s, "pain", 12, f"today_flow {i}", need=False)
        if not str(s.get("who", "")).strip():
            errs.append(f"today_flow {i}: say who acts")
        if s.get("screen") and s["screen"] not in ids:
            errs.append(f"today_flow {i}: screen '{s['screen']}' is not in today")
    def branches(steps, where):
        out = []
        for i, st in enumerate(steps, 1):
            for j, b in enumerate(st.get("branches") or [], 1):
                out += lim(b, "if", 8, f"{where} {i} branch {j}") + lim(b, "then", 12, f"{where} {i} branch {j}")
                if b.get("kind", "alt") not in ("alt", "error"):
                    out.append(f"{where} {i} branch {j}: kind must be alt or error")
        return out
    errs += branches(tf, "today_flow")
    for x in c.get("concepts") or []:
        errs += branches(x.get("steps") or [], f"concept {x.get('key')} step")
        if not any(st.get("branches") for st in x.get("steps") or []):
            errs.append(f"concept {x.get('key')}: add what happens when something goes wrong (branches) on at least one step, for the flow chart")
    if not any(s.get("pain") for s in tf):
        errs.append("today_flow: mark where today breaks (pain) on at least one step")

    cs = c["concepts"]
    if mode == "light" and len(cs) != 1:
        errs.append("light mode shows one concept (plus the directions dropped)")
    if mode == "full" and len(cs) != 2 and not (len(cs) == 1 and str(c.get("single_reason", "")).strip()):
        errs.append("full mode shows two concepts (one only with single_reason)")
    keys = [x.get("key") for x in cs]
    if keys != ["A", "B"][:len(cs)]:
        errs.append("concepts must be keyed A then B")
    if len(cs) == 2 and (cs[0].get("name") == cs[1].get("name") or cs[0].get("idea") == cs[1].get("idea")):
        errs.append("the two concepts must really differ (name and idea)")
    for x in cs:
        w = f"concept {x.get('key')}"
        errs += lim(x, "solution_words", 150, w)
        dr = x.get("drafts") or []
        lo, hi = (1, 2) if mode == "light" else (2, 4)
        if not lo <= len(dr) <= hi:
            errs.append(f"{w}: show {lo} to {hi} draft screens of the proposed design (drafts) in {mode} mode")
        for i, d in enumerate(dr, 1):
            if not os.path.exists(os.path.join(base, str(d.get("draft", "")))):
                errs.append(f"{w} draft {i}: {d.get('draft')} not found (render it with render_drafts.py)")
            if d.get("today") and d["today"] not in ids:
                errs.append(f"{w} draft {i}: today screen '{d['today']}' is not in today")
            errs += lim(d, "caption", 6, f"{w} draft {i}") + lim(d, "note", 15, f"{w} draft {i}")
        errs += lim(x, "name", 6, w) + lim(x, "idea", 40, w) + lim(x, "helps_goal", 25, w) + lim(x, "for_customer", 25, w)
        st = x.get("steps") or []
        if not 3 <= len(st) <= 8:
            errs.append(f"{w}: write it as 3 to 8 steps")
        for i, s in enumerate(st, 1):
            errs += lim(s, "step", 12, f"{w} step {i}")
            if not str(s.get("who", "")).strip():
                errs.append(f"{w} step {i}: say who acts")
        for i, ch in enumerate(x.get("changes") or [], 1):
            if ch.get("screen") not in ids:
                errs.append(f"{w} change {i}: screen '{ch.get('screen')}' is not in today")
            if ch.get("kind") not in ("change", "add", "remove"):
                errs.append(f"{w} change {i}: kind must be change, add or remove")
            errs += lim(ch, "note", 15, f"{w} change {i}")
            b, size = ch.get("box"), ids.get(ch.get("screen"))
            if b is not None:
                if len(b) != 4 or not (b[0] < b[2] and b[1] < b[3]) or (size and (b[2] > size[0] or b[3] > size[1] or min(b) < 0)):
                    errs.append(f"{w} change {i}: box {b} is not inside the screen image {size}")
        for i, o in enumerate(x.get("outside_app") or [], 1):
            errs += lim(o, "what", 15, f"{w} outside_app {i}")
            if not str(o.get("owner", "")).strip():
                errs.append(f"{w} outside_app {i}: name the owner")
        ck = x.get("checks") or {}
        for k, allowed in CHECKS.items():
            r = ck.get(k) or {}
            if r.get("result") not in allowed:
                errs.append(f"{w} check {k}: result must be one of {', '.join(allowed)}")
            errs += lim(r, "line", 20, f"{w} check {k}")
        errs += lim(x.get("bet") or {}, "believe", 25, f"{w} bet") + lim(x.get("bet") or {}, "know_when", 25, f"{w} bet")
        errs += lim(x.get("riskiest") or {}, "assumption", 20, f"{w} riskiest") + lim(x.get("riskiest") or {}, "test", 20, f"{w} riskiest")
        for k in ("good", "bad"):
            v = x.get(k) or []
            if not 1 <= len(v) <= 3:
                errs.append(f"{w}: {k} needs 1 to 3 points")
            for i, s in enumerate(v, 1):
                if words(s) > 15:
                    errs.append(f"{w} {k} {i} is {words(s)} words; at most 15")
                errs += plain(s, f"{w} {k} {i}")

    for p_ in POINTS:
        row = (c.get("compare") or {}).get(p_) or []
        if len(row) != len(cs):
            errs.append(f"compare.{p_}: one cell per concept")
        for i, cell in enumerate(row):
            if words(cell) > 18:
                errs.append(f"compare.{p_} cell {i + 1} is {words(cell)} words; at most 18")
    for i, a_ in enumerate(c.get("alignments") or [], 1):
        for k in ("suggestion", "conflict", "what", "owner", "reported_by", "when", "words"):
            if not str(a_.get(k, "")).strip():
                errs.append(f"alignment {i}: needs {k} (an alignment is stored as a fact: the suggestion, the conflict, what was agreed, owner, who said it, when, their words; if the person did not say, ask them and write 'Not given: asked <name>')")
    for g in c.get("challenges") or []:
        gid = g.get("id", "?")
        if g.get("status") not in ("open", "aligned", "changed", "decided_against"):
            errs.append(f"challenge {gid}: status must be open, aligned, changed or decided_against")
        for k in ("suggestion", "concern", "owner", "next"):
            if not str(g.get(k, "")).strip():
                errs.append(f"challenge {gid}: needs {k} (who to align with and what to do next; it never blocks)")
        if g.get("status") == "decided_against" and not str(g.get("reason", "")).strip():
            errs.append(f"challenge {gid}: decided against the critic needs the decider's reason")
    if mode != "light" and not str(c.get("prototype_url", "")).strip():
        errs.append("prototype_url: build the click-through of each concept's main flow first (it is on the page by default; formats/draft-screens.md)")
    cons = c.get("considered") or []
    lo = 2 if mode == "light" else 1
    if not lo <= len(cons) <= 5:
        errs.append(f"considered: list {lo} to 5 other directions looked at, and why each was dropped")
    for i, d in enumerate(cons, 1):
        errs += lim(d, "name", 6, f"considered {i}") + lim(d, "why_not", 15, f"considered {i}")
    if c.get("suggested") not in keys:
        errs.append("suggested must be a concept key (A or B)")
    errs += lim(c, "why", 30, "why")
    for q in c.get("questions") or []:
        errs += check_question(q, "question")
    nums = [q.get("id") for q in c.get("questions") or []]
    if nums != [f"Q{i}" for i in range(1, len(nums) + 1)]:
        errs.append("questions must be numbered Q1, Q2 ... in order")
    d = c.get("decision")
    if c.get("status") == "agreed" and not (d and d.get("pick") in keys and d.get("who") and d.get("words")):
        errs.append("status agreed needs decision with pick, who and the decider's words")

    for path_, txt in readable(c):
        for s in re.split(r"(?<=[.?!।])\s+", txt):
            if words(s) > 25:
                errs.append(f"{path_}: a sentence of {words(s)} words; split it (25 at most)")
    known = " ".join(str(t.get("term", "")) for t in terms)
    seen = json.dumps({k: c.get(k) for k in ("problem", "concepts", "compare", "why", "questions")}, ensure_ascii=False)
    for pat in INSIDER:
        m = re.search(pat, seen, re.I)
        if m and not re.search(pat, known, re.I):
            errs.append(f"'{m.group(0)}' is used but not explained: add it to terms")
    return errs


def readable(c):
    """Every piece of text a reader sees, with where it is."""
    out = []
    def walk(o, path_):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ("img", "files", "sources", "calls", "decision", "id", "screen", "kind", "box", "key", "result", "suggested", "status", "draft", "today", "prototype_request", "prototype_url", "mode", "today_source"):
                    walk(v, f"{path_}.{k}" if path_ else k)
        elif isinstance(o, list):
            for i, v in enumerate(o, 1):
                walk(v, f"{path_} {i}")
        elif isinstance(o, str):
            out.append((path_, o))
    walk({k: c.get(k) for k in ("problem", "today", "today_flow", "concepts", "compare", "considered", "why", "questions")}, "")
    return out


STATUS = [r"^📍", r"^\**Running now:?\**", r"^\**You need to:?\**", r"^\**Next:?\**"]


def validate_message(t):
    errs = []
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    for pat in STATUS:
        if not any(re.match(pat, l) for l in lines[:6]):
            errs.append(f"the message must open with the four status lines (missing {pat.strip('^').replace(chr(92), '')})")
    errs += plain(t, "message")
    # every numbered question: options, suggested, four points, Why, how to reply
    qs = re.split(r"\n(?=\**\s*(?:Q)?\d+[.·]\s)", "\n" + t)
    for block in qs:
        head = block.strip().splitlines()[0] if block.strip() else ""
        if not re.match(r"^\**\s*(?:Q)?\d+[.·]\s.*\?", head):
            continue
        n = re.match(r"^\**\s*(?:Q)?(\d+)", head).group(1)
        if not re.search(r"\*\*A\.?\*\*|^A\.|\bA\.\s", block, re.M) or not re.search(r"\*\*B\.?\*\*|^B\.|\bB\.\s", block, re.M):
            errs.append(f"question {n}: needs options A and B")
        if "(suggested)" not in block:
            errs.append(f"question {n}: mark one option (suggested)")
        for p in ("Goal", "Customer effort", "Risk", "Team effort"):
            if p.lower() not in block.lower():
                errs.append(f"question {n}: compare the options on {p}")
        if not re.search(r"\bWhy\b", block):
            errs.append(f"question {n}: add a Why line")
        if not re.search(r"\bReply\b", block, re.I):
            errs.append(f"question {n}: say how to reply")
    if re.search(r"\b(thoughts\?|what do you (want|think)\?|any (feedback|comments)\?)", t, re.I):
        errs.append("an open or vague question; ask it in the HARD RULE shape")
    before = re.split(r"\n\**\s*(?:Q)?1[.·]\s", t)[0]
    if words(before) > 180:
        errs.append(f"{words(before)} words before the first question; keep it to about 12 lines (put detail on the page)")
    return errs


def cmd_reply(path, reply, who):
    c = json.load(open(path, encoding="utf-8"))
    text = open(reply, encoding="utf-8").read() if os.path.exists(reply) else reply
    when = datetime.date.today().isoformat()
    parts = {"problem": "problem", "concept a": "A", "concept b": "B", "a": "A", "b": "B"}
    errs, done = [], []
    calls = c.setdefault("calls", {})
    for line in [l.strip() for l in text.splitlines() if l.strip()]:
        m = re.match(r"^(problem|concept a|concept b)\s*:\s*(agree|change)\b\s*:?\s*(.*)$", line, re.I)
        if m:
            part, call, why = parts[m.group(1).lower()], m.group(2).lower(), m.group(3).strip()
            if call == "change" and words(why) < 3:
                errs.append(f"{m.group(1)}: Change needs what to change (a few words)")
                continue
            calls.setdefault(part, []).append({"call": call, "why": why, "who": who, "date": when, "round": c.get("round", 1)})
            done.append(f"{m.group(1)} {call}")
            continue
        m = re.match(r"^pick\s*:\s*(?:concept\s*)?([AB])\b\s*:?\s*(.*)$", line, re.I)
        if m:
            c["pick_said"] = {"pick": m.group(1).upper(), "who": who, "date": when, "words": line}
            done.append(f"pick {m.group(1).upper()} (the gate yes is recorded only from the decider's own words)")
            continue
        qs = re.findall(r"\b(Q\d+)\s+([A-C])\b", line)
        if qs:
            for qid, letter in qs:
                q = next((q for q in c.get("questions") or [] if q.get("id") == qid), None)
                if not q or letter not in [o["key"] for o in q["options"]]:
                    errs.append(f"{qid} {letter}: no such question or option")
                    continue
                q["answer"] = f"{letter} by {who}, {when}"
                done.append(f"{qid} {letter}")
            continue
        m = re.match(r'^aligned with ([^:]+):\s*(.+?)\.?\s*(?:suggestion:\s*(.+?)\.?\s*)?(?:conflict:\s*(.+?)\.?\s*)?words:\s*"?(.+?)"?\s*(?:link:\s*(\S+))?$', line, re.I)
        if m:
            c.setdefault("alignments", []).append({"suggestion": (m.group(3) or "").strip(), "conflict": (m.group(4) or "").strip(), "what": m.group(2).strip(), "rule": "",
                                                   "owner": m.group(1).strip(), "reported_by": who, "when": when, "words": m.group(5).strip(), "link": m.group(6) or ""})
            done.append(f"alignment with {m.group(1).strip()} stored as a fact")
            continue
        if line.lower().startswith("suggestion:"):
            n = len(c.get("challenges") or []) + 1
            c.setdefault("challenges", []).append({"id": f"G{n}", "suggestion": line[11:].strip(), "by": who, "concern": "", "rule": "",
                                                   "owner": "", "next": "", "status": "new", "reason": ""})
            done.append(f"suggestion G{n} recorded for the critic")
            continue
        if line.lower().startswith("prototype:"):
            c["prototype_request"] = {"flows": line[10:].strip(), "who": who, "date": when}
            done.append("prototype requested")
            continue
        if line.lower().startswith("from:"):
            who = line[5:].strip() or who
            continue
        if line.lower().startswith("note:"):
            calls.setdefault("notes", []).append({"text": line[5:].strip(), "who": who, "date": when})
            done.append("note")
    if errs:
        fail(errs)
    json.dump(c, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("recorded: " + ("; ".join(done) or "nothing recognised"))


HANDOFF_EXTRA = ["## 11. Alignments (facts)", "## 12. Open alignment and decisions against the critic"]
HANDOFF = ["## 1. The problem", "## 2. The customer's jobs", "## 3. The agreed concept", "## 4. What changes in today's app",
           "## 5. Outside the app", "## 6. Rules it must keep", "## 7. The number that moves first",
           "## 8. Open questions and known gaps", "## 9. Not chosen", "## 10. Sources"]


def validate_handoff(t):
    errs = []
    if not re.search(r"^# Concept: \S", t, re.M):
        errs.append("starts with '# Concept: <problem title>'")
    if not re.search(r"\*\*Agreed by:\*\*\s*\S.+:\s*\".+\"", t):
        errs.append("the plain-words box must say who agreed it, when, and their words in quotes")
    for h in HANDOFF + HANDOFF_EXTRA:
        if h not in t:
            errs.append(f"missing section '{h}'")
        else:
            body = t.split(h, 1)[1].split("\n## ", 1)[0].strip()
            if len(body.split()) < 3:
                errs.append(f"section '{h}' is empty")
    if "—" in t:
        errs.append("has an em dash")
    return errs


FEEDBACK_SECTIONS = ["## ★ Check the problem", "## ★ Pick", "## Overall"]


def validate_feedback(t):
    errs = []
    for h in FEEDBACK_SECTIONS:
        if h not in t:
            errs.append(f"missing section '{h}'")
    if "In the problem owner's words" not in t:
        errs.append("needs the problem owner's own words (or 'none')")
    if re.search(r"(?<!\d)(?:\+?91[ -]?)?[6-9]\d{9}(?!\d)", t):
        errs.append("looks like it holds a phone number: remove customer personal data")
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
        errs.append("holds an email address: people by role only")
    if re.search(r"(ghp_|gho_|sk-|xox[bp]-)[A-Za-z0-9]", t):
        errs.append("holds what looks like a secret")
    if re.search(r"<[a-z][^>]*>", t.split("## Overall", 1)[-1]) or "<n>" in t:
        errs.append("still has template placeholders (<...>)")
    if "—" in t:
        errs.append("has an em dash")
    return errs


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "page":
        c = json.load(open(a[1], encoding="utf-8"))
        e = validate_page(c, os.path.dirname(os.path.abspath(a[1])))
        fail(e) if e else print(f"PASS: concept page '{c['title']}', {len(c['concepts'])} concepts, {len(c['today'])} screens, {len(c.get('questions') or [])} questions")
    elif len(a) == 2 and a[0] == "message":
        e = validate_message(open(a[1], encoding="utf-8").read())
        fail(e) if e else print("PASS: message")
    elif len(a) == 4 and a[0] == "reply":
        cmd_reply(*a[1:])
    elif len(a) == 2 and a[0] == "feedback":
        e = validate_feedback(open(a[1], encoding="utf-8").read())
        fail(e) if e else print("PASS: feedback file")
    elif len(a) == 2 and a[0] == "handoff":
        e = validate_handoff(open(a[1], encoding="utf-8").read())
        fail(e) if e else print("PASS: hand-off")
    else:
        print(__doc__)
        sys.exit(2)
