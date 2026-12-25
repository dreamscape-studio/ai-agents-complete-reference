---
name: sqlite-wal-embedded-tuning
description: "Use when: Embedded SQLite corrupts or locks under concurrency."
license: MIT
---

# SQLite Wal Embedded Tuning

Category: databases

## When to use

Embedded SQLite corrupts or locks under concurrency. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Access pattern
- Journal mode
- Sync settings

## Steps

1. Enable WAL mode for concurrent readers with one writer.
2. Set synchronous NORMAL with WAL for balanced durability.
3. Busy_timeout to absorb writer contention gracefully.
4. Checkpoint WAL periodically to bound file growth.
5. Use transactions batching writes for throughput.
6. Backup via VACUUM INTO or online backup API, not file copy.

## Outputs

- Tuned embedded SQLite with safe backups.

## Limits and pitfalls

- WAL files need checkpointing before copying database alone.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
