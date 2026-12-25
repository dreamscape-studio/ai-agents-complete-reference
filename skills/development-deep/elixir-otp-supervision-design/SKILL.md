---
name: elixir-otp-supervision-design
description: "Use when: Elixir processes crash and take the system down."
license: MIT
---

# Elixir Otp Supervision Design

Category: languages

## When to use

Elixir processes crash and take the system down. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Process topology
- Restart strategy
- State recovery

## Steps

1. Design supervision tree: one_for_one for independent workers.
2. Use GenServer only when state or serialisation is required.
3. Keep state rebuildable from DB or events after restart.
4. Set max_restarts intensity to avoid restart storms.
5. Use DynamicSupervisor for per-connection or per-room processes.
6. Observe with :observer and telemetry events on restarts.

## Outputs

- Supervision tree with bounded restart behaviour.

## Limits and pitfalls

- Let-it-crash works only if state recovery is designed.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
