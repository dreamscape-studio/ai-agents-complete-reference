#!/usr/bin/env bash
# line_length_buckets.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash line_length_buckets.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Histogram of line lengths in a file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Histogram of line lengths in a file (or stdin)." "Usage: bash line_length_buckets.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
b0=0; b1=0; b2=0; b3=0; b4=0
while IFS= read -r line || [[ -n "$line" ]]; do
  n=${#line}
  if (( n == 0 )); then b0=$((b0 + 1));
  elif (( n <= 40 )); then b1=$((b1 + 1));
  elif (( n <= 80 )); then b2=$((b2 + 1));
  elif (( n <= 120 )); then b3=$((b3 + 1));
  else b4=$((b4 + 1)); fi
done < "$input"
printf '0 chars: %d\n1-40: %d\n41-80: %d\n81-120: %d\nover 120: %d\n' "$b0" "$b1" "$b2" "$b3" "$b4"
