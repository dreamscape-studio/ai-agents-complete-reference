---
name: sales-forecast-builder
description: "Use to build a sales forecast from pipeline stages and historical conversion."
license: MIT
---

# Sales Forecast Builder

## When to use

Use to build a sales forecast from pipeline stages and historical conversion.

## Inputs

- Pipeline by stage
- historical win rates
- average cycle length
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Apply stage win rates from history, not rep optimism.
2. Adjust for deal age: old deals convert worse.
3. Build commit, best-case, and pipeline categories separately.
4. Compare forecast to quota and name the gap actions.
5. Track forecast accuracy monthly to calibrate rates.

## Output

A forecast with categories, gap actions, and accuracy tracking.

## Quality checks

- Win rates from history.
- Commit separated from best case.
- Accuracy tracked over time.

## Limits

- This skill organises analysis and preparation; it is not legal, tax, or regulatory advice. Get qualified professional advice before signing contracts, franchising, hiring or firing decisions, or regulated commitments.
- Do not invent market data, customer evidence, or financial figures. Label every number as sourced, estimated, or assumed, and state what is unknown.
- Verify current prices, laws, platform rules, and competitor facts against primary sources before acting on them.
