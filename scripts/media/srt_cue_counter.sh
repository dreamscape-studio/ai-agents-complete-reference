#!/usr/bin/env bash
# srt_cue_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash srt_cue_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count subtitle cues (timing lines) in an SRT file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count subtitle cues (timing lines) in an SRT file (or stdin)." "Usage: bash srt_cue_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
cues=0
while IFS= read -r line || [[ -n "$line" ]]; do
  case "$line" in
    *'-->'*) cues=$((cues + 1)) ;;
  esac
done < "$input"
printf 'cues: %d\n' "$cues"
