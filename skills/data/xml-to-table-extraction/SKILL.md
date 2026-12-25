---
name: xml-to-table-extraction
description: "Use when: XML feeds must land as relational tables with attributes preserved."
license: MIT
---

# XML To Table Extraction

## When to use

XML feeds must land as relational tables with attributes preserved.

## Inputs

XML samples; XSD if available; target schema.

## Steps

1. Map elements/attributes to columns; note repeating groups
2. Handle namespaces explicitly in paths
3. Decide child tables for repeating elements vs concatenation
4. Validate against XSD or inferred schema per batch
5. Preserve document order/IDs for traceability

## Output

Relational extraction with repeating groups as child tables.

## Quality checks

- Namespaces handled
- repeating groups modeled
- batch validation on

## Limits

Flattening repeating elements into comma lists destroys queryability.
