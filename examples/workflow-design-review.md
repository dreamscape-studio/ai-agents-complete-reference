# Screenshot-based UI review and fix list

> Category: Design. Part of the unofficial Muse reference — worked examples. Availability of any capability varies by plan, region, connected accounts, and permissions. Adapt every prompt with your real details, and keep a human check before anything is sent, published, paid, or signed.

## Scenario

A designer and developer review a mobile checkout flow from screenshots, fix hierarchy and accessibility issues, and document states before handoff.

## Inputs to prepare

- Screenshots at phone width, light and dark mode
- The flow's job and primary action per screen
- Brand tokens: colour roles, type scale, spacing

## Workflow

### Step 1

Prompt:

> Review these screenshots: hierarchy, alignment, contrast, touch targets, ranked fixes.

Expected output: Findings with measurements where possible and the three highest-value fixes first.

### Step 2

Prompt:

> Design the missing states: empty cart, payment error, offline, success, with copy.

Expected output: State designs plus microcopy that helps recovery.

### Step 3

Prompt:

> Check accessibility: contrast ratios, focus order, labels, text scaling behaviour.

Expected output: Accessibility report with pass/fail per criterion.

### Step 4

Prompt:

> Write the handoff note: components, states, responsive behaviour, open questions.

Expected output: Handoff document engineering can build from without guessing.

## Verification checklist

- [ ] Re-screenshot after fixes at the same sizes and compare
- [ ] Test with real content lengths, including long names and addresses
- [ ] Verify contrast with a tool, not by eye

## Limits and approvals

- Generated mockups can hide impossible layouts; real content decides
- Font and icon licences must cover commercial use

## Variations

- Web variant: add keyboard navigation and breakpoint checks
- Brand variant: audit assets for token consistency across channels

---

[Back to the examples index](README.md)
