#!/usr/bin/env python3
"""Lint the agent files against AGENTS-TEMPLATE.md ("Lint") and contract.md (contract#formats-and-check).

Usage: check_agents.py [--agents DIR] [--template FILE] [--contract FILE] [--formats DIR]
Defaults: ../agents, ../AGENTS-TEMPLATE.md, ../contract.md, ../formats (from this script); when a default is
missing, the shared/ layout is tried (../shared/... from the agents folder).
Lints these agent folders when present: guide, concept-reviewer, prd-validator, csp-os-review,
customer-os-review. Other folders (retired agents, shared, repo-finder) and maintenance/ folders are skipped.

Checks, per AGENTS.md:
- `# <Agent name>` first, then the header line `agent: <id> <MAJOR.MINOR> · contract <MAJOR.MINOR> · <YYYY-MM-DD>`
  (id = folder name, contract = contract.md's version);
- the `##` headings are exactly the template's 11, in order; no heading below `##`; no numbered `##` heading;
- at most 160 lines; no "section N", "contract N" or "§N" references; no MUST or CRITICAL;
- a ```reading block in #what-you-can-reach whose lines are `always: <path>`, `when: <path> | <condition>` or
  `never: <path or glob>`, and whose `always:` lines include the contract, writing rules and both terminology files;
- every skill folder is named in the file; every skill the file names exists;
- every step ID of every doc the agent writes is named in AGENTS.md or one of its skills;
- every `Next:` value named in backticks is in contract.md's Next values table;
- outside the guide, "Linear" appears only on a `Linear: none` tool line (AGENTS.md and skills);
- CHANGELOG.md exists with the template's columns.
Per skill: `name:` equals the folder; a description of the form "<what it does>. Use when <trigger>." with no ": "
and no numbered steps; SKILL.md under 500 lines; reference files beside SKILL.md (one level deep); a reference
file over 100 lines opens with a contents list.
Across agents: every copy of the prd-os-review-core skill is byte-identical; in the two OS reviewers' AGENTS.md the
sections in OS_SAME_SECTIONS match once side words are set aside; the repo-path paragraph (the one that starts
PATH_PARAGRAPH) is identical in every agent.
Shared copy: when <agents>/shared/ exists and --sources (default: the folder above this script) holds
contract.md, every file scripts/sync_copies.sh step 1 copies must match its source, and shared/formats/ and
shared/standards/ hold no stale extra file. Fix by running `scripts/sync_copies.sh` with no clone path.
Prints one problem per line, then OK or FAIL. Exit 0 when none, 1 otherwise, 2 on a usage error.
"""
import argparse
import filecmp
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))  # repo layout
from check_output import STAGES, fenced_blocks, load_format, read, split_row  # noqa: E402

LINTED = ["guide", "concept-reviewer", "prd-validator", "csp-os-review", "customer-os-review"]
WRITES = {"guide": ["code-facts", "options", "concept", "change-request", "prd", "design-brief", "gate"],
          "concept-reviewer": ["dimension", "review"], "prd-validator": ["validation"],
          "csp-os-review": ["os-review"], "customer-os-review": ["os-review"]}
SHARED_CORE = "prd-os-review-core"
OS_PAIR = ("csp-os-review", "customer-os-review")
OS_SAME_SECTIONS = ["Which text wins", "What starts a run", "People you talk to", "Run steps", "Output and handoff",
                    "When to stop or assume"]
SIDE_WORDS = re.compile(r"customer-os-review|csp-os-review|customer os|csp os|\bcustomers?\b|\bcsp\b", re.I)
PATH_PARAGRAPH = "Every file in the list below comes from repo `wiom-builder-documents`"
MAX_LINES, SKILL_MAX = 160, 500
CHANGELOG_COLS = ["Date", "Version", "Section", "Change", "Why (evidence)", "Knock-on checked", "Test"]
MUST_READ = ["shared/contract.md",
             "shared/writing-rules.md",
             "Wiom-Operational-Terminology.md",
             "Wiom-System-Terminology.md"]
