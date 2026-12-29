---
name: feature-prioritization-framework
description: "Use to prioritise features with reach, impact, confidence, and effort scoring."
license: MIT
---

# Feature Prioritization Framework

## When to use

Use to prioritise features with reach, impact, confidence, and effort scoring.

## Inputs

- Feature list
- user counts
- impact estimates
- engineering estimates
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Estimate reach as users affected per period, not total users.
2. Score impact per user on a fixed scale with examples.
3. Apply confidence discount where evidence is thin.
4. Estimate effort in person-weeks including design and QA.
5. Rank by score but sanity-check dependencies and strategy fit.

## Output

A prioritised feature list with scores and dependency notes.

## Quality checks

- Reach is per-period affected users.
- Confidence reflects evidence quality.
- Effort includes design and QA.

## Limits

- This skill organises analysis and preparation; it is not legal, tax, or regulatory advice. Get qualified professional advice before signing contracts, franchising, hiring or firing decisions, or regulated commitments.
- Do not invent market data, customer evidence, or financial figures. Label every number as sourced, estimated, or assumed, and state what is unknown.
- Verify current prices, laws, platform rules, and competitor facts against primary sources before acting on them.
