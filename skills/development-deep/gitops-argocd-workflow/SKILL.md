---
name: gitops-argocd-workflow
description: "Use when: Kubernetes deploys drift from git desired state."
license: MIT
---

# Gitops Argocd Workflow

Category: cloud

## When to use

Kubernetes deploys drift from git desired state. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Repos
- Environments
- Argo cd applications

## Steps

1. App-of-apps or ApplicationSets per environment cluster.
2. Sync waves order CRDs before workloads using them.
3. Automated sync with self-heal for prod, manual for sensitive.
4. Image updater or CI commits tag bumps to git.
5. RBAC per team project in Argo CD.
6. Test rollback by reverting git commit.

## Outputs

- GitOps deploys with auditable history.

## Limits and pitfalls

- Secrets in git need Sealed Secrets or External Secrets operator.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
