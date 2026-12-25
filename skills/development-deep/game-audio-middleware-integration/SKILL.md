---
name: game-audio-middleware-integration
description: "Use when: Game audio needs adaptive music and mixing control."
license: MIT
---

# Game Audio Middleware Integration

Category: game

## When to use

Game audio needs adaptive music and mixing control. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Audio events
- Middleware choice
- Platforms

## Steps

1. Integrate FMOD or Wwise with event-driven playback.
2. Define RTPCs for intensity, health, environment parameters.
3. Set up buses and ducking for dialogue clarity.
4. Stream long music, load short SFX into memory banks.
5. Profile voice count and CPU in middleware profiler.
6. Test with headphones, TV speakers and muted states.

## Outputs

- Adaptive audio system integrated and profiled.

## Limits and pitfalls

- Middleware licensing terms vary by budget and platform.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
