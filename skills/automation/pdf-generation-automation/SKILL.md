---
name: pdf-generation-automation
description: "Use when generating PDFs from templates and data: certificates, reports, letters."
license: MIT
---

# PDF Generation Automation

## When to use

Documents repeat with only names and numbers changing.

## Inputs

- Template design
- Data source
- Output naming
- Delivery method

## Steps

1. Build the template with named placeholders
2. Map data fields and validate before rendering
3. Generate a sample batch and proof visually
4. Name outputs predictably and file them by date
5. Log generation failures per record

## Output

Batch PDF generation with proofed samples.

## Quality checks

- Sample batch proofed before full run
- Failures logged per record
- File names predictable and unique

## Limits

- Personal documents need secure delivery, not plain email where sensitive
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
