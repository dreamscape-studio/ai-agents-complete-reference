---
name: shader-graph-optimization
description: "Use when: Custom shaders tank GPU frame time on target hardware."
license: MIT
---

# Shader Graph Optimization

Category: game

## When to use

Custom shaders tank GPU frame time on target hardware. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Shader source
- Target gpu
- Frame budget

## Steps

1. Profile with GPU capture: RenderDoc or platform tools.
2. Reduce texture samples and dependent reads in fragment stage.
3. Move computation to vertex shader where interpolation allows.
4. Avoid branches with divergent execution in pixel shaders.
5. Use half precision on mobile GPUs where quality allows.
6. Check shader variants count and compile stutter.

## Outputs

- Shader within GPU budget on target device.

## Limits and pitfalls

- Desktop GPU headroom hides mobile shader cost.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
