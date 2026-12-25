---
name: computer-vision-yolo-deployment
description: "Use when: Object detection model deployment to edge device."
license: MIT
---

# Computer Vision Yolo Deployment

Category: ml-data

## When to use

Object detection model deployment to edge device. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Model size
- Target hardware
- Fps requirement

## Steps

1. Export YOLO to ONNX then TensorRT or CoreML per platform.
2. Quantise INT8 with calibration dataset representative of scenes.
3. Preprocess letterbox resize matching training exactly.
4. NMS thresholds tuned per class precision/recall needs.
5. Benchmark end-to-end latency including camera capture.
6. Fallback model smaller when thermal throttling detected.

## Outputs

- Edge detection meeting FPS and accuracy targets.

## Limits and pitfalls

- Benchmark dataset accuracy drops under real lighting changes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
