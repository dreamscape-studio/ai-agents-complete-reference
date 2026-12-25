---
name: late-arriving-data-handling
description: "Use when: Events arrive late/out of order; aggregates must stay correct."
license: MIT
---

# Late Arriving Data Handling

## When to use

Events arrive late/out of order; aggregates must stay correct.

## Inputs

Event lateness distribution; aggregation windows; SLAs.

## Steps

1. Measure lateness distribution from real data
2. Set allowed lateness/watermark per stream
3. Restate affected partitions when late data lands
4. Communicate provisional vs final numbers to consumers
5. Monitor late fraction trend

## Output

Late-data policy with restatement process.

## Quality checks

- Lateness measured
- provisional labeling
- restatement automated

## Limits

Final numbers published before late data arrives get quietly wrong.
