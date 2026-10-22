"""Split a folder's interface candidates into reader-sized parts and fill one interface-reader prompt per part.

Usage:  python3 tools/fill_reader.py <slug> [<only-section-substring>]
Reads interfaces/candidates-<slug>.md; writes interfaces/parts/<slug>-<interface>[-N].md (that part's rows) and
prompts/reader-<slug>-<interface>[-N].md, and prints one line per prompt. Parts hold at most MAX candidates.
Safe to re-run.
"""
import os, re, sys

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents'
SKILL = REPO + '/skills/product/workflow-context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
MAX = 35
DESC = {
    'booking-to-install': "from the customer's booking fee payment succeeding, through the address and the connection "
        "request, allocation to a CSP, slot, Technician assignment and the on-site install (customer security deposit, "
        "install Handshake), to the install completing or failing, or the booking being cancelled and refunded",
    'recharge-to-isp-renewal': "from the first plan the install creates, through every customer recharge (payment, "
        "autopay, validation, grace, lapse), to the CSP's ISP renewal for that connection succeeding or failing",
    'service-task-to-resolution': "a customer's internet problem raised through the customer app, chat, an IVR call or "
        "the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including "
        "escalation, platform takeover and a Netbox swap), and resolved",
}
NAMES = {'Customer app': 'customer-app', 'CSP app': 'csp-app', 'Technician app': 'technician-app',
         'Wiom Hub': 'wiom-hub', 'Server presenters': 'presenters'}


def main():
    slug = sys.argv[1]; only = sys.argv[2] if len(sys.argv) > 2 else ''
    text = open(f'{RUN}/interfaces/candidates-{slug}.md').read()
    os.makedirs(f'{RUN}/interfaces/parts', exist_ok=True)
    body = open(f'{SKILL}/prompts/interface-reader.md').read().split('\n---\n', 1)[1]
    sections = re.split(r'\n(?=## )', text)
    groups = {}
    for sec in sections:
        if not sec.startswith('## '): continue
        title = sec.splitlines()[0][3:]
        base = next((v for k, v in NAMES.items() if title.startswith(k)), None)
        if not base or (only and only not in title): continue
        rows = [l for l in sec.splitlines() if re.match(r'^\| [a-z]', l)]
        groups.setdefault(base, []).extend((title, r) for r in rows)
    for base, rows in groups.items():
        if not rows: continue
        n = (len(rows) + MAX - 1) // MAX
        for k in range(n):
            part = rows[k * MAX:(k + 1) * MAX]
            name = base if n == 1 else f'{base}-{k + 1}'
            pf = f'{RUN}/interfaces/parts/{slug}-{name}.md'
            with open(pf, 'w') as f:
                f.write(f'# Candidates for {name} ({slug})\n\n| Kind | Candidate | Seeds found | Path |\n|---|---|---|---|\n')
                last = None
                for title, r in part:
                    if title != last: f.write(f'| — | **{title}** | | |\n'); last = title
                    f.write(r + '\n')
            rep = {'{{SLUG}}': slug, '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{INTERFACE}}': name,
                   '{{SECTION}}': 'Candidates', '{{CANDIDATES_FILE}}': pf, '{{SRC}}': SRC, '{{SKILL}}': SKILL,
                   '{{FOLDER}}': f'{REPO}/context/02-workflow-context/{slug}'}
            t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
            for a, b in rep.items(): t = t.replace(a, b)
            assert not re.findall(r'\{\{\w+\}\}', t), re.findall(r'\{\{\w+\}\}', t)
            t = t.replace('the candidates listed under the heading "Candidates" in', 'every candidate row in')
            out = f'{RUN}/prompts/reader-{slug}-{name}.md'
            open(out, 'w').write(f'# Interface reader prompt: {slug}, {name}\n\n' + t)
            print(f'{len(part):3d} {out}')


if __name__ == '__main__':
    main()
