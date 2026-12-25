#!/usr/bin/env bash
# first_word_each_line.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash first_word_each_line.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Print the first word of each line of a file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Print the first word of each line of a file (or stdin)." "Usage: bash first_word_each_line.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
while IFS= read -r line || [[ -n "$line" ]]; do
  read -ra words <<< "$line"
  printf '%s\n' "${words[0]:-}"
done < "$input"
