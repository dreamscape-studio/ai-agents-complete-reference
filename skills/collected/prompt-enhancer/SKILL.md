---
name: prompt-enhancer
description: "Turn a weak draft prompt into a structured, production-grade instruction with an acceptance check."
license: MIT
---

# Prompt Enhancer

- Source: renky1025/agent-skills (prompt-enhancer)
- Author: Kangyao (renky1025)
- Licence: MIT
- Source URL: https://github.com/renky1025/agent-skills/blob/HEAD/prompt-enhancer/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

The user gives a draft instruction and wants it rewritten to be steadier and more accurate, with less rework. This skill writes the prompt; it does not execute the task the prompt describes. (English adaptation of a Chinese-language source skill.)

## Inputs

The original draft prompt (required), plus optional domain background, examples, audience, and output language.

## Steps

1. Structure the enhanced prompt in eight parts: role+goal, context, restate-to-align, think-first, execution requirements, explicit do-nots, self-critique, output and acceptance.
2. Apply the guiding ideas: clear role/goal, restate before acting, think before executing, explicit prohibitions, self-critique, consider alternative directions, give examples, supply full context.
3. Deliver three artefacts: the paste-ready enhanced prompt, a before/after table (weakness in the draft -> enhancement applied), and usage notes (placeholders and trimmable gates).
4. Keep placeholders visible where only the user can supply facts; do not invent them.

## Outputs

A paste-ready strong prompt, an enhancement comparison table, and usage notes.

## Limits and pitfalls

A stronger prompt reduces ambiguity; it does not guarantee a correct result or replace missing facts.
