---
name: which-chart
description: "Use when: Recommending the right chart type for given data and use case."
license: MIT
---

# Which Chart

- Source: mostafa-drz/claude-skills (`which-chart`)
- Author: mostafa-drz
- Licence: MIT
- Source URL: https://github.com/mostafa-drz/claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Recommending the right chart type for given data and use case.

## Inputs

Data shape, comparison or trend to show, audience, constraints.

## Steps

1. Identify the task: compare, trend, distribution, relationship, composition, or flow.
2. Check variable types and counts; eliminate chart types the data cannot support.
3. Recommend one primary chart with alternatives, drawn or sketched from the actual rows when possible.
4. State what each option hides as well as what it shows.
5. Give axis, scale, and labeling guidance for the chosen chart.

## Outputs

One recommended chart, alternatives with trade-offs, and labeling guidance.

## Limits and pitfalls

Ask at most a few clarifying questions. Do not recommend pie/donut charts for precise comparison of many categories.
