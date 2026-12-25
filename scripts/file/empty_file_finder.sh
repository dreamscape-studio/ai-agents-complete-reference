#!/usr/bin/env bash
# empty_file_finder.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash empty_file_finder.sh [DIR]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: List empty regular files under a directory, recursively. Report only.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "List empty regular files under a directory, recursively. Report only." "Usage: bash empty_file_finder.sh [DIR]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
dir="${1:-.}"
if [[ ! -d "$dir" ]]; then
  printf 'error: not a directory: %s\n' "$dir" >&2
  exit 1
fi
shopt -s nullglob globstar dotglob
found=0
for entry in "$dir"/**/*; do
  if [[ -f "$entry" && ! -L "$entry" && ! -s "$entry" ]]; then
    printf '%s\n' "$entry"
    found=$((found + 1))
  fi
done
printf 'empty_files: %d\n' "$found"
