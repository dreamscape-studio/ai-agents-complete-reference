---
name: database-storage-engine-lsm
description: "Use when: Building LSM-tree storage engine prototype."
license: MIT
---

# Database Storage Engine LSM

Category: systems

## When to use

Building LSM-tree storage engine prototype. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Workload read/write ratio
- Value sizes

## Steps

1. Memtable skiplist with WAL for durability.
2. Flush to SSTables with bloom filters per file.
3. Compaction strategy leveled vs tiered tradeoff analysis.
4. Block cache for hot SSTable blocks.
5. Crash recovery replay WAL to last synced sequence.
6. Benchmark with db_bench style workloads.

## Outputs

- LSM engine with compaction and recovery.

## Limits and pitfalls

- Write amplification surprises; measure bytes written per op.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
