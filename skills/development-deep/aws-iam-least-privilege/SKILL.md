---
name: aws-iam-least-privilege
description: "Use when: AWS IAM policies grant wildcard access everywhere."
license: MIT
---

# AWS IAM Least Privilege

Category: cloud

## When to use

AWS IAM policies grant wildcard access everywhere. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Policies
- Cloudtrail usage
- Roles per service

## Steps

1. Generate policies from CloudTrail with IAM Access Analyzer.
2. Scope resources by ARN and conditions like aws:SourceOrg.
3. Use permission boundaries for delegated admin roles.
4. Replace long-lived access keys with IAM roles and OIDC federation.
5. Review unused access findings monthly.
6. Test policies with IAM policy simulator before deploy.

## Outputs

- Least-privilege policies derived from actual usage.

## Limits and pitfalls

- Wildcard removal breaks unknown consumers; stage with analysis first.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
