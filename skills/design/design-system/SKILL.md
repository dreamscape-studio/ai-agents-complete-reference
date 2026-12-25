---
name: design-system
description: "Use when preserving or polishing interfaces through semantic tokens, shared components, and visual verification."
license: MIT
---

# Design System

- Source: ShayanSpiel/Skills
- Author: Shayan Spiel
- Licence: MIT
- Source URL: https://github.com/ShayanSpiel/Skills/blob/HEAD/skills/06-design-system/SKILL.md
- Copyright: Copyright (c) 2026 Shayan Spiel

> Adapted from the source above under the MIT licence. Attribution and copyright notice are preserved in this header. Bundled scripts, references, templates, and assets from the source repository are not included; follow the workflow text and recreate any helper files you need.

## When to use

Use when preserving or polishing interfaces through semantic tokens, shared components, and visual verification.

## Workflow

# Design System

## Customize This Skill

Before using this skill, you MUST:

1. **Fill in `tokens-reference.md`** with your actual CSS custom properties
2. **Replace `[YOUR_PRODUCT]`** with your product name
3. **Define your theme palette** - list all available themes
4. **Map your Tailwind utilities** to your semantic tokens
5. **Define your component patterns** - cards, buttons, sections, etc.
6. **Adjust verification commands** - map to your actual build/lint commands

## Mission

Preserve and polish the interface through semantic tokens, shared components, interaction contracts, theme mappings, and visual verification workflow.

## Scope

Owns: Implementation, review, refactor, component creation, layout changes, form/selection behavior, loading/error/success states, icons, typography, modals, popovers, drawers, animations, accessibility, themes, visual polish.

Does NOT own:
- Analytics implementation -> see `skills/05-analytics/`
- SEO metadata -> see `skills/04-seo/`
- Video creation -> see `skills/07-video-creation/`

## Reference files

Before editing UI, read:

- `tokens-reference.md` - your CSS custom property catalog
- Your component library (if you have one)
- Your theme configuration

---

## Core principle: Zero hardcoding

All colors, spacing, radii, and typography come from CSS custom properties or Tailwind utilities that map to tokens. No raw values.

### What "zero hardcoding" means

Bad:
```html
<div style="color: #ebdbb2; padding: 16px;">
```

Good:
```html
<div class="text-foreground p-4">
```

Bad:
```css
.card { background: #282828; border: 1px solid #504945; }
```

Good:
```css
.card { background: var(--panel); border: 1px solid var(--border); }
```

---

## Semantic color tokens

Every color in the system maps to a semantic purpose:

| Token | Use |
|---|---|
| `--background` | Page background |
| `--panel` | Card/section background |
| `--panel-raised` | Elevated card background |
| `--foreground` | Body text |
| `--foreground-strong` | Headings, strong text |
| `--foreground-muted` | Subtle text |
| `--primary` | Brand/accent color |
| `--primary-soft` | Primary at low opacity |
| `--border` | Default borders |
| `--border-strong` | Emphasized borders |
| `--success` | Success states |
| `--warning` | Warning states |
| `--destructive` | Error states |

See `tokens-reference.md` for the complete catalog.

---

## Border radius tokens

| Token | Use |
|---|---|
| `--radius-sm` | Small elements, tags |
| `--radius-md` | Cards, buttons, containers |
| `--radius-lg` | Large cards |
| `--radius-xl` | Hero containers |
| `--radius-pill` | Badges, pills |

---

## Font size tokens

| Token | Value |
|---|---|
| `--font-size-3xs` | 10px |
| `--font-size-2xs` | 11px |
| `--font-size-xs` | 12px |
| `--font-size-sm` | 14px |
| `--font-size-base` | 16px |
| `--font-size-lg` | 18px |
| `--font-size-xl` | 20px |
| `--font-size-2xl` | 24px |
| `--font-size-3xl` | 30px |
| `--font-size-4xl` | 36px |
| `--font-size-5xl` | 48px |

---

## Tailwind mappings

Use Tailwind utilities that map to tokens:

