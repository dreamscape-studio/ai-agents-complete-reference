#!/usr/bin/env bash
# html_tag_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash html_tag_counter.sh TAG [FILE]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count opening tags of one kind in a saved HTML file (or stdin).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count opening tags of one kind in a saved HTML file (or stdin)." "Usage: bash html_tag_counter.sh TAG [FILE]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
tag="${1:-}"
if [[ -z "$tag" ]]; then
  printf 'error: give a tag name, e.g. div\n' >&2
  exit 1
fi
input="${2:-/dev/stdin}"
count=0
while IFS= read -r line || [[ -n "$line" ]]; do
  rest="$line"
  while [[ "$rest" == *"<$tag"* ]]; do
    count=$((count + 1))
    rest="${rest#*"<$tag"}"
  done
done < "$input"
printf '<%s> opening tags: %d\n' "$tag" "$count"
