---
name: embedded-rtos-task-design
description: "Use when: Firmware tasks starve or miss deadlines on RTOS."
license: MIT
---

# Embedded RTOS Task Design

Category: embedded

## When to use

Firmware tasks starve or miss deadlines on RTOS. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Rtos choice
- Task list
- Timing requirements

## Steps

1. Assign priorities by deadline monotonic analysis.
2. Keep ISRs short; defer work to tasks via queues.
3. Avoid priority inversion with mutex priority inheritance.
4. Size stacks from high-water mark measurements.
5. Use watchdog with per-task check-in supervision.
6. Profile CPU per task with trace tools like Tracealyzer.

## Outputs

- Deadline-meeting RTOS task set.

## Limits and pitfalls

- Adding tasks without schedulability analysis invites misses.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
