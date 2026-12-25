#!/usr/bin/env bash
# script_shebang_checker.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash script_shebang_checker.sh FILE...
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Check that each given file starts with a shebang line.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Check that each given file starts with a shebang line." "Usage: bash script_shebang_checker.sh FILE..." "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
if (( $# == 0 )); then
  printf 'error: give at least one file\n' >&2
  exit 1
fi
for file in "$@"; do
  first=""
  IFS= read -r first < "$file" || true
  case "$first" in
    '#!'*) printf 'OK      %s  %s\n' "$file" "$first" ;;
    *)     printf 'MISSING %s\n' "$file" ;;
  esac
done
