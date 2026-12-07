#!/usr/bin/env bash
# log.sh: write one gate-log line (s2dcheck.py logline) as one plain command, safe from zsh (R-2, R-26).
#
#   checks/log.sh <run>/MISSION_NOTEBOOK.md "<entry>" [--at HH:MM] [--dry-run]
#   S2D_NOTEBOOK=<run>/MISSION_NOTEBOOK.md checks/log.sh "<entry>"
#
# zsh does not word-split an unquoted variable, so `L="python3 … logline nb"; $L "…"` fails there and
# `set -- $p` in a loop leaves one word. Call this script by its path instead (it is one word), and build
# loops in bash (`bash -c '…'`) or with arrays. logline also takes the entry unquoted, as several words.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
if [[ $# -ge 1 && "$1" != *.md && -n "${S2D_NOTEBOOK:-}" ]]; then
  set -- "$S2D_NOTEBOOK" "$@"
fi
if [[ $# -lt 2 ]]; then
  echo 'usage: log.sh MISSION_NOTEBOOK.md "ENTRY" [--at HH:MM] [--dry-run]  (or set S2D_NOTEBOOK)' >&2
  exit 2
fi
exec python3 "$here/s2dcheck.py" logline "$@"
