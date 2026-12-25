---
name: microsoft-365-admin-center
description: "Use when: administration in Microsoft 365 Admin Center is needed, covering users, licenses, groups, and service health."
license: MIT
---

# Microsoft 365 Admin Center

Category: platforms-tools

## When to use

Administration in Microsoft 365 Admin Center is needed, covering users, licenses, groups, and service health.

## Inputs

Admin access, user list, license counts, security policies, and offboarding process.

## Steps

1. Inventory users, licenses, and admins in Microsoft 365 Admin Center before changing settings; remove stale accounts first.
2. Organize people with users, licenses, groups, and service health so policies apply by group, not per person.
3. Enforce MFA, password policy, and session controls, communicating changes before enforcing them.
4. Define joiner, mover, and leaver steps with owners and same-day deprovisioning for departures.
5. Review audit logs, sharing settings, and third-party app access on a fixed schedule.
6. Document admin procedures and keep a break-glass account secured and tested.

## Outputs

A cleaned directory with group-based policies, MFA enforced, and documented joiner/leaver steps.

## Limits and pitfalls

Admin consoles concentrate risk: least privilege for daily work, separate admin accounts, and never share a super-admin login between people.
