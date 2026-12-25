---
name: og-image-generation
description: "Use when generating Open Graph or social preview images from HTML templates."
license: MIT
---

# Og Image Generation

- Source: ShayanSpiel/Skills
- Author: Shayan Spiel
- Licence: MIT
- Source URL: https://github.com/ShayanSpiel/Skills/blob/HEAD/skills/10-og-image-generation/SKILL.md
- Copyright: Copyright (c) 2026 Shayan Spiel

> Adapted from the source above under the MIT licence. Attribution and copyright notice are preserved in this header. Bundled scripts, references, templates, and assets from the source repository are not included; follow the workflow text and recreate any helper files you need.

## When to use

Use when generating Open Graph or social preview images from HTML templates.

## Workflow

# OG Image Generation

## Customize This Skill

Before using this skill, you MUST:

1. **Replace `[YOUR_PRODUCT]`** with your product name
2. **Replace `[YOUR_URL]`** with your website URL
3. **Update the color tokens** in the HTML template with your brand colors
4. **Update the font** with your brand font
5. **Install dependencies**: `npm install puppeteer`
6. **Define your page-to-image mapping** - which pages get unique OG images

## Mission

Generate consistent, on-brand Open Graph images from HTML templates using Puppeteer. Every page gets a unique OG image that matches the design system.

## Scope

Owns: OG image generation, HTML-to-image rendering, template design, batch rendering, page-specific customization.

Does NOT own:
- Design tokens -> see `skills/06-design-system/`
- SEO metadata -> see `skills/04-seo/`
- Video creation -> see `skills/07-video-creation/`

## Reference files

Before generating OG images, read:

- Your design tokens (see `skills/06-design-system/tokens-reference.md`)
- Your SEO setup (see `skills/04-seo/SKILL.md`)

---

## How it works

1. **HTML template** defines the OG image layout (1200x630px)
2. **Puppeteer renders** the HTML in headless Chrome
3. **Screenshot** captures the rendered page as PNG
4. **Batch script** generates images for all pages

---

## Requirements

| Tool | Install | Purpose |
|---|---|---|
| Node.js | `brew install node` | Runtime |
| Puppeteer | `npm install puppeteer` | Headless Chrome for rendering |

---

## OG image template

### Standard dimensions

- Width: 1200px
- Height: 630px
- Format: PNG
- Max file size: 300KB (optimize if larger)

### Template structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1200">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    width: 1200px;
    height: 630px;
    font-family: 'Outfit', system-ui, sans-serif;
    background: var(--bg);
    color: var(--fg);
    overflow: hidden;
  }

  .container {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 80px;
    position: relative;
  }

  .grid-bg {
    position: absolute;
    inset: 0;
    background-image:
      linear-gradient(var(--border) 1px, transparent 1px),
      linear-gradient(90deg, var(--border) 1px, transparent 1px);
    background-size: 64px 64px;
    opacity: 0.15;
  }

  .glow-blob {
    position: absolute;
    width: 300px;
    height: 300px;
    border-radius: 50%;
    background: radial-gradient(closest-side, var(--primary), transparent 72%);
    opacity: 0.3;
    filter: blur(60px);
    top: 20%;
    right: 15%;
  }

  .accent-bar {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, var(--primary), var(--accent));
  }

  .label {
    font-size: 16px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--primary);
    margin-bottom: 16px;
    position: relative;
    z-index: 1;
  }

  .title {
    font-size: 52px;
    font-weight: 800;
    line-height: 1.1;
    color: var(--fg-strong);
    max-width: 700px;
    position: relative;
    z-index: 1;
  }

  .subtitle {
    font-size: 20px;
    font-weight: 400;
    color: var(--fg-muted);
    margin-top: 16px;
    max-width: 600px;
    position: relative;
    z-index: 1;
  }

  .brand {
    position: absolute;
    bottom: 40px;
    left: 80px;
    font-size: 18px;
    font-weight: 700;
    color: var(--fg-strong);
    z-index: 1;
  }
