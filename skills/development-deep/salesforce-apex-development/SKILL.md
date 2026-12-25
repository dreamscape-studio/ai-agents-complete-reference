---
name: salesforce-apex-development
description: "Use when: Salesforce Apex triggers and Lightning components."
license: MIT
---

# Salesforce Apex Development

Category: platforms

## When to use

Salesforce Apex triggers and Lightning components. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Org
- Objects
- Governor limits
- Lwc needs

## Steps

1. Bulkify triggers handler pattern one trigger per object.
2. SOQL selective queries with indexed fields; avoid queries in loops.
3. Async Apex Queueable for callouts and heavy processing.
4. Test classes with test data factory and governor assertions.
5. LWC components with wire adapters and Lightning Data Service.
6. Deploy via SFDX source format and scratch orgs.

## Outputs

- Governor-limit-safe Apex and LWC.

## Limits and pitfalls

- Org-specific customisations complicate package portability.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
