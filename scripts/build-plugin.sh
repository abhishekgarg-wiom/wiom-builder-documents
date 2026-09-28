#!/usr/bin/env bash
# Regenerate plugin/ from the repo's skill taxonomy.
#
# Claude Code scans plugin skills as skills/*/SKILL.md — ONE level, not recursive
# (confirmed against the CLI bundle). This repo deliberately nests skills by
# category, so plugin/skills/ is a generated flat view of relative symlinks.
# Git preserves symlinks, so they survive clone/install.
#
# It also VALIDATES every plugin listed in .claude-plugin/marketplace.json, including the
# hand-maintained ones it does not generate. Exits 1 on any problem.
#
# Re-run after adding or removing a skill, or editing any plugin manifest or command.
#   ./scripts/build-plugin.sh
set -euo pipefail

SELF="$(python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' "${BASH_SOURCE[0]}")"
R="$(cd "$(dirname "$SELF")/.." && pwd -P)"
P="$R/plugin"

# Skills that must never ship: retired, or wrong platform for these repos.
EXCLUDE="vs-sc-implementation figma-swiftui"

# This plugin is scoped to Android + Figma work. Backend, product, testing and
# analytics skills live in the same repo but belong in their own plugin — they
# would only add token cost to every Android session.
#
# Roots are relative to the REPO ROOT, not to skills/, because the design system
# now lives inside "Wiom Design Builder V.0/skills/" (the single design-document
# home) while the Android skills stay under skills/. One list, two trees.
INCLUDE_ROOTS=("skills/code-generation/app-skills" "Wiom Design Builder V.0/skills/wiom-design-system" "skills/wiom-mission")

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
          find "$R/$root" -name SKILL.md -not -path "$P/*" 2>/dev/null
        done | sort)

ln -sfn "../Wiom Design Builder V.0/agents" "$P/agents"
a=$(find "$R/Wiom Design Builder V.0/agents" -name '*.md' | wc -l | tr -d ' ')

echo "plugin/skills: $n skills linked${skipped:+ — excluded:$skipped}"
echo "plugin/agents: $a agents"

# --- validate the generated plugin ----------------------------------------
rc=0
if ! python3 - "$P" <<'PY'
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
print(f"validate plugin/: {ok} skills, {bad} broken, {dangling} dangling")
sys.exit(1 if (bad or dangling) else 0)
PY
then rc=1; fi

# --- validate the marketplace and its hand-maintained plugins --------------
# plugin/ is generated, so the pass above covers it. Every OTHER plugin listed in
# marketplace.json is hand-written and gets no generator to catch a typo — this
# checks the manifests resolve and that each command carries loadable frontmatter.
# A command with broken frontmatter does not error: it silently fails to load.
if ! python3 - "$R" <<'PZ'
import sys, os, json, glob

R = sys.argv[1]
bad = 0

def fm(fp):
    t = open(fp, encoding='utf-8', errors='replace').read()
    if not t.startswith('---'): return None
    e = t.find('\n---', 3)
    return t[3:e] if e > 0 else None

mp_path = os.path.join(R, '.claude-plugin', 'marketplace.json')
try:
    mp = json.load(open(mp_path, encoding='utf-8'))
except Exception as ex:
    print(f"  UNPARSEABLE marketplace.json: {ex}"); sys.exit(1)

plugins = mp.get('plugins') or []
if not plugins:
    print("  marketplace.json lists no plugins"); bad += 1

cmds = 0
for entry in plugins:
    nm, src = entry.get('name'), entry.get('source')
    if not nm or not src:
        print(f"  INCOMPLETE marketplace entry: {entry}"); bad += 1; continue
    d = os.path.normpath(os.path.join(R, src))
    if not os.path.isdir(d):
        print(f"  MISSING source dir for {nm}: {src}"); bad += 1; continue
    mf = os.path.join(d, '.claude-plugin', 'plugin.json')
    if not os.path.isfile(mf):
        print(f"  NO plugin.json for {nm}: {src}"); bad += 1; continue
    try:
        pj = json.load(open(mf, encoding='utf-8'))
    except Exception as ex:
        print(f"  UNPARSEABLE plugin.json for {nm}: {ex}"); bad += 1; continue
    # The command namespace is the plugin NAME, not the folder. If these two
    # disagree, the docs promise a slash command that does not exist.
    if pj.get('name') != nm:
        print(f"  NAME MISMATCH: marketplace={nm} plugin.json={pj.get('name')}"); bad += 1
    if not pj.get('description'):
        print(f"  NO description in plugin.json for {nm}"); bad += 1

    for c in sorted(glob.glob(os.path.join(d, 'commands', '**', '*.md'), recursive=True)):
        cmds += 1
        rel = os.path.relpath(c, d)
        f = fm(c)
        if f is None:
            print(f"  NO frontmatter: {nm}/{rel}"); bad += 1
        elif 'description:' not in f:
            print(f"  NO description: {nm}/{rel}"); bad += 1

print(f"validate marketplace: {len(plugins)} plugins, {cmds} commands, {bad} broken")
sys.exit(1 if bad else 0)
PZ
then rc=1; fi

exit $rc
