---
name: seo
description: "Use when setting, reviewing, or preserving crawlability, metadata, structured data, sitemaps, redirects, and internal linking."
license: MIT
---

# Seo

- Source: ShayanSpiel/Skills
- Author: Shayan Spiel
- Licence: MIT
- Source URL: https://github.com/ShayanSpiel/Skills/blob/HEAD/skills/04-seo/SKILL.md
- Copyright: Copyright (c) 2026 Shayan Spiel

> Adapted from the source above under the MIT licence. Attribution and copyright notice are preserved in this header. Bundled scripts, references, templates, and assets from the source repository are not included; follow the workflow text and recreate any helper files you need.

## When to use

Use when setting, reviewing, or preserving crawlability, metadata, structured data, sitemaps, redirects, and internal linking.

## Workflow

# SEO

## Customize This Skill

Before using this skill, you MUST:

1. **Replace `[YOUR_PRODUCT]`** with your product name
2. **Replace `[YOUR_URL]`** with your website URL
3. **Update the route table** - list your actual routes and their purposes
4. **Update the structured data schema map** - define what schema each page type needs
5. **Adjust the protected scope** - define which files must not be modified
6. **Update verification commands** - map to your actual build/lint commands

## Mission

Set, review, and preserve crawlability, indexability, canonicalization, hreflang, metadata, structured data, sitemap, robots, redirects, internal linking, image SEO, on-page semantic structure, and search-intent mapping.

## Scope

Owns: crawlability, canonicalization, hreflang, metadata, sitemap, robots, redirects, status codes, internal linking, structured data (JSON-LD), Search Console, image SEO, headings, search intent, SEO validation.

Does NOT own:
- Analytics implementation -> see `skills/05-analytics/`
- Editorial voice -> see `skills/01-content-writing-en/`
- Consent behavior -> see `skills/05-analytics/`

## Reference files

Before editing SEO, read:

- Your site configuration (routes, URLs, locale settings)
- Your analytics setup (see `skills/05-analytics/`)
- Your content writing skills (for on-page copy quality)

---

## Non-negotiable invariants

Every indexable page MUST have:

1. Non-empty, unique `<title>` (50-60 chars recommended)
2. Unique `<meta description>` (150-160 chars recommended)
3. `<link rel="canonical">` pointing to the canonical URL
4. Correct `robots` meta (index/follow unless explicitly noindex)
5. Complete Open Graph tags: `og:title`, `og:description`, `og:url`, `og:image`, `og:type`
6. Complete Twitter Card tags
7. Correct `lang` and `dir` attributes on `<html>`
8. `google-site-verification` meta tag

---

## Metadata validation

### Required (build failures)

- Title non-empty and unique
- Description non-empty and unique
- Canonical URL present and valid
- OG tags complete
- Correct locale attributes

### Recommended (warnings)

- Title length 50-60 chars
- Description length 150-160 chars
- OG image dimensions 1200x630
- Twitter card type specified

---

## Structured data

### Per-page schema map

Define your schema per page type:

| Page type | Schema |
|---|---|
| Homepage | WebSite, Organization/Person |
| About | AboutPage, Person/Organization |
| Features | WebPage, BreadcrumbList |
| Notes/articles | BlogPosting, BreadcrumbList |
| Contact | ContactPage, BreadcrumbList |

### Schema rules

- Use JSON-LD format
- Include `@context: "https://schema.org"`
- Include `@type` and required properties
- Validate with Google Rich Results Test
- Include `breadcrumb` structured data on all pages

---

## Hreflang

If your site is multilingual:

- Every page must have reciprocal hreflang tags (EN -> FA, FA -> EN)
- Use absolute URLs
- Self-canonicalize (the x-default should point to the canonical version)
- Validate: no missing targets, no asymmetric targets, no broken targets

Example:
```html
<link rel="alternate" hreflang="en" href="https://[YOUR_URL]/page/" />
<link rel="alternate" hreflang="fa" href="https://[YOUR_URL]/fa/page/" />
<link rel="alternate" hreflang="x-default" href="https://[YOUR_URL]/page/" />
```

---

## XML sitemap

Rules:
- Include only canonical, indexable, 200-returning URLs
- Exclude noindex pages, redirect URLs, 404s
- Include `<lastmod>` if you track modification dates
- Reference from robots.txt
- Validate with sitemap validators

---

## robots.txt

```
User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin/

Sitemap: https://[YOUR_URL]/sitemap-index.xml
```

Rules:
- Reference the sitemap
- Do not block CSS, JS, or images
- Do not block pages you want indexed

---

## URL and migration integrity

- No redirect chains (A -> B -> C should be A -> C)
- No broken links (all internal links return 200)
- Consistent trailing slash convention
- Localized 404 pages (one per locale)

---

## Internal linking

- Every indexable page must be reachable from at least one other page
- No orphan pages
- Use contextual links (links within body content, not just nav)
- English links stay in English routes, FA links stay in FA routes
- Use descriptive anchor text (not "click here")

---

## Content SEO workflow

For every new page or article:

1. **ICP segment**: Who is this page for?
2. **Awareness level**: Problem-aware, solution-aware, or product-aware?
3. **Reader problem**: What brings them here?
4. **Search intent**: Informational, navigational, or transactional?
5. **Primary query**: What do they search for?
6. **Secondary questions**: What else do they need to know?
7. **Real capability**: What does your product actually do for this?
8. **Existing page**: Is there already a page for this? (avoid cannibalization)
9. **Internal links**: What should this page link to? What should link to it?
10. **CTA**: What should they do after reading?

---

## On-page semantics

- Every page has exactly one `<h1>`
- Headings follow logical hierarchy (h1 -> h2 -> h3)
- Images have descriptive `alt` text
- Links have descriptive labels (not "click here" or "read more")
- Every page has a clear introduction paragraph

---

## Image SEO

- Descriptive file names (not `img1.png`)
- Descriptive `alt` text
- Explicit `width` and `height` attributes
- Lazy loading below the fold
- WebP/AVIF format where supported
- Compressed file sizes

---

## Verification workflow

### Automated

```bash
npm run typecheck
npm run build
npm run seo:check    # if available
```

### Manual

- Check every new page for required metadata
- Validate structured data with Google Rich Results Test
- Test hreflang with hreflang tag checker
- Check sitemap includes all indexable pages
- Test robots.txt with Google robots.txt tester
- Verify no redirect chains
- Check internal links with crawling tool

---

## Output rules

After completing SEO work, report:

- Pages modified
- Metadata changes
- Structured data added/modified
- Hreflang changes
- Sitemap updates
- Redirects added/removed
- Any warnings or issues found

## Limits

- This is an adapted text-only version; verify any tool, script, file path, price, law, or current fact against the original source and primary sources before acting.
- Do not invent missing inputs, references, metrics, or outcomes; state what is unknown.
- For legal, financial, medical, tax, or other regulated decisions, use this only as preparation and get qualified professional advice.
