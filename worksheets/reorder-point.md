# Inventory Reorder Point — Worksheet

[← Worksheets index](README.md)


**Area:** Business

**Purpose:** Decide when to reorder stock so you do not run out during lead time.

## Instructions

1. Measure average daily sales of the item.
2. Note supplier lead time in days, honestly, including weekends.
3. Add safety stock for demand spikes and late deliveries.

## Inputs

| Input | Unit | Your value | Worked-example value |
|---|---|---|---|
| Average daily sales | units / day |  | 14 |
| Lead time | days |  | 6 |
| Safety stock | units |  | 40 |
| Current stock | units |  | 150 |

## Formula

```text
Reorder point = daily sales x lead time + safety stock
```

## Worked example

1. Lead-time demand = 14 x 6 = 84 units.
2. Reorder point = 84 + 40 = 124 units.
3. With 150 in stock, reorder when stock falls to 124, roughly two days of sales from now.

## Interpreting the result

Review reorder points seasonally; last year's quiet month makes a poor guide for peak season.

## Common errors

- Using best-case lead time instead of typical.
- Counting stock already promised to orders as available.
- Setting safety stock by gut feel for every line alike.

## Your record

| Date | Inputs used | Result | Decision taken |
|---|---|---|---|
|  |  |  |  |

Repeat the calculation when inputs change materially, and keep the dated record so you can see which assumption moved the answer.
