---
name: evidence-reconciliation
description: "Resolve conflicting sources, stale facts, and authority ambiguity before relying on them."
license: MIT
---

# Evidence Reconciliation

- Source: TheGoat395/Agent-Skills (skills/evidence-reconciliation)
- Author: TheGoat395 and contributors
- Licence: MIT
- Source URL: https://github.com/TheGoat395/Agent-Skills/blob/HEAD/skills/evidence-reconciliation/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Documents, status files, prior assistants, or vendor pages disagree about current state, and a conclusion, plan, price, limit, or capability depends on it. Not needed for simple writing with no factual conflict.

## Inputs

The conflicting sources with dates/authors, and the decision that depends on them.

## Steps

1. Classify each material statement: governing current rule, verified current fact, historical source, source-supported interpretation, recommendation, or assumption/unknown.
2. Prefer the newest controlling instruction/contract/decision for rules, and direct observation (account, runtime, checkout, source, official docs) for facts.
3. Preserve the existing capability floor: never turn a related fact into a different fact because it supports an appealing answer.
4. Make the conclusion traceable to the right source and keep superseded material labelled historical, not deleted silently.

## Outputs

A traceable conclusion or revision with each statement's status and source.

## Limits and pitfalls

Multiple consistent sources alone do not prove a fact; consistency is not verification.
