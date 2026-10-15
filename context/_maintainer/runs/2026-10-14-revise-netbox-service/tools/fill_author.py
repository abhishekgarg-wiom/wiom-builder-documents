"""Fill the revise author prompt for one folder of this run.

Usage: python3 tools/fill_author.py <slug>   (writes prompts/author-<slug>.md; prints its path). Safe to re-run.
"""
import os, re, subprocess, sys
RUN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = '/Users/dmw/Claude/wiom-builder-documents-revise'
SKILL, CTX = REPO + '/skills/product/workflow-context', REPO + '/context'
SRC = '/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src'
OLD = CTX + '/_maintainer/runs/2026-10-08-three-workflows'
EVO = CTX + '/_maintainer/runs/2026-10-09-skill-evolution'
PROFILES = REPO + '/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json'
DESC = {
 'netbox-recovery': "a customer's Netbox brought back after the service ends (plan lapse past the grace period, a "
   "return request, a customer exit or a CSP's exit): the pickup task raised and assigned to the CSP or a Technician, "
   "the pickup or walk-in return, Netbox custody and loss, the CSP's carry fee, and the customer security deposit refund",
 'service-task-to-resolution': "a customer's internet problem raised through the customer app chat, an IVR call or "
   "the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including "
   "escalation, platform takeover and a Netbox swap), and resolved",
}
def shas():
    out = []
    for l in open(OLD + '/repos.txt'):
        if l.startswith('#') or not l.strip(): continue
        n, _, rest = l.strip().split('|', 2); out.append(f'{n}@{rest.split()[0]}')
    return ', '.join(out)
COMMON = f"""
Read first, beyond the skill files: `{CTX}/_maintainer/RULINGS.md` (owner rulings that are not terms; apply SW-SV1
and SW-NB1), and `{RUN}/RUN.md` "Log" (leads from the interface readers: seams, dead code, the swap's only entry).
Inventory profiles (leads only): `{PROFILES}`. Duration units to check, from `duration-bindings.py`:
`{CTX}/_maintainer/runs/2026-10-14-sweep/duration-bindings.txt` (every line naming a service this folder cites).
Sibling folders (read-only): `{CTX}/04-workflow-context/*`. A word two folders share has one home (WRITING-RULES
"Which file wins"); a record a sibling already has a lifecycle for keeps that sibling's lifecycle name and states.
Status `DRAFT`, As of: 2026-10-14. The CSP app is read at `development` (production builds from `master`; say so
where it matters). Production configuration is out of scope (TEMPLATE rule (4)).
"""
CFG = {
 'service-task-to-resolution': dict(
   changed="the refs are unchanged (the folder was built on this snapshot on 2026-10-08)",
   leads=f"`{OLD}/leads/service-task-to-resolution-checker.md`, `{OLD}/rounds/service-task-to-resolution/` (grades), "
         f"`{EVO}/interfaces/control-service/COMPARISON.md` (three gaps a control inventory found), and the folder's "
         f"entries in `{CTX}/_maintainer/OPEN-ITEMS.md` (those three gaps; restore tasks of subtype \"recharge expired\" "
         f"get a CSP gateway notice and a \"visit anyway\" line in the CSP app but none in the Technician App)",
   hints="Issue prefix: SERVICE (ids continue). Seeds used: restore, complaint, service task, swap, escalat, resolve, "
         "diagnos, ivr pin, no internet, ticket. Presenter servers: CSP gateway, UAF, customer backend, message "
         "orchestrator. Main path (TEMPLATE \"Main path\", SW-SV1): an unknown Kapture title is refused (shadow mode's "
         "code default is off); the Netbox swap entry is off by code default (`netbox_swap_enabled` false), so the "
         "swap is a branch, not the main path. Reader seams: shifting tasks are a shared hand-off (`shifting-flow`, no "
         "folder; core §8) — the drilldown rows are in the inventory, decide what the folder carries; the Netbox swap "
         "screens are this folder's (their only entry is the restore drilldown), and netbox-recovery links here. "
         "The customer app's support chat entry is chosen by remote config `supportChatAvailableScreens` "
         "(`SUPPORT_CHAT_AVAILABILITY`): trace it into chat-raised problems."),
 'netbox-recovery': dict(
   changed="the folder's provenance refs (2026-10-01) → the 2026-10-08 snapshot; per repo, old → new sha and the "
           f"changed files (tests and docs excluded) are in `{RUN}/inventory/netbox-changed-since-provenance.txt`",
   leads=f"the folder's own issues register and builder notes (it never passed testing; its older evidence files were "
         f"deleted on 2026-10-14, git history keeps them), the cross-folder leads for it in `{OLD}/leads/cross-folder-"
         f"checker.md`, and its entries in `{CTX}/_maintainer/OPEN-ITEMS.md`",
   hints="Issue prefix: NBREC (ids continue). Seeds used: pickup, netbox, nbrec, recovery, custody, mark lost, deposit "
         "refund, upi, carry fee, rescue, return request; a second pass added router and refund "
         f"(`{RUN}/inventory/candidates-netbox-recovery-pass2.md`). Presenter servers as for service. Main path "
         "(SW-NB1): with no offboarding cap set, a CSP's exit stays in offboarding. Reader seams: the Netbox swap is "
         "service-task-to-resolution's (link to it, don't redescribe); the customer's return screens (return method, "
         "pickup summary, UPI ID, where to submit) were found by following chat buttons and appear in two reader "
         "files: merge them; Wiom Hub has two live pickup-ticket screens on different backends (the newer one through "
         "the CSP gateway, the older one through the slot service): describe both. The grace period's configurable "
         "days and the hard-coded day-15 check are ISS-NBREC-260."),
}
slug = sys.argv[1]; c = CFG[slug]
body = open(f'{SKILL}/prompts/author.md').read().split('\n---\n', 1)[1]
mode = ("The folder exists but failed testing, or was built before the current skill. You are a fresh author. Code "
        f"has moved since it was built: {c['changed']}. Keep every state list unless code differs. Rebuild "
        "01-actions.md from the interface inventory in _maintainer/interfaces/, and re-check the whole folder against "
        "TEMPLATE.md and WRITING-RULES.md (wiring, strong claims, units, production configuration); fix what fails, in "
        f"place. The earlier run's leads and open items are in {c['leads']}: read them as leads, not facts.")
base = subprocess.run(['git', '-C', REPO, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
rep = {'{{FOLDER}}': f'{CTX}/04-workflow-context/{slug}', '{{SLUG}}': slug, '{{SLUG_UPPER}}': slug.upper(),
       '{{ONE_LINE_DESCRIPTION}}': DESC[slug], '{{MODE_LINE}}': mode, '{{EXTRA_SCOPE}}': '', '{{SKILL}}': SKILL,
       '{{CTX}}': CTX, '{{SRC}}': SRC, '{{SHAS}}': shas(), '{{BASE}}': base,
       '{{WORKFLOW_HINTS}}': c['hints'] + '\n' + COMMON}
t = re.sub(r'<!--.*?-->', '', body, flags=re.S)
for a, b in rep.items(): t = t.replace(a, b)
left = sorted(set(re.findall(r'\{\{\w+\}\}', t)))
assert not left, left
out = f'{RUN}/prompts/author-{slug}.md'
open(out, 'w').write(f'# Author prompt: {slug} (revise, 2026-10-14)\n\n' + t)
print(out)
