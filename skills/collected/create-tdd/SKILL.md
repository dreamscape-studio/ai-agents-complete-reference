---
name: create-tdd
description: "Generate a technical design document from a PRD and TRD, with grounded alternatives and tradeoffs."
license: MIT
---

# Create Tdd

- Source: justinyoo/skills (skills/create-tdd)
- Author: Justin Yoo
- Licence: MIT
- Source URL: https://github.com/justinyoo/skills/blob/HEAD/skills/create-tdd/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Designing how a system satisfies an approved PRD (product intent) and TRD (technical obligations). Here TDD means Technical Design Document, not test-driven development.

## Inputs

PRD, TRD, technical context/existing code, and any ADRs to reference.

## Steps

1. Establish both requirements baselines before drafting; investigate answers available in sources instead of asking the user to repeat them.
2. Inspect existing systems, then propose alternatives with explicit tradeoffs before recommending one.
3. Interview only about consequential gaps; keep a lean core document with conditional detail rather than an exhaustive template.
4. Reference ADRs without automatically creating them; a changed decision needs an explicitly authorized superseding record.
5. Do not implement code, change infrastructure, install dependencies, or publish merely because design generation was requested; propose evidence-gathering separately.

## Outputs

A requirements-led design document explaining how the solution satisfies the PRD/TRD, with alternatives and risks.

## Limits and pitfalls

A design document is not proof the design works; name the riskiest unknown and how it will be tested.
