---
name: threat-modeling-stride
description: "Use when: New feature needs structured threat analysis."
license: MIT
---

# Threat Modeling Stride

Category: security

## When to use

New feature needs structured threat analysis. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Architecture diagram
- Data flows
- Trust boundaries

## Steps

1. Diagram data flows marking trust boundary crossings.
2. Apply STRIDE per element: spoofing, tampering, repudiation, disclosure, DoS, elevation.
3. Rank threats by impact and likelihood with team.
4. Convert mitigations to tracked engineering tasks.
5. Revisit model when architecture changes materially.
6. Include abuse cases from attacker perspective.

## Outputs

- Threat model with owned mitigations.

## Limits and pitfalls

- Threat modelling once at design misses later changes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
