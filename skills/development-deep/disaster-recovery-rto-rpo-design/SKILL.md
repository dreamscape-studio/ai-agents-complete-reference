---
name: disaster-recovery-rto-rpo-design
description: "Use when: Disaster recovery plan untested with undefined targets."
license: MIT
---

# Disaster Recovery Rto Rpo Design

Category: cloud

## When to use

Disaster recovery plan untested with undefined targets. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Systems criticality
- Backup methods
- Regions

## Steps

1. Define RTO and RPO per system with business owners.
2. Backup strategy 3-2-1 with immutable copies against ransomware.
3. Pilot light or warm standby per criticality tier.
4. Automate restore runbooks; manual steps fail under stress.
5. Game day restore drill quarterly measuring actual RTO.
6. Cross-region replication lag monitored against RPO.

## Outputs

- Tested DR plan meeting stated RTO/RPO.

## Limits and pitfalls

- Backups never restore-tested are hopes, not backups.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
