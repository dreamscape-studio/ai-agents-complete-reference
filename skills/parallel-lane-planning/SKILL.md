---
name: parallel-lane-planning
description: Split a large project into parallel implementation lanes with single owners, exclusive file paths, independent reviewers, and one integration gate. Use for multi-agent or multi-person builds.
license: MIT
---

# Parallel Lane Planning

## When to use
A project is too large for one worker and parts can proceed independently.

## Steps
1. **Define lanes by deliverable,** not by person: each lane owns exclusive paths/files and one clear output.
2. **One owner per lane, one reviewer who is not the owner.** The reviewer runs tests or inspects output personally.
3. **Delivery standard:** source + tests + README with exact commands/results + explicit NOT TESTED list. Documentary-only delivery is returned.
4. **One integration authority.** Only the integrator merges into the main tree, after reviewer acceptance and an integration gate (tests in-tree).
5. **Next slice immediately.** When a lane finishes, assign its next larger slice; nobody idles, nobody invents indexing busywork.
6. **Teach while reviewing.** Each numbered defect states problem, why it matters, correct pattern; then recheck.
7. **Watch the bottleneck.** Writing parallelizes; merging, reviewing, and real-device testing do not. Add integrators before adding writers.

## Anti-patterns
- Registration/index/review-of-index chains that consume the team without product progress.
- Two lanes editing the same files.
- Marking work done before merge + tests.
- Deadlines instead of a continuous queue.
