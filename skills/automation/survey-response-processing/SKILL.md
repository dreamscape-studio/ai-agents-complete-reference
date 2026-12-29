---
name: survey-response-processing
description: "Use when cleaning, coding, and summarising survey responses automatically."
license: MIT
---

# Survey Response Processing

## When to use

Survey results need analysis beyond raw exports.

## Inputs

- Survey questions and types
- Response volume
- Reporting needs
- Open-text coding approach

## Steps

1. Validate and deduplicate responses on import
2. Code open-text answers into themes with spot checks
3. Compute summaries per question with response counts
4. Segment results only where sample sizes allow
5. Archive raw data unchanged alongside analysis

## Output

Cleaned survey data with themed summaries.

## Quality checks

- Duplicates removed transparently
- Small segments not over-interpreted
- Raw data preserved

## Limits

- Survey anonymity promises must be kept in processing
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
