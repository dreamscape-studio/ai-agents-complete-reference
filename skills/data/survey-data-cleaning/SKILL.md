---
name: survey-data-cleaning
description: "Use when: Survey responses include speeders, straight-liners, and partials."
license: MIT
---

# Survey Data Cleaning

## When to use

Survey responses include speeders, straight-liners, and partials.

## Inputs

Raw responses; questionnaire; completion metadata.

## Steps

1. Flag speeders by per-question timing distribution
2. Detect straight-lining on grid questions
3. Handle partials: threshold for inclusion stated
4. Recode reverse-worded items; verify direction
5. Weight to population demographics if frame known

## Output

Cleaned survey data with exclusion log.

## Quality checks

- Exclusions logged with criteria
- reverse items verified
- weights documented

## Limits

Deleting inconvenient respondents without criteria biases results.
