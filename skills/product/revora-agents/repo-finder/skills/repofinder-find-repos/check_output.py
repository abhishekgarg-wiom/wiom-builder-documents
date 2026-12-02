#!/usr/bin/env python3
"""Check the shape of a repo-pointer.md file.

Usage: python3 check_output.py <path-to-repo-pointer.md>
Prints one line per problem. Exit 0 = shape is fine, 1 = problems found.
Checks shape and repo names only, not whether the choice is right.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HEADINGS = ["## Main repo", "## Other repos to explore", "## Not in index",
            "## Open question", "## Index warnings"]
CONF = {"high", "medium", "low"}
ROLES = {"same flow", "upstream", "downstream", "entry point", "old copy",
         "new copy", "data", "other meaning", "related"}


def load_never():
    """Repos listed in gaps.md section 5."""
    text = open(os.path.join(HERE, "gaps.md"), encoding="utf-8").read()
    part = text.split("## 5.", 1)[-1]
    return set(re.findall(r"`([^`]+)`", part))


NEVER = load_never()


MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
WARN_STATUS = re.compile(r"legacy|replac|early build", re.I)
OLD_BEFORE = (2026, 9, 28)  # 60 days before the index date


def load_index():
    text = open(os.path.join(HERE, "repo-index.md"), encoding="utf-8").read()
    repos = set(re.findall(r"^### (\S+)\s*$", text, re.M))
    folders = set(re.findall(r"^\| `(services/[^`]+)` \|", text, re.M))
    needs_warning = set()
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        name = block.split()[0]
        status = re.search(r"^- Status: (.+)$", block, re.M)
        checked = re.search(r"^- Last checked: (\d+) (\w{3}) (\d{4})", block, re.M)
        if status and WARN_STATUS.search(status.group(1)):
            needs_warning.add(name)
        if checked:
            d, m, y = checked.groups()
            if (int(y), MONTHS.get(m, 12), int(d)) < OLD_BEFORE:
                needs_warning.add(name)
    return repos, folders, needs_warning


def table_rows(block):
    rows = []
    for line in block.splitlines():
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|\s*-{3}", s):
            continue
        rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows[1:] if rows else []  # drop header


def main(path):
    problems = []
    text = open(path, encoding="utf-8").read()
    repos, folders, needs_warning = load_index()
    named = set()

    if not text.lstrip().startswith("# Repo pointer"):
        problems.append("HEADER: first line must be '# Repo pointer'")
    if not re.search(r"^agent: repo-finder \S+ · index date: .+$", text, re.M):
        problems.append("HEADER: missing 'agent: repo-finder <v> · index date: <date>' line")
    if not re.search(r"^Input: (linear ticket|document|question) · .+$", text, re.M):
        problems.append("HEADER: missing 'Input: <linear ticket|document|question> · <ref>' line")
    if not re.search(r"^Ask: .+$", text, re.M):
        problems.append("HEADER: missing 'Ask:' line")

    pos = []
    for h in HEADINGS:
        m = re.search("^" + re.escape(h) + r"\s*$", text, re.M)
        if not m:
            problems.append(f"HEADING: missing '{h}'")
            pos.append(None)
        else:
            pos.append(m.start())
    found = [p for p in pos if p is not None]
    if found != sorted(found):
        problems.append("HEADING: sections out of order")

    if text.rstrip().splitlines()[-1].strip() != "Next: return to caller":
        problems.append("END: last line must be 'Next: return to caller'")

    def block(i):
        if pos[i] is None:
            return ""
        nxt = [p for p in pos[i + 1:] if p is not None]
        end = nxt[0] if nxt else text.find("\nNext:", pos[i])
        return text[pos[i]:end if end != -1 else len(text)]

    def check_repo(repo, folder, where):
        named.add(repo)
        if repo in NEVER:
            problems.append(f"{where}: '{repo}' is on the never-name list")
        elif repo not in repos:
            problems.append(f"{where}: '{repo}' is not in repo-index.md")
        if repo == "csp-os-yaml" and folder not in folders:
            problems.append(f"{where}: csp-os-yaml needs a folder from repo-index.md, got '{folder}'")

    main_rows = table_rows(block(0))
    if len(main_rows) != 1:
        problems.append(f"MAIN: need exactly 1 row, found {len(main_rows)}")
    for r in main_rows:
        if len(r) != 4:
            problems.append(f"MAIN: need 4 columns, found {len(r)}")
            continue
        repo, folder, why, conf = r
        if repo == "none":
            if conf != "low":
                problems.append("MAIN: 'none' row must have confidence 'low'")
        else:
            check_repo(repo.strip("`"), folder.strip("`"), "MAIN")
        if conf not in CONF:
            problems.append(f"MAIN: confidence '{conf}' not high/medium/low")
        if not why:
            problems.append("MAIN: empty Why")
    main_key = {(r[0].strip("`"), r[1].strip("`")) for r in main_rows if len(r) == 4}

    other = table_rows(block(1))
    if len(other) > 8:
        problems.append(f"OTHER: at most 8 rows, found {len(other)}")
    if not other and "- none" not in block(1):
        problems.append("OTHER: no rows and no '- none'")
    for r in other:
        if len(r) != 5:
            problems.append(f"OTHER: need 5 columns, found {len(r)}")
            continue
        repo, folder, role, why, conf = r
        check_repo(repo.strip("`"), folder.strip("`"), "OTHER")
        if (repo.strip("`"), folder.strip("`")) in main_key:
            problems.append(f"OTHER: repeats the main repo '{repo}'")
        if role not in ROLES:
            problems.append(f"OTHER: role '{role}' not one of {sorted(ROLES)}")
        if conf not in CONF:
            problems.append(f"OTHER: confidence '{conf}' not high/medium/low")
        if not why:
            problems.append(f"OTHER: empty Why for '{repo}'")

    warn_block = block(4)
    for repo in sorted(named & needs_warning):
        if not re.search(r"^- .*" + re.escape(repo) + r"\b", warn_block, re.M):
            problems.append(f"WARNINGS: '{repo}' needs an Index warnings line (status or last-checked date)")

    for i in (2, 3, 4):
        b = block(i)
        if b and not re.search(r"^- .+", b, re.M):
            problems.append(f"{HEADINGS[i]}: needs at least one '- ' line (or '- none')")

    for p in problems:
        print(p)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    return 0 if not problems else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
