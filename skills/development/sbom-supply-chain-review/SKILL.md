---
name: sbom-supply-chain-review
description: "Use when: Software supply chain contents and provenance are unknown."
license: MIT
---

# SBOM Supply Chain Review

## When to use

Software supply chain contents and provenance are unknown.

## Inputs

Build pipeline; dependencies; signing tooling.

## Steps

1. Generate SBOM per release artifact
2. Pin dependencies with hashes; verify at build
3. Sign artifacts; verify signatures at deploy
4. Monitor new CVEs against shipped SBOMs
5. Record build provenance: source, builder, inputs

## Output

SBOM plus signing/verification in pipeline.

## Quality checks

- SBOM per release
- signatures verified
- CVE watch on shipped versions

## Limits

SBOM generated but never consulted is compliance theater.
