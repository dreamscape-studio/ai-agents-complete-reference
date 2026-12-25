---
name: audio-interface-latency-tuning
description: "Use when: buffer size and driver tuning for low-latency monitoring."
license: MIT
---

# Audio Interface Latency Tuning

Category: audio

## When to use

Reach for this skill when the work calls for buffer size and driver tuning for low-latency monitoring. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Target format, loudness, and sample rate
- Cleanest available source recording
- Delivery platform specifications

## Steps

1. Define the target first: format, loudness, sample rate, and delivery platform.
2. Fix gain staging and obvious source problems before any processing chain.
3. Apply the core work, buffer size and driver tuning for low-latency monitoring, in small reversible steps with bypass comparisons.
4. Verify round-trip latency is playable with no dropouts on headphones and on a small speaker at low volume.
5. Edit breaths, silences, and fades so every join is inaudible; label regions.
6. Export master plus delivery copies with metadata; back up the session.

## Outputs

- Master file and delivery-format copies
- Loudness/peak report for the delivery spec
- Backed-up session with labelled regions

## Limits

- Ear fatigue lies; take breaks and compare against a reference.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
