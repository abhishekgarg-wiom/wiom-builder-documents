#!/usr/bin/env bash
# Verify (default) or re-sync (--sync) the two copied parts of the Wiom Unified Design Builder (C+I) V2.0
# folder against their sources. Run from anywhere inside a wiom-builder-documents clone.
#
#   ./sync-builders.sh                 verify: exit 0 if both copies are byte-identical
#   ./sync-builders.sh --sync          copy the sources in again, then verify
#
# Copied parts and their sources:
#   customer-design-builder/   <- rukmumvatsalya/wiom-customer-design-builder @ CUSTOMER_REF:
#                                 "Wiom Customer Design Builder V1.0 (C+I)/"
#   00-router/skills/wiom-problem-diagnosis/
#                              <- wiom-builder-documents:
#                                 skills/product/wiom-agents/wiom-problem-diagnosis/wiom-problem-diagnosis/
#
# csp-design-builder/ is NOT a copy: it is the CSP builder's home, edited here directly.
#
# CUSTOMER_REPO may point at a local clone (default ~/wiom-customer-design-builder);
# CUSTOMER_REF defaults to origin/main there. After --sync, rebuild the packages
# (python3 00-router/split-packages.py --build) and update MANIFEST.md's
# "Sources" table with the new commits and add a CHANGELOG.md line.
set -euo pipefail

HERE="$(cd "$(dirname "$0")/.." && pwd)"
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"
CUSTOMER_REPO="${CUSTOMER_REPO:-$HOME/wiom-customer-design-builder}"
CUSTOMER_REF="${CUSTOMER_REF:-origin/main}"

DIAG_SRC="$REPO/skills/product/wiom-agents/wiom-problem-diagnosis/wiom-problem-diagnosis"
CUST_DIR="Wiom Customer Design Builder V1.0 (C+I)"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git -C "$CUSTOMER_REPO" fetch -q origin || echo "warn: could not fetch $CUSTOMER_REPO; using local refs" >&2
git -C "$CUSTOMER_REPO" archive "$CUSTOMER_REF" "$CUST_DIR" | tar -x -C "$tmp"
CUST_SRC="$tmp/$CUST_DIR"

if [[ "${1:-}" == "--sync" ]]; then
  rm -rf "$HERE/customer-design-builder" "$HERE/00-router/skills/wiom-problem-diagnosis"
  cp -Rp "$CUST_SRC" "$HERE/customer-design-builder"
  cp -Rp "$DIAG_SRC" "$HERE/00-router/skills/wiom-problem-diagnosis"
  echo "synced: customer @ $(git -C "$CUSTOMER_REPO" rev-parse --short "$CUSTOMER_REF"), diagnosis @ $(git -C "$REPO" rev-parse --short HEAD)"
fi

fail=0
check() {
  if diff -rq -x .DS_Store "$1" "$2" >/dev/null; then echo "ok    $3"; else echo "DRIFT $3"; diff -rq -x .DS_Store "$1" "$2" | head -20; fail=1; fi
}
check "$CUST_SRC" "$HERE/customer-design-builder"                  "customer-design-builder ($CUSTOMER_REF)"
check "$DIAG_SRC" "$HERE/00-router/skills/wiom-problem-diagnosis"  "00-router/skills/wiom-problem-diagnosis"
exit $fail
