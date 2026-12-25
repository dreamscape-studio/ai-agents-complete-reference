---
name: physics-measurement-uncertainty-analysis
description: Quantify measurement uncertainty, propagation, and significant figures in results.
license: MIT
---

# Measurement Uncertainty Analysis

Category: sciences / physics

## When to use
Experimental results need honest error bars and defensible precision.

## Inputs
- Raw readings
- instrument resolutions
- formula linking quantities

## Steps
1. Separate random scatter from systematic offsets in the data.
2. Estimate standard uncertainty from repeats or instrument resolution.
3. Propagate uncertainties through the formula using partial derivatives or extremes.
4. Round the result to match the uncertainty's precision.
5. Compare against accepted values in units of combined uncertainty.
6. State which contribution dominates and how to reduce it.

## Outputs
Result with propagated uncertainty and dominant-source note.

## Limits and pitfalls
Do not inflate precision; uncertainty statements must reflect the actual method used.
