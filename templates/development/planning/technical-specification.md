# Technical Specification Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / planning

## Purpose

Define a feature's behavior, interfaces, and edge cases before building.

## When to Use

Before implementing anything non-trivial.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Problem and goals

[user outcome]

### 2. Non-goals

[explicitly out]

### 3. User flows

[happy path and errors]

### 4. Data model

[entities and fields]

### 5. API or interface changes

[endpoints and payloads]

### 6. Edge cases

[empty, duplicate, offline]

### 7. Rollout and metrics

[flags and success signals]

## Example / Filling Guidance

Guidance: write the error states first. They are where specs usually lie by omission.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Problem and goals" is complete enough for a reader with no prior context
- [ ] "Rollout and metrics" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
