---
name: ocr-document-pipeline
description: "Use when converting scanned documents into searchable, filed text automatically."
license: MIT
---

# OCR Document Pipeline

## When to use

Paper archives need to become searchable digital records.

## Inputs

- Document types and volume
- Scanner quality
- Filing structure
- Accuracy needs

## Steps

1. Scan at 300 dpi or better with consistent settings
2. Run OCR and embed a text layer in PDFs
3. Extract key fields with validation where needed
4. File by type, date, and reference number
5. Sample-check recognition accuracy per document type

## Output

Searchable document archive with field extraction.

## Quality checks

- Text layer searchable in sample documents
- Filing consistent and findable
- Accuracy sampled per type

## Limits

- OCR errors in numbers are dangerous
- Verify critical fields
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