HEADER = re.compile(r"agent: (?P<id>[a-z-]+) \d+\.\d+ · contract (?P<c>\d+\.\d+) · \d{4}-\d{2}-\d{2}")
NUMBERED_REF = re.compile(r"\bsection\s+\d|\bcontract\s+\d|§\s*\d", re.I)
NEXT_TOKEN = re.compile(r"`Next: ([^`]+)`|`([a-z]+(?:-[a-z]+)*:[a-z]+(?:-[a-z]+)*)`")


def template_headings(path):
    """The `## ` lines of the first ```markdown block in the template."""
    for info, lines in fenced_blocks(read(path)):
        if info == "markdown":
            return [l for l in lines if l.startswith("## ")]
    return []


def contract_info(path):
    """(version, Next values) from contract.md: the `Version X.Y` line and the first column of #next-values."""
    text = read(path)
    m = re.search(r"Version (\d+\.\d+)", text)
    values, inside = set(), False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Next values"
        elif inside and line.startswith("|"):
            cells = split_row(line)
            values.update(re.findall(r"`([^`]+)`", cells[0]))       # the Next value column
            for cell in cells[1:]:                                  # values Revora starts with ("Guide with `x`")
                values.update(re.findall(r"`([a-z]+:[a-z-]+)`", cell))
    return (m.group(1) if m else None), values


def next_ok(value, values):
    v = value.strip()
    return v in values or (v.startswith("blocked:") and any(x.startswith("blocked:") for x in values))


def strip_fences(lines):
    out, inside = [], False
    for l in lines:
        if l.strip().startswith("```"):
            inside = not inside
            out.append("")
        else:
            out.append("" if inside else l)
    return out


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict((k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)) \
        if m else None


def skill_dirs(agent_dir):
    return sorted(d for d in glob.glob(os.path.join(agent_dir, "skills", "*")) if os.path.isdir(d))


def check_skill(agent, d):
    problems, name = [], os.path.basename(d)
    rel = "%s/skills/%s" % (agent, name)
    path = os.path.join(d, "SKILL.md")
    if not os.path.isfile(path):
        return ["%s: SKILL.md missing" % rel]
    text = read(path)
    fm = frontmatter(text)
    if fm is None:
        return ["%s/SKILL.md: no frontmatter block" % rel]
    desc = fm.get("description", "")
    if fm.get("name", "") != name:
        problems.append("%s/SKILL.md: name '%s' differs from folder '%s'" % (rel, fm.get("name", ""), name))
    if not desc:
        problems.append("%s/SKILL.md: description missing" % rel)
    else:
        if ": " in desc:
            problems.append("%s/SKILL.md: description contains ': '" % rel)
        if not re.search(r"\. Use when \S", desc):
            problems.append("%s/SKILL.md: description must read '<what it does>. Use when <trigger>.'" % rel)
        if re.search(r"(^|\s)(\d+[.)]|step \d)\s", desc, re.I):
            problems.append("%s/SKILL.md: description lists steps" % rel)
    if len(text.splitlines()) >= SKILL_MAX:
        problems.append("%s/SKILL.md: %d lines, want under %d" % (rel, len(text.splitlines()), SKILL_MAX))
    for root, dirs, files in os.walk(d):
        for f in files:
            fp = os.path.join(root, f)
            if root != d:
                problems.append("%s: reference file not one level deep: %s" % (rel, os.path.relpath(fp, d)))
            elif f != "SKILL.md" and f.endswith(".md"):
                lines = read(fp).splitlines()
                if len(lines) > 100 and not any(re.search(r"contents", l, re.I) for l in lines[:15]):
                    problems.append("%s/%s: over 100 lines with no contents list at the top" % (rel, f))
    return problems


def named_skills(text, lines, agent, not_skills=()):
    """(skill, agent) pairs the file names: the Skill column of #what-starts-a-run, `x` skill, skills/x."""
    found = set()
    in_run, cols = False, None
    for l in lines:
        if l.startswith("## "):
            in_run, cols = l.strip() == "## What starts a run", None
        elif in_run and l.strip().startswith("|"):
            cells = split_row(l)
            if cols is None:
                cols = cells
            elif "Skill" in cols and not all(re.fullmatch(r":?-+:?", c) for c in cells):
                cell = cells[cols.index("Skill")] if len(cells) > cols.index("Skill") else ""
                found.update((s, agent) for s in re.findall(r"`([a-z0-9-]+)`", cell) if s not in not_skills)
    for m in re.finditer(r"`([a-z0-9-]+)` skill\b|\bskill `([a-z0-9-]+)`", text):
        found.add((m.group(1) or m.group(2), agent))
    for m in re.finditer(r"(?:\b(%s)/)?(?<![\w.-])skills/([a-z0-9-]+)" % "|".join(LINTED), text):
        if m.group(2) != "product":                 # skills/product/... is a repo path, not a skill
            found.add((m.group(2), m.group(1) or agent))
    return found


