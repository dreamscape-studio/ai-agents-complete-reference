---
name: unit-conversion-audit
description: "Use when: Measurements mix metric/imperial or scales; conversions suspect."
license: MIT
---

# Unit Conversion Audit

## When to use

Measurements mix metric/imperial or scales; conversions suspect.

## Inputs

Fields with units; source systems; expected ranges.

## Steps

1. Inventory unit per source field; find unitless ambiguous fields
2. Apply conversions with exact factors; document each
3. Range-check converted values against physical plausibility
4. Spot-check known reference values end to end
5. Store canonical unit plus original value/unit

## Output

Audited conversions with plausibility checks.

## Quality checks

- Factors documented
- ranges plausible
- originals retained

## Limits

Unitless numbers from mixed sources are guilty until proven.
