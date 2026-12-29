---
name: inventory-policy-designer
description: "Use to set reorder points, safety stock, and review cycles per item class."
license: MIT
---

# Inventory Policy Designer

## When to use

Use to set reorder points, safety stock, and review cycles per item class.

## Inputs

- SKU list
- demand history
- lead times
- holding cost
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Classify items by value and demand variability (ABC/XYZ).
2. Compute reorder point from lead-time demand plus safety stock.
3. Set order quantity balancing ordering and holding costs.
4. Assign review cycle per class: continuous for A, periodic for C.
5. Define stockout and overstock alerts with thresholds.

## Output

An inventory policy table per class with reorder parameters.

## Quality checks

- Safety stock reflects variability, not a flat guess.
- A items reviewed more often than C items.
- Alert thresholds stated numerically.

## Limits

- This skill organises analysis and preparation; it is not legal, tax, or regulatory advice. Get qualified professional advice before signing contracts, franchising, hiring or firing decisions, or regulated commitments.
- Do not invent market data, customer evidence, or financial figures. Label every number as sourced, estimated, or assumed, and state what is unknown.
- Verify current prices, laws, platform rules, and competitor facts against primary sources before acting on them.
