---
name: runbook-writing
description: "Use when: On-call responders improvise during known failure modes."
license: MIT
---

# Runbook Writing

## When to use

On-call responders improvise during known failure modes.

## Inputs

Failure mode; diagnostic commands; escalation paths.

## Steps

1. Start with symptom and user impact, not theory
2. Give copy-paste diagnostics with expected outputs
3. Branch: if X then mitigation A, else escalate
4. State rollback and data-safety warnings prominently
5. Test runbook with someone who did not write it

## Output

Tested runbook for one failure mode.

## Quality checks

- Non-author executed it successfully
- escalation clear
- warnings prominent

## Limits

Untested runbooks fail exactly when needed.
