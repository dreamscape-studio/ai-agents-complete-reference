---
name: terraform-state-management
description: "Use when: Terraform state conflicts and drift across team."
license: MIT
---

# Terraform State Management

Category: cloud

## When to use

Terraform state conflicts and drift across team. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Backend
- Workspaces
- Module structure

## Steps

1. Remote state in S3 with DynamoDB locking or Terraform Cloud.
2. Separate state per environment and blast radius.
3. Use modules with pinned versions from registry or git tags.
4. Run plan in CI on PR, apply only from main with approval.
5. Detect drift with scheduled plan and alerting.
6. Import existing resources carefully with moved blocks for refactors.

## Outputs

- Locked, separated Terraform state with drift detection.

## Limits and pitfalls

- State files contain secrets; encrypt and restrict access.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
