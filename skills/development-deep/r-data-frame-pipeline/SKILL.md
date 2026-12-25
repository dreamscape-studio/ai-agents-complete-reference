---
name: r-data-frame-pipeline
description: "Use when: R analysis scripts are unreproducible and slow."
license: MIT
---

# R Data Frame Pipeline

Category: languages

## When to use

R analysis scripts are unreproducible and slow. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data sources
- Tidyverse usage
- Output format

## Steps

1. Use renv to lock package versions per project.
2. Pipe dplyr verbs with explicit column selection, avoid attach.
3. Read data with readr col_types specified, not guessed.
4. Set seed before sampling and record sessionInfo in output.
5. Vectorise instead of row loops; use data.table for large frames.
6. Render Quarto report from clean session to prove reproducibility.

## Outputs

- Reproducible R pipeline with locked packages.

## Limits and pitfalls

- Factors silently convert strings; check stringsAsFactors legacy code.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
