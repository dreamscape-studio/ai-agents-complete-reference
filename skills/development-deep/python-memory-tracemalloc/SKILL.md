---
name: python-memory-tracemalloc
description: "Use when: Python process memory grows until the OOM killer strikes."
license: MIT
---

# Python Memory Tracemalloc

Category: languages

## When to use

Python process memory grows until the OOM killer strikes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Reproduction workload
- Container memory limit
- Heap snapshots

## Steps

1. Enable tracemalloc and snapshot before and after the workload.
2. Compare snapshots grouped by filename to find allocating lines.
3. Check caches without maxsize and global lists that only append.
4. Use objgraph to find reference cycles keeping objects alive.
5. Verify file handles and DB cursors close via context managers.
6. Set resource limits in staging to reproduce failure safely.

## Outputs

- Leak source identified with snapshot diff evidence.

## Limits and pitfalls

- tracemalloc adds overhead; enable it in staging, sample in production.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
