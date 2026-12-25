---
name: chaos-engineering-experiments
description: "Use when: Resilience claims untested until real outages."
license: MIT
---

# Chaos Engineering Experiments

Category: testing

## When to use

Resilience claims untested until real outages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Steady-state metrics
- Blast radius
- Rollback

## Steps

1. Define steady state and hypothesis before injecting faults.
2. Start small: kill one pod, add latency to one dependency.
3. Use Litmus or Chaos Mesh with scheduled game days.
4. Automate rollback when SLO burn exceeds threshold.
5. Communicate experiments to on-call and stakeholders.
6. Record findings as reliability backlog items.

## Outputs

- Chaos experiments with measured blast radius.

## Limits and pitfalls

- Chaos without observability is just causing outages.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
