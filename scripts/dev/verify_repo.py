#!/usr/bin/env python3
"""Verify this repository before publishing or merging.

Checks, all offline and read-only:
1. Internal Markdown links point at files that exist.
2. No Arabic-script text anywhere (this repo is English-only).
3. Every collected skill (skills/<category>/<name>/SKILL.md) carries a
   licence and source header and appears in ATTRIBUTION.md.
4. Counts claimed in the README badges match the real file counts.
5. VERSION matches the release badge in the README.
6. Release completeness: a pushed VERSION has a matching GitHub Release
   (tag v<VERSION>, marked Latest) on the public repo. A pushed version
   without its Release FAILS. An unpushed version bump, or gh/network
   being unavailable, produces a loud WARNING -- never a silent pass.

Usage: python3 scripts/dev/verify_repo.py [repo-root]
Exit code 0 = all checks passed (warnings may still be printed),
1 = at least one failure.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

GITHUB_REPO = "dreamscape-studio/ai-agents-complete-reference"

ARABIC = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
TEXT_SUFFIXES = {".md", ".py", ".sh", ".svg", ".yml", ".yaml", ".txt", ""}


def iter_files(root):
    for path in sorted(root.rglob("*")):
        if path.is_file() and ".git" not in path.parts:
            yield path


def check_links(root, files):
    failures = []
    for path in files:
        if path.suffix != ".md":
            continue
        text = path.read_text(errors="ignore")
        for target in LINK.findall(text):
            target = target.strip().strip("<>").split("#")[0].split(" ")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).exists():
                failures.append(f"broken link: {path.relative_to(root)} -> {target}")
    return failures


def check_english_only(root, files):
    failures = []
    for path in files:
        if path.suffix in TEXT_SUFFIXES and path.name != "i18n.js" and ARABIC.search(path.read_text(errors="ignore")):  # site/i18n.js is the one interface-translation file
            failures.append(f"non-English (Arabic-script) text: {path.relative_to(root)}")
    return failures


def check_attribution(root):
    failures = []
    attribution = (root / "ATTRIBUTION.md").read_text(errors="ignore")
    for skill in sorted(root.glob("skills/**/SKILL.md")):
        header = "\n".join(skill.read_text(errors="ignore").splitlines()[:25])
        rel = skill.relative_to(root)
        if "collected" in skill.parts or re.search(r"^Source:.*github\.com", header, re.M):
            if not re.search(r"licen[cs]e", header, re.I):
                failures.append(f"missing licence header: {rel}")
            if "github.com" not in header:
                failures.append(f"missing source URL header: {rel}")
            if skill.parent.name not in attribution:
                failures.append(f"not listed in ATTRIBUTION.md: {rel}")
    return failures


def real_counts(root):
    return {
        "skills": len(list(root.glob("skills/**/SKILL.md"))),
        "scripts": len([p for p in root.glob("scripts/**/*") if p.suffix in {".py", ".sh"}]),
        "templates": len([p for p in root.glob("templates/**/*.md") if p.name != "README.md"]),
        "bundles": len([p for p in (root / "bundles").iterdir() if p.is_dir()]),
        "prompts": len([p for p in root.glob("prompts/**/*.md") if p.name != "README.md"]),
        "connectors": len([p for p in (root / "docs/connectors").glob("*.md") if p.name != "README.md"]),
        "checklists": len([p for p in root.glob("checklists/**/*.md") if p.name != "README.md"]),
        "glossaries": len([p for p in (root / "glossaries").glob("*.md") if p.name != "README.md"]),
        "decision-trees": len([p for p in (root / "decision-trees").glob("*.md") if p.name != "README.md"]),
        "rubrics": len([p for p in (root / "rubrics").glob("*.md") if p.name != "README.md"]),
        "examples": len([p for p in (root / "examples").glob("*.md") if p.name != "README.md"]),
        "playbooks": len([p for p in (root / "playbooks").glob("*.md") if p.name != "README.md"]),
        "case-studies": len([p for p in (root / "case-studies").glob("*.md") if p.name != "README.md"]),
        "interview-kits": len([p for p in (root / "interview-kits").glob("*.md") if p.name != "README.md"]),
        "study-plans": len([p for p in (root / "study-plans").glob("*.md") if p.name != "README.md"]),
        "troubleshooting": len([p for p in (root / "troubleshooting").glob("*.md") if p.name != "README.md"]),
        "comparisons": len([p for p in (root / "comparisons").glob("*.md") if p.name != "README.md"]),
        "worksheets": len([p for p in (root / "worksheets").glob("*.md") if p.name != "README.md"]),
        "message-packs": len([p for p in (root / "message-packs").glob("*.md") if p.name != "README.md"]),
        "agents": len([p for p in (root / "agents").iterdir() if p.is_dir()]) if (root / "agents").exists() else 0,
    }


def check_badges(root):
    failures = []
    readme = (root / "README.md").read_text(errors="ignore")
    for name, count in real_counts(root).items():
        match = re.search(rf"badge/{name.replace(chr(45), chr(45)*2)}-(\d+)-", readme)
        if not match:
            failures.append(f"README badge missing for {name}")
        elif int(match.group(1)) != count:
            failures.append(f"README badge says {name}={match.group(1)}, real count is {count}")
    if not (root / "catalog.json").exists() or not (root / "site/index.html").exists():
        failures.append("catalog.json or site/index.html missing")
    version = (root / "VERSION").read_text().strip()
    if f"badge/release-v{version}-" not in readme:
        failures.append(f"README release badge does not match VERSION ({version})")
    return failures


def check_indexes(root):
    failures = []
    # Connector index must list every guide with a matching stated total.
    guides = [f for f in (root / "docs/connectors").glob("*.md") if f.name != "README.md"]
    index = (root / "docs/connectors/README.md").read_text(errors="ignore")
    rows = index.count("| [")
    if rows != len(guides):
        failures.append(f"connectors index rows={rows}, real guides={len(guides)}")
    if f"**Total connector guides: {len(guides)}**" not in index:
        failures.append("connectors index stated total does not match real count")
    # Agents index must list every agent reference with a matching total.
    agents_dir = root / "agents"
    if agents_dir.exists():
        agent_dirs = [p for p in agents_dir.iterdir() if p.is_dir()]
        aindex = (agents_dir / "README.md").read_text(errors="ignore")
        arows = aindex.count("| [")
        if arows != len(agent_dirs):
            failures.append(f"agents index rows={arows}, real agents={len(agent_dirs)}")
        if f"**Total agent references: {len(agent_dirs)}**" not in aindex:
            failures.append("agents index stated total does not match real count")
        for d in agent_dirs:
            pages = len([f for f in d.rglob("*") if f.is_file()
                         and "__pycache__" not in f.parts])
            if pages < 500:
                failures.append(f"agent {d.name} has {pages} files, expected at least 500")
            # README breakdown arithmetic must match the measured tree:
            # total = overview pages + category indexes + library items.
            import re as _re
            readme = (d / "README.md").read_text(errors="ignore")
            cats = len([p for p in d.iterdir() if p.is_dir()])
            m = _re.search(r"(\d+) files in total — (\d+) overview pages,\s*"
                           r"(\d+) category indexes and ([\d,]+) library items", readme)
            if m:
                total, over, idx, items = (int(m.group(1)), int(m.group(2)),
                                           int(m.group(3)), int(m.group(4).replace(",", "")))
                if total != pages or idx != cats or over + idx + items != total:
                    failures.append(
                        f"agent {d.name} README breakdown {total}={over}+{idx}+{items} "
                        f"does not match measured {pages} files / {cats} categories")
            m = _re.search(r"All (\d+) categories in this reference", readme)
            if m and int(m.group(1)) != cats:
                failures.append(
                    f"agent {d.name} README says All {m.group(1)} categories, measured {cats}")
    # Site calculator PRICING must mirror data/api/pricing.json exactly.
    index_html = root / "site/index.html"
    pricing_json = root / "data/api/pricing.json"
    if index_html.exists() and pricing_json.exists():
        import re as _re2
        m = _re2.search(r"PRICING=(\[.*?\]);", index_html.read_text(errors="ignore"), _re2.S)
        if not m:
            failures.append("site calculator PRICING block missing")
        else:
            calc = {e["name"]: e["monthly"] for e in json.loads(m.group(1))}
            real = {a["name"]: a["lowest_documented_monthly_usd"]
                    for a in json.loads(pricing_json.read_text())["agents"]}
            if calc != real:
                failures.append(
                    f"site calculator PRICING differs from pricing.json: "
                    f"missing={sorted(set(real)-set(calc))} extra={sorted(set(calc)-set(real))} "
                    f"wrong={sorted(k for k in real if k in calc and calc[k] != real[k])}")
    return failures



def check_no_stale_counts(root):
    import re, subprocess
    total=len(subprocess.check_output(['git','ls-files'],cwd=root,text=True).splitlines()); agent_total=len(subprocess.check_output(['git','ls-files','agents'],cwd=root,text=True).splitlines())
    bad=[]
    for f in ['README.md','LAUNCH-POSTS.md']:
        txt=(root/f).read_text(errors='ignore')
        for m in re.findall(r'(?<!agent )([0-9]{1,3}(?:,[0-9]{3})+) files',txt):
            if abs(int(m.replace(',',''))-total)>10 and abs(int(m.replace(',',''))-agent_total)>10 and int(m.replace(',',''))>1000:
                bad.append(f'{f}: stale {m} files, total {total:,}') if f'{m} agent files' not in txt else None
    major=(root/'VERSION').read_text().strip().split('.')[0]
    for svg in [root/'assets/growth-by-release.svg', root/f'assets/growth-v{major}.svg']:
        if not svg.exists(): continue
        txt=svg.read_text(errors='ignore')
        nums=[int(x.replace(',','')) for x in re.findall(r'([0-9]{1,3}(?:,[0-9]{3})+)',txt)];
        if 'Files by release' in txt and not any(abs(n-total)<=10 for n in nums):
            bad.append(f'{svg.name}: growth chart missing current total {total:,}')
    return bad

def check_release_completeness(root, version=None):
    """Return (failures, warnings) for the GitHub Release gate.

    The gate binds once VERSION is pushed: if origin/main carries this
    VERSION, tag v<VERSION> must exist as the Latest GitHub Release.
    Before the push (local bump only) or when gh/network is unavailable
    it warns explicitly instead of passing silently.
    VERIFY_RELEASE_VERSION=<x> overrides VERSION and treats it as pushed
    (gate self-test hook, e.g. a fake version must FAIL).
    """
    failures, warnings = [], []
    version = version or (root / "VERSION").read_text().strip()
    tag = f"v{version}"
    # Is this VERSION already pushed?
    try:
        remote_version = subprocess.run(
            ["git", "show", "origin/main:VERSION"], cwd=root,
            capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired) as exc:
        warnings.append(f"release gate UNVERIFIED: cannot read origin/main:VERSION ({exc}); "
                        f"confirm GitHub Release {tag} exists on {GITHUB_REPO}")
        return failures, warnings
    if remote_version.returncode != 0:
        warnings.append("release gate UNVERIFIED: origin/main:VERSION unreadable "
                        f"(fetch first); confirm GitHub Release {tag} exists on {GITHUB_REPO}")
        return failures, warnings
    if remote_version.stdout.strip() != version and not os.environ.get("VERIFY_RELEASE_VERSION"):
        warnings.append(f"release gate pending: VERSION {version} not pushed yet "
                        f"(origin/main has {remote_version.stdout.strip()}); "
                        f"GitHub Release {tag} must be created at publish time")
        return failures, warnings
    # Pushed: the Release must exist and be Latest.
    if not shutil.which("gh"):
        warnings.append(f"release gate UNVERIFIED: gh CLI unavailable; cannot confirm "
                        f"GitHub Release {tag} on {GITHUB_REPO} -- check manually")
        return failures, warnings
    try:
        view = subprocess.run(
            ["gh", "release", "view", tag, "--repo", GITHUB_REPO,
             "--json", "tagName,isDraft,isPrerelease"],
            capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        warnings.append(f"release gate UNVERIFIED: gh release view {tag} errored ({exc}); "
                        "check the Releases page manually")
        return failures, warnings
    if view.returncode != 0:
        err = (view.stderr or view.stdout).strip()
        if "not found" in err.lower() or "404" in err:
            failures.append(f"pushed VERSION {version} has no GitHub Release {tag} on "
                            f"{GITHUB_REPO} -- release is incomplete until it is created")
        else:
            warnings.append(f"release gate UNVERIFIED: gh release view {tag} failed "
                            f"({err[:200]}); check the Releases page manually")
        return failures, warnings
    if '"isDraft":true' in view.stdout.replace(" ", ""):
        failures.append(f"GitHub Release {tag} exists but is still a draft -- publish it")
        return failures, warnings
    try:
        latest = subprocess.run(
            ["gh", "api", f"repos/{GITHUB_REPO}/releases/latest",
             "--jq", ".tag_name"],
            capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        warnings.append(f"release gate UNVERIFIED: cannot read Latest release ({exc})")
        return failures, warnings
    if latest.returncode != 0:
        warnings.append("release gate UNVERIFIED: cannot read Latest release "
                        f"({(latest.stderr or latest.stdout).strip()[:200]})")
    elif latest.stdout.strip() != tag:
        failures.append(f"GitHub Releases Latest is {latest.stdout.strip()}, not {tag} "
                        f"for pushed VERSION {version} -- release is incomplete")
    return failures, warnings


def check_descriptions(root):
    """Catalog/index descriptions must not be backlinks, slugs, or raw truncations."""
    failures = []
    catalog = root / "catalog.json"
    if catalog.exists():
        try:
            items = json.loads(catalog.read_text()).get("items", [])
        except Exception:
            items = []
        for it in items:
            desc = it.get("description", "")
            if desc.startswith("[\u2190"):
                failures.append(f"catalog description is a backlink: {it.get('path')}")
            if not desc.strip() or desc.strip() in ("<!--", "[ ]", "[]"):
                failures.append(f"catalog description empty/placeholder: {it.get('path')}")
            if desc.lstrip().startswith(('\"\"\"', "<!--", "import ", "set -")):
                failures.append(f"catalog description is code/comment: {it.get('path')}")
            if "____" in desc:
                failures.append(f"catalog description is a form line: {it.get('path')}")
            if len(desc) == 110 and desc[-1] not in ".!?\u2026":
                failures.append(f"catalog description truncated at 110 chars: {it.get('path')}")
            if 0 < len(desc.strip()) < 20:
                failures.append(f"catalog description too short (<20 chars): {it.get('path')}")
            if desc == it.get("path", "").split("/")[-1] or desc.startswith("> Category:") \
                    or "reference item in this repository" in desc:
                failures.append(f"catalog placeholder description: {it.get('path')}")
            if desc.rstrip().endswith(("...", "\u2026")):
                failures.append(f"catalog description ellipsis-truncated: {it.get('path')}")
        from collections import Counter
        for desc, n in Counter(it.get("description", "") for it in items).items():
            if n > 10:
                failures.append(f"catalog description duplicated {n} times: {desc[:60]!r}")
    conn = root / "docs/connectors/README.md"
    if conn.exists():
        for line in conn.read_text(errors="ignore").splitlines():
            if line.startswith("| [") and line.rstrip().endswith(("...", "\u2026", "\u2026 |")):
                failures.append(f"connectors index description truncated: {line[:80]!r}")
    cap = root / "docs/capabilities/README.md"
    if cap.exists():
        for line in cap.read_text(errors="ignore").splitlines():
            m = re.match(r"\| \[[^\]]+\]\(([a-z0-9-]+)\.md\) \| ([^|]+) \|", line)
            if m and m.group(2).strip() == m.group(1):
                failures.append(f"capabilities index description is a slug: {m.group(1)}")
    return failures


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    files = list(iter_files(root))
    checks = {
        "internal links": check_links(root, files),
        "English-only": check_english_only(root, files),
        "licence/attribution": check_attribution(root),
        "README counts": check_badges(root),
        "indexes": check_indexes(root),
        "no stale counts": check_no_stale_counts(root),
        "descriptions": check_descriptions(root),
    }
    release_failures, release_warnings = check_release_completeness(
        root, version=os.environ.get("VERIFY_RELEASE_VERSION") or None)
    checks["release completeness (GitHub Release)"] = release_failures
    failed = 0
    for name, failures in checks.items():
        status = "PASS" if not failures else f"FAIL ({len(failures)})"
        print(f"[{status}] {name}")
        for failure in failures:
            print(f"  - {failure}")
        failed += len(failures)
    for warning in release_warnings:
        print(f"[WARN] {warning}")
    counts = real_counts(root)
    print("counts:", ", ".join(f"{k}={v}" for k, v in counts.items()),
          f"| files={len(files)}")
    if failed:
        print(f"RESULT: FAIL ({failed} problems)")
    elif release_warnings:
        print("RESULT: PASS WITH WARNINGS (release gate not fully verified -- see [WARN] above)")
    else:
        print("RESULT: PASS")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
