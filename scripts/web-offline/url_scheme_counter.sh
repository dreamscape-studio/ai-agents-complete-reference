#!/usr/bin/env bash
# url_scheme_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash url_scheme_counter.sh [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count URL schemes in a list file (or stdin). Offline, list only.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count URL schemes in a list file (or stdin). Offline, list only." "Usage: bash url_scheme_counter.sh [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
input="${1:-/dev/stdin}"
https=0; http=0; ftp=0; other=0
while IFS= read -r line || [[ -n "$line" ]]; do
  case "$line" in
    https://*) https=$((https + 1)) ;;
    http://*)  http=$((http + 1)) ;;
    ftp://*)   ftp=$((ftp + 1)) ;;
    '') ;;
    *) other=$((other + 1)) ;;
  esac
done < "$input"
printf 'https: %d\nhttp: %d\nftp: %d\nother: %d\n' "$https" "$http" "$ftp" "$other"
