---
name: queue-worker-scaling
description: "Use when: Job queue backlog grows; worker scaling and fairness need design."
license: MIT
---

# Queue Worker Scaling

## When to use

Job queue backlog grows; worker scaling and fairness need design.

## Inputs

Queue metrics; job durations; priority classes.

## Steps

1. Measure arrival vs completion rates per job type
2. Separate queues by priority/latency class
3. Autoscale workers on backlog age, not just depth
4. Cap concurrency per downstream dependency
5. Shed or defer low-priority work under overload policy

## Output

Worker scaling policy by backlog age and class.

## Quality checks

- Age-based scaling
- dependency caps
- overload policy defined

## Limits

Scaling workers into a saturated database worsens outage.
