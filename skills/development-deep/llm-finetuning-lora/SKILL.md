---
name: llm-finetuning-lora
description: "Use when: Fine-tuning LLM for domain task with limited GPU."
license: MIT
---

# LLM Finetuning Lora

Category: ml-data

## When to use

Fine-tuning LLM for domain task with limited GPU. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Base model
- Dataset size
- Task type
- Gpu memory

## Steps

1. Format instruction data consistently with chat template.
2. LoRA rank and alpha chosen by dataset size; target attention+MLP modules.
3. Hold out eval set measuring task metric, not just loss.
4. Merge adapter or serve with vLLM LoRA support.
5. Check catastrophic forgetting on general benchmarks.
6. Deduplicate and quality-filter training examples aggressively.

## Outputs

- LoRA adapter with task eval improvement.

## Limits and pitfalls

- Fine-tuning cannot inject reliable factual knowledge; use RAG for facts.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
