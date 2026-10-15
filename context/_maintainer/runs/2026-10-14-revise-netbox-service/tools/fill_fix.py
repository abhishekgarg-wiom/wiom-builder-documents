"""Fill a fresh fix-pass author prompt: author.md (fix mode) followed by author-fix.md.
Usage: python3 tools/fill_fix.py <slug> <N> <source> <leads-file> <summary-file>"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents-revise'
SKILL, CTX = REPO + '/skills/product/workflow-context', REPO + '/context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
slug, n, source, leads, summ = sys.argv[1:6]
import importlib.util
spec = importlib.util.spec_from_file_location('fa', os.path.join(RUN, 'tools', 'fill_author.py'))
base = subprocess.run(['git', '-C', REPO, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
a = open(f'{SKILL}/prompts/author.md').read().split('\n---\n', 1)[1]
f = open(f'{SKILL}/prompts/author-fix.md').read().split('\n---\n', 1)[1]
src = open(os.path.join(RUN, 'tools', 'fill_author.py')).read()
DESC = eval(re.search(r'DESC = (\{.*?\n\})', src, re.S).group(1))
shas = ', '.join(f"{l.split('|')[0]}@{l.split('|')[2].split()[0]}" for l in open(CTX + '/_maintainer/runs/2026-10-08-three-workflows/repos.txt') if l.strip() and not l.startswith('#'))
rep = {'{{FOLDER}}': f'{CTX}/04-workflow-context/{slug}', '{{SLUG}}': slug, '{{SLUG_UPPER}}': slug.upper(),
       '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{MODE_LINE}}': 'The folder exists and is current; you are fixing leads on it.',
       '{{EXTRA_SCOPE}}': '', '{{SKILL}}': SKILL, '{{CTX}}': CTX, '{{SRC}}': SRC, '{{SHAS}}': shas, '{{BASE}}': base,
       '{{WORKFLOW_HINTS}}': f'See `{RUN}/RUN.md` "Log" and `{CTX}/_maintainer/RULINGS.md`.',
       '{{N}}': n, '{{SOURCE}}': source, '{{LEADS_FILE}}': leads, '{{SUMMARY}}': open(summ).read().strip()}
t = re.sub(r'<!--.*?-->', '', a + '\n\n---\n\n# Fix pass\n\n' + f, flags=re.S)
for k, v in rep.items(): t = t.replace(k, v)
left = sorted(set(re.findall(r'\{\{\w+\}\}', t))); assert not left, left
out = f'{RUN}/prompts/fix{n}-{slug}.md'
open(out, 'w').write(f'# Fix pass {n} prompt: {slug} (fresh author, 2026-10-14)\n\n' + t); print(out)
