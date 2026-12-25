# EV Charging Cost Estimator — Worksheet

[← Worksheets index](README.md)


**Area:** Transport

**Purpose:** Estimate charging cost per journey at home and public prices.

## Instructions

1. Enter distance and the car's consumption in kWh per 100 km.
2. Apply your home electricity price, then a public charging price.
3. Compare cost per 100 km with a petrol equivalent if useful.

## Inputs

| Input | Unit | Your value | Worked-example value |
|---|---|---|---|
| Distance | km |  | 300 |
| Consumption | kWh / 100 km |  | 17 |
| Home price | currency / kWh |  | 0.28 |
| Public price | currency / kWh |  | 0.65 |

## Formula

```text
Energy = distance x consumption / 100; cost = energy x price per kWh
```

## Worked example

1. Energy needed = 300 x 17 / 100 = 51 kWh.
2. At home: 51 x 0.28 = 14.28; at public prices: 51 x 0.65 = 33.15.
3. Cost per 100 km at home is 4.76, versus 11.05 public.

## Interpreting the result

Where you charge matters as much as what you drive; home charging usually undercuts public rapid charging several-fold.

## Common errors

- Ignoring charging losses of roughly 10 percent.
- Using summer consumption for winter trips.
- Forgetting subscription fees for charging networks.

## Your record

| Date | Inputs used | Result | Decision taken |
|---|---|---|---|
|  |  |  |  |

Repeat the calculation when inputs change materially, and keep the dated record so you can see which assumption moved the answer.
