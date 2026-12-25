---
name: supply-chain-sbom-signing
description: "Use when: Software supply chain attacks via dependencies."
license: MIT
---

# Supply Chain SBOM Signing

Category: security

## When to use

Software supply chain attacks via dependencies. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Build pipeline
- Artifacts
- Registries

## Steps

1. Generate SBOM SPDX or CycloneDX per release.
2. Sign artifacts with Sigstore cosign keyless OIDC.
3. Pin dependencies by hash; review lockfile diffs in PRs.
4. Use private registry proxy with vulnerability scanning.
5. SLSA provenance attestations from CI builder.
6. Verify signatures at deploy admission controller.

## Outputs

- Signed artifacts with SBOM and provenance.

## Limits and pitfalls

- SBOM without response process is paperwork.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
