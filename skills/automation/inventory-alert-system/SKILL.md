---
name: inventory-alert-system
description: "Use when alerting on low stock, slow movers, and reorder points."
license: MIT
---

# Inventory Alert System

## When to use

Stock-outs or overstock surprise the business.

## Inputs

- Product list and sales velocity
- Supplier lead times
- Reorder quantities
- Alert recipients

## Steps

1. Calculate reorder points from sales rate and lead time
2. Alert at reorder point, not at zero
3. Flag slow movers tying up cash
4. Include supplier and order quantity in alerts
5. Review thresholds after seasonal shifts

## Output

Inventory alerts with reorder points and supplier details.

## Quality checks

- Alerts fire before stock-outs
- Slow movers identified
- Thresholds reviewed seasonally

## Limits

- Sales data quality drives alert quality
- Keep counts accurate
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
