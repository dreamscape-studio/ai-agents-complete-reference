---
name: release-notes-automation
description: "Use when generating release notes from merged changes, tickets, and commits."
license: MIT
---

# Release Notes Automation

## When to use

Users learn about changes late or not at all.

## Inputs

- Change sources
- Audience (users, admins, developers)
- Release cadence
- Tone guidelines

## Steps

1. Collect changes from tickets or pull requests with labels
2. Group into new, improved, fixed, and breaking
3. Rewrite technical titles into user benefits
4. Flag breaking changes with migration steps
5. Publish with version, date, and support links

## Output

Release notes grouped by impact with migration steps.

## Quality checks

- Breaking changes impossible to miss
- Notes written for users, not committers
- Version and date on every release

## Limits

- Do not announce features that are not actually released
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
