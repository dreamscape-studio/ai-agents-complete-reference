---
name: trend-forecasting-baseline
description: "Use when: Forecast needs honest baseline before complex models."
license: MIT
---

# Trend Forecasting Baseline

## When to use

Forecast needs honest baseline before complex models.

## Inputs

Historical series; horizon; accuracy metric.

## Steps

1. Start naive/seasonal-naive baselines
2. Evaluate with rolling-origin backtests, not single split
3. Add trend/seasonal model; beat baseline or stop
4. Produce prediction intervals, not point only
5. Monitor forecast error drift after deployment

## Output

Baseline-beating forecast with intervals.

## Quality checks

- Backtest rolling-origin
- intervals calibrated
- drift monitored

## Limits

Complex model worse than seasonal-naive is decoration.
