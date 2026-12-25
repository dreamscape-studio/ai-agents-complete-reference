#!/usr/bin/env bash
# minutes_to_hhmm.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash minutes_to_hhmm.sh MINUTES
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Convert a minute count to H:MM format.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Convert a minute count to H:MM format." "Usage: bash minutes_to_hhmm.sh MINUTES" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
minutes="${1:-0}"
if [[ ! "$minutes" =~ ^[0-9]+$ ]]; then
  printf 'error: MINUTES must be a non-negative integer\n' >&2
  exit 1
fi
printf '%d:%02d\n' "$((minutes / 60))" "$((minutes % 60))"
