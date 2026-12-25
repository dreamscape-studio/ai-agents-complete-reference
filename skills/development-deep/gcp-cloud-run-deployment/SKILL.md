---
name: gcp-cloud-run-deployment
description: "Use when: Deploying containers to Cloud Run with production settings."
license: MIT
---

# GCP Cloud Run Deployment

Category: cloud

## When to use

Deploying containers to Cloud Run with production settings. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Container image
- Traffic
- Concurrency
- Secrets

## Steps

1. Set concurrency per instance based on CPU-bound vs I/O profile.
2. Configure min instances only where cold start matters.
3. Store secrets in Secret Manager mounted as env or volume.
4. Use revision traffic splitting for canary deploys.
5. Set CPU always allocated only for background processing needs.
6. Connect Cloud SQL via Auth Proxy sidecar or connector.

## Outputs

- Cloud Run service with canary revisions.

## Limits and pitfalls

- Request timeout max and instance limits shape architecture.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
