#!/usr/bin/env python3
"""Design gate: rendered surfaces must follow DESIGN.md and carry
measured counts. Fails on the primitive-page regression class:
inline legacy styles, gradients/glass, missing shared stylesheet,
stale agent/catalog counts, missing agent links on the index.

Usage: python3 tools/design_gate.py [--root .]
Exit 0 = pass, 1 = violations listed. Read-only.
"""
import json, re, sys
from pathlib import Path

root = (Path(sys.argv[sys.argv.index("--root") + 1])
        if "--root" in sys.argv and sys.argv.index("--root") + 1 < len(sys.argv)
        else Path(__file__).resolve().parent.parent)
site = root / "site"
problems = []

agents = json.loads((root / "data/agents.json").read_text())["agents"]
n_agents = len(agents)
catalog = json.loads((root / "catalog.json").read_text())
items = catalog["items"] if isinstance(catalog, dict) else catalog
n_catalog = len({tuple(i) if isinstance(i, list) else i.get("path", str(i)) for i in items})

css = site / "site.css"
if not css.exists():
    problems.append("site/site.css missing (shared design system)")
else:
    text = css.read_text()
    for banned in ("linear-gradient", "backdrop-filter", "scroll-snap-type: y mandatory"):
        if banned in text:
            problems.append(f"site.css contains banned default: {banned}")
    if "prefers-reduced-motion" not in text:
        problems.append("site.css lacks prefers-reduced-motion")
    if ":focus-visible" not in text:
        problems.append("site.css lacks visible focus style")
    # Touch targets: nav and footer links must declare min-height >= 44px.
    for selector in ("nav a", ".foot a"):
        m = re.search(re.escape(selector) + r"\{([^}]*)\}", text)
        h = re.search(r"min-height:(\d+)px", m.group(1)) if m else None
        if not h or int(h.group(1)) < 44:
            problems.append(f"site.css {selector} touch target < 44px")

if not (root / "DESIGN.md").exists():
    problems.append("DESIGN.md missing at repo root")

pages = sorted(site.rglob("*.html"))
for page in pages:
    html = page.read_text(errors="replace")
    rel = page.relative_to(root)
    if "<style>" in html:
        problems.append(f"{rel}: inline <style> (legacy primitive page)")
    if "linear-gradient" in html:
        problems.append(f"{rel}: gradient background (banned default)")
    if "site.css" not in html:
        problems.append(f"{rel}: does not link shared site.css")

index = (site / "index.html").read_text(errors="replace")
for a in agents:
    if f'agents/{a["slug"]}.html' not in index:
        problems.append(f"site/index.html: missing agent link {a['slug']}")
for label, n in (("agents", n_agents), ("catalog", n_catalog)):
    if f"{n:,}" not in index and str(n) not in index:
        problems.append(f"site/index.html: stale/missing {label} count (measured {n:,})")
if "class=\"empty\"" not in index and 'id="results"' in index:
    pass  # empty state is rendered by JS; checked below
if "No results" not in index:
    problems.append("site/index.html: no designed empty state in search JS")

i18n = (site / "i18n.js").read_text(errors="replace")
# strip ISO dates first: 2026-12-31 is a check date, not a stale agent count
i18n_counts = re.sub(r"\d{4}-\d{2}-\d{2}", "", i18n)
if re.search(r"\b31\b", i18n_counts) and n_agents != 31:
    problems.append(f"site/i18n.js: stale agent count 31 (measured {n_agents})")

banner = (root / "assets/banner.svg").read_text(errors="replace")
for n in (n_agents, n_catalog):
    if f"{n:,}" not in banner and str(n) not in banner:
        problems.append(f"assets/banner.svg: stale/missing count (measured {n:,})")
if "agent-atlas" not in banner:
    problems.append("assets/banner.svg: Agent Atlas motif missing (regenerate graphics)")
version = (root / "VERSION").read_text().strip()
social_svg = root / "assets/social-preview.svg"
if not social_svg.exists() or f"v{version}" not in social_svg.read_text(errors="replace"):
    problems.append("assets/social-preview.svg: missing or stale version")
png = root / "assets/social-preview.png"
if not png.exists() or png.stat().st_size < 20000:
    problems.append("assets/social-preview.png: missing or suspiciously small")
else:
    head = png.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n" or int.from_bytes(head[16:20], "big") != 1280 or int.from_bytes(head[20:24], "big") != 640:
        problems.append("assets/social-preview.png: not a 1280x640 PNG")
# A39: graphics regenerate every release — gate derives the current
# major from VERSION (never a hardcoded release) and checks every
# generated graphic carries measured counts / current version.
major = version.split(".")[0]
n_skills = len(list(root.glob("skills/**/SKILL.md")))
graphics = {
    "banner.svg": [n_agents, n_catalog, n_skills],
    "social-preview.svg": [n_agents, n_catalog, n_skills],
    "skills-by-category.svg": [n_skills],
    f"structure-v{major}.svg": [n_agents, n_catalog],
    "repo-structure.svg": [n_agents, n_catalog],
    f"growth-v{major}.svg": [],
    "growth-by-release.svg": [],
}
for name, counts in graphics.items():
    f = root / "assets" / name
    if not f.exists():
        problems.append(f"assets/{name}: missing for v{version} (regenerate graphics every release)")
        continue
    text = f.read_text(errors="replace")
    for n in counts:
        if f"{n:,}" not in text and str(n) not in text:
            problems.append(f"assets/{name}: stale/missing count (measured {n:,}; regenerate graphics)")
    if name.startswith("growth") and f"v{major}" not in text:
        problems.append(f"assets/{name}: stale release label (current v{major}; regenerate graphics)")

print(f"measured: agents={n_agents} catalog={n_catalog:,} pages={len(pages)}")
if problems:
    print(f"DESIGN GATE FAIL ({len(problems)}):")
    for p in problems[:60]:
        print(" -", p)
    sys.exit(1)
print("DESIGN GATE PASS")
