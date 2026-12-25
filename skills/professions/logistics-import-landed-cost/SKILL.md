---
name: logistics-import-landed-cost
description: Calculate true landed cost per unit including freight, duty, insurance, and handling.
license: MIT
---

# Import Landed Cost Calculation

Category: professions / logistics

## When to use
Import pricing or margin decisions need full costs.

## Inputs
- Supplier invoice
- freight quote
- duty rates
- exchange rates

## Steps
1. Convert currency at the rate that will actually be paid, noting hedge or spot basis
2. Allocate freight and insurance by weight or value consistently across SKUs
3. Apply duty by commodity code and origin, checking preference schemes that may reduce it
4. Add brokerage, port, warehousing, and inland transport to reach cost at your door
5. Include expected damage, returns, and compliance testing costs for new suppliers
6. Present landed cost with the assumptions listed so price changes can be re-run quickly

## Outputs
Landed-cost sheet per SKU with assumptions.

## Limits and pitfalls
Duty and tax treatment must follow customs law; undervaluation to save duty is illegal.
