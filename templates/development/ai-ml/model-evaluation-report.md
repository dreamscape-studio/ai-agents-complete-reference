# Model Evaluation Report Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / ai-ml

## Purpose

Report how a model or prompt version performed on a test set.

## When to Use

Before adopting a model or prompt change.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Test set

[size and source]

### 2. Metrics

[accuracy, latency, cost]

### 3. Results table

[per category]

### 4. Failure examples

[representative cases]

### 5. Comparison

[versus current version]

### 6. Recommendation

[adopt, tune, or reject]

## Example / Filling Guidance

Example: overall accuracy up 3 points but refusals doubled on billing questions, so recommendation is tune first.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Test set" is complete enough for a reader with no prior context
- [ ] "Recommendation" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
