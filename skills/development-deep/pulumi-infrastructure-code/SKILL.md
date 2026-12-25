---
name: pulumi-infrastructure-code
description: "Use when: Infrastructure as code in general-purpose language with Pulumi."
license: MIT
---

# Pulumi Infrastructure Code

Category: cloud

## When to use

Infrastructure as code in general-purpose language with Pulumi. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Cloud provider
- Language
- State backend

## Steps

1. Model components as classes encapsulating resource groups.
2. Use stack config per environment with secrets encrypted.
3. Preview changes in CI and require approval for prod stack.
4. Export stack outputs for application deployment steps.
5. Test components with Pulumi unit testing mocks.
6. Adopt existing resources with import option gradually.

## Outputs

- Pulumi stacks with preview-gated applies.

## Limits and pitfalls

- Imperative code can hide non-determinism; keep infra declarative.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
