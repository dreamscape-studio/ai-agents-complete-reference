#!/usr/bin/env bash
# checklist_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash checklist_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count open and done items in a Markdown checklist file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count open and done items in a Markdown checklist file (or stdin)." "Usage: bash checklist_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
open_items=0; done_items=0
while IFS= read -r line || [[ -n "$line" ]]; do
  case "$line" in
    *'- [ ]'*) open_items=$((open_items + 1)) ;;
    *'- [x]'*|*'- [X]'*) done_items=$((done_items + 1)) ;;
  esac
done < "$input"
printf 'open: %d\ndone: %d\ntotal: %d\n' "$open_items" "$done_items" "$((open_items + done_items))"
