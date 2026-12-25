---
name: spark-job-optimization
description: "Use when: Spark jobs spill, skew or run for hours."
license: MIT
---

# Spark Job Optimization

Category: databases

## When to use

Spark jobs spill, skew or run for hours. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data size
- Join types
- Cluster config
- Spark ui

## Steps

1. Inspect Spark UI stages for skew and shuffle read/write.
2. Broadcast small dimension tables under threshold.
3. Repartition by join key; salt skewed keys.
4. Cache reused DataFrames with storage level chosen deliberately.
5. Use columnar formats Parquet with predicate pushdown.
6. Tune executor memory overhead for Python UDFs; prefer native functions.

## Outputs

- Optimised Spark job with stage evidence.

## Limits and pitfalls

- Adding executors cannot fix a single skewed partition.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
