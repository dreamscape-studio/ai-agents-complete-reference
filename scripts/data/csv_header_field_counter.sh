#!/usr/bin/env bash
# csv_header_field_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash csv_header_field_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count and list fields in a simple CSV header (no quoted commas).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count and list fields in a simple CSV header (no quoted commas)." "Usage: bash csv_header_field_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
IFS= read -r header < "$input" || true
IFS=',' read -ra fields <<< "$header"
printf 'fields: %d\n' "${#fields[@]}"
for field in "${fields[@]}"; do
  printf '%s\n' "$field"
done
