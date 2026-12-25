---
name: code-review-checklist
description: "Use when: Reviewing a diff or pull request for correctness, security, and team standards before merge."
license: MIT
---

# Code Review

- Source: khasky/agent-skills (`code-review`)
- Author: khasky
- Licence: MIT
- Source URL: https://github.com/khasky/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Reviewing a diff or pull request for correctness, security, and team standards before merge.

## Inputs

Diff/PR, stated intent, linked issue/spec, test results, project conventions.

## Steps

1. Read intent and tests first, then the diff; identify behavior changes and blast radius.
2. Check correctness: edge cases, error paths, concurrency, data loss, and backwards compatibility.
3. Check security: injection, authorization per object, secrets, unsafe deserialization, and dependency changes.
4. Check maintainability: naming, duplication, dead code, and whether abstractions earn their cost.
5. Verify tests actually fail without the change and cover the risky paths; run them when tools allow.
6. Report findings by severity with file/line evidence, impact, and a concrete suggested fix; separate blockers from nits.
7. End with a clear verdict and list anything not assessed.

## Outputs

Severity-ranked findings with evidence, verdict, test evidence, and not-assessed list.

## Limits and pitfalls

Read-only by default: do not rewrite the author's code unless asked. Do not invent line numbers or claim tests ran when they did not.
