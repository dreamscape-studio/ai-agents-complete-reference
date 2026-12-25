---
name: firebase-console-project-operations
description: "Use when: resources in Firebase Console Project Operations need provisioning, review, or cleanup, covering authentication providers, Firestore rules, hosting channels, and crashlytics."
license: MIT
---

# Firebase Console Project Operations

Category: platforms-tools

## When to use

Resources in Firebase Console Project Operations need provisioning, review, or cleanup, covering authentication providers, Firestore rules, hosting channels, and crashlytics.

## Inputs

Account or project access, workload requirements, budget limits, region choice, and naming conventions.

## Steps

1. Confirm you are in the correct account, project, and region before creating or deleting anything.
2. Provision the minimum resources for the workload using authentication providers, Firestore rules, hosting channels, and crashlytics, tagging everything with owner and purpose.
3. Apply least-privilege access: separate users or roles per person and service, with MFA on human accounts.
4. Set billing alerts and quotas on day one so a runaway resource cannot surprise the budget.
5. Enable backups, logging, and health checks, then verify a restore or restart actually works.
6. Document what was created, its monthly cost estimate, and how to tear it down cleanly.

## Outputs

Provisioned, tagged resources with access controls, billing alerts, backups, and teardown notes.

## Limits and pitfalls

Cloud consoles make destructive actions one click away: double-check account and region, never paste long-lived access keys into code or chat, and review idle resources monthly.
