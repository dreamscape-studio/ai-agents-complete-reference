---
name: go-modules-versioning
description: "Use when: Go module upgrades break builds across services."
license: MIT
---

# Go Modules Versioning

Category: languages

## When to use

Go module upgrades break builds across services. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Go.mod files
- Internal modules
- Release tags

## Steps

1. Run go mod tidy and commit go.sum changes with the upgrade.
2. Upgrade one major dependency at a time with go get pkg@version.
3. Use replace directives only temporarily and remove before release.
4. Tag internal modules with semver; v2 needs /v2 module path.
5. Check go list -m -u all weekly for security updates.
6. Vendor only when builds must work offline.

## Outputs

- Reproducible module graph with deliberate upgrades.

## Limits and pitfalls

- Major version suffix mistakes cause silent duplicate imports.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
