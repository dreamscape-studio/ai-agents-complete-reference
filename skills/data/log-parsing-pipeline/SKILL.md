---
name: log-parsing-pipeline
description: "Use when: Unstructured logs need parsing into queryable events."
license: MIT
---

# Log Parsing Pipeline

## When to use

Unstructured logs need parsing into queryable events.

## Inputs

Log samples; format variants; volume/retention.

## Steps

1. Inventory formats per source/version
2. Write parsers with named fields; test against samples incl. malformed lines
3. Route unparseable lines to dead-letter with samples
4. Extract timestamps to UTC with original offset kept
5. Measure parse success rate; alert on drops

## Output

Parsed event stream with dead-letter and success metrics.

## Quality checks

- Parse rate measured
- malformed routed not dropped
- timestamps normalized

## Limits

Regex that matches happy path only loses exactly the error lines that matter.
