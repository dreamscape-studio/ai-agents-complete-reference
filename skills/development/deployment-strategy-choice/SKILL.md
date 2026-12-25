---
name: deployment-strategy-choice
description: "Use when: Releases need a rollout method matching risk and infrastructure."
license: MIT
---

# Deployment Strategy Choice

## When to use

Releases need a rollout method matching risk and infrastructure.

## Inputs

Traffic; rollback needs; infra capabilities; DB changes.

## Steps

1. Compare rolling, blue-green, canary by blast radius/cost
2. Ensure DB migrations compatible with both versions during rollout
3. Define health signals that halt promotion automatically
4. Rehearse rollback; time it
5. Decide feature-flag vs deploy separation for risky features

## Output

Deployment strategy with halt/rollback rehearsal.

## Quality checks

- Rollback timed in rehearsal
- migration compatibility checked
- halt signals automated

## Limits

Rollback that has never run is a hope, not a plan.
