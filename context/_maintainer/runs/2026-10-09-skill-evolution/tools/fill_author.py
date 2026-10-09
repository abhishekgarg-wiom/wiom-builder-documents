"""Fill the author prompt for this run's revise and split authors.

Usage:  python3 tools/fill_author.py <slug>      slug: booking-fee-to-address | address-to-install | recharge-to-isp-renewal
Writes prompts/author-<slug>.md and prints its path. Safe to re-run.
"""
import os, re, sys

RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD_RUN = os.path.join(os.path.dirname(RUN), '2026-10-08-three-workflows')
REPO = '/Users/dmw/Claude/wiom-builder-documents'
SKILL = REPO + '/skills/product/workflow-context'
CTX = REPO + '/context'
WC = CTX + '/02-workflow-context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
PROFILES = REPO + '/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json'


def shas():
    out = []
    for l in open(f'{OLD_RUN}/repos.txt'):
        if l.startswith('#') or not l.strip(): continue
        name, _, rest = l.strip().partition('|')
        sha = rest.split('|')[1].split()[0] if '|' in rest else ''
        out.append(f'{name}@{sha}')
    return ', '.join(out)


RULINGS = """**Owner rulings that bind this folder.**
- Terms (2026-10-08): the CSP's earning for an ISP renewal is the **ISP renewal payout**; free days of internet at
  install are **extra internet days** (never for service-failure compensation, which is **entitlement extension**);
  the install happy code check is the **Handshake** (customer to Technician); who works a service task moved to the
  PLATFORM executor is UNKNOWN. A customer **recharge** and a CSP's **ISP renewal** are different events: never
  "renewal" alone, never "ISP recharge" or "CSP recharge" in prose. CSPs have connections, never customers.
- Code (2026-10-08): the CSP app is read at `development` (production builds from `master`; say so where it matters).
- Scope (2026-10-09):
  - booking-to-install is split at the moment the booking is sent to CSP OS to spawn a connection, after the
    customer's address input: **booking-fee-to-address** (booking fee paid → address → connection request) and
    **address-to-install** (connection request → install completing or failing).
  - **booking-fee-to-address owns the booking fee and its refund on any cancellation**, before or after the
    connection request (a cancellation in address-to-install hands the refund off to it). address-to-install owns
    the customer security deposit refund when an install fails.
  - **The install payout:** booking ends when the install completes and the payout is triggered; its verification
    and release are earnings' work (no folder). recharge-to-isp-renewal owns only the ISP renewal proof review.
  - **After install:** split by subject: internet problems → service-task-to-resolution; plan and recharge
    questions → recharge-to-isp-renewal.
  - **Refunds by what is refunded:** plan refunds and refund disputes belong to recharge-to-isp-renewal. Each folder
    describes Wiom Hub's Refund Requests queue for its own refunds.
  - **Wiom Hub teams:** the **Wiom Ops team** reviews ISP renewal proofs; the **Wiom CX team** handles refunds.
  - **Zero-deposit booking groups other than J2:** the whole booking payment is the booking fee; the first plan is
    separate.
"""

COMMON_HINTS = f"""Read first, as leads (not facts; re-derive from code):
- the diagnosis of what went wrong last time in this workflow:
  `{RUN}/diagnosis/{{diag}}.md` (its lead table and section 8), and `{RUN}/diagnosis/DIAGNOSIS.md`;
- the old scouting notes `{OLD_RUN}/scout-booking-to-install.md` or `scout-recharge-to-isp-renewal.md`, whichever is
  yours (conclusions in them are unverified).

Sibling folders (read-only; don't edit): `{WC}/netbox-recovery/`, `{WC}/service-task-to-resolution/` and the other
folders in `{WC}/`. Where your workflow moves a record a sibling already has a lifecycle for (Connection, Netbox
custody, Customer access, Customer status, Customer security deposit order, Plan), use **the same lifecycle name and
state list**, and show the transitions your workflow makes or reacts to. Your core §8 names the new folders
`booking-fee-to-address` and `address-to-install` (not `booking-to-install`).

{RULINGS}
Status: `DRAFT`, As of: 2026-10-09. Never run a git command that changes anything (no add, commit, checkout, stash);
the orchestrator commits. Inventory profiles (leads only): `{PROFILES}`.

**Reply briefly (under 400 words):** files written; lifecycles (name, owner, states, transitions count); actor
sections with action counts; inventory rows ended as actions vs not design-level; Critical issues by id with one line
each; doubts resolved and those left UNKNOWN; helper spawns refused or failed; questions for the owner; the final lint
line. Everything else goes in the files."""

