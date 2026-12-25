---
name: game-save-system-versioning
description: "Use when: Game saves must survive updates without corruption."
license: MIT
---

# Game Save System Versioning

Category: game

## When to use

Game saves must survive updates without corruption. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Save format
- Version history
- Platforms

## Steps

1. Version save schema and migrate stepwise on load.
2. Write atomically: temp file then rename over save.
3. Checksum saves to detect corruption and keep backup slot.
4. Separate settings, progress and cloud sync metadata.
5. Test loading saves from every shipped version.
6. Handle cloud conflict with timestamps and user choice.

## Outputs

- Versioned saves migrating across releases.

## Limits and pitfalls

- Serialising engine objects directly couples saves to code layout.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
