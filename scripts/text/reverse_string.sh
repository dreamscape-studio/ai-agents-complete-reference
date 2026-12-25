#!/usr/bin/env bash
# reverse_string.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash reverse_string.sh TEXT
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Reverse the characters of a string argument.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Reverse the characters of a string argument." "Usage: bash reverse_string.sh TEXT" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
text="${1:-}"
out=""
for (( i=${#text}-1; i>=0; i-- )); do
  out+="${text:i:1}"
done
printf '%s\n' "$out"