CFG = {
    'booking-fee-to-address': dict(
        desc="from the customer's booking fee payment succeeding, through the install date for groups that pick it "
             "first and the customer's address input, to the booking being sent to CSP OS as a connection request; "
             "and the booking fee's refund when the booking is cancelled at any point",
        mode='split', diag='booking-to-install',
        id_rule="keep the ISS-BOOKING prefix: issues whose cause lives on your side keep their old ids; new ones "
                "continue from ISS-BOOKING-69. The other folder uses ISS-INSTALL",
        hints="Seeds and the candidate list behind the staging inventory: "
              f"`{RUN}/interfaces/candidates-booking-to-install.md`."),
    'address-to-install': dict(
        desc="from the connection request (the booking sent to CSP OS after the customer's address), through "
             "allocation to a CSP, the install date, Technician assignment and the on-site install (customer security "
             "deposit, install Handshake), to the install completing (the install payout triggered) or failing",
        mode='split', diag='booking-to-install',
        id_rule="use the prefix ISS-INSTALL, numbered from 01. An issue you take from the old register keeps "
                "'(formerly ISS-BOOKING-NN)' at the end of its heading line; new ones follow. The other folder keeps "
                "ISS-BOOKING",
        hints="Seeds and the candidate list behind the staging inventory: "
              f"`{RUN}/interfaces/candidates-booking-to-install.md`."),
    'recharge-to-isp-renewal': dict(
        desc="from the first plan the install creates, through every customer recharge (payment, autopay, "
             "validation, grace, lapse), to the CSP's ISP renewal for that connection succeeding or failing, "
             "including the ISP renewal proof review",
        mode='revise', diag='recharge-to-isp-renewal',
        hints="Issue id prefix stays ISS-RECHARGE; new issues continue after the last id. Seeds and candidates: "
              f"`{RUN}/interfaces/candidates-recharge-to-isp-renewal.md`. Apply the 2026-10-09 scope rulings: the "
              "install verification and the install payout's release move out (earnings hand-off); plan refunds and "
              "disputes stay; the proof reviewer is the Wiom Ops team."),
}


def main():
    slug = sys.argv[1]; c = CFG[slug]
    body = open(f'{SKILL}/prompts/author.md').read().split('\n---\n', 1)[1]
    old_leads = (f'`{OLD_RUN}/leads/{c["diag"]}-checker.md`, `{OLD_RUN}/leads/cross-folder-checker.md` and the grades '
                 f'in `{OLD_RUN}/rounds/{c["diag"]}/`')
    if c['mode'] == 'revise':
        mode = ("The folder exists but failed testing, and the skill has changed. You are a fresh author. Keep every "
                "state list unless code differs. Rebuild 01-actions.md from the interface inventory in "
                "_maintainer/interfaces/, and re-check the whole folder against the wiring and state-space rules "
                f"below; fix what fails, in place. The earlier run's leads are in {old_leads}: read them as leads, not "
                "facts.")
        extra = ''
    else:
        other = 'address-to-install' if slug == 'booking-fee-to-address' else 'booking-fee-to-address'
        old = f'{WC}/booking-to-install'
        mode = (f"The old folder {old} is being split into {WC}/booking-fee-to-address and {WC}/address-to-install "
                "at the moment the booking is sent to CSP OS to spawn a connection (the connection request), after "
                f"the customer's address input. Another author writes {other} at the same time. Write {WC}/{slug} "
                "from the old folder and the code: the facts that happen on your side of the split, re-checked as in a "
                "revise (keep state lists unless code differs; build 01-actions.md from the interface inventory; apply "
                "the wiring and state-space rules). Copy the staging inventory rows "
                f"({old}/_maintainer/interfaces/) your folder owns into {WC}/{slug}/_maintainer/interfaces/ (same file "
                "names) and end them; a row that belongs to the other folder stays out of yours. A defect goes to the "
                "folder where its cause lives; cite the other folder's id where it bites here. Issue ids: "
                f"{c['id_rule']}. The earlier run's leads are in {old_leads}: read them as leads, not facts.")
        extra = f", and reading {old} (you don't edit or delete it)"
    rep = {'{{FOLDER}}': f'{WC}/{slug}', '{{SLUG}}': slug, '{{SLUG_UPPER}}': slug.upper(),
           '{{ONE_LINE_DESCRIPTION}}': c['desc'], '{{MODE_LINE}}': mode, '{{EXTRA_SCOPE}}': extra,
           '{{SKILL}}': SKILL, '{{CTX}}': CTX, '{{SRC}}': SRC, '{{SHAS}}': shas(),
           '{{WORKFLOW_HINTS}}': c['hints'] + '\n\n' + COMMON_HINTS.replace('{diag}', c['diag'])}
    t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
    for a, b in rep.items(): t = t.replace(a, b)
    left = re.findall(r'\{\{\w+\}\}', t)
    assert not left, left
    out = f'{RUN}/prompts/author-{slug}.md'
    open(out, 'w').write(f'# Author prompt: {slug} ({c["mode"]}, 2026-10-09)\n\n' + t)
    print(out)


if __name__ == '__main__':
    main()
