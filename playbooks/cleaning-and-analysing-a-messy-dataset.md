# Cleaning and Analysing a Messy Dataset Playbook

[← Playbooks index](README.md)

## Goal

Turn a raw export into a trustworthy table with documented decisions a colleague could reproduce.

## Prerequisites

- The raw file preserved untouched in a separate folder
- A question the analysis must answer, written in one sentence
- A spreadsheet or scripting tool you know reasonably well

## Phases

### Phase 1: Profile before touching

1. Count rows, check duplicates, missing values, and impossible dates or amounts.
2. Note every anomaly instead of silently fixing it.

### Phase 2: Clean with a log

1. Standardise categories and formats, recording each rule you apply.
2. Keep excluded rows in a separate sheet with reasons, never delete silently.

### Phase 3: Analyse against the question

1. Start with simple totals and distributions before any clever modelling.
2. Sanity-check results against known figures from another source.

### Phase 4: Present with caveats

1. Show definitions, exclusions, and uncertainty alongside every chart.
2. Archive raw data, cleaned data, and the cleaning log together.

## Checkpoints

- [ ] Raw file untouched and cleaning steps logged
- [ ] Totals reconcile with an independent source
- [ ] Caveats visible wherever results are shown

## Common errors

- Editing the only copy of the raw data
- Deleting outliers without investigating them
- Charts with truncated axes exaggerating small differences
