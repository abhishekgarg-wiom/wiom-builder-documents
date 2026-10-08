#!/usr/bin/env bash
# snapshot.sh — extract read-only copies of repos at their DEPLOYED refs, for a workflow-context run.
#
# Usage:  snapshot.sh [--fetch] <out-dir> <spec-file>
#   spec-file: one repo per line, `name|local-path|ref`, e.g.
#     csp-os-yaml|/Users/me/Claude/csp-os-yaml|origin/main
#     customer-app|~/Claude/CustomerApp-KOTLIN|6905e1155
#   ref must be a remote branch (origin/<branch>) or a commit sha. HEAD and local branches are refused:
#   they are a developer's tree, not what is deployed. Blank lines and lines starting with # are ignored.
#   Use absolute paths (a leading ~ is expanded).
#
# --fetch: run `git fetch origin <branch>` first for origin/ refs. Without it the script uses the
#   remote-tracking ref as it stands, so the sha you scouted is the sha you get. Fetch never touches a
#   working tree, but it moves origin/<branch>; pin a sha in the spec if you need the scouted commit.
#
# For each repo it runs `git archive <sha>` into <out-dir>/<name>/. It NEVER checks out, stashes, resets or
# merges, so a developer's working tree is untouched.
#
# Output: one line per repo, `name sha ref files=N`, or a FAIL line. Exit 1 if any repo failed.
# Record the shas in the author's prompt and in the folder's _maintainer/provenance.md.
set -uo pipefail
fetch=0
if [ "${1:-}" = "--fetch" ]; then fetch=1; shift; fi
out="${1:?out-dir required}"; spec="${2:?spec-file required}"
mkdir -p "$out"
status=0
fail() { echo "FAIL $1"; status=1; }
while IFS='|' read -r name path ref || [ -n "${name:-}" ]; do
  name="$(echo "${name:-}" | xargs)"; path="$(echo "${path:-}" | xargs)"; ref="$(echo "${ref:-}" | xargs)"
  case "$name" in ''|\#*) continue ;; esac
  path="${path/#\~/$HOME}"
  if [ -z "$path" ] || [ -z "$ref" ]; then fail "$name (line needs name|path|ref)"; continue; fi
  top=$(git -C "$path" rev-parse --show-toplevel 2>/dev/null) || { fail "$name (not a git repo: $path)"; continue; }
  if [ "$(cd "$path" && pwd -P)" != "$(cd "$top" && pwd -P)" ]; then
    fail "$name ($path is inside a repo, not its top level: $top)"; continue
  fi
  case "$ref" in
    origin/*) if [ $fetch = 1 ]; then
                git -C "$path" fetch -q origin "${ref#origin/}" || { fail "$name (fetch of $ref failed)"; continue; }
              fi ;;
    *) if ! [[ "$ref" =~ ^[0-9a-f]{7,40}$ ]]; then fail "$name (ref $ref is not origin/<branch> or a sha)"; continue; fi ;;
  esac
  sha=$(git -C "$path" rev-parse --verify --quiet "$ref^{commit}") || { fail "$name (unknown ref $ref)"; continue; }
  rm -rf "${out:?}/$name" && mkdir -p "$out/$name"
  if ! git -C "$path" archive "$sha" | tar -x -C "$out/$name"; then fail "$name (archive failed)"; continue; fi
  n=$(find "$out/$name" -type f | wc -l | tr -d ' ')
  if [ "$n" -eq 0 ]; then fail "$name (archive is empty)"; continue; fi
  echo "$name ${sha:0:9} $ref files=$n"
done < "$spec"
exit $status
