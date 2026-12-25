---
name: backbone-marionette-legacy-care
description: "Use when: Backbone legacy app needs safe maintenance."
license: MIT
---

# Backbone Marionette Legacy Care

Category: frontend

## When to use

Backbone legacy app needs safe maintenance. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Views
- Models
- Event buses
- Test coverage

## Steps

1. Characterise behaviour with tests before touching views.
2. Fix zombie views: remove listeners on view close.
3. Introduce module bundling gradually around globals.
4. Replace jQuery AJAX scattered calls with central sync layer.
5. Extract new features as web components embedded in pages.
6. Document event catalogue to stop mystery triggers.

## Outputs

- Stabilised legacy Backbone with characterisation tests.

## Limits and pitfalls

- Undocumented global events make any change risky.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
