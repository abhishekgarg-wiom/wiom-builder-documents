#!/usr/bin/env python3
"""Validate LEADING_METRICS_<X>.md against its concept, its JTBD proof and the confirmed diagnosis.

Usage:  python3 metriccheck.py <run-dir> <A|B>
Reads <run-dir>/LEADING_METRICS_<X>.md, SOLUTION_CONCEPT_<X>.md, JTBD_PROOF_<X>.md and DIAGNOSIS.md.
Prints one line per problem and exits 1 if there are any; prints a summary and exits 0 otherwise.
Format authority: metrics-format.md beside this file. Stdlib only.
Shared by both design builders, byte-identical: the CSP builder (leading-metric-proof) and the
customer builder (customer-leading-metric-proof).
"""
import os
import re
import sys

VERDICTS = ("EXPECTED TO MOVE", "CANNOT SHOW", "WILL MOVE")  # longest first
RESULTS = ("PASS", "ANSWERED", "FAIL", "N/A")
FIELDS = ["Role", "Reads", "Numerator", "Denominator", "Cohort", "Window", "Unit", "Good direction",
          "Source", "Baseline", "Expected change", "First read", "Attribution", "Counter-metric",
          "Falsifier", "Lagging check"]
LINKS = {
    "Change": ("EXISTS", "NEW", "ASSUMPTION"),
    "Response": ("SAW", "DATA", "REPORTED", "PERSONA", "BELIEF", "ASSUMPTION"),
    "Metric": ("DATA", "ANALOGUE", "BY-CONSTRUCTION", "REPORTED", "ASSUMPTION"),
    "Lag": ("DATA", "ANALOGUE", "BY-CONSTRUCTION", "REPORTED", "ASSUMPTION"),
}
WEAK = ("ASSUMPTION", "BELIEF")
TESTS = [f"M-{i}" for i in range(1, 9)]
EMPTY = {"", "—", "-"}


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


def sections(text, level="## "):
    out, key, buf = {}, None, []
    for line in text.splitlines():
        if line.startswith(level) and not line.startswith(level + "#"):
            if key is not None:
                out[key] = "\n".join(buf)
            head = line[len(level):].strip()
            key = head.split()[0] if head else ""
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


def verdict_of(text):
    t = norm(text).upper()
    return next((v for v in VERDICTS if t.startswith(v)), None)


