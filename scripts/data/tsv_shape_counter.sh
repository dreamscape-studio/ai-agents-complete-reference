#!/usr/bin/env bash
# tsv_shape_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash tsv_shape_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count rows and first-row columns of a TSV file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count rows and first-row columns of a TSV file (or stdin)." "Usage: bash tsv_shape_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
rows=0; cols=0
while IFS= read -r line || [[ -n "$line" ]]; do
  rows=$((rows + 1))
  if (( rows == 1 )); then
    IFS=$'\t' read -ra fields <<< "$line"
    cols=${#fields[@]}
  fi
done < "$input"
printf 'rows: %d\ncolumns_first_row: %d\n' "$rows" "$cols"
