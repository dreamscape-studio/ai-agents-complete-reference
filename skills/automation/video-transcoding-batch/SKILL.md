---
name: video-transcoding-batch
description: "Use when converting batches of videos to delivery formats and resolutions."
license: MIT
---

# Video Transcoding Batch

## When to use

Many videos need platform-ready versions.

## Inputs

- Source videos
- Target formats and resolutions
- Caption handling
- Storage for outputs

## Steps

1. Define encoding presets per platform
2. Queue jobs with priority and overnight scheduling
3. Verify audio sync and captions survive conversion
4. Compare output sizes and quality on samples
5. Archive masters separately from delivery files

## Output

Transcoded batches with verified sync and captions.

## Quality checks

- Audio sync verified after conversion
- Captions preserved
- Masters archived separately

## Limits

- Transcoding from compressed sources loses quality
- Start from masters
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