- `bg-background`, `bg-panel`, `bg-panel-raised`
- `text-foreground`, `text-foreground-strong`, `text-foreground-muted`
- `bg-primary`, `text-primary-foreground`
- `border-border`, `border-border-strong`
- `rounded-sm`, `rounded-md`, `rounded-lg`, `rounded-xl`, `rounded-full`
- `text-3xs`, `text-2xs`, `text-xs`, `text-sm`, `text-base`, etc.

---

## Component patterns

### Section structure

```astro
<section class="relative py-24 sm:py-32">
  <div class="mx-auto max-w-6xl px-6">
    <!-- SectionHeader + content -->
  </div>
</section>
```

For alternating backgrounds:
```astro
<section class="relative py-24 sm:py-32 overflow-hidden">
  <div class="absolute inset-0 bg-panel-deep/50"></div>
  <div class="relative mx-auto max-w-6xl px-6">
```

### Card pattern

```astro
<div class="rounded-md border border-border bg-panel p-5 transition-all hover:border-border-strong hover:bg-panel-raised">
  <div class="flex h-9 w-9 items-center justify-center rounded-md bg-{color}-soft mb-3">
    <i class="bx bx-{icon} text-{color} icon-xl"></i>
  </div>
  <h3 class="text-sm font-semibold text-foreground-strong mb-1">Title</h3>
  <p class="text-xs text-muted-foreground leading-relaxed">Description</p>
</div>
```

### Button patterns

Primary:
```astro
<a href="..." class="inline-flex items-center justify-center rounded-md bg-primary text-primary-foreground px-6 h-11 text-sm font-semibold hover:brightness-110 active:brightness-95 transition-all">
```

Secondary:
```astro
<a href="..." class="inline-flex items-center justify-center rounded-md border border-border bg-panel px-6 h-11 text-sm font-medium hover:bg-panel-raised hover:border-border-strong transition-all">
```

---

## Interaction contracts

Every interactive element must define:

| State | Behavior |
|---|---|
| Resting | Default appearance |
| Hover | Visual feedback (brightness, border, background) |
| Active/Pressed | Feedback on click |
| Focus | Keyboard accessibility (focus ring) |
| Disabled | Visual indication, no interaction |
| Loading | Spinner or shimmer |
| Success | Confirmation feedback |
| Warning | Caution feedback |
| Error | Error feedback |
| Empty | No-data state |

---

## Theme architecture

Define your themes as CSS custom property sets:

```css
[data-theme="dark"] {
  --background: #1a1a1a;
  --panel: #242424;
  --foreground: #e0e0e0;
  /* ... */
}

[data-theme="light"] {
  --background: #ffffff;
  --panel: #f5f5f5;
  --foreground: #1a1a1a;
  /* ... */
}
```

Rules:
- Every theme must define ALL semantic tokens
- Theme toggle must persist across sessions
- Respect `prefers-color-scheme` for initial theme
- No theme-specific hardcoding in components

---

## Reduced motion

All animations must respect `prefers-reduced-motion: reduce`:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## Accessibility

- All interactive elements must be keyboard accessible
- Focus states must be visible
- Color contrast must meet WCAG AA (4.5:1 for text)
- Images must have alt text
- Forms must have labels
- ARIA attributes must be correct

---

## Verification

### Automated

```bash
npm run typecheck
npm run lint
npm run build
```

### Manual

1. Check all states (resting, hover, active, focus, disabled, loading, success, warning, error, empty)
2. Verify dark/light/monochrome themes
3. Test keyboard navigation
4. Test with screen reader
5. Check color contrast
6. Verify responsive behavior
7. Test reduced motion

---

## Output rules

After completing UI work, report:

- Component changed
- Token owner (theme palette, semantic token, shared primitive, composition component, page code)
- States verified
- Accessibility checked
- Themes verified
- Checks ran

## Limits

- This is an adapted text-only version; verify any tool, script, file path, price, law, or current fact against the original source and primary sources before acting.
- Do not invent missing inputs, references, metrics, or outcomes; state what is unknown.
- For legal, financial, medical, tax, or other regulated decisions, use this only as preparation and get qualified professional advice.
