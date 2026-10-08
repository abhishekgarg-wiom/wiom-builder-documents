"""Fill a workflow-context role prompt for this run, and save it in prompts/.

Usage:  python3 fill_prompt.py <role> <slug> <round> [mix text]
  role: problem-author | solver | grader
Writes prompts/<role>-<slug>-r<round>.md and prints its path. Safe to re-run.
"""
import os, re, sys

REPO = '/Users/dmw/Claude/wiom-builder-documents'
RUN = REPO + '/context/_maintainer/runs/2026-10-08-three-workflows'
SKILL = REPO + '/skills/product/workflow-context'
CTX = REPO + '/context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
PROFILES = REPO + '/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json'

DESC = {
    'service-task-to-resolution': "a customer's internet problem raised through the customer app, chat, an IVR call or "
        "the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including "
        "escalation, platform takeover and a Netbox swap), and resolved",
    'booking-to-install': "from the customer's booking fee payment succeeding, through allocation to a CSP, slot, "
        "Technician assignment and the on-site install (customer security deposit, install Handshake), to the install "
        "completing or failing, or the booking being cancelled and refunded",
    'recharge-to-isp-renewal': "from the first plan the install creates, through every customer recharge (payment, "
        "autopay, validation, grace, lapse), to the CSP's ISP renewal for that connection succeeding or failing",
}
SLUGS_FOR_PROFILE = {
    'service-task-to-resolution': 'restore-flow (and restore-escalation-ladder, netbox-swap)',
    'booking-to-install': 'install-task-lifecycle (and customer-acquisition-booking, install-slot-scheduling, '
        'install-security-fee-payment)',
    'recharge-to-isp-renewal': 'renewal-recharge-habit (and welcome-internet-first-recharge, recharge-automation, '
        'recharge-batch-claim)',
}


def body(role):
    t = open(f'{SKILL}/prompts/{role}.md').read().split('\n---\n', 1)[1]
    return re.sub(r'<!--.*?-->', '', t, flags=re.S)


def main():
    role, slug, rnd = sys.argv[1], sys.argv[2], sys.argv[3]
    mix = sys.argv[4] if len(sys.argv) > 4 else ''
    rd = f'{RUN}/rounds/{slug}'
    os.makedirs(rd, exist_ok=True)
    prior = f'{RUN}/prior-problems-{slug}.txt'
    if not os.path.exists(prior):
        open(prior, 'w').close()
    rep = {
        '{{SLUG}}': slug, '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{CTX}}': CTX, '{{SKILL}}': SKILL,
        '{{SRC}}': SRC, '{{FOLDER}}': f'{CTX}/02-workflow-context/{slug}',
        '{{INVENTORY_PROFILES}}': PROFILES, '{{MIX}}': mix, '{{PRIOR_PROBLEMS_FILE}}': prior,
        '{{PROBLEMS_FILE}}': f'{rd}/r{rnd}-problems.md', '{{ANSWERS_FILE}}': f'{rd}/r{rnd}-answers.md',
    }
    rep['{{OUT_FILE}}'] = {'problem-author': rep['{{PROBLEMS_FILE}}'], 'solver': rep['{{ANSWERS_FILE}}'],
                           'grader': f'{rd}/r{rnd}-grade.md'}[role]
    t = body(role)
    if role == 'problem-author':
        t = t.replace('search "{{SLUG}}" in', f'search "{SLUGS_FOR_PROFILE[slug]}" in')
    for k, v in rep.items():
        t = t.replace(k, v)
    left = re.findall(r'\{\{\w+\}\}', t)
    assert not left, left
    t += ('\n\n## Run notes\nRead only what your role allows; edit nothing but your output file; never run a git '
          'command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.\n')
    out = f'{RUN}/prompts/{role}-{slug}-r{rnd}.md'
    open(out, 'w').write(f'# {role} prompt: {slug}, round {rnd}\n\n' + t)
    print(out)


if __name__ == '__main__':
    main()
