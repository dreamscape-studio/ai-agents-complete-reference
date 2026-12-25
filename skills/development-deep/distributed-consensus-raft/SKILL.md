---
name: distributed-consensus-raft
description: "Use when: Replicated state machine needs Raft implementation care."
license: MIT
---

# Distributed Consensus Raft

Category: systems

## When to use

Replicated state machine needs Raft implementation care. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Node count
- Failure model
- Log storage

## Steps

1. Implement leader election with randomised timeouts.
2. Persist currentTerm and votedFor before responding RPCs.
3. Log replication with consistency check and conflict truncation.
4. Snapshot compaction for unbounded log growth.
5. Test with network partitions and node crash injection.
6. Use joint consensus for membership changes.

## Outputs

- Raft cluster surviving minority failures.

## Limits and pitfalls

- Raft correctness subtle; prefer proven libraries in production.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
