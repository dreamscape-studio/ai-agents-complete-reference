---
name: timezone-normalization
description: "Use when: Timestamps from multiple zones/DST need one timeline."
license: MIT
---

# Timezone Normalization

## When to use

Timestamps from multiple zones/DST need one timeline.

## Inputs

Timestamp fields; source zones; DST rules.

## Steps

1. Determine whether stored times are UTC, local, or naive-unknown
2. Convert known zones with DST-aware library
3. Flag ambiguous/nonexistent local times during DST transitions
4. Store UTC instant plus original zone for display
5. Test around DST boundaries explicitly

## Output

UTC timeline with DST edge cases flagged.

## Quality checks

- DST transitions tested
- naive times flagged not guessed
- zone retained

## Limits

Fixed UTC offsets break twice a year at DST.
