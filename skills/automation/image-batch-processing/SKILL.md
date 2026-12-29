---
name: image-batch-processing
description: "Use when resizing, converting, or watermarking many images in one automated pass."
license: MIT
---

# Image Batch Processing

## When to use

Hundreds of images need identical treatment.

## Inputs

- Image set
- Target sizes and formats
- Watermark rules
- Output folders

## Steps

1. Work on copies, never originals
2. Define presets per destination: web, print, thumbnail
3. Preview the preset on three varied images
4. Batch process with progress and error reporting
5. Spot-check outputs including portrait and panorama shots

## Output

Processed image sets per destination preset.

## Quality checks

- Originals untouched
- Spot checks pass for varied orientations
- Errors reported per file

## Limits

- Batch tools strip metadata
- Preserve copyright fields if needed
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
