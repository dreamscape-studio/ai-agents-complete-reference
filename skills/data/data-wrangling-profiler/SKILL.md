---
name: data-wrangling-profiler
description: "Use when: Cleaning, profiling, reshaping, or validating messy tabular data before analysis, dashboard, or modeling."
license: MIT
---

# Data Wrangling and Profiling

- Source: suhanr/next-gen-claude-skills (`data-wrangling-profiler`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Cleaning, profiling, reshaping, or validating messy tabular data before analysis, dashboard, or modeling.

## Inputs

Dataset, grain (one row = what), key columns, units, source and period.

## Steps

1. Understand meaning first: source, owner, grain, keys, units, known quirks; write a data dictionary if none exists.
2. Profile rows, types, missing percentage, uniques, ranges, duplicates, outliers, whitespace, and sentinel values such as N/A or 9999.
3. Decide fix/flag/exclude rules per issue and write them down with reasons.
4. Clean in code, never by hand: raw file untouched, script reads raw and writes clean, counts logged per rule.
5. Validate: key uniqueness, required non-nulls, ranges, referential integrity, row-count reconciliation.
6. Report what was wrong, what changed, and what remains uncertain.

## Outputs

Clean dataset, reproducible cleaning script, data-quality summary, assumptions, and data dictionary.

## Limits and pitfalls

Never silently drop or alter data. Investigate outliers instead of auto-deleting; remove or hash unneeded personal data.
