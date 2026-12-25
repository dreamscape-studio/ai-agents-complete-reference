---
name: soc2-readiness-engineering
description: "Use when: SOC 2 Type II engineering controls preparation."
license: MIT
---

# Soc2 Readiness Engineering

Category: security

## When to use

SOC 2 Type II engineering controls preparation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Controls scope
- Evidence systems
- Audit window

## Steps

1. Map controls to systems: access reviews, change management.
2. Automate evidence collection from GitHub, cloud, IdP.
3. Enforce MFA and least privilege with quarterly access reviews.
4. Vulnerability management SLA by severity tracked.
5. Incident response plan tested with tabletop exercise.
6. Vendor risk reviews for subprocessors documented.

## Outputs

- Audit-ready controls with automated evidence.

## Limits and pitfalls

- SOC 2 is process discipline over months, not a scan.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