def check_agent(agent, agents_dir, headings, version, next_values, formats_dir):
    adir = os.path.join(agents_dir, agent)
    rel = "%s/AGENTS.md" % agent
    path = os.path.join(adir, "AGENTS.md")
    if not os.path.isfile(path):
        return ["%s: missing" % rel]
    text = read(path)
    lines = text.splitlines()
    prose = strip_fences(lines)
    problems = []
    if len(lines) > MAX_LINES:
        problems.append("%s: %d lines, cap is %d" % (rel, len(lines), MAX_LINES))
    if not lines or not re.match(r"# \S", lines[0]):
        problems.append("%s: first line must be '# <Agent name>'" % rel)
    hdr = next((i for i, l in enumerate(lines[:6]) if l.startswith("agent:")), None)
    m = HEADER.fullmatch(lines[hdr].strip()) if hdr is not None else None
    if not m:
        problems.append("%s: header line must read 'agent: <id> <MAJOR.MINOR> · contract <MAJOR.MINOR> · "
                        "<YYYY-MM-DD>'" % rel)
    else:
        if m.group("id") != agent:
            problems.append("%s: header agent id '%s' differs from folder '%s'" % (rel, m.group("id"), agent))
        if version and m.group("c") != version:
            problems.append("%s: header names contract %s, contract.md is %s" % (rel, m.group("c"), version))
    found = [(n, l.strip()) for n, l in enumerate(prose, 1) if re.match(r"#{2,6} ", l)]
    for n, h in found:
        if not h.startswith("## ") or h.startswith("### "):
            problems.append("%s:%d: heading below ## (move the detail to a skill): %s" % (rel, n, h))
        elif re.match(r"## \d", h):
            problems.append("%s:%d: numbered heading: %s" % (rel, n, h))
    got = [h for _, h in found if h.startswith("## ") and not h.startswith("### ")]
    if got != headings:
        missing = [h for h in headings if h not in got]
        extra = [h for h in got if h not in headings]
        detail = "; ".join(filter(None, ["missing " + ", ".join(missing) if missing else "",
                                         "not in the template " + ", ".join(extra) if extra else "",
                                         "out of order" if not missing and not extra else ""]))
        problems.append("%s: headings must be the template's 11 in order (%s)" % (rel, detail))
    for n, l in enumerate(prose, 1):
        if n - 1 == hdr:
            continue
        for ref in NUMBERED_REF.finditer(l):
            problems.append("%s:%d: cite by id, not number: %s" % (rel, n, ref.group(0)))
        if re.search(r"\b(MUST|CRITICAL)\b", l):
            problems.append("%s:%d: no MUST or CRITICAL; use plain words" % (rel, n))
    problems += check_reading(rel, text)
    folders = {os.path.basename(d) for d in skill_dirs(adir)}
    for f in sorted(folders):
        if not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(f), "\n".join(prose)):
            problems.append("%s: skill folder '%s' is not named in the file" % (rel, f))
    for skill, owner in sorted(named_skills("\n".join(prose), prose, agent,
                                            set(STAGES) | {v for v in next_values if ":" not in v})):
        if not os.path.isdir(os.path.join(agents_dir, owner, "skills", skill)):
            problems.append("%s: names skill '%s' but %s/skills/%s does not exist" % (rel, skill, owner, skill))
    skills_text = "\n".join(read(p) for p in glob.glob(os.path.join(adir, "skills", "**", "*.md"), recursive=True))
    for doc in WRITES.get(agent, []):
        fmt = os.path.join(formats_dir, doc + ".md")
        for step in load_format(fmt)["steps"] if os.path.isfile(fmt) else []:
            if not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(step), text + "\n" + skills_text):
                problems.append("%s: step '%s' of %s is named neither here nor in a skill" % (rel, step, doc))
    for n, l in enumerate(lines, 1):
        for mm in NEXT_TOKEN.finditer(l):
            v = mm.group(1) or mm.group(2)
            if mm.group(1) is None and v.split(":")[0] in ("always", "when", "never", "agent", "contract"):
                continue
            if not next_ok(v, next_values):
                problems.append("%s:%d: Next value '%s' is not in contract#next-values" % (rel, n, v))
    if agent != "guide":
        files = [path] + sorted(glob.glob(os.path.join(adir, "skills", "**", "*.md"), recursive=True))
        for fp in files:
            for n, l in enumerate(read(fp).splitlines(), 1):
                if "Linear" in l and not re.match(r"\s*([-*]\s*)?`?Linear`?: none\b", l):
                    problems.append("%s:%d: 'Linear' outside the guide (only a 'Linear: none' tool line)"
                                    % (os.path.relpath(fp, agents_dir), n))
    log = os.path.join(adir, "CHANGELOG.md")
    if not os.path.isfile(log):
        problems.append("%s/CHANGELOG.md: missing" % agent)
    elif not any(l.strip().startswith("|") and split_row(l) == CHANGELOG_COLS for l in read(log).splitlines()):
        problems.append("%s/CHANGELOG.md: no table | %s |" % (agent, " | ".join(CHANGELOG_COLS)))
    for d in skill_dirs(adir):
        problems += check_skill(agent, d)
    return problems


