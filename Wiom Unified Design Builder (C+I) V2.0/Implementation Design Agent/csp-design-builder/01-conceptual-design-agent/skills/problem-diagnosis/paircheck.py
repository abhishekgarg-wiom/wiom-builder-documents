#!/usr/bin/env python3
"""Check the two-concept pair of a run directory.

Usage:  python3 paircheck.py <run-dir>             before every presentation and critic run
        python3 paircheck.py <run-dir> --gate      before the Gate C question (C-5 to C-7 per concept)
        python3 paircheck.py <run-dir> --promoted  after the Gate C yes (the two-concept rules: Promotion)
Checks SOLUTION_CONCEPT_A.md / _B.md, CONCEPT_COMPARISON.md and each concept's proof,
leading metrics, gap report and values check (the builder's two-concept rules; comparison-format.md).
Shared by both design builders, byte-identical: the CSP builder (problem-diagnosis/concept-format.md,
"Two concepts") and the customer builder (customer-conceptual-design-agent/two-concepts.md).
Prints one line per problem and exits 1 if there are any; prints a summary and exits 0 otherwise.
Stdlib only.
"""
import os
import re
import sys


def norm(s):
    return " ".join(s.replace("**", "").replace("*", "").split()).strip()


def matches(stamp, status, concept=""):
    """A stamp is current when it equals the concept's Status; when the concept is CONFIRMED or
    NOT CHOSEN at Gate C and the stamp names a revision of the same version (v<n>); or when every
    revision after the stamped one is logged in the concept's §G as record-only
    (the builder's two-concept rules: "Record-only revisions")."""
    if stamp is None or status is None:
        return False
    s, t = norm(stamp), norm(status)
    if s == t:
        return True
    a = re.search(r"\bv(\d+)(?:\.r(\d+))?", s)
    b = re.search(r"\bv(\d+)(?:\.r(\d+))?", t)
    if not (a and b) or a.group(1) != b.group(1):
        return False
    if t.startswith(("CONFIRMED", "NOT CHOSEN")):
        return True
    if a.group(2) and b.group(2) and int(a.group(2)) < int(b.group(2)):
        return all(re.search(rf"\bv{b.group(1)}\.r{k}\s+—\s+record-only", concept)
                   for k in range(int(a.group(2)) + 1, int(b.group(2)) + 1))
    return False

def sections(text):
    out, key, buf = {}, None, []
    for line in text.splitlines():
        if line.startswith("## ") and not line.startswith("###"):
            if key is not None:
                out[key] = "\n".join(buf)
            key = line[3:].strip().split()[0] if line[3:].strip() else ""
            buf = []
        elif key is not None:
            buf.append(line)
    if key is not None:
        out[key] = "\n".join(buf)
    return out


def tables(body):
    found, cur = [], []
    for line in body.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s[1:-1].split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            cur.append(cells)
        elif cur:
            found.append(cur)
            cur = []
    return found


def field(text, name):
    m = re.search(rf"^{re.escape(name)}\s*(.+)$", text, re.M)
    return norm(m.group(1)) if m else None


def carried(text):
    """The 'Risks carried from the diagnosis' block, from its marker to the next '## ' heading."""
    i = text.find("Risks carried from the diagnosis")
    if i < 0:
        return ""
    j = text.find("\n## ", i)
    return norm(text[i:j if j > 0 else None])


def stamp(path, name):
    if not os.path.isfile(path):
        return None
    v = field(open(path, encoding="utf-8").read(), name)
    return norm(v.split("·", 1)[1]) if v and "·" in v else None


def realised(text):
    """The set of values in a concept's own §6 'Realised in' column."""
    out = set()
    for t in tables(sections(text).get("§6", "")):
        head = [norm(h) for h in t[0]]
        if head and head[0] == "CE":
            col = next((i for i, h in enumerate(head) if h.startswith("Realised in")), None)
            for r in t[1:]:
                if col is not None and col < len(r):
                    out |= {v.strip().lower() for v in re.split(r"[/·,+]", norm(r[col])) if v.strip()}
    return out


