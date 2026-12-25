---
name: voice-agent-conversation-design
description: "Use when: voice agent flows with interruption and confirmation handling."
license: MIT
---

# Voice Agent Conversation Design

Category: ai

## When to use

Reach for this skill when the work calls for voice agent flows with interruption and confirmation handling. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Task definition and quality bar
- Examples of good and bad output
- Data-privacy constraints for inputs

## Steps

1. Define the task, quality bar, and good/bad examples before choosing prompts or tools.
2. Build around voice agent flows with interruption and confirmation handling with a small test set you can re-run after every change.
3. Add grounding, citations, or human review wherever an error costs money or trust.
4. Verify callers can correct mistakes without restarting on held-out examples, not only on the demo cases.
5. Log prompt, model version, and cost per run so changes are attributable.
6. Ship with a fallback path for when the model is unavailable or unsure.

## Outputs

- Working setup with a re-runnable test set
- Quality/cost log per run
- Human-review and fallback procedure

## Limits

- Check input and output licence terms for commercial use.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
