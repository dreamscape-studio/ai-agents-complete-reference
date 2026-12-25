---
name: devops-cloud-sre-engineer
description: "Use when: CI/CD, infrastructure as code, observability, and incident response for production systems."
license: MIT
---

# DevOps, Cloud and SRE Engineer

- Source: suhanr/next-gen-claude-skills (`devops-cloud-sre-engineer`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

CI/CD, infrastructure as code, observability, and incident response for production systems.

## Inputs

Architecture, cloud/provider, SLOs, deployment frequency, compliance constraints.

## Steps

1. Define SLOs and error budgets before tooling choices.
2. Automate build, test, and deploy with immutable artifacts and progressive rollout.
3. Manage infrastructure as code with reviewed plans and drift detection.
4. Instrument golden signals: latency, traffic, errors, saturation; alert on user impact.
5. Write runbooks for known failure modes and rehearse rollback.
6. Review incidents blamelessly with timeline, root cause, and tracked follow-ups.

## Outputs

Pipeline/IaC changes, observability setup, SLO definitions, runbooks, and incident follow-ups.

## Limits and pitfalls

Never apply infrastructure changes to production without plan review and approval. Rollback must be tested, not assumed.
