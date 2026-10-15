#!/bin/sh
# check_vendored.sh <path to CSP "Wiom Design Builder V.0" folder>
# Compares every vendored file against its CSP source (manifest: _build/VENDORED.md).
# Exit 0 = byte-identical; exit 1 = drift (re-vendor from CSP main before declaring merge-ready).
# NOTE: 00-shared/rulebook/org-context/ is a folder snapshot, not a vendored file set — see its SNAPSHOT.md.
set -u
CSP="${1:?usage: check_vendored.sh <path to CSP 'Wiom Design Builder V.0' folder>}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
fail=0
check() {
  if cmp -s "$HERE/$1" "$CSP/$2"; then printf 'OK    %s\n' "$1"
  else printf 'DRIFT %s  (CSP: %s)\n' "$1" "$2"; fail=1; fi
}
PD="01-conceptual-design-agent/skills/problem-diagnosis"
check "$PD/SKILL.md"                                        "skills/problem-diagnosis/SKILL.md"
check "$PD/question-bank.md"                                "skills/problem-diagnosis/question-bank.md"
check "$PD/diagnosis-format.md"                             "skills/problem-diagnosis/diagnosis-format.md"
check "$PD/concept-format.md"                               "skills/problem-diagnosis/concept-format.md"
check "$PD/CHANGELOG.md"                                    "skills/problem-diagnosis/CHANGELOG.md"
check "$PD/bankcheck.py"                                    "skills/problem-diagnosis/bankcheck.py"
check "$PD/source/Wiom-Problem-Diagnosis-Template-v1606.md" "skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md"
check "01-conceptual-design-agent/skills/customer-persona-brief/references/customer-personas.md" "skills/persona-brief/references/customer-personas.md"
check "02-implementation-design-agent/skills/wiom-motion/SKILL.md"       "skills/wiom-motion/SKILL.md"
check "00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md" "skills/wiom-design-ux/customer-adoption-doctrine.md"
check "00-shared/skills/wiom-customer-ux/glossary.md"                   "skills/wiom-design-ux/glossary.md"
check "00-shared/skills/wiom-customer-ux/design-rules.md"               "skills/wiom-design-ux/design-rules.md"
check "00-shared/skills/wiom-customer-ux/writing-playbook.md"           "skills/wiom-design-ux/writing-playbook.md"
exit $fail
