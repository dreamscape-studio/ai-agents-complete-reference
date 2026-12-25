---
name: time-series-forecasting-validation
description: "Use when: Forecasting model validation leaks future information."
license: MIT
---

# Time Series Forecasting Validation

Category: ml-data

## When to use

Forecasting model validation leaks future information. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Series frequency
- Horizon
- Exogenous variables

## Steps

1. Use rolling-origin backtesting, never random splits.
2. Features lagged strictly before forecast origin.
3. Compare against naive seasonal baseline honestly.
4. Prediction intervals via quantile models or conformal methods.
5. Handle holidays and promotions as known-future covariates.
6. Monitor forecast bias per horizon after deployment.

## Outputs

- Backtested forecaster beating seasonal naive.

## Limits and pitfalls

- In-sample fit says nothing about forecast skill.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
