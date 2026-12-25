---
name: python-cprofile-optimization
description: "Use when: Python service is slow and guesses about hot spots keep failing."
license: MIT
---

# Python Cprofile Optimization

Category: languages

## When to use

Python service is slow and guesses about hot spots keep failing. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Workload script
- Production-like data volume
- Latency target

## Steps

1. Profile with cProfile and sort by cumulative time, not call count.
2. Use py-spy top on the live process to confirm without code changes.
3. Check for accidental O(n squared) loops and repeated attribute lookups.
4. Cache with functools.lru_cache only on pure functions with hashable args.
5. Move CPU-bound work to multiprocessing or a Rust extension via PyO3.
6. Re-profile after each change and keep a benchmark with pytest-benchmark.

## Outputs

- Before/after profile showing the hot function and measured gain.

## Limits and pitfalls

- Micro-optimising cold code wastes time; profile under realistic load.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
