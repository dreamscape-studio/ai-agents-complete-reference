#!/usr/bin/env python3
"""A44 generated-facts gate for AI Agents - Complete - Reference (staging).

Lesson applied (AGENTS.md, Rasid tree): generated facts, never hand-written
numbers; a register warns when its own stamp is stale; claims enforced by a
gate that cannot silently pass.

Existing gates and their holes (measured 2026-12-30):
- scripts/dev/verify_repo.py: README badges + VERSION only.
- tools/design_gate.py: site index agent/catalog counts, banner counts,
  social-preview version; i18n checked only for the literal stale "31".
Neither checks: i18n.js hardcoded agent count in every language, README
table claims (agent files, pack skills, skill-quality snapshot), site meta
counts, structure/growth SVG counts, site.css ?v= cache-buster vs VERSION,
sitemap vs actual pages, pairwise-comparison arithmetic C(agents,2),
catalog counts vs badges, or a generated BUILD-FACTS register with a
staleness stamp. This gate measures from source and checks all of them.

Usage:
  facts_gate.py generate --root REPO --out DIR   # BUILD-FACTS.md + facts.json
  facts_gate.py check    --root REPO [--facts DIR/facts.json]
Exit 0 = pass (warnings printed), 1 = violations. Read-only on REPO.
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path


def measure(root: Path) -> dict:
    version = (root / "VERSION").read_text().strip()
    catalog = json.loads((root / "catalog.json").read_text())
    agents_data = json.loads((root / "data/agents.json").read_text())
    packs = json.loads((root / "data/packs.json").read_text())
    quality = json.loads((root / "data/skill-quality.json").read_text())
    tracked = subprocess.run(["git", "-C", str(root), "ls-files"],
                             capture_output=True, text=True).stdout.splitlines()
    if not tracked:  # fixture trees without git: walk instead
        tracked = [str(p.relative_to(root)) for p in sorted(root.rglob("*"))
                   if p.is_file() and ".git" not in p.parts]
    agent_dirs = sorted(d.name for d in (root / "agents").iterdir() if d.is_dir())
    n_agents = len(agents_data["agents"])
    facts = {
        "version": version,
        "agents": n_agents,
        "agent_dirs": len(agent_dirs),
        "catalog_items": len(catalog["items"]),
        "catalog_version": catalog.get("version"),
        "catalog_counts": catalog.get("counts", {}),
        "tracked_files": len(tracked),
        # Definition pinned: files under agents/ excluding agents/README.md
        "agent_files_excl_index": sum(1 for f in tracked
                                      if f.startswith("agents/") and f != "agents/README.md"),
        "pairwise_comparisons": n_agents * (n_agents - 1) // 2,
        "packs": packs.get("count"),
        "pack_skills": sum(p.get("skills", 0) for p in packs.get("packs", []))
                       if packs.get("packs") and isinstance(packs["packs"][0], dict) else None,
        "skill_quality": {k: quality.get(k) for k in
                          ("checked", "skills_checked", "passed", "failed")},
        "site_pages": len(list((root / "site").rglob("*.html"))),
        "sitemap_urls": (root / "site/sitemap.xml").read_text(errors="ignore").count("<url>") + (root / "site/sitemap.xml").read_text(errors="ignore").count("<url/>")
                        if (root / "site/sitemap.xml").exists() else None,
    }
    stamp_src = (root / "VERSION").read_bytes() + (root / "catalog.json").read_bytes() \
        + (root / "data/agents.json").read_bytes()
    facts["stamp_sha256"] = hashlib.sha256(stamp_src).hexdigest()
    return facts


def fmt(n):
    return f"{n:,}" if isinstance(n, int) else str(n)


def generate(root: Path, out: Path) -> dict:
    f = measure(root)
    out.mkdir(parents=True, exist_ok=True)
    (out / "facts.json").write_text(json.dumps(f, indent=2, ensure_ascii=False) + "\n")
    rows = [
        ("Version", f["version"], "VERSION"),
        ("Agents", fmt(f["agents"]), "data/agents.json"),
        ("Catalog items", fmt(f["catalog_items"]), "catalog.json items"),
        ("Tracked files", fmt(f["tracked_files"]), "git ls-files"),
        ("Agent files (excl. agents/README.md)", fmt(f["agent_files_excl_index"]), "git ls-files"),
        ("Pairwise comparisons", fmt(f["pairwise_comparisons"]), "C(agents, 2)"),
        ("Skills", fmt(f["catalog_counts"].get("skills")), "catalog.json counts"),
        ("Site pages / sitemap URLs", f"{f['site_pages']} / {f['sitemap_urls']}", "site/**/*.html, site/sitemap.xml"),
        ("Skill quality passed/failed (checked "
         f"{f['skill_quality']['checked']})",
         f"{fmt(f['skill_quality']['passed'])}/{f['skill_quality']['failed']}",
         "data/skill-quality.json"),
    ]
    md = ["# BUILD-FACTS — generated, do not hand-edit",
          "",
          f"Stamp (sha256 of VERSION+catalog.json+data/agents.json): `{f['stamp_sha256']}`",
          "If the stamp no longer matches the tree, this file is stale: regenerate",
          "with `facts_gate.py generate` and re-check every surface that quotes a number.",
          "",
          "| Fact | Measured | Source |", "|---|---:|---|"]
    md += [f"| {a} | {b} | {c} |" for a, b, c in rows]
    md.append("")
    (out / "BUILD-FACTS.md").write_text("\n".join(md))
    return f


def check(root: Path, facts_path: Path | None) -> tuple[list, list, dict]:
    f = measure(root)
    problems, warnings = [], []
    def need(cond, msg):
        if not cond:
            problems.append(msg)
    def text(rel):
        p = root / rel
        return p.read_text(errors="ignore") if p.exists() else ""

    need(f["agents"] == f["agent_dirs"],
         f"agents: data/agents.json={f['agents']} but agents/ dirs={f['agent_dirs']}")
    need(f["catalog_version"] == f["version"],
         f"catalog.json version {f['catalog_version']} != VERSION {f['version']}")
    need(f["catalog_counts"].get("agents") == f["agents"],
         "catalog counts.agents != measured agents")
    need(f["sitemap_urls"] == f["site_pages"],
         f"sitemap URLs {f['sitemap_urls']} != site pages {f['site_pages']}")

    readme = text("README.md")
    for label, n in [("catalog", f["catalog_items"]), ("agents files", f["agent_files_excl_index"]),
                     ("comparisons", f["pairwise_comparisons"])]:
        need(fmt(n) in readme or str(n) in readme, f"README.md: missing/stale {label} count (measured {fmt(n)})")
    # Badges must equal catalog counts (verify_repo checks badges vs files;
    # this closes badge-vs-catalog drift).
    for name, n in f["catalog_counts"].items():
        m = re.search(rf"badge/{re.escape(name)}-(\d+)-", readme)
        if m:
            need(int(m.group(1)) == n,
                 f"README badge {name}={m.group(1)} != catalog count {n}")
    q = f["skill_quality"]
    if q["passed"] is not None:
        need(fmt(q["passed"]) in readme,
             f"README.md: skill-quality passed {fmt(q['passed'])} not quoted")
        warnings.append(f"skill-quality is a dated snapshot (checked {q['checked']}); "
                        "re-run tools/skill_quality.py at delivery, do not quote as live")

    # i18n: hardcoded agent count in EVERY language (design_gate only bans "31")
    i18n = text("site/i18n.js")
    langs = re.findall(r"^\s{2}(\w+):\s*\{dir:", i18n, re.M)
    for lang in langs:
        block = re.search(rf"^\s{{2}}{lang}:\s*\{{(.*?)\}}", i18n, re.M | re.S)
        nums = re.findall(r"\b(\d+)\b", block.group(1)) if block else []
        need(str(f["agents"]) in nums,
             f"site/i18n.js [{lang}]: agent count {f['agents']} missing (found {nums})")
    if langs:
        warnings.append(f"site/i18n.js hardcodes the agent count in {len(langs)} languages "
                        f"({','.join(langs)}); generate it from facts instead of hand-editing")

    index = text("site/index.html")
    for label, n in [("agents", f["agents"]), ("catalog", f["catalog_items"]),
                     ("skills", f["catalog_counts"].get("skills")),
                     ("comparisons", f["pairwise_comparisons"])]:
        if n is not None:
            need(fmt(n) in index or str(n) in index,
                 f"site/index.html: missing/stale {label} count (measured {fmt(n)})")

    # Every site page: css cache-buster must equal VERSION
    for page in sorted((root / "site").rglob("*.html")):
        for v in re.findall(r"site\.css\?v=([\d.]+)", page.read_text(errors="ignore")):
            need(v == f["version"],
                 f"{page.relative_to(root)}: site.css?v={v} != VERSION {f['version']}")

    major = f["version"].split(".")[0]
    for rel in ["assets/banner.svg", "assets/social-preview.svg",
                f"assets/structure-v{major}.svg", f"assets/growth-v{major}.svg"]:
        svg = text(rel)
        need(bool(svg), f"{rel}: missing (A39 graphics regenerate every release)")
        if svg:
            need(fmt(f["tracked_files"]) in svg or fmt(f["catalog_items"]) in svg,
                 f"{rel}: neither tracked-files {fmt(f['tracked_files'])} nor catalog "
                 f"{fmt(f['catalog_items'])} present (stale graphic?)")
    warnings.append("GitHub social-preview card upload is a manual step: NOT TESTED "
                    "until confirmed on the live repo settings page")

    if facts_path and facts_path.exists():
        old = json.loads(facts_path.read_text())
        need(old.get("stamp_sha256") == f["stamp_sha256"],
             "BUILD-FACTS stamp stale vs tree: regenerate before quoting any number")
    elif not (root / "BUILD-FACTS.md").exists():
        warnings.append("no BUILD-FACTS.md in repo: numbers are hand-scattered across "
                        "README/site/SVG/i18n with no generated register")
    return problems, warnings, f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["generate", "check"])
    ap.add_argument("--root", required=True)
    ap.add_argument("--out")
    ap.add_argument("--facts")
    a = ap.parse_args()
    root = Path(a.root)
    if a.cmd == "generate":
        f = generate(root, Path(a.out or "."))
        print(f"generated BUILD-FACTS.md + facts.json stamp={f['stamp_sha256'][:16]} "
              f"agents={f['agents']} catalog={fmt(f['catalog_items'])} "
              f"tracked={fmt(f['tracked_files'])}")
        return 0
    problems, warnings, f = check(root, Path(a.facts) if a.facts else None)
    print(f"measured: version={f['version']} agents={f['agents']} "
          f"catalog={fmt(f['catalog_items'])} tracked={fmt(f['tracked_files'])} "
          f"agent_files={fmt(f['agent_files_excl_index'])} "
          f"pairs={fmt(f['pairwise_comparisons'])} pages={f['site_pages']}")
    for w in warnings:
        print(f"WARNING: {w}")
    for p in problems:
        print(f"FAIL: {p}")
    print("FACTS GATE PASS" if not problems else f"FACTS GATE FAIL ({len(problems)})")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
