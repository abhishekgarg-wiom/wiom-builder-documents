"""Fill one round's prompts for one folder and extract its siblings at the current commit.
Usage: python3 tools/fill_round.py <slug> <K> <count> <mix-file>
Writes prompts/r<K>-{problem-author,solver,grader}-<slug>.md; prints the sibling path and sha."""
import os, re, subprocess, sys
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents-revise'
SKILL, CTX = REPO + '/skills/product/workflow-context', REPO + '/context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
SCR = '/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad'
PROFILES = REPO + '/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json'
slug, k, count, mixf = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
src = open(os.path.join(RUN, 'tools', 'fill_author.py')).read()
DESC = eval(re.search(r'DESC = (\{.*?\n\})', src, re.S).group(1))
sha = subprocess.run(['git', '-C', REPO, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
sib = f'{SCR}/siblings-{slug}-r{k}'
os.makedirs(sib, exist_ok=True)
others = [d for d in os.listdir(CTX + '/04-workflow-context') if os.path.isdir(f'{CTX}/04-workflow-context/{d}') and d != slug and not d.startswith(('.', '_'))]
for o in others:
    a = subprocess.run(['git', '-C', REPO, 'archive', sha, f'context/04-workflow-context/{o}'], capture_output=True)
    subprocess.run(['tar', '-x', '-C', sib], input=a.stdout, check=True)
sibtxt = (f'`{sib}/context/04-workflow-context/` (folders {", ".join(sorted(others))}, extracted at commit {sha}); '
          'read-only, the same frozen copies for the solver and the grader')
D = f'{RUN}/rounds/{slug}'
rep = {'{{SKILL}}': SKILL, '{{CTX}}': CTX, '{{SRC}}': SRC, '{{SLUG}}': slug, '{{ONE_LINE_DESCRIPTION}}': DESC[slug],
       '{{FOLDER}}': f'{CTX}/04-workflow-context/{slug}', '{{INVENTORY_PROFILES}}': PROFILES,
       '{{MIX}}': open(mixf).read().strip(), '{{COUNT}}': count, '{{PRIOR_PROBLEMS_FILE}}': f'{D}/prior-problems.txt',
       '{{PROBLEMS_FILE}}': f'{D}/r{k}-problems.md', '{{ANSWERS_FILE}}': f'{D}/r{k}-answers.md', '{{SIBLINGS}}': sibtxt}
outs = {'problem-author': f'{D}/r{k}-new.md', 'solver': f'{D}/r{k}-answers.md', 'grader': f'{D}/r{k}-grade.md'}
for role, out in outs.items():
    body = open(f'{SKILL}/prompts/{role}.md').read().split('\n---\n', 1)[1]
    t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    for a, b in {**rep, '{{OUT_FILE}}': out}.items(): t = t.replace(a, b)
    left = sorted(set(re.findall(r'\{\{\w+\}\}', t))); assert not left, (role, left)
    p = f'{RUN}/prompts/r{k}-{role}-{slug}.md'
    open(p, 'w').write(f'# Round {k} {role} prompt: {slug} (2026-10-15)\n\n' + t); print(p)
print(sib, sha)
