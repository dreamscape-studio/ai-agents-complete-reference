#!/usr/bin/env python3
"""Generate the repo's creative graphics from measured counts.

Direction: Agent Atlas — a navy star chart where each of the agent
references is one orbiting node around a DreamScape crescent. Every
number is measured from the tree (plus files this release adds), never
hand-typed. Outputs banner, social preview (SVG source), skills chart,
structure map and growth chart. Render social-preview.png from the SVG
with a headless browser at 1280x640.
"""
import collections, json, math, pathlib, random, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAVY, SURF, LINE = "#081120", "#0d1b31", "#24395c"
TEXT, MUTED, FAINT = "#eef2f8", "#a9bad2", "#7e93b3"
GOLD, BRIGHT, TEAL, CORAL = "#d4af37", "#ffd970", "#5eead4", "#fb923c"
SERIF = "Georgia,'Times New Roman',serif"
SANS = "-apple-system,'Segoe UI',Roboto,Arial,sans-serif"
MONO = "ui-monospace,Menlo,Consolas,monospace"

agents = json.loads((ROOT / "data/agents.json").read_text())["agents"]
catalog = json.loads((ROOT / "catalog.json").read_text())
items = catalog["items"] if isinstance(catalog, dict) else catalog
N_AGENTS, N_CATALOG = len(agents), len(items)
N_SKILLS = len(list(ROOT.glob("skills/**/SKILL.md")))
N_COMPARE = N_AGENTS * (N_AGENTS - 1) // 2
VERSION = (ROOT / "VERSION").read_text().strip()
MAJOR = VERSION.split(".")[0]
tracked = len(subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines())
untracked = subprocess.check_output(
    ["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines()
N_FILES = tracked + len([u for u in untracked if u.strip()])


def stars(w, h, n=90, seed=17):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, s = r.uniform(0, w), r.uniform(0, h), r.choice([1, 1.4, 1.8, 2.6])
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="{TEXT}" opacity="{r.uniform(.12,.55):.2f}"/>')
    return "".join(out)


def orbit(cx, cy, scale=1.0):
    """One orbiting node per agent reference on three tilted rings around a crescent core."""
    parts = []
    for rx, ry, rot, op in [(250, 92, -18, .55), (196, 72, -18, .4), (140, 52, -18, .3)]:
        parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*scale:.0f}" ry="{ry*scale:.0f}" '
                     f'transform="rotate({rot} {cx} {cy})" fill="none" stroke="{GOLD}" '
                     f'stroke-width="1.4" opacity="{op}"/>')
    r = random.Random(N_AGENTS)
    outer = round(N_AGENTS * 0.44); mid = round(N_AGENTS * 0.33)
    rings = [(250, 92, outer), (196, 72, mid), (140, 52, N_AGENTS - outer - mid)]
    placed = 0
    for rx, ry, count in rings:
        for i in range(count):
            a = 2 * math.pi * i / count + r.uniform(-.06, .06)
            x0, y0 = rx * math.cos(a), ry * math.sin(a)
            t = math.radians(-18)
            x = cx + (x0 * math.cos(t) - y0 * math.sin(t)) * scale
            y = cy + (x0 * math.sin(t) + y0 * math.cos(t)) * scale
            col = [BRIGHT, TEAL, TEXT, GOLD][placed % 4]
            rad = (5.5 if placed % 7 == 0 else 3.6) * scale
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad+5*scale:.1f}" fill="{col}" opacity=".16"/>'
                         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" fill="{col}"/>')
            placed += 1
    assert placed == N_AGENTS, (placed, N_AGENTS)
    s = scale
    parts.append(
        f'<circle cx="{cx}" cy="{cy}" r="{46*s:.0f}" fill="{SURF}" stroke="{GOLD}" stroke-width="1.6"/>'
        f'<path d="M {cx+17*s:.0f} {cy-27*s:.0f} A {30*s:.0f} {30*s:.0f} 0 1 0 {cx+17*s:.0f} {cy+27*s:.0f} '
        f'A {37*s:.0f} {37*s:.0f} 0 1 1 {cx+17*s:.0f} {cy-27*s:.0f} Z" fill="{GOLD}"/>'
        f'<path d="M {cx+24*s:.0f} {cy-34*s:.0f} l {4*s:.0f} {9*s:.0f} {9*s:.0f} {4*s:.0f} {-9*s:.0f} {4*s:.0f} '
        f'{-4*s:.0f} {9*s:.0f} {-4*s:.0f} {-9*s:.0f} {-9*s:.0f} {-4*s:.0f} {9*s:.0f} {-4*s:.0f} Z" fill="{BRIGHT}"/>')
    return "".join(parts)


