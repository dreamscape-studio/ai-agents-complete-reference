---
name: terraform
description: "Use when: Planning, applying, and managing infrastructure with Terraform and HCL."
license: MIT
---

# Terraform

- Source: greedychipmunk/agent-skills (`terraform`)
- Author: Dawson Blackhouse (greedychipmunk)
- Licence: MIT
- Source URL: https://github.com/greedychipmunk/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Planning, applying, and managing infrastructure with Terraform and HCL.

## Inputs

Provider, existing state, modules, environments, approval process.

## Steps

1. Pin provider and module versions; configure remote state with locking.
2. Write resources with variables and outputs; avoid hard-coded environment values.
3. Run fmt, validate, and plan; review the plan diff line by line for destroys/replacements.
4. Apply only with approval, then verify real resources match intent.
5. Detect drift with scheduled plans and reconcile deliberately.
6. Protect state: it can contain secrets and must never be committed publicly.

## Outputs

Terraform configuration, reviewed plan, apply evidence, and drift-check setup.

## Limits and pitfalls

A plan that destroys resources needs explicit confirmation. Never edit state by hand except as a documented last resort.
