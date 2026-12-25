#!/usr/bin/env bash
# git_recent_summary.sh
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: bash git_recent_summary.sh [REPO_DIR] [COUNT]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
set -eu
repo="${1:-.}"
count="${2:-20}"
git -C "$repo" rev-parse --is-inside-work-tree >/dev/null
echo "Branch: $(git -C "$repo" branch --show-current)"
echo "Commits (total): $(git -C "$repo" rev-list --count HEAD)"
echo "Latest $count commit(s):"
git -C "$repo" log --oneline --decorate -n "$count"
echo "Working tree:"
git -C "$repo" status --short
