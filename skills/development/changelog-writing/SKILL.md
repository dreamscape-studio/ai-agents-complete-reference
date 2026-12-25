---
name: changelog-writing
description: "Use when: Release changes are opaque to users and support."
license: MIT
---

# Changelog Writing

## When to use

Release changes are opaque to users and support.

## Inputs

Merged changes; versioning scheme; audience.

## Steps

1. Group by Added/Changed/Fixed/Removed/Deprecated
2. Write user impact, not commit subjects
3. Call out breaking changes with migration steps
4. Link issues/PRs for depth
5. Keep unreleased section updated per merge

## Output

User-facing changelog per release.

## Quality checks

- Breaking changes flagged
- impact language
- unreleased maintained

## Limits

Auto-generated commit lists are not changelogs.
