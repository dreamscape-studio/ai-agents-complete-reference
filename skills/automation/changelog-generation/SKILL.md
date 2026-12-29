---
name: changelog-generation
description: "Use when maintaining a structured changelog from version history automatically."
license: MIT
---

# Changelog Generation

## When to use

Project history is scattered across commits and tags.

## Inputs

- Repository or release list
- Changelog format
- Versioning scheme
- Audience

## Steps

1. Adopt a consistent format with dated version sections
2. Generate entries from labelled changes, then edit for clarity
3. Keep unreleased section for upcoming work
4. Link versions to releases or tags
5. Never rewrite published history silently

## Output

A maintained changelog generated from labelled changes.

## Quality checks

- Every version has a dated section
- Entries edited for clarity
- History corrections are transparent

## Limits

- Generated changelogs still need human editing for meaning
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
