---
name: signal-processing-dsp-filters
description: "Use when: Sensor data noisy; DSP filter design needed."
license: MIT
---

# Signal Processing DSP Filters

Category: embedded

## When to use

Sensor data noisy; DSP filter design needed. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Sample rate
- Signal band
- Latency allowance

## Steps

1. Characterise noise spectrum with FFT of recorded data.
2. Choose FIR for linear phase or IIR for efficiency.
3. Design coefficients with scipy.signal and verify response.
4. Implement fixed-point carefully checking overflow headroom.
5. Measure group delay impact on control loop stability.
6. Validate against recorded real-world signals.

## Outputs

- Filter meeting noise and latency specs.

## Limits and pitfalls

- Filtering cannot recover aliased signals; anti-alias in hardware.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
