#!/usr/bin/env bash
# hex_color_validator.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash hex_color_validator.sh COLOR
# Safety: shell builtins only; no network, no deletion, no external commands,
#         no secrets; prints to stdout only and writes no files.
# Description: Validate a hex colour such as #abc or #a1b2c3 (exit 1 when invalid).
set -eu
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" ]]; then
  printf '%s\n' "Validate a hex colour such as #abc or #a1b2c3 (exit 1 when invalid)." "Usage: bash hex_color_validator.sh COLOR" "Safety: builtins only, stdout only, writes no files."
  exit 0
fi
color="${1:-}"
if [[ "$color" =~ ^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$ ]]; then
  printf 'valid: %s\n' "$color"
else
  printf 'invalid: %s\n' "$color"
  exit 1
fi
