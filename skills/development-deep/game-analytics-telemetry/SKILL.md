---
name: game-analytics-telemetry
description: "Use when: Game telemetry must answer design questions, not drown data."
license: MIT
---

# Game Analytics Telemetry

Category: game

## When to use

Game telemetry must answer design questions, not drown data. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Design questions
- Events
- Privacy consent

## Steps

1. Define events from questions: funnel, retention, difficulty.
2. Schema-version events with session and build identifiers.
3. Batch and compress uploads; respect offline play.
4. Anonymise and consent-gate per platform policy.
5. Build dashboards for D1 retention and level completion.
6. Validate events in debug builds with on-screen log.

## Outputs

- Telemetry answering named design questions.

## Limits and pitfalls

- Collecting everything creates cost and privacy risk.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