def stat_pills(x, y, stats, w=1180):
    gap, pw = 16, (w - 48) / 4
    out = []
    for i, (num, label) in enumerate(stats):
        px = x + i * (pw + gap)
        out.append(f'<rect x="{px:.0f}" y="{y}" width="{pw:.0f}" height="86" rx="14" fill="{SURF}" stroke="{LINE}"/>'
                   f'<rect x="{px:.0f}" y="{y}" width="5" height="86" rx="2.5" fill="{[GOLD,TEAL,BRIGHT,CORAL][i]}"/>'
                   f'<text x="{px+26:.0f}" y="{y+42}" fill="{TEXT}" font-size="34" font-weight="bold" font-family="{SERIF}">{num}</text>'
                   f'<text x="{px+26:.0f}" y="{y+68}" fill="{FAINT}" font-size="12.5" letter-spacing="2" font-family="{MONO}">{label}</text>')
    return "".join(out)


STATS = [(f"{N_AGENTS}", "AGENT REFERENCES"), (f"{N_CATALOG:,}", "CATALOG ITEMS"),
         (f"{N_SKILLS:,}", "SKILLS"), (f"{N_COMPARE:,}", "COMPARISONS")]


def banner():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="560" viewBox="0 0 1600 560" role="img" aria-label="AI Agents Complete Reference agent atlas: {N_AGENTS} agents, {N_CATALOG:,} catalog items">
<!-- agent-atlas: {N_AGENTS} orbiting nodes, one per agent reference -->
<rect width="1600" height="560" fill="{NAVY}"/>{stars(1600,560)}
<rect width="1600" height="5" fill="{GOLD}"/>
{orbit(1245,215,1.12)}
<text x="72" y="84" fill="{GOLD}" font-size="16" letter-spacing="4" font-family="{MONO}">DREAMSCAPE STUDIO · UNOFFICIAL REFERENCE · MIT</text>
<text x="70" y="168" fill="{TEXT}" font-size="82" font-weight="bold" font-family="{SERIF}">AI Agents</text>
<text x="70" y="244" fill="{MUTED}" font-size="52" font-family="{SERIF}">— Complete — <tspan fill="{TEXT}" font-weight="bold">Reference</tspan></text>
<text x="72" y="302" fill="{MUTED}" font-size="25" font-family="{SANS}">Every personal AI agent on one star chart:</text>
<text x="72" y="338" fill="{MUTED}" font-size="25" font-family="{SANS}">pricing, limits, safety, skills, comparisons.</text>
<text x="72" y="388" fill="{TEAL}" font-size="17" letter-spacing="2" font-family="{MONO}">ONE NODE PER AGENT · DATED · SOURCED · NOT VERIFIED WHERE UNCONFIRMED</text>
{stat_pills(72,424,STATS,1456)}
<text x="72" y="540" fill="{FAINT}" font-size="16" font-family="{MONO}">v{VERSION} · {N_FILES:,} files · unofficial community reference</text>
</svg>'''


def social():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640" viewBox="0 0 1280 640" role="img" aria-label="AI Agents Complete Reference">
<!-- agent-atlas social preview -->
<rect width="1280" height="640" fill="{NAVY}"/>{stars(1280,640,110,29)}
<rect width="1280" height="6" fill="{GOLD}"/>
{orbit(1010,225,0.92)}
<text x="64" y="92" fill="{GOLD}" font-size="16" letter-spacing="4" font-family="{MONO}">DREAMSCAPE STUDIO · MIT</text>
<text x="62" y="188" fill="{TEXT}" font-size="88" font-weight="bold" font-family="{SERIF}">AI Agents</text>
<text x="62" y="262" fill="{MUTED}" font-size="54" font-family="{SERIF}">— Complete — <tspan fill="{TEXT}" font-weight="bold">Reference</tspan></text>
<text x="64" y="330" fill="{MUTED}" font-size="27" font-family="{SANS}">Every personal AI agent, one structure.</text>
<text x="64" y="368" fill="{TEAL}" font-size="18" letter-spacing="2" font-family="{MONO}">PRICING · LIMITS · SAFETY · COMPARISONS</text>
{stat_pills(64,452,STATS,1152)}
<text x="64" y="596" fill="{FAINT}" font-size="16" font-family="{MONO}">v{VERSION} · {N_FILES:,} files · unofficial community reference</text>
</svg>'''


