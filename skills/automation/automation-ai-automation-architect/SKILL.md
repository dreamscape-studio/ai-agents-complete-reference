---
name: automation-ai-automation-architect
description: "Use when: Designing reliable workflows that mix APIs, events, agents, and human approval (for example n8n or Zapier style automation)."
license: MIT
---

# Automation Architect

- Source: suhanr/next-gen-claude-skills (`automation-ai-automation-architect`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Designing reliable workflows that mix APIs, events, agents, and human approval (for example n8n or Zapier style automation).

## Inputs

Trigger, systems involved, data sensitivity, approval points, failure cost.

## Steps

1. Map trigger, steps, systems, and the exact data crossing each boundary.
2. Make every step idempotent or deduplicated so retries cannot double-send or double-charge.
3. Put human approval before irreversible or externally visible actions.
4. Design failure handling: retries with backoff, dead-letter path, alerting, and manual replay.
5. Log inputs, decisions, and outputs with secrets redacted; define retention.
6. Test with dry runs and failure injection before enabling on live data.

## Outputs

Workflow design with idempotency, approval gates, failure paths, logging, and test plan.

## Limits and pitfalls

Automation amplifies mistakes at machine speed. Never automate payments, deletions, or mass messaging without explicit approval gates.