def check_reading(rel, text):
    lines = text.splitlines()
    sec = next((i for i, l in enumerate(lines) if l.strip() == "## What you can reach"), None)
    end = next((i for i in range((sec or 0) + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    blocks = [b for info, b in fenced_blocks("\n".join(lines[sec:end])) if info == "reading"] if sec is not None else []
    if not blocks:
        return ["%s: no ```reading block in ## What you can reach" % rel]
    problems, always = [], []
    for s in blocks[0]:
        kind, _, rest = s.partition(": ")
        if kind == "when" and " | " not in rest:
            problems.append("%s: reading line '%s' needs 'when: <path> | <condition>'" % (rel, s))
        elif kind not in ("always", "when", "never") or not rest.strip():
            problems.append("%s: reading line '%s' must start always:, when: or never:" % (rel, s))
        elif kind == "always":
            always.append(rest.strip().strip("`"))
    for p in MUST_READ:
        if p not in always:
            problems.append("%s: reading block lacks 'always: %s'" % (rel, p))
    return problems


def check_core_copies(agents_dir):
    copies = [d for d in (os.path.join(agents_dir, a, "skills", SHARED_CORE) for a in LINTED) if os.path.isdir(d)]
    problems = []
    for other in copies[1:]:
        cmp = filecmp.dircmp(copies[0], other)
        diff = cmp.left_only + cmp.right_only + cmp.diff_files + cmp.funny_files
        for sub in cmp.subdirs.values():
            diff += sub.left_only + sub.right_only + sub.diff_files
        if diff:
            problems.append("%s differs from %s: %s" % (os.path.relpath(other, agents_dir),
                                                       os.path.relpath(copies[0], agents_dir), ", ".join(sorted(diff))))
    return problems


def sections(text):
    out, name = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            name = line[3:].strip()
            out[name] = []
        elif name:
            out[name].append(SIDE_WORDS.sub("SIDE", line))
    return out


def check_os_pair(agents_dir):
    paths = [os.path.join(agents_dir, a, "AGENTS.md") for a in OS_PAIR]
    if not all(os.path.isfile(p) for p in paths):
        return []
    a, b = (sections(read(p)) for p in paths)
    return ["%s/AGENTS.md#%s differs from %s/AGENTS.md beyond side words; keep the shared lines the same"
            % (OS_PAIR[1], name.lower().replace(" ", "-"), OS_PAIR[0])
            for name in OS_SAME_SECTIONS if a.get(name) != b.get(name)]


def check_path_paragraph(agents_dir):
    found = {}
    for agent in LINTED:
        p = os.path.join(agents_dir, agent, "AGENTS.md")
        if os.path.isfile(p):
            lines = [l for l in read(p).splitlines() if l.startswith(PATH_PARAGRAPH)]
            found[agent] = lines[0] if lines else None
    texts = {l for l in found.values() if l}
    problems = ["%s/AGENTS.md: no repo-path paragraph starting '%s'" % (a, PATH_PARAGRAPH)
                for a, l in found.items() if l is None] if texts else []
    if len(texts) > 1:
        first = next(a for a, l in found.items() if l)
        problems += ["%s/AGENTS.md: repo-path paragraph differs from %s/AGENTS.md" % (a, first)
                     for a, l in found.items() if l and l != found[first]]
    return problems


def check_shared(agents_dir, src):
    """agents/shared/ must equal what sync_copies.sh step 1 copies from the sources."""
    shared = os.path.join(agents_dir, "shared")
    if not os.path.isdir(shared) or not os.path.isfile(os.path.join(src, "contract.md")):
        return []
    want = {n: os.path.join(src, n) for n in ("contract.md", "AGENTS-TEMPLATE.md", "os-owners.md")}
    want["check_output.py"] = os.path.join(src, "scripts", "check_output.py")
    want["CHANGELOG.md"] = os.path.join(src, "shared-CHANGELOG.md")
    writing = os.path.join(src, "..", "shared", "writing-rules.md")
    if os.path.isfile(writing):
        want["writing-rules.md"] = writing
    for sub in ("standards", "formats"):
        for f in glob.glob(os.path.join(src, sub, "*.md")):
            want["%s/%s" % (sub, os.path.basename(f))] = f
    problems = []
    for rel, source in sorted(want.items()):
        copy = os.path.join(shared, rel)
        if not os.path.isfile(source):
            continue
        if not os.path.isfile(copy):
            problems.append("shared/%s: missing; run scripts/sync_copies.sh" % rel)
        elif not filecmp.cmp(source, copy, shallow=False):
            problems.append("shared/%s: differs from its source; run scripts/sync_copies.sh" % rel)
    for sub in ("standards", "formats"):
        for f in sorted(glob.glob(os.path.join(shared, sub, "*.md"))):
            if "%s/%s" % (sub, os.path.basename(f)) not in want:
                problems.append("shared/%s/%s: no source (stale); run scripts/sync_copies.sh" % (sub, os.path.basename(f)))
    return problems


def pick(arg, *options):
    return arg or next((o for o in options if os.path.exists(o)), options[0])


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description="Lint agent folders against AGENTS-TEMPLATE.md and contract.md.")
    ap.add_argument("--agents")
    ap.add_argument("--template")
    ap.add_argument("--contract")
    ap.add_argument("--formats")
    ap.add_argument("--sources", default=os.path.join(here, ".."), help="folder holding the shared sources")
    a = ap.parse_args(argv)
    agents = pick(a.agents, os.path.join(here, "..", "agents"), os.path.join(here, ".."))
    shared = os.path.join(agents, "shared")
    template = pick(a.template, os.path.join(here, "..", "AGENTS-TEMPLATE.md"), os.path.join(shared, "AGENTS-TEMPLATE.md"))
    contract = pick(a.contract, os.path.join(here, "..", "contract.md"), os.path.join(shared, "contract.md"))
    formats = pick(a.formats, os.path.join(here, "..", "formats"), os.path.join(shared, "formats"))
    for p in (agents, formats):
        if not os.path.isdir(p):
            return print("usage error: folder not found: %s" % p, file=sys.stderr) or 2
    for p in (template, contract):
        if not os.path.isfile(p):
            return print("usage error: file not found: %s" % p, file=sys.stderr) or 2
    headings = template_headings(template)
    if len(headings) != 11:
        return print("usage error: want 11 headings in the template's ```markdown block, found %d" % len(headings),
                     file=sys.stderr) or 2
    version, next_values = contract_info(contract)
    present = [x for x in LINTED if os.path.isdir(os.path.join(agents, x))]
    if not present:
        return print("usage error: no agent folder to lint in %s" % agents, file=sys.stderr) or 2
    problems = []
    for agent in present:
        problems += check_agent(agent, agents, headings, version, next_values, formats)
    problems += check_core_copies(agents)
    problems += check_os_pair(agents)
    problems += check_path_paragraph(agents)
    problems += check_shared(agents, a.sources)
    print("\n".join(problems + ["FAIL" if problems else "OK"]))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