</style>
</head>
<body>
  <div class="container">
    <div class="grid-bg"></div>
    <div class="glow-blob"></div>
    <div class="accent-bar"></div>

    <p class="label">{{LABEL}}</p>
    <h1 class="title">{{TITLE}}</h1>
    <p class="subtitle">{{SUBTITLE}}</p>

    <p class="brand">{{BRAND}}</p>
  </div>
</body>
</html>
```

### Template variables

| Variable | Description | Example |
|---|---|---|
| `{{LABEL}}` | Category or tag | "Journey" / "AI & Agents" |
| `{{TITLE}}` | Page title | "Gates Not Models" |
| `{{SUBTITLE}}` | Page description | "Why your AI agents produce garbage..." |
| `{{BRAND}}` | Your product name | "[YOUR_PRODUCT]" |

---

## Rendering script

```javascript
// scripts/generate-og.mjs
import puppeteer from "puppeteer";
import { readFileSync, writeFileSync, existsSync } from "fs";
import { resolve } from "path";

const TEMPLATE_PATH = resolve("src/og-templates/og-base.html");
const OUTPUT_DIR = resolve("public/assets/og");

const pages = [
  { slug: "homepage", label: "[YOUR_PRODUCT]", title: "[YOUR_TAGLINE]", subtitle: "[YOUR_DESCRIPTION]" },
  { slug: "about", label: "About", title: "About [YOUR_PRODUCT]", subtitle: "[YOUR_ABOUT_DESCRIPTION]" },
  // Add all your pages here
];

async function generateOG() {
  const template = readFileSync(TEMPLATE_PATH, "utf-8");

  const browser = await puppeteer.launch({
    headless: true,
    args: ["--no-sandbox", "--disable-setuid-sandbox"],
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1200, height: 630 });

  for (const p of pages) {
    const html = template
      .replace("{{LABEL}}", p.label)
      .replace("{{TITLE}}", p.title)
      .replace("{{SUBTITLE}}", p.subtitle)
      .replace("{{BRAND}}", "[YOUR_PRODUCT]");

    await page.setContent(html, { waitUntil: "networkidle0" });

    const outputPath = resolve(OUTPUT_DIR, `${p.slug}.png`);
    await page.screenshot({ path: outputPath, type: "png" });

    console.log(`Generated: ${outputPath}`);
  }

  await browser.close();
}

generateOG().catch(console.error);
```

---

## Batch rendering

For multiple pages:

```bash
node scripts/generate-og.mjs
```

### Output structure

```
public/assets/og/
 homepage.png
 about.png
 features.png
 notes/
    my-post-1.png
    my-post-2.png
 ...
```

---

## Design integration

OG images must match your design system:

1. Use the same color tokens as your website
2. Use the same font as your website
3. Use the same visual language (grid, glow blobs, accent bars)
4. Maintain consistency across all OG images

---

## Per-page customization

For notes/articles, generate unique OG images:

```javascript
// In your build script
const notePages = notes.map(note => ({
  slug: `notes/${note.slug}`,
  label: note.data.category,
  title: note.data.title,
  subtitle: note.data.description,
}));
```

---

## Verification

### Automated

```bash
node scripts/generate-og.mjs
```

### Manual

1. Check all pages have OG images
2. Verify dimensions are exactly 1200x630
3. Check file sizes are under 300KB
4. Verify text is readable at small sizes (social previews)
5. Test with Facebook Sharing Debugger
6. Test with Twitter Card Validator

---

## Output rules

After generating OG images, report:

- Pages generated
- Image dimensions
- File sizes
- Any rendering issues
- Social preview test results

## Limits

- This is an adapted text-only version; verify any tool, script, file path, price, law, or current fact against the original source and primary sources before acting.
- Do not invent missing inputs, references, metrics, or outcomes; state what is unknown.
- For legal, financial, medical, tax, or other regulated decisions, use this only as preparation and get qualified professional advice.
