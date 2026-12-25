# Loan Monthly Payment Estimator — Worksheet

[← Worksheets index](README.md)


**Area:** Household money

**Purpose:** Estimate the fixed monthly payment on an amortising loan.

## Instructions

1. Enter the amount borrowed, the annual interest rate and the term in months.
2. Convert the annual rate to a monthly rate by dividing by 12.
3. Apply the formula; a spreadsheet PMT function gives the same result.

## Inputs

| Input | Unit | Your value | Worked-example value |
|---|---|---|---|
| Amount borrowed | currency |  | 10,000 |
| Annual interest rate | % per year |  | 7.2% |
| Term | months |  | 48 |

## Formula

```text
Payment = P x r / (1 - (1 + r)^-n), where r is the monthly rate and n the number of payments
```

## Worked example

1. Monthly rate r = 0.072 / 12 = 0.0060.
2. Payment = 10,000 x 0.006 / (1 - 1.006^-48) = 240.39 per month.
3. Total repaid is about 11,539, so interest is about 1,539.

## Interpreting the result

Compare loans by total repaid and fees, not monthly payment alone; stretching the term lowers the payment but raises total interest.

## Common errors

- Using the annual rate as the monthly rate.
- Ignoring arrangement fees and insurance add-ons.
- Assuming a variable rate will stay at its starting level.

## Your record

| Date | Inputs used | Result | Decision taken |
|---|---|---|---|
|  |  |  |  |

Repeat the calculation when inputs change materially, and keep the dated record so you can see which assumption moved the answer.
