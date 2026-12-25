---
name: anomaly-detection-timeseries
description: "Use when: Metric anomalies need detection tuned to false-alarm tolerance."
license: MIT
---

# Anomaly Detection Timeseries

## When to use

Metric anomalies need detection tuned to false-alarm tolerance.

## Inputs

Metric history; incident labels if any; alert consumers.

## Steps

1. Model expected value with seasonality/trend context
2. Set thresholds by historical residual distribution
3. Suppress known-event windows (deploys, campaigns)
4. Evaluate precision on labeled incidents
5. Tune alert aggregation to avoid storms

## Output

Anomaly detector with measured precision.

## Quality checks

- Seasonality-aware
- precision measured
- storms prevented

## Limits

Fixed thresholds alarm every seasonal peak.
