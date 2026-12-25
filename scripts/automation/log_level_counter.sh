#!/usr/bin/env bash
# log_level_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash log_level_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count ERROR/WARN/INFO lines in a log file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count ERROR/WARN/INFO lines in a log file (or stdin)." "Usage: bash log_level_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
errors=0; warnings=0; infos=0; other=0
while IFS= read -r line || [[ -n "$line" ]]; do
  case "$line" in
    *ERROR*|*CRITICAL*|*FATAL*) errors=$((errors + 1)) ;;
    *WARN*) warnings=$((warnings + 1)) ;;
    *INFO*) infos=$((infos + 1)) ;;
    *) other=$((other + 1)) ;;
  esac
done < "$input"
printf 'errors: %d\nwarnings: %d\ninfo: %d\nother: %d\n' "$errors" "$warnings" "$infos" "$other"
