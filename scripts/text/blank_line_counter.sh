#!/usr/bin/env bash
# blank_line_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash blank_line_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count blank and non-blank lines in a file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count blank and non-blank lines in a file (or stdin)." "Usage: bash blank_line_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
blank=0; filled=0
while IFS= read -r line || [[ -n "$line" ]]; do
  if [[ "$line" =~ ^[[:space:]]*$ ]]; then
    blank=$((blank + 1))
  else
    filled=$((filled + 1))
  fi
done < "$input"
printf 'blank: %d\nnon_blank: %d\ntotal: %d\n' "$blank" "$filled" "$((blank + filled))"
