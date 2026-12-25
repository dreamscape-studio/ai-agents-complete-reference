#!/usr/bin/env bash
# countdown_sequence.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash countdown_sequence.sh N
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Print a countdown sequence from N to 1 (prints only, does not wait).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Print a countdown sequence from N to 1 (prints only, does not wait)." "Usage: bash countdown_sequence.sh N" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
n="${1:-10}"
if [[ ! "$n" =~ ^[0-9]+$ ]]; then
  printf 'error: N must be a non-negative integer\n' >&2
  exit 1
fi
for (( i=n; i>=1; i-- )); do
  printf '%d\n' "$i"
done
