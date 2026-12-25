---
name: penetration-test-scope-preparation
description: "Use when: Preparing application for penetration test engagement."
license: MIT
---

# Penetration Test Scope Preparation

Category: security

## When to use

Preparing application for penetration test engagement. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Scope
- Environments
- Accounts
- Rules of engagement

## Steps

1. Define scope assets, exclusions, testing window.
2. Provide test accounts per role and seeded data.
3. Whitelist tester IPs from WAF/rate limiting as agreed.
4. Backups and rollback plan before testing starts.
5. Agree severity definitions and reporting format.
6. Remediation retest window scheduled in contract.

## Outputs

- Pen test ready environment and scope document.

## Limits and pitfalls

- Testing production without safeguards risks real outage.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
