---
name: react-native-offline-sync
description: "Use when: React Native app must work offline and sync later."
license: MIT
---

# React Native Offline Sync

Category: mobile

## When to use

React Native app must work offline and sync later. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data model
- Conflict policy
- Backend api

## Steps

1. Store locally in SQLite via WatermelonDB or op-sqlite.
2. Queue mutations with client-generated UUIDs and timestamps.
3. Sync pull-then-push with lastPulledAt watermark.
4. Resolve conflicts per-field or server-wins documented policy.
5. Show sync state UI: pending, syncing, conflict.
6. Test airplane mode toggling mid-sync.

## Outputs

- Offline-first sync with conflict policy.

## Limits and pitfalls

- Clock skew makes timestamp conflict resolution unreliable.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
