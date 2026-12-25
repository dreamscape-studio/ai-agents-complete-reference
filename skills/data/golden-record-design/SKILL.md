---
name: golden-record-design
description: "Use when: Master data needs one trusted record per entity from many sources."
license: MIT
---

# Golden Record Design

## When to use

Master data needs one trusted record per entity from many sources.

## Inputs

Source systems; entity attributes; stewardship process.

## Steps

1. Rank sources per attribute, not globally
2. Define survivorship and conflict-resolution rules
3. Assign stewardship: who resolves queued conflicts
4. Version golden records; keep source lineage per attribute
5. Measure conflict queue aging

## Output

Golden record rules with lineage and stewardship.

## Quality checks

- Per-attribute source ranking
- lineage kept
- conflicts owned

## Limits

One source winning all attributes imports its worst fields too.
