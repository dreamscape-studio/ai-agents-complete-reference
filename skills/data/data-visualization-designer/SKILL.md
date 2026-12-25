---
name: data-visualization-designer
description: "Use when: Choosing and building honest, accessible charts for a dataset and audience."
license: MIT
---

# Data Visualization Designer

- Source: suhanr/next-gen-claude-skills (`data-visualization-designer`)
- Author: Suhanur Rahman (suhanr)
- Licence: MIT
- Source URL: https://github.com/suhanr/next-gen-claude-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Choosing and building honest, accessible charts for a dataset and audience.

## Inputs

Data, message/decision, audience, medium and size constraints.

## Steps

1. State the one message the chart must carry; pick the chart type that encodes it directly.
2. Use position/length encodings over area/angle where precision matters.
3. Label axes with units, start bar charts at zero, and show denominators for rates.
4. Make it accessible: sufficient contrast, colorblind-safe palette, direct labels over legends where possible, alt text.
5. Annotate the insight and source; remove chartjunk that does not carry data.
6. Verify rendered output at final size, not only in code.

## Outputs

Chart specification or rendered chart, alt text, source note, and design rationale.

## Limits and pitfalls

Do not truncate axes or use dual axes to exaggerate. A chart that needs a paragraph to decode has failed.
