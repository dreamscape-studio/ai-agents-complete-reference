#!/usr/bin/env bash
# markdown_heading_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash markdown_heading_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count Markdown headings by level in a file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count Markdown headings by level in a file (or stdin)." "Usage: bash markdown_heading_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
h1=0; h2=0; h3=0; deeper=0
while IFS= read -r line || [[ -n "$line" ]]; do
  case "$line" in
    '####'*|'#####'*|'######'*) deeper=$((deeper + 1)) ;;
    '### '*) h3=$((h3 + 1)) ;;
    '## '*)  h2=$((h2 + 1)) ;;
    '# '*)   h1=$((h1 + 1)) ;;
  esac
done < "$input"
printf 'h1: %d\nh2: %d\nh3: %d\nh4-h6: %d\n' "$h1" "$h2" "$h3" "$deeper"
