---
name: audio-level-normalization
description: "Use when balancing loudness across audio files, episodes, or clips."
license: MIT
---

# Audio Level Normalization

## When to use

Audio volumes jump between files or segments.

## Inputs

- Audio files
- Target loudness standard
- True-peak ceiling
- Delivery format

## Steps

1. Measure integrated loudness of each file
2. Adjust gain to the target, respecting true-peak limits
3. Check quiet intros and loud peaks after adjustment
4. Listen across file boundaries for jumps
5. Document settings for future batches

## Output

Normalised audio files with measurement report.

## Quality checks

- Loudness consistent across files
- No clipping introduced
- Boundaries checked by ear

## Limits

- Loudness targets differ by platform
- Confirm current values
- Publish or share media only with the consent of identifiable people and rights for music, clips, and images.
- Keep original masters backed up separately from edited and exported versions.
