# Data cleaning skills

> Part of the unofficial Muse reference — capabilities. Availability varies by plan, region, connected accounts, and permissions; check your own account for current status.

## What it is

Data cleaning skills turn messy exports into analysis-ready tables: standardising dates and categories, deduplicating, handling missing values, and logging every transformation. The log matters as much as the clean file, because someone will ask why a number changed.

## What you can ask

- "Profile this CSV: shape, types, missing values, duplicates, implausible ranges."
- "Standardise these date and category columns; log every value you changed and why."
- "Find duplicate records that differ only by spelling or spacing; propose merge rules."
- "Reconcile these two exports by id and group mismatches by likely cause."
- "Convert this wide table to tidy format with a data dictionary."
- "Flag outliers in this column and separate likely errors from genuine extremes."

## How it works

- Profile before cleaning; write down problems before fixing them.
- Keep the raw file untouched; clean into a new file with a change log.
- Define category spellings once and apply them everywhere.

## Limits and approvals

- Deleting outliers without investigating can erase the most important signal.
- Personal data in datasets needs lawful handling, minimisation, and secure storage.
- Imputed values are estimates; label them so analysis can exclude or sensitivity-test them.

## Tips

- Name files with date and stage: raw, clean, final.
- Keep the cleaning script; manual edits cannot be repeated or audited.
- Reconcile headline totals after cleaning against the source system.

---

[Back to the capabilities index](README.md)

Page checked 2026-12-29. Unofficial community reference; availability varies by plan and region, anything unconfirmed is NOT VERIFIED, and official documentation wins where it conflicts with this page.
