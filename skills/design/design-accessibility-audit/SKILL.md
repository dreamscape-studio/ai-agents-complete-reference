---
name: design-accessibility-audit
description: "Use when reviewing a design for accessibility barriers before development or release."
license: MIT
---

# Design Accessibility Audit

## When to use

A site or app must serve users with visual, motor, or cognitive disabilities.

## Inputs

- Screens or pages to review
- Target standard such as WCAG level
- User tasks to walk through
- Assistive tech available for testing

## Steps

1. Check text contrast, size, and spacing against the target standard
2. Walk core tasks by keyboard and note focus visibility
3. Review labels, alt text needs, and heading order
4. Flag motion, flashing, and time limits
5. Rank findings by user impact with fix suggestions

## Output

An audit report with ranked findings and fixes.

## Quality checks

- Findings cite the exact screen and element
- Fixes are concrete, not generic advice
- Keyboard path tested, not assumed

## Limits

- An audit is not a legal compliance certification
- Use only fonts, images, and icons you have the rights to use; record licences with the project.
- Check the final design at real size on the real medium before calling it done.