def skills_chart():
    counts = collections.Counter(p.relative_to(ROOT).parts[1] for p in ROOT.glob("skills/**/SKILL.md"))
    top = counts.most_common(12)
    rows, y = [], 150
    for i, (name, n) in enumerate(top):
        w = 620 * n / top[0][1]
        col = [GOLD, TEAL, BRIGHT, CORAL][i % 4]
        rows.append(
            f'<text x="64" y="{y+6}" fill="{FAINT}" font-size="15" font-family="{MONO}">{i+1:02d}</text>'
            f'<text x="112" y="{y+6}" fill="{TEXT}" font-size="19" font-family="{SANS}">{name}</text>'
            f'<line x1="430" y1="{y}" x2="{430+w:.0f}" y2="{y}" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>'
            f'<line x1="430" y1="{y}" x2="{430+w:.0f}" y2="{y}" stroke="{col}" stroke-width="3" stroke-linecap="round" opacity=".9"/>'
            f'<circle cx="{430+w:.0f}" cy="{y}" r="10" fill="{col}" opacity=".2"/><circle cx="{430+w:.0f}" cy="{y}" r="5.5" fill="{col}"/>'
            f'<text x="{452+w:.0f}" y="{y+6}" fill="{TEXT}" font-size="18" font-weight="bold" font-family="{MONO}">{n}</text>')
        y += 42
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700" role="img" aria-label="Skills by category, top 12 of {len(counts)}, {N_SKILLS:,} total">
<rect width="1200" height="700" fill="{NAVY}"/>{stars(1200,700,55,7)}
<rect width="1200" height="5" fill="{GOLD}"/>
<text x="64" y="70" fill="{TEXT}" font-size="40" font-weight="bold" font-family="{SERIF}">Skills by category</text>
<text x="64" y="106" fill="{MUTED}" font-size="19" font-family="{SANS}">Top 12 of {len(counts)} categories · {N_SKILLS:,} skills · each dot is a shelf in the atlas</text>
{''.join(rows)}
<text x="64" y="672" fill="{FAINT}" font-size="15" font-family="{MONO}">FULL INDEX: skills/README.md · COUNTS MEASURED FROM THE TREE</text>
</svg>'''


def structure():
    min_files = min(a.get("reference_files", 0) for a in agents)
    cards = [(f"{N_AGENTS} AGENTS", f"{min_files}+ files each", GOLD, 92, 128), (f"{N_SKILLS:,} SKILLS", f"{N_AGENTS} packs + 16 use-case", TEAL, 92, 330),
             (f"{N_COMPARE:,} COMPARISONS", "every agent pair", BRIGHT, 884, 128), ("DATA API", "catalog · pricing · RSS", CORAL, 884, 330)]
    lines, boxes = "", ""
    for title, sub, col, x, y in cards:
        lines += f'<path d="M 600 300 C {x+112} 300, {x+112} {y+52}, {x+112} {y+52}" fill="none" stroke="{col}" stroke-width="1.6" opacity=".55"/>'
        boxes += (f'<rect x="{x}" y="{y}" width="224" height="104" rx="16" fill="{SURF}" stroke="{LINE}"/>'
                  f'<circle cx="{x+28}" cy="{y+34}" r="7" fill="{col}"/>'
                  f'<text x="{x+48}" y="{y+42}" fill="{TEXT}" font-size="{19 if len(title) <= 12 else 15}" font-weight="bold" font-family="{MONO}">{title}</text>'
                  f'<text x="{x+28}" y="{y+76}" fill="{MUTED}" font-size="16" font-family="{SANS}">{sub}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="620" viewBox="0 0 1200 620" role="img" aria-label="Repository structure map">
<rect width="1200" height="620" fill="{NAVY}"/>{stars(1200,620,65,11)}
<rect width="1200" height="5" fill="{GOLD}"/>
<text x="64" y="72" fill="{TEXT}" font-size="42" font-weight="bold" font-family="{SERIF}">One atlas, four orbits</text>
<text x="64" y="108" fill="{MUTED}" font-size="19" font-family="{SANS}">How the {N_FILES:,} files connect — search once, land anywhere.</text>
{lines}{boxes}
<circle cx="600" cy="300" r="104" fill="{SURF}" stroke="{GOLD}" stroke-width="2"/>
<circle cx="600" cy="300" r="126" fill="none" stroke="{GOLD}" stroke-width="1.2" opacity=".35"/>
<text x="600" y="282" text-anchor="middle" fill="{TEXT}" font-size="38" font-weight="bold" font-family="{SERIF}">{N_CATALOG:,}</text>
<text x="600" y="316" text-anchor="middle" fill="{GOLD}" font-size="15" letter-spacing="3" font-family="{MONO}">CATALOG ITEMS</text>
<text x="600" y="344" text-anchor="middle" fill="{MUTED}" font-size="15" font-family="{SANS}">one searchable index</text>
<text x="600" y="566" text-anchor="middle" fill="{FAINT}" font-size="15" font-family="{MONO}">CATALOG SITE · AGENTREF CLI · VIDEOS · WEEKLY DIGEST · MIT</text>
</svg>'''


