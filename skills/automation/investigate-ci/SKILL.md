---
name: investigate-ci
description: "Use when: Investigating GitHub Actions workflow failures for a repository."
license: MIT
---

# Investigate CI

- Source: mostafa-drz/claude-skills (`investigate-ci`)
- Author: mostafa-drz
- Licence: MIT
- Source URL: https://github.com/mostafa-drz/claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Investigating GitHub Actions workflow failures for a repository.

## Inputs

Repository, failing run/workflow, recent changes.

## Steps

1. Identify the first failing job and step; ignore cascading failures.
2. Read the full error log around the failure, not only the summary annotation.
3. Compare with the last green run: code, dependency, runner image, and configuration changes.
4. Reproduce locally with the same command where possible.
5. Classify: code defect, flaky test, infrastructure, or configuration; support with evidence.
6. Propose the smallest fix and the check that proves it.

## Outputs

Failure classification with log evidence, root cause, fix proposal, and verification step.

## Limits and pitfalls

Do not rerun blindly hoping for green. A rerun that passes without explanation is a flake to investigate, not a fix.
