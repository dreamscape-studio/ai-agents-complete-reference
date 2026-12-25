---
name: opencv-python-image-processing
description: "Use when: a Python task using OpenCV Python Image Processing, covering thresholding, contours, feature detection, and video capture."
license: MIT
---

# OpenCV Python Image Processing

Category: languages-frameworks

## When to use

A Python task using OpenCV Python Image Processing, covering thresholding, contours, feature detection, and video capture.

## Inputs

Input data or files, Python version, expected output format, and performance constraints.

## Steps

1. Create an isolated environment and pin OpenCV Python Image Processing plus dependencies in a lockfile or requirements file.
2. Prototype on a small sample using thresholding, contours, feature detection, and video capture, checking shapes, types, and edge cases interactively.
3. Move proven steps into functions with type hints and docstrings; keep notebooks for exploration only.
4. Handle missing, malformed, and empty inputs explicitly instead of assuming clean data.
5. Add tests with tiny fixture data that cover the transformations end to end.
6. Profile before optimizing; vectorize or chunk only where measurements show a bottleneck.

## Outputs

A reproducible script or module with pinned dependencies, tests, and documented inputs and outputs.

## Limits and pitfalls

Silent dtype coercion and index misalignment cause wrong-but-plausible results: assert shapes and totals at each stage, and never trust a result you cannot reconcile.
