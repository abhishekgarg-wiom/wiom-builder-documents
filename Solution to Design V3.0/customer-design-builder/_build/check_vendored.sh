#!/bin/sh
# check_vendored.sh [path to the CSP builder folder]
# Compares every vendored file against its CSP source (manifest: _build/VENDORED.md).
# Default source: the sibling CSP builder in the same V2.0 folder (../../csp-design-builder from here),
# so the check needs nothing outside "Wiom Unified Design Builder (C+I) V2.0".
# Exit 0 = byte-identical (except the KNOWN pair below); exit 1 = drift (re-vendor before declaring merge-ready).
# NOTE: 00-shared/rulebook/org-context/ is a folder snapshot, not a vendored file set — see its SNAPSHOT.md.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
CSP="${1:-$HERE/../csp-design-builder}"
[ -d "$CSP" ] || { echo "CSP builder not found: $CSP"; exit 2; }
fail=0
check() {
  if cmp -s "$HERE/$1" "$CSP/$2"; then printf 'OK    %s\n' "$1"
  else printf 'DRIFT %s  (CSP: %s)\n' "$1" "$2"; fail=1; fi
}
# Known accepted drift (VENDORED.md item 4): the CSP copy carries the two-concept change in-file;
# this builder reads its vendored copy through the two-concepts.md overlay until the overlay folds back.
known() {
  if cmp -s "$HERE/$1" "$CSP/$2"; then printf 'OK    %s  (KNOWN item 4 closed: remove from known list)\n' "$1"
  else printf 'KNOWN %s  (two-concept change; overlay governs, VENDORED.md item 4)\n' "$1"; fi
}
PD="01-conceptual-design-agent/skills/problem-diagnosis"
known "$PD/SKILL.md"                                        "$PD/SKILL.md"
check "$PD/question-bank.md"                                "$PD/question-bank.md"
check "$PD/diagnosis-format.md"                             "$PD/diagnosis-format.md"
known "$PD/concept-format.md"                               "$PD/concept-format.md"
check "$PD/CHANGELOG.md"                                    "$PD/CHANGELOG.md"
check "$PD/bankcheck.py"                                    "$PD/bankcheck.py"
check "$PD/source/Wiom-Problem-Diagnosis-Template-v1606.md" "$PD/source/Wiom-Problem-Diagnosis-Template-v1606.md"
check "01-conceptual-design-agent/skills/customer-persona-brief/references/customer-personas.md" "00-shared/rulebook/wiom-context/personas/customer-personas.md"
check "02-implementation-design-agent/skills/wiom-motion/SKILL.md"       "02-implementation-design-agent/skills/wiom-motion/SKILL.md"
check "00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md" "00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md"
check "00-shared/skills/wiom-customer-ux/glossary.md"                   "00-shared/skills/wiom-design-ux/glossary.md"
check "00-shared/skills/wiom-customer-ux/design-rules.md"               "00-shared/skills/wiom-design-ux/design-rules.md"
check "00-shared/skills/wiom-customer-ux/writing-playbook.md"           "00-shared/skills/wiom-design-ux/writing-playbook.md"
exit $fail
