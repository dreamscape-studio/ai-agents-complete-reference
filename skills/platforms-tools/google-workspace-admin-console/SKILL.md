---
name: google-workspace-admin-console
description: "Use when: administration in Google Workspace Admin Console is needed, covering users, organizational units, groups, and security settings."
license: MIT
---

# Google Workspace Admin Console

Category: platforms-tools

## When to use

Administration in Google Workspace Admin Console is needed, covering users, organizational units, groups, and security settings.

## Inputs

Admin access, user list, license counts, security policies, and offboarding process.

## Steps

1. Inventory users, licenses, and admins in Google Workspace Admin Console before changing settings; remove stale accounts first.
2. Organize people with users, organizational units, groups, and security settings so policies apply by group, not per person.
3. Enforce MFA, password policy, and session controls, communicating changes before enforcing them.
4. Define joiner, mover, and leaver steps with owners and same-day deprovisioning for departures.
5. Review audit logs, sharing settings, and third-party app access on a fixed schedule.
6. Document admin procedures and keep a break-glass account secured and tested.

## Outputs

A cleaned directory with group-based policies, MFA enforced, and documented joiner/leaver steps.

## Limits and pitfalls

Admin consoles concentrate risk: least privilege for daily work, separate admin accounts, and never share a super-admin login between people.
