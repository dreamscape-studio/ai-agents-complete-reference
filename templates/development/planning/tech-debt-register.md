# Tech Debt Register Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / planning

## Purpose

Track known debt with cost, risk, and payoff plan.

## When to Use

When debt is identified but not fixed immediately.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Debt item

[location and description]

### 2. Type

[code, test, infra, docs]

### 3. Cost of carrying

[slowdowns or incidents]

### 4. Risk if ignored

[failure mode]

### 5. Payoff estimate

[effort to fix]

### 6. Trigger

[when it must be addressed]

## Example / Filling Guidance

Guidance: debt without a carrying cost is just code you dislike. Record the cost.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Debt item" is complete enough for a reader with no prior context
- [ ] "Trigger" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source
