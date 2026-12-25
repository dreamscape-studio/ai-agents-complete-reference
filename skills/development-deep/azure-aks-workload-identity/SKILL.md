---
name: azure-aks-workload-identity
description: "Use when: AKS pods need Azure resource access without stored secrets."
license: MIT
---

# Azure AKS Workload Identity

Category: cloud

## When to use

AKS pods need Azure resource access without stored secrets. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Aks cluster
- Managed identities
- Azure resources

## Steps

1. Enable OIDC issuer and workload identity on cluster.
2. Federate Kubernetes service accounts to managed identities.
3. Scope Azure RBAC roles to resource group minimum.
4. Remove client secrets from Helm values and Key Vault references.
5. Test token exchange from pod to Azure SDK call.
6. Rotate by identity, not secret expiry calendars.

## Outputs

- Secretless Azure access from AKS pods.

## Limits and pitfalls

- Workload identity setup spans Azure and K8s; document both sides.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
