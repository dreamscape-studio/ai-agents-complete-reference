#!/usr/bin/env bash
# directory_entry_counter.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash directory_entry_counter.sh [DIR]
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Count files, directories and symlinks directly inside a directory.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Count files, directories and symlinks directly inside a directory." "Usage: bash directory_entry_counter.sh [DIR]" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
dir="${1:-.}"
if [[ ! -d "$dir" ]]; then
  printf 'error: not a directory: %s\n' "$dir" >&2
  exit 1
fi
shopt -s nullglob
files=0; dirs=0; links=0; other=0
for entry in "$dir"/* "$dir"/.[!.]*; do
  if [[ -L "$entry" ]]; then links=$((links + 1));
  elif [[ -d "$entry" ]]; then dirs=$((dirs + 1));
  elif [[ -f "$entry" ]]; then files=$((files + 1));
  else other=$((other + 1)); fi
done
printf 'files: %d\ndirectories: %d\nsymlinks: %d\nother: %d\n' "$files" "$dirs" "$links" "$other"
