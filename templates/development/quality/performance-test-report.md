# Performance Test Report Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / quality

## Purpose

Report load and latency results against targets.

## When to Use

After performance testing a change or release.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Scenario

[users, ramp, duration]

### 2. Targets

[latency and error budgets]

### 3. Results

[percentiles, not just averages]

### 4. Bottlenecks

[where time went]

### 5. Comparison

[versus previous run]

### 6. Recommendations

[fixes ranked]

## Example / Filling Guidance

Example: p95 latency 420ms against a 500ms target, bottleneck is one unindexed query.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Scenario" is complete enough for a reader with no prior context
- [ ] "Recommendations" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
