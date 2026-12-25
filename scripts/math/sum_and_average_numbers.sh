#!/usr/bin/env bash
# sum_and_average_numbers.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash sum_and_average_numbers.sh NUM...
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Sum and average of integer arguments.
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Sum and average of integer arguments." "Usage: bash sum_and_average_numbers.sh NUM..." "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
if (( $# == 0 )); then
  printf 'error: give at least one integer\n' >&2
  exit 1
fi
sum=0
for value in "$@"; do
  if [[ ! "$value" =~ ^-?[0-9]+$ ]]; then
    printf 'error: not an integer: %s\n' "$value" >&2
    exit 1
  fi
  sum=$((sum + value))
done
avg_x100=$((sum * 100 / $#))
sign=""
if (( avg_x100 < 0 )); then
  sign="-"
  avg_x100=$((-avg_x100))
fi
printf 'count: %d\nsum: %d\naverage: %s%d.%02d\n' "$#" "$sum" "$sign" \
  "$((avg_x100 / 100))" "$((avg_x100 % 100))"