def accepted(gid, cls, where, concept):
    """The decider's stance on a gap, recorded in the concept (the gap finder's §5)."""
    if f"DX-STANCE-{gid}" in concept:
        return True
    return cls == "CG-JTBD" and any(f"DX-STANCE-JP-{j}" in concept for j in re.findall(r"J-([ES])\b", where))


def gate(run, x, text, problems):
    """Gate C's C-5 to C-7 for one concept offered."""
    proof_p, gaps_p = os.path.join(run, f"JTBD_PROOF_{x}.md"), os.path.join(run, f"CONCEPT_GAPS_{x}.md")
    if os.path.isfile(proof_p):
        receipt = next((t for t in tables(sections(open(proof_p, encoding="utf-8").read()).get("§0", ""))
                        if t and norm(t[0][0]) == "JTBD"), None)
        for r in (receipt or [[]])[1:]:
            j, v = norm(r[0]), norm(r[1]).upper() if len(r) > 1 else ""
            if not v.startswith("NOT PROVEN"):
                continue
            if j == "J-F":
                problems.append(f"--gate C-5: Concept {x}'s functional JTBD is NOT PROVEN; it cannot be offered (R12)")
            elif j in ("J-E", "J-S") and f"DX-STANCE-JP-{j[-1]}" not in text:
                problems.append(f"--gate C-5: Concept {x}'s {j} is NOT PROVEN and the concept records no DX-STANCE-JP-{j[-1]}")
    lm_p = os.path.join(run, f"LEADING_METRICS_{x}.md")
    if os.path.isfile(lm_p):
        m = re.search(r"\*\*Concept's leading-metric verdict:\*\*\s*(.+)", open(lm_p, encoding="utf-8").read())
        if m and norm(m.group(1)).upper().startswith("CANNOT SHOW") and "DX-STANCE-LM-F" not in text:
            problems.append(f"--gate C-7: Concept {x}'s primary leading metric is CANNOT SHOW and the concept records no DX-STANCE-LM-F")
    if os.path.isfile(gaps_p):
        g2 = sections(open(gaps_p, encoding="utf-8").read()).get("§2", "")
        gt = next((t for t in tables(g2) if t and norm(t[0][0]) == "ID"), None)
        for r in (gt or [[]])[1:]:
            r = [norm(c) for c in r] + [""] * (9 - len(r))
            if r[8] != "OPEN":
                continue
            if r[2] == "CRITICAL":
                problems.append(f"--gate C-6: Concept {x} has an open CRITICAL gap, {r[0]}; it cannot be offered (R12)")
            elif r[2] == "MAJOR" and not accepted(r[0], r[1], r[3], text):
                problems.append(f"--gate C-6: Concept {x}'s open MAJOR gap {r[0]} is neither closed nor accepted (DX-STANCE-{r[0]})")


