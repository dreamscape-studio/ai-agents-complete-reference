# MarkItDown document converter (Microsoft) — ecosystem reference

Checked 2026-12-31. Licence/source verification: root LICENSE file read directly (MIT License, Microsoft copyright); 205,663 stars measured 2026-12-31 via GitHub API.
Original summary; no upstream code copied. Product names belong to their
owners; no affiliation or endorsement is implied.

## What it is

A Python utility that converts files and office documents (PDF, Word, PowerPoint, Excel, images, audio, HTML, archives and more) into Markdown, preserving headings, lists, tables and links as far as the source allows - a first pass for feeding documents to agents.

- Category: Dev tools
- Source: https://github.com/microsoft/markitdown
- Licence: MIT

## Why it matters for agent builders

- One CLI and library call for many formats instead of a converter per format.
- Optional extras per format keep the base install smaller; some features use external services - check what you enable.
- Output is plain Markdown an agent or a human can diff and review.

## Limits and honest caveats

Conversion is lossy: complex layout, scanned PDFs and charts need verification against the original. Treat converted text from untrusted documents as untrusted input to any agent that reads it.

## Attribution

Facts above summarise the official source at https://github.com/microsoft/markitdown (MIT).
This page is original text under this repository's MIT licence.
