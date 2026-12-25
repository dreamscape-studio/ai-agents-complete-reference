---
name: disaster-recovery-plan
description: "Use when: Region/provider failure needs a decided response, not improvisation."
license: MIT
---

# Disaster Recovery Plan

## When to use

Region/provider failure needs a decided response, not improvisation.

## Inputs

Critical services; dependencies; RPO/RTO per service.

## Steps

1. Tier services by recovery priority
2. Map dependencies incl. DNS, auth, third parties
3. Choose strategy per tier: backup-restore, pilot light, active-active
4. Write communication plan for users and stakeholders
5. Game-day the plan annually

## Output

DR plan tiered by service criticality.

## Quality checks

- Dependencies mapped
- comms drafted
- game-day scheduled

## Limits

DR plan assuming the status page survives the disaster.
