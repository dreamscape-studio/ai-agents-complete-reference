---
name: logistics-freight-quote-comparison
description: Compare freight quotes on total landed cost, transit time, and terms.
license: MIT
---

# Freight Quote Comparison

Category: professions / logistics

## When to use
Goods must move by road, sea, or air and quotes differ in structure.

## Inputs
- Shipment dimensions and weight
- quotes
- Incoterms

## Steps
1. Normalise quotes to the same scope: collection, freight, fuel surcharge, customs, delivery
2. Check chargeable weight rules (volumetric divisors) per carrier before comparing prices
3. Compare transit times as ranges with cut-offs, not single optimistic days
4. Read liability limits, excluded goods, and claims deadlines in the small print
5. Confirm who handles customs brokerage and duty payment under the chosen Incoterm
6. Add insurance cost where carrier liability would not cover the goods' value

## Outputs
Comparison table with total cost, transit, and terms differences.

## Limits and pitfalls
Quotes exclude duties and taxes unless stated; never promise customers a landed price from a freight-only quote.
