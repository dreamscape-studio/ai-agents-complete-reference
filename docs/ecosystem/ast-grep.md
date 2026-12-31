# ast-grep structural code search — ecosystem reference

Checked 2026-12-31. Licence/source verification: GitHub API licence detection (MIT), 17,289 stars at check time; isolated trial run 2026-12-26 (see below).
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A CLI for structural code search, linting and rewriting based on syntax trees rather than text: patterns like `print($X)` match code shapes across many languages, which plain grep cannot do reliably.

- Category: Dev tools
- Source: https://github.com/ast-grep/ast-grep
- Licence: MIT

## Why it matters for agent builders

- Search, lint with YAML rules, and rewrite with pattern replacement.
- Tree-sitter based parsing; fast enough for whole-repository scans.
- Useful for agents: precise, low-noise code location instead of fuzzy text matches.

## Limits and honest caveats

Patterns are language-specific and a rewrite rule needs tests like any code change. Trial (2026-12-26, isolated /tmp venv, ast-grep-cli 0.51.4): pattern `print($X)` on a sample Python file matched exactly the print call, exit code 0. Wired into this repo as `scripts/dev/ast_grep_structural_search.py`, a thin wrapper that fails clearly when ast-grep is not installed.

## Attribution

Facts above summarise the official source at https://github.com/ast-grep/ast-grep (MIT).
This page is original text under this repository's MIT licence.
