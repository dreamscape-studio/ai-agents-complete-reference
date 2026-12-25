---
name: kubernetes-helm-chart-design
description: "Use when: Helm charts unmaintainable values spaghetti."
license: MIT
---

# Kubernetes Helm Chart Design

Category: cloud

## When to use

Helm charts unmaintainable values spaghetti. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Chart consumers
- Environments
- Templating needs

## Steps

1. Expose minimal values; default sane, document each.
2. Use named templates for labels and selectors consistently.
3. Validate values with values.schema.json.
4. Test rendering with helm template and kubeconform in CI.
5. Version charts semver independent of app version.
6. Keep secrets out of values; reference external secret stores.

## Outputs

- Maintainable Helm chart with schema validation.

## Limits and pitfalls

- Helm templating logic belongs in charts, not environment overlays.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
