# Mortgage Payment Estimator — Worksheet

[← Worksheets index](README.md)


**Area:** Housing

**Purpose:** Estimate a repayment mortgage payment and stress-test it at a higher rate.

## Instructions

1. Enter the loan amount, annual rate and term in years.
2. Calculate at the offered rate, then again two percentage points higher.
3. Check the stressed payment against your budget before committing.

## Inputs

| Input | Unit | Your value | Worked-example value |
|---|---|---|---|
| Loan amount | currency |  | 220,000 |
| Annual rate | % per year |  | 4.5% |
| Term | years |  | 25 |

## Formula

```text
Payment = P x r / (1 - (1 + r)^-n), r monthly, n = years x 12
```

## Worked example

1. At 4.5 percent, r = 0.00375 and n = 300, payment = 1,223 per month.
2. At 6.5 percent, r = 0.00542, payment = 1,485 per month.
3. The stress increase is about 263 per month.

## Interpreting the result

If the stressed payment breaks your budget, borrow less or fix for longer. This is an estimate, not mortgage advice.

## Common errors

- Forgetting insurance, property taxes and maintenance on top of the payment.
- Assuming the initial deal rate lasts the whole term.
- Ignoring fees added to the loan, which then earn interest.

## Your record

| Date | Inputs used | Result | Decision taken |
|---|---|---|---|
|  |  |  |  |

Repeat the calculation when inputs change materially, and keep the dated record so you can see which assumption moved the answer.
