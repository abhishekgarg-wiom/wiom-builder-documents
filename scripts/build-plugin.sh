#!/usr/bin/env bash
# Regenerate plugin/ from the repo's skill taxonomy.
#
# Claude Code scans plugin skills as skills/*/SKILL.md — ONE level, not recursive
# (confirmed against the CLI bundle). This repo deliberately nests skills by
# category, so plugin/skills/ is a generated flat view of relative symlinks.
# Git preserves symlinks, so they survive clone/install.
#
# Re-run after adding or removing any skill.  ./scripts/build-plugin.sh
set -euo pipefail

SELF="$(python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' "${BASH_SOURCE[0]}")"
R="$(cd "$(dirname "$SELF")/.." && pwd -P)"
P="$R/plugin"

# Skills that must never ship: retired, or wrong platform for these repos.
EXCLUDE="vs-sc-implementation figma-swiftui"

# This plugin is scoped to Android + Figma work. Backend, product, testing and
# analytics skills live in the same repo but belong in their own plugin — they
# would only add token cost to every Android session.
INCLUDE_ROOTS=("code-generation/app-skills" "design")

# plugin/ is fully generated and safe to wipe — but only ever wipe links, never
# real files. If plugin/agents is not a symlink, someone has put source files
# inside the generated tree and a rebuild would destroy them.
if [[ -e "$P/agents" && ! -L "$P/agents" ]]; then
  echo "refusing to rebuild: $P/agents is a real directory, not a symlink." >&2
  echo "Agent sources belong in $R/Wiom Design Builder V.0/agents/ — move them there first." >&2
  exit 1
fi
rm -rf "$P/skills" "$P/agents"
mkdir -p "$P/.claude-plugin" "$P/skills"

cat > "$P/.claude-plugin/plugin.json" <<'JSON'
{
  "name": "wiom-android",
  "description": "Wiom's Android + Figma build skills and repo-adaptive agents. Ships the android-* skill library, the vendored Figma MCP skills, the Wiom design system, and two agents (figma-analyst, ui-builder) that discover whichever skills the current repo provides.",
  "version": "0.1.0",
  "author": { "name": "Wiom" },
  "homepage": "https://github.com/wiom-tech/wiom-builder-documents",
  "license": "UNLICENSED",
  "keywords": ["android", "kotlin", "compose", "figma", "design-to-code"]
}
JSON

n=0; skipped=""
# Every SKILL.md anywhere under skills/, flattened to its own directory name.
while IFS= read -r f; do
  d="$(dirname "$f")"
  # A skill's identity is its frontmatter `name:`, not its directory. Where the
  # two disagree the docs follow the declared name, so link by that.
  name="$(python3 -c '
import sys,os
p=sys.argv[1]; s=open(p,encoding="utf-8",errors="replace").read()
n=""
if s.startswith("---"):
    e=s.find("\n---",3)
    for line in (s[3:e] if e>0 else "").splitlines():
        if line.startswith("name:"): n=line.split(":",1)[1].strip(); break
print(n or os.path.basename(os.path.dirname(p)))' "$f")"
  if [[ " $EXCLUDE " == *" $name "* ]]; then skipped="$skipped $name"; continue; fi
  if [[ -e "$P/skills/$name" ]]; then
    echo "!! name collision: $name (skipping $d)" >&2; continue
  fi
  ln -sfn "$(python3 -c 'import os,sys;print(os.path.relpath(*sys.argv[1:3]))' "$d" "$P/skills")" "$P/skills/$name"
  n=$((n+1))
done < <(for root in "${INCLUDE_ROOTS[@]}"; do
          find "$R/skills/$root" -name SKILL.md -not -path "$P/*" 2>/dev/null
        done | sort)

ln -sfn "../Wiom Design Builder V.0/agents" "$P/agents"
a=$(find "$R/Wiom Design Builder V.0/agents" -name '*.md' | wc -l | tr -d ' ')

echo "plugin/skills: $n skills linked${skipped:+ — excluded:$skipped}"
echo "plugin/agents: $a agents"

# --- validate -------------------------------------------------------------
python3 - "$P" <<'PY'
import sys, os, glob
p = sys.argv[1]; bad = dangling = 0
def fm(fp):
    s = open(fp, encoding='utf-8', errors='replace').read()
    if not s.startswith('---'): return None
    e = s.find('\n---', 3); return s[3:e] if e > 0 else None
names = {}
for e in sorted(glob.glob(os.path.join(p, 'skills/*'))):
    if not os.path.exists(e):
        print(f"  DANGLING: {os.path.basename(e)}"); dangling += 1; continue
    sk = os.path.join(e, 'SKILL.md')
    if not os.path.isfile(sk):
        print(f"  NO SKILL.md: {os.path.basename(e)}"); bad += 1; continue
    f = fm(sk)
    if f is None or 'name:' not in f or 'description:' not in f:
        print(f"  BROKEN frontmatter: {os.path.basename(e)}"); bad += 1; continue
    for line in f.splitlines():
        if line.startswith('name:'):
            declared = line.split(':', 1)[1].strip()
            if declared and declared != os.path.basename(e):
                print(f"  NAME MISMATCH: link={os.path.basename(e)} frontmatter={declared}")
                bad += 1
            names.setdefault(declared, []).append(e)
            break
for e in sorted(glob.glob(os.path.join(p, 'agents/*.md'))):
    f = fm(e)
    if f is None or 'name:' not in f or 'description:' not in f:
        print(f"  BROKEN agent: {os.path.basename(e)}"); bad += 1
ok = len([e for e in glob.glob(os.path.join(p,'skills/*')) if os.path.isfile(os.path.join(e,'SKILL.md'))])
print(f"validate: {ok} skills, {bad} broken, {dangling} dangling")
sys.exit(1 if (bad or dangling) else 0)
PY
