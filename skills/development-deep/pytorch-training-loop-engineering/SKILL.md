---
name: pytorch-training-loop-engineering
description: "Use when: PyTorch training unstable or GPU underutilised."
license: MIT
---

# PyTorch Training Loop Engineering

Category: ml-data

## When to use

PyTorch training unstable or GPU underutilised. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dataset
- Model
- Gpu type
- Batch size

## Steps

1. Use DataLoader num_workers with pin_memory and persistent_workers.
2. Mixed precision autocast with GradScaler for fp16, bf16 preferred where supported.
3. Gradient clipping and LR scheduler warmup for stability.
4. Checkpoint model, optimizer, scheduler and RNG state for resume.
5. Profile with torch.profiler to find data vs compute bottleneck.
6. Log metrics and configs to experiment tracker per run.

## Outputs

- Reproducible training loop with resumable checkpoints.

## Limits and pitfalls

- GPU utilisation low often means data pipeline starvation.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
