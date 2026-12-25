---
name: chatbot-fallback-escalation-design
description: "Use when: fallback and human-escalation paths for support chatbots."
license: MIT
---

# Chatbot Fallback Escalation Design

Category: ai

## When to use

Reach for this skill when the work calls for fallback and human-escalation paths for support chatbots. It gives a concrete, checkable path rather than general advice, and it ends with evidence that the result works.

## Inputs

- Task definition and quality bar
- Examples of good and bad output
- Data-privacy constraints for inputs

## Steps

1. Define the task, quality bar, and good/bad examples before choosing prompts or tools.
2. Build around fallback and human-escalation paths for support chatbots with a small test set you can re-run after every change.
3. Add grounding, citations, or human review wherever an error costs money or trust.
4. Verify unanswerable questions escalate with context attached on held-out examples, not only on the demo cases.
5. Log prompt, model version, and cost per run so changes are attributable.
6. Ship with a fallback path for when the model is unavailable or unsure.

## Outputs

- Working setup with a re-runnable test set
- Quality/cost log per run
- Human-review and fallback procedure

## Limits

- Model updates change behaviour; re-run the test set after upgrades.
- Verify tool versions and platform rules against current documentation before relying on version-specific details.
