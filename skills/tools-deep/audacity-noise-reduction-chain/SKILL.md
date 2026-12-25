---
name: audacity-noise-reduction-chain
description: "Use when: a noise-profile reduction chain that avoids underwater artifacts."
license: MIT
---

# Audacity Noise Reduction Chain

Category: audio

## When to use

Reach for this skill when the work calls for a noise-profile reduction chain that avoids underwater artifacts. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Target format, loudness, and sample rate
- Cleanest available source recording
- Delivery platform specifications

## Steps

1. Define the target first: format, loudness, sample rate, and delivery platform.
2. Fix gain staging and obvious source problems before any processing chain.
3. Apply the core work, a noise-profile reduction chain that avoids underwater artifacts, in small reversible steps with bypass comparisons.
4. Verify silences are clean and voice timbre is unchanged on headphones and on a small speaker at low volume.
5. Edit breaths, silences, and fades so every join is inaudible; label regions.
6. Export master plus delivery copies with metadata; back up the session.

## Outputs

- Master file and delivery-format copies
- Loudness/peak report for the delivery spec
- Backed-up session with labelled regions

## Limits

- Processing cannot repair clipped or badly echoing source audio.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
