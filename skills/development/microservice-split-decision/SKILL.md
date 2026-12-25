---
name: microservice-split-decision
description: "Use when: Splitting a monolith is proposed; costs and benefits unclear."
license: MIT
---

# Microservice Split Decision

## When to use

Splitting a monolith is proposed; costs and benefits unclear.

## Inputs

Monolith pain points; domain boundaries; team size.

## Steps

1. Name the specific pain: scaling, deployment, ownership
2. Check data ownership separability per candidate service
3. Price distributed costs: network, consistency, observability
4. Pilot one extraction with strangler routing
5. Define success metrics before committing further

## Output

Evidence-based split decision with pilot plan.

## Quality checks

- Pain quantified
- data ownership clean
- pilot metrics defined

## Limits

Splitting by technical layer creates distributed monolith.
