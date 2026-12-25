---
name: offline-first-design
description: "Use when: App must work without connectivity and sync later."
license: MIT
---

# Offline First Design

## When to use

App must work without connectivity and sync later.

## Inputs

Data model; conflict likelihood; storage limits.

## Steps

1. Store locally first; queue mutations for sync
2. Define conflict resolution per entity type
3. Show sync state honestly per item/globally
4. Cap local storage; evict media before records
5. Test airplane-mode flows end to end

## Output

Offline architecture with conflict rules.

## Quality checks

- Offline flows tested
- conflicts resolved by rule
- storage bounded

## Limits

Last-write-wins silently destroys concurrent edits.
