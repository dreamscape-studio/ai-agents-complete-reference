---
name: csv-dialect-detection
description: "Use when: CSV files arrive with unknown delimiters, quoting, and line endings."
license: MIT
---

# CSV Dialect Detection

## When to use

CSV files arrive with unknown delimiters, quoting, and line endings.

## Inputs

Sample files from each source; parser options.

## Steps

1. Inspect raw bytes for delimiter, quote char, BOM, line endings
2. Test parse with candidate dialects; compare column counts per row
3. Detect header presence and preamble junk rows
4. Lock dialect per source in config, not per-file guessing
5. Fail loudly when a file deviates from locked dialect

## Output

Per-source dialect config with deviation alerts.

## Quality checks

- Column counts stable across rows
- preamble handled
- deviations fail

## Limits

Sniffing every file independently makes pipelines nondeterministic.
