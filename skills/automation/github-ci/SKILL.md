---
name: github-ci
description: "Use when: Writing and maintaining GitHub Actions workflows: triggers, runners, and caching."
license: MIT
---

# GitHub Actions CI

- Source: greedychipmunk/agent-skills (`github-ci`)
- Author: Dawson Blackhouse (greedychipmunk)
- Licence: MIT
- Source URL: https://github.com/greedychipmunk/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Writing and maintaining GitHub Actions workflows: triggers, runners, and caching.

## Inputs

Repository, build/test commands, required checks, secrets and permissions.

## Steps

1. Trigger on the right events and paths; cancel superseded runs where safe.
2. Pin actions to versions or SHAs and grant least-privilege permissions per job.
3. Cache dependencies keyed on lockfiles; verify cache hits actually occur.
4. Split fast checks from slow suites so feedback arrives early.
5. Upload artifacts/logs on failure for diagnosis; never echo secrets.
6. Verify the workflow on a real run and report its result, not only YAML validity.

## Outputs

Workflow files, required-check setup, cache strategy, and verified run evidence.

## Limits and pitfalls

Treat pull-request code from forks as untrusted; do not expose secrets to it. YAML that parses is not a passing pipeline.