def growth():
    data = [("v1", 244), ("v5", 8971), ("v7", 18622), ("v8", 25661), ("v11", 26291),
            ("v13", 26395), ("v14", 29609), ("v15", 33116), ("v16", 36876), ("v17", 40914), ("v18", 45224), ("v19", 49803), ("v20", 54656), (f"v{MAJOR}", N_FILES)]
    x0, x1, y0, y1 = 90, 1110, 470, 120
    pts = [(x0 + (x1 - x0) * i / (len(data) - 1), y0 - (y0 - y1) * n / N_FILES) for i, (_, n) in enumerate(data)]
    path = f"M {pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(
        f"C {pts[i-1][0]+55:.0f} {pts[i-1][1]:.0f}, {pts[i][0]-55:.0f} {pts[i][1]:.0f}, {pts[i][0]:.0f} {pts[i][1]:.0f}"
        for i in range(1, len(pts)))
    marks = ""
    for (label, n), (x, y) in zip(data, pts):
        marks += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{GOLD}" opacity=".18"/>'
                  f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{BRIGHT}"/>'
                  f'<text x="{x:.0f}" y="{y-20:.0f}" text-anchor="middle" fill="{TEXT}" font-size="14.5" font-family="{MONO}">{n:,}</text>'
                  f'<text x="{x:.0f}" y="512" text-anchor="middle" fill="{FAINT}" font-size="16" font-family="{MONO}">{label}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="560" viewBox="0 0 1200 560" role="img" aria-label="Files by release, {N_FILES:,} at v{MAJOR}">
<rect width="1200" height="560" fill="{NAVY}"/>{stars(1200,560,60,23)}
<rect width="1200" height="5" fill="{GOLD}"/>
<text x="64" y="70" fill="{TEXT}" font-size="42" font-weight="bold" font-family="{SERIF}">Files by release</text>
<text x="64" y="106" fill="{MUTED}" font-size="19" font-family="{SANS}">From 244 files to a {N_FILES:,}-file atlas — measured at each plotted release.</text>
<path d="{path} L {x1} {y0} L {x0} {y0} Z" fill="{GOLD}" opacity=".13"/>
<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-linecap="round"/>
<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{LINE}"/>
{marks}
</svg>'''


if __name__ == "__main__":
    out = {"banner.svg": banner(), "social-preview.svg": social(),
           "skills-by-category.svg": skills_chart(), f"structure-v{MAJOR}.svg": structure(),
           "repo-structure.svg": structure(), f"growth-v{MAJOR}.svg": growth(),
           "growth-by-release.svg": growth()}
    for name, svg in out.items():
        (ROOT / "assets" / name).write_text(svg + "\n")
        print(name, len(svg))
    print(f"measured agents={N_AGENTS} catalog={N_CATALOG:,} skills={N_SKILLS:,} files={N_FILES:,} version={VERSION}")
