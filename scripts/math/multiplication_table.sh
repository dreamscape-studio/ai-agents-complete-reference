#!/usr/bin/env bash
# multiplication_table.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash multiplication_table.sh [N]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Print a multiplication table up to N (default 10).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Print a multiplication table up to N (default 10)." "Usage: bash multiplication_table.sh [N]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
n="${1:-10}"
if [[ ! "$n" =~ ^[0-9]+$ ]] || (( n < 1 || n > 30 )); then
  printf 'error: N must be 1-30\n' >&2
  exit 1
fi
for (( i=1; i<=n; i++ )); do
  row=""
  for (( j=1; j<=n; j++ )); do
    printf -v cell '%4d' "$((i * j))"
    row+="$cell"
  done
  printf '%s\n' "$row"
done
