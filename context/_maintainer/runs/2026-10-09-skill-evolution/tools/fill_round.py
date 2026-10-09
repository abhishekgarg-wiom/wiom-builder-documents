"""Fill this run's test-round prompts (round 5 of the earlier numbering is not used; this run's round is "r1").

Usage:  python3 tools/fill_round.py <role> <slug> <siblings-path-or-none> <siblings-sha-or-none>
  role: problem-author | solver | grader
Writes prompts/<role>-<slug>-r1.md and prints its path. Safe to re-run.
"""
import os, re, sys

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = os.path.join(os.path.dirname(RUN), '2026-10-08-three-workflows')
REPO = '/Users/dmw/Claude/wiom-builder-documents'
SKILL = REPO + '/skills/product/workflow-context'
CTX = REPO + '/context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
PROFILES = REPO + '/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json'

DESC = {
    'booking-fee-to-address': "from the customer's booking fee payment succeeding, through the install date for groups "
        "that pick it first and the customer's address, to the booking being sent to CSP OS as a connection request; "
        "and the booking fee's refund when the booking is cancelled at any point",
    'address-to-install': "from the connection request (the booking sent to CSP OS after the customer's address), "
        "through allocation to a CSP, the install date, Technician assignment and the on-site install (customer "
        "security deposit, install Handshake), to the install completing or failing",
    'recharge-to-isp-renewal': "from the first plan the install creates, through every customer recharge (payment, "
        "autopay, validation, grace, lapse), to the CSP's ISP renewal for that connection succeeding or failing",
}
PROFILE_SLUGS = {
    'booking-fee-to-address': 'customer-acquisition-booking (after payment) and serviceability-waitlist',
    'address-to-install': 'install-task-lifecycle (and lead-allocation, install-slot-scheduling, '
        'install-execution-wizard, install-security-fee-payment, install-decline-exit, technician-job-execution, '
        'fpn-overlay)',
    'recharge-to-isp-renewal': 'renewal-recharge-habit (and welcome-internet-first-recharge, recharge-automation, '
        'recharge-batch-claim)',
}
MIX = {
    'booking-fee-to-address': "N1 a customer in the days after paying the booking fee, before anyone visits; N2 a Wiom "
        "CX team member handling a customer who wants their money back; N3 a Wiom Ops person looking at the week's "
        "paid bookings.",
    'address-to-install': "N1 a CSP owner or Admin with a new install to take on; N2 a Technician on an install "
        "day; N3 a customer between the day a partner takes the booking and the install day.",
    'recharge-to-isp-renewal': "N1 a customer whose plan is near its end; N2 a CSP owner doing the month's ISP "
        "renewals; N3 a Wiom Finance or Ops person checking what was paid to CSPs this month.",
}
PRIOR = {'booking-fee-to-address': 'booking-to-install', 'address-to-install': 'booking-to-install',
         'recharge-to-isp-renewal': 'recharge-to-isp-renewal'}

GRADER_EXTRA = """

## This run's extra duties (2026-10-10)
1. **Grade under both rubrics.** First under the current `{SKILL}/RUBRIC.md` (your main verdict). Then add a section
   "Under the 2026-10-08 rubric": read it with `git -C {REPO} show ee14b87:skills/product/workflow-context/RUBRIC.md`,
   re-label each lead's severity by its definitions, and say whether the round passes under it.
2. **Tag each critical and major lead by inventory status:** find the interface the lead is about in
   `{FOLDER}/_maintainer/interfaces/` (you may read that folder; the solver could not) and write one of: `absent` (no
   row for it), `not design-level` (a row ended so), `action row` (a row ended as an action), or `server` (no
   interface involved).
3. **Tag each critical and major lead with a root cause:** E (code nobody opened), U (read and misread), A (known
   but left out), F (a fix pass put it in), S (seam), T (test calibration), using the folder's `_maintainer/sources.md`
   and inventory to judge what was read.
"""


def main():
    role, slug, sib, sha = sys.argv[1:5]
    rd = f'{RUN}/rounds/{slug}'; os.makedirs(rd, exist_ok=True)
    prior = f'{RUN}/prior-problems-{slug}.txt'
    if not os.path.exists(prior):
        open(prior, 'w').write(open(f'{OLD}/prior-problems-{PRIOR[slug]}.txt').read())
    sibl = 'no sibling folders' if sib == 'none' else f'`{sib}` (sibling folders extracted at commit {sha})'
    folder = f'{CTX}/02-workflow-context/{slug}'
    rep = {'{{SLUG}}': slug, '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{CTX}}': CTX, '{{SKILL}}': SKILL, '{{SRC}}': SRC,
           '{{FOLDER}}': folder, '{{INVENTORY_PROFILES}}': PROFILES, '{{MIX}}': MIX[slug], '{{COUNT}}': '3',
           '{{PRIOR_PROBLEMS_FILE}}': prior, '{{PROBLEMS_FILE}}': f'{rd}/r1-problems.md',
           '{{ANSWERS_FILE}}': f'{rd}/r1-answers.md', '{{SIBLINGS}}': sibl}
    rep['{{OUT_FILE}}'] = {'problem-author': f'{rd}/r1-new.md', 'solver': rep['{{ANSWERS_FILE}}'],
                           'grader': f'{rd}/r1-grade.md'}[role]
    t = open(f'{SKILL}/prompts/{role}.md').read().split('\n---\n', 1)[1]
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    if role == 'problem-author':
        t = t.replace('search "{{SLUG}}" in', f'search "{PROFILE_SLUGS[slug]}" in')
    for a, b in rep.items(): t = t.replace(a, b)
    if role == 'grader':
        t += GRADER_EXTRA.format(SKILL=SKILL, REPO=REPO, FOLDER=folder)
    left = re.findall(r'\{\{\w+\}\}', t); assert not left, left
    t += ('\n\n## Run notes\nRead only what your role allows; edit nothing but your output file; never run a git '
          'command that changes anything; no helper agents. Reply briefly (under 250 words); the detail goes in the '
          'output file.\n')
    out = f'{RUN}/prompts/{role}-{slug}-r1.md'
    open(out, 'w').write(f'# {role} prompt: {slug}, round 1 of the 2026-10-09 run\n\n' + t)
    print(out)


if __name__ == '__main__':
    main()