def field(text, name):
    m = re.search(rf"^{re.escape(name)}\s*(.+)$", text, re.M)
    return norm(m.group(1)) if m else None


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("A", "B"):
        print(__doc__.strip().splitlines()[2])
        return 2
    run, x = sys.argv[1], sys.argv[2]
    names = {"lm": f"LEADING_METRICS_{x}.md", "concept": f"SOLUTION_CONCEPT_{x}.md",
             "proof": f"JTBD_PROOF_{x}.md", "diagnosis": "DIAGNOSIS.md"}
    problems = [f"missing file: {n}" for n in names.values() if not os.path.isfile(os.path.join(run, n))]
    if problems:
        print("\n".join(problems))
        return 1
    lm, concept, proof, diagnosis = (open(os.path.join(run, names[k]), encoding="utf-8").read()
                                     for k in ("lm", "concept", "proof", "diagnosis"))

    # Stamps.
    status = field(concept, "Status:")
    proves = field(proof, "Proves:")
    proves = norm(proves.split("·", 1)[1]) if proves and "·" in proves else None
    for name, want in (("For:", status), ("Proof:", proves)):
        v = field(lm, name)
        if not v or "·" not in v:
            problems.append(f"header: no '{name} <file> · <version>' line")
        elif not matches(v.split("·", 1)[1], want, concept):
            problems.append(f"LM-STALE: '{name}' stamp {norm(v.split('·', 1)[1])!r} ≠ current {want!r}")
    if status and proves and not matches(proves, status, concept):
        problems.append("the JTBD proof is stale (JP-STALE); re-run it first")
    for f in ("Written:", "metriccheck:"):
        if field(lm, f) is None:
            problems.append(f"header: no '{f}' line")

    sec = sections(lm)
    for s in ("§0", "§1", "§2", "§3", "§4", "§5"):
        if s not in sec:
            problems.append(f"missing section '## {s} …'")

    # §1 lagging metric quoted from DIAGNOSIS.
    ident = re.search(r"\*\*Identifier:\*\*\s*`([^`]+)`", sec.get("§1", ""))
    if not ident:
        problems.append("§1: no '**Identifier:** `<metric identifier>`' line")
    elif ident.group(1) not in diagnosis:
        problems.append(f"§1: lagging metric `{ident.group(1)}` is not in DIAGNOSIS.md (quote §S3's identifier exactly)")

    ces = set(re.findall(r"^\|\s*(CE-\d+)\s*\|", concept, re.M))
    mts = set(re.findall(r"^\|\s*(MT-[FES]\.\d+)\s*\|", proof, re.M))
    not_proven = {k for k, body in sections(sections(proof).get("§3", ""), "### ").items()
                  if re.search(r"\*\*Verdict:\*\*\s*NOT PROVEN", body)}

    # §3 metrics.
    subs = sections(sec.get("§3", ""), "### ")
    metrics = {k: v for k, v in subs.items() if re.fullmatch(r"LM-\d+", k)}
    if not 1 <= len(metrics) <= 3:
        problems.append(f"§3: {len(metrics)} leading metrics; one primary and at most two secondary")
    verdicts, primaries = {}, []
    tests = {}
    st = next((t for t in tables(sec.get("§4", "")) if t and norm(t[0][0]) == "LM"), None)
    if not st:
        problems.append("§4: no stress-test table (| LM | M-1 | … | M-8 |)")
    else:
        if [norm(h) for h in st[0][1:]] != TESTS:
            problems.append("§4: columns must be M-1 … M-8 in order")
        for r in st[1:]:
            tests[norm(r[0])] = [norm(c) for c in r[1:9]]
    for lid, body in metrics.items():
        where = f"§3 {lid}"
        tbls = tables(body)
        deft = next((t for t in tbls if [norm(h) for h in t[0]] == ["Field", "Value"]), None)
        movt = next((t for t in tbls if [norm(h) for h in t[0]] == ["Link", "Claim", "Cites", "Evidence"]), None)
        d = {norm(r[0]): norm(r[1]) if len(r) > 1 else "" for r in (deft or [[]])[1:]}
        if not deft:
            problems.append(f"{where}: no definition table (| Field | Value |)")
        for f in FIELDS:
            if d.get(f, "") in EMPTY:
                problems.append(f"{where}: empty or missing field '{f}'")
        role = d.get("Role", "").lower()
        if role not in ("primary", "secondary"):
            problems.append(f"{where}: Role must be primary or secondary")
        if role == "primary":
            primaries.append(lid)
        reads = re.findall(r"MT-[FES]\.\d+", d.get("Reads", ""))
        for m in reads:
            if m not in mts:
                problems.append(f"{where}: {m} is not a chain row of JTBD_PROOF_{x}.md")
        if role == "primary" and not any(m.startswith("MT-F.") for m in reads):
            problems.append(f"{where}: the primary metric must read a J-F link (MT-F.<n>)")
        arrow = d.get("Good direction", "")
        if arrow not in ("↑", "↓"):
            problems.append(f"{where}: Good direction must be ↑ or ↓")
        exp = d.get("Expected change", "")
        if not exp.startswith(arrow or "?"):
            problems.append(f"{where}: Expected change must start with the good direction ({arrow})")
        if re.search(r"\d", exp) and not re.search(r"\bE-\d+|D5\.5|benchmark", exp, re.I):
            problems.append(f"{where}: a size needs its reference (an E-ID or the D5.5 benchmark), or write 'direction only'")
        if not d.get("Source", "").lower().startswith(("canonical", "reported", "not instrumented")):
            problems.append(f"{where}: Source must start with canonical, reported or not instrumented")
        unknown_base = d.get("Baseline", "").upper().startswith("UNKNOWN")
        if not unknown_base and not re.search(r"\bE-\d+|D\d\.\d", d.get("Baseline", "")):
            problems.append(f"{where}: a known Baseline cites its source (E-ID or a D-answer); otherwise UNKNOWN — <plan> · by <date>")
        weak = False
        if not movt:
            problems.append(f"{where}: no movement table (| Link | Claim | Cites | Evidence |)")
        else:
            rows = {norm(r[0]): r for r in movt[1:]}
            if list(rows) != list(LINKS):
                problems.append(f"{where}: movement rows must be Change, Response, Metric, Lag in order")
            for link, allowed in LINKS.items():
                r = rows.get(link)
                if not r:
                    continue
                ev = [w for w in re.findall(r"\b[A-Z][A-Z-]{2,}\b", r[3] if len(r) > 3 else "") if w in allowed]
                if not ev:
                    problems.append(f"{where} {link}: evidence class must be one of {' · '.join(allowed)}")
                weak |= any(w in WEAK for w in ev)
                for c in re.findall(r"CE-\d+", r[2] if len(r) > 2 else ""):
                    if c not in ces:
                        problems.append(f"{where} {link}: {c} is not in SOLUTION_CONCEPT_{x}.md §6")
                for m in re.findall(r"MT-[FES]\.\d+", r[2] if len(r) > 2 else ""):
                    if m not in mts:
                        problems.append(f"{where} {link}: {m} is not a chain row of the proof")
        res = tests.get(lid)
        if res is None:
            problems.append(f"§4: no stress-test row for {lid}")
            res = []
        for i, cell in enumerate(res):
            if not cell.startswith(RESULTS):
                problems.append(f"§4 {lid} {TESTS[i]}: result {cell!r} not one of {' · '.join(RESULTS)}")
        failed = [TESTS[i] for i, c in enumerate(res) if c.startswith("FAIL")]
        vm = re.search(r"\*\*Verdict:\*\*\s*(.+)", body)
        v = verdict_of(vm.group(1)) if vm else None
        if v is None:
            problems.append(f"{where}: no '**Verdict:**' line with WILL MOVE · EXPECTED TO MOVE · CANNOT SHOW")
            continue
        jt = {f"J-{m[3]}" for m in reads}
        if (not reads or failed or jt & not_proven) and v != "CANNOT SHOW":
            why = "no MT- link" if not reads else f"stress test {', '.join(failed)} failed" if failed else "it reads a NOT PROVEN JTBD"
            problems.append(f"{where}: {why}, so the verdict must be CANNOT SHOW")
        if (weak or unknown_base) and v == "WILL MOVE":
            problems.append(f"{where}: a link on ASSUMPTION/BELIEF or an UNKNOWN baseline cannot be WILL MOVE")
        verdicts[lid] = v
    if len(primaries) != 1:
        problems.append(f"§3: {len(primaries)} primary metrics; exactly one")

    # §0 receipt agrees.
    rt = next((t for t in tables(sec.get("§0", "")) if t and norm(t[0][0]) == "LM"), None)
    if not rt:
        problems.append("§0: no receipt table (| LM | Metric | Role | … |)")
    else:
        for r in rt[1:]:
            lid = norm(r[0])
            vcol = [norm(h) for h in rt[0]].index("Verdict") if "Verdict" in [norm(h) for h in rt[0]] else None
            if lid in verdicts and vcol is not None and verdict_of(r[vcol]) != verdicts[lid]:
                problems.append(f"§0: {lid} reads {verdict_of(r[vcol])!r}, §3 says {verdicts[lid]!r}")
    cv = re.search(r"\*\*Concept's leading-metric verdict:\*\*\s*(.+)", sec.get("§0", ""))
    if not cv:
        problems.append("§0: no \"**Concept's leading-metric verdict:**\" line")
    elif primaries and primaries[0] in verdicts and verdict_of(cv.group(1)) != verdicts[primaries[0]]:
        problems.append(f"§0: the concept's verdict must equal the primary metric's ({verdicts[primaries[0]]!r})")

    if problems:
        print("\n".join(problems))
        return 1
    tally = ", ".join(f"{k} {v}" for k, v in sorted(verdicts.items()))
    print(f"metriccheck: OK — Concept {x} · {tally} · concept verdict {verdicts.get(primaries[0])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