def main():
    args = sys.argv[1:]
    if len(args) not in (1, 2) or (len(args) == 2 and args[1] not in ("--promoted", "--gate")):
        print(__doc__.strip().splitlines()[2])
        return 2
    run, mode = args[0], (args[1] if len(args) == 2 else "")
    p = lambda name: os.path.join(run, name)
    problems, notes = [], []
    texts = {x: open(p(f"SOLUTION_CONCEPT_{x}.md"), encoding="utf-8").read()
             for x in ("A", "B") if os.path.isfile(p(f"SOLUTION_CONCEPT_{x}.md"))}
    if not texts:
        print("missing file: SOLUTION_CONCEPT_A.md (and SOLUTION_CONCEPT_B.md)")
        return 1
    single = len(texts) == 1
    first = next(iter(texts.values()))
    if single:
        x = next(iter(texts))
        if "DX-SINGLE-CONCEPT" not in texts[x]:
            problems.append(f"only SOLUTION_CONCEPT_{x}.md is present and it raises no DX-SINGLE-CONCEPT")
    for x, t in texts.items():
        c = field(t, "Concept:")
        ok = (f"{x} of 1", f"{x} of 2") if single else (f"{x} of 2",)
        if not c or not c.startswith(ok):
            problems.append(f"SOLUTION_CONCEPT_{x}.md: header needs 'Concept: {ok[0]} — <name>'")
        if not field(t, "Status:"):
            problems.append(f"SOLUTION_CONCEPT_{x}.md: no 'Status:' line")

    secs = {x: sections(t) for x, t in texts.items()}
    if not single:
        A, B = texts["A"], texts["B"]
        # Shared parts are identical in both files.
        for name in ("Built on:", "Decider:"):
            if field(A, name) != field(B, name):
                problems.append(f"shared header '{name}' differs between A and B")
        if carried(A) != carried(B):
            problems.append("shared 'Risks carried from the diagnosis' block differs between A and B")
        for s in ("§2", "§3"):
            if not secs["A"].get(s):
                problems.append(f"section {s} missing")
            elif norm(secs["A"].get(s, "")) != norm(secs["B"].get(s, "")):
                problems.append(f"shared section {s} differs between A and B")
        lt = {x: [l for l in secs[x].get("§L", "").splitlines() if l.strip().startswith("|")] for x in texts}
        if [norm(l) for l in lt["A"]] != [norm(l) for l in lt["B"]]:
            problems.append("shared §L table differs between A and B (only the closing paragraph may differ)")

        # §3 verdicts name both concepts; the developed directions differ.
        t3 = next((t for t in tables(secs["A"].get("§3", "")) if t and norm(t[0][0]) == "#"), None)
        lt3 = next((t for t in tables(secs["A"].get("§L", "")) if t and norm(t[0][0]) == "#"), None)
        if not t3:
            problems.append("§3: directions table (first column '#') not found")
        else:
            head = [norm(h) for h in t3[0]]
            vcol = next((i for i, h in enumerate(head) if h.startswith("Verdict")), None)
            dev = {"A": [], "B": []}
            for r in t3[1:]:
                if norm(r[0]) in ("A", "B"):
                    problems.append(f"§3: direction '{norm(r[0])}' — number directions 1, 2, 3; A and B name the concepts")
                v = norm(r[vcol]) if vcol is not None and vcol < len(r) else ""
                hits = [x for x in ("A", "B") if f"Concept {x}" in v]
                if len(hits) > 1:
                    problems.append(f"§3 direction {norm(r[0])}: verdict names both concepts")
                for x in hits:
                    dev[x].append(norm(r[0]))
            for x in ("A", "B"):
                if not dev[x]:
                    problems.append(f"§3: no direction's verdict reads 'Concept {x}'")
            if len(t3) - 1 < 3:
                problems.append(f"§3: {len(t3) - 1} directions; at least three (concept-format §3)")
            if dev["A"] and dev["B"] and lt3:
                lh = [norm(h) for h in lt3[0]]
                lrow = {norm(r[0]): r for r in lt3[1:]}
                for x in ("A", "B"):
                    for d in dev[x]:
                        if d not in lrow:
                            problems.append(f"§L: no row for direction {d} (Concept {x}); §3 and §L must use the same numbers")
                col = lambda name: next((i for i, h in enumerate(lh) if h.startswith(name)), None)
                cell = lambda ds, c: " / ".join(norm(lrow[d][c]) for d in ds if d in lrow and c is not None and c < len(lrow[d]))
                mech = [cell(dev[x], col("Mechanism")) for x in ("A", "B")]
                lev = [cell(dev[x], col("Leverage")) for x in ("A", "B")]
                if mech[0] == mech[1]:
                    problems.append("pair test: the two concepts' §L mechanisms are identical")
                comp = open(p("CONCEPT_COMPARISON.md"), encoding="utf-8").read() if os.path.isfile(p("CONCEPT_COMPARISON.md")) else ""
                actor = next((r for t in tables(comp) for r in t if norm(r[0]).startswith("Whose behaviour changes")), None)
                actor_differs = bool(actor and len(actor) > 2 and norm(actor[1]) != norm(actor[2]))
                if lev[0] == lev[1] and realised(A) == realised(B) and not actor_differs:
                    problems.append("pair test: same leverage point, same 'Realised in' and same actor — UI-only variants count as one (comparison-format §P1)")

    # Comparison file.
    if not os.path.isfile(p("CONCEPT_COMPARISON.md")):
        problems.append("missing file: CONCEPT_COMPARISON.md")
    else:
        comp = open(p("CONCEPT_COMPARISON.md"), encoding="utf-8").read()
        parts = (field(comp, "Compares:") or "").split("|")
        for x, t in texts.items():
            st = field(t, "Status:")
            seg = next((q for q in parts if f"SOLUTION_CONCEPT_{x}.md" in q), None)
            if seg is None or "·" not in seg:
                problems.append(f"CONCEPT_COMPARISON.md: 'Compares:' does not name SOLUTION_CONCEPT_{x}.md · <Status>")
            elif st and not matches(seg.split("·", 1)[1], st, t):
                problems.append(f"CONCEPT_COMPARISON.md is stale: 'Compares:' carries {norm(seg.split('·', 1)[1])!r} for Concept {x}, whose Status is {st!r}")
        if field(comp, "Built on:") != field(first, "Built on:"):
            problems.append("CONCEPT_COMPARISON.md 'Built on:' differs from the concepts'")
        for s in ("§P1", "§P2", "§P5") + (() if single else ("§P3", "§P4")):
            if s not in sections(comp):
                problems.append(f"CONCEPT_COMPARISON.md: missing section '## {s} …'")

    # Each concept's companions are present and current.
    for x, t in texts.items():
        st = field(t, "Status:")
        for f, name in ((f"JTBD_PROOF_{x}.md", "Proves:"), (f"LEADING_METRICS_{x}.md", "For:"), (f"CONCEPT_GAPS_{x}.md", "Scans:")):
            s = stamp(p(f), name)
            if s is None:
                problems.append(f"missing or unstamped: {f}")
            elif st and not matches(s, st, t):
                problems.append(f"{f} is stale: stamped {s!r}, concept is {st!r}")
        if not os.path.isfile(p(f"CONCEPT_VALUES_CHECK_{x}.md")):
            problems.append(f"missing file: CONCEPT_VALUES_CHECK_{x}.md")

    # Before the Gate C question: C-5 to C-7 for every concept offered.
    if mode == "--gate":
        for x, t in texts.items():
            gate(run, x, t, problems)
        notes.append("Gate C C-5 to C-7 hold for " + " and ".join(f"Concept {x}" for x in texts))

    # After Gate C: the promoted copy.
    if mode == "--promoted":
        if not os.path.isfile(p("SOLUTION_CONCEPT.md")):
            problems.append("--promoted: SOLUTION_CONCEPT.md is missing")
        else:
            S = open(p("SOLUTION_CONCEPT.md"), encoding="utf-8").read()
            ch = re.search(r"^Chosen:\s*.*SOLUTION_CONCEPT_([AB])\.md", S, re.M)
            if not ch or ch.group(1) not in texts:
                problems.append("--promoted: SOLUTION_CONCEPT.md has no 'Chosen: … SOLUTION_CONCEPT_<X>.md' line")
            else:
                x = ch.group(1)
                strip = lambda s: [l for l in s.splitlines() if not l.startswith("Chosen:")]
                if strip(S) != strip(texts[x]):
                    problems.append(f"--promoted: SOLUTION_CONCEPT.md differs from SOLUTION_CONCEPT_{x}.md beyond the 'Chosen:' line")
                if not (field(S, "Status:") or "").startswith("CONFIRMED"):
                    problems.append("--promoted: SOLUTION_CONCEPT.md Status is not CONFIRMED")
                vx, v = p(f"CONCEPT_VALUES_CHECK_{x}.md"), p("CONCEPT_VALUES_CHECK.md")
                if not os.path.isfile(v) or not os.path.isfile(vx) or open(v, "rb").read() != open(vx, "rb").read():
                    problems.append(f"--promoted: CONCEPT_VALUES_CHECK.md is not a byte copy of CONCEPT_VALUES_CHECK_{x}.md")
                comp_status = field(open(p("CONCEPT_COMPARISON.md"), encoding="utf-8").read(), "Status:") if os.path.isfile(p("CONCEPT_COMPARISON.md")) else None
                if not (comp_status or "").startswith("DECIDED"):
                    problems.append("--promoted: CONCEPT_COMPARISON.md Status is not DECIDED")
                notes.append(f"promoted Concept {x}")

    if problems:
        print("\n".join(problems))
        return 1
    kind = "single concept (DX-SINGLE-CONCEPT)" if single else "pair A + B; shared sections identical"
    print(f"paircheck: OK — {kind}; companions current" + ("; " + "; ".join(notes) if notes else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
