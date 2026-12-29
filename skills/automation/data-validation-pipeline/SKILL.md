---
name: data-validation-pipeline
description: "Use when validating incoming data against rules before it reaches production systems."
license: MIT
---

# Data Validation Pipeline

## When to use

Bad data breaks reports, billing, or operations.

## Inputs

- Data sources
- Validation rules
- Error handling
- Owners per source

## Steps

1. Define schema, type, range, and referential rules per source
2. Quarantine invalid records with reasons, never silently drop
3. Alert source owners with examples of failures
4. Track error rates per source over time
5. Promote only validated batches to production

## Output

Validation pipeline with quarantine and error metrics.

## Quality checks

- Invalid data quarantined with reasons
- Error rates tracked per source
- Production receives only valid batches

## Limits

- Validation rules encode business truth
- Review them as rules change
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
