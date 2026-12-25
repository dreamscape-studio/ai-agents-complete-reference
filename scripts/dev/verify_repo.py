#!/usr/bin/env python3
"""Verify this repository before publishing or merging.

Checks, all offline and read-only:
1. Internal Markdown links point at files that exist.
2. No Arabic-script text anywhere (this repo is English-only).
3. Every collected skill (skills/<category>/<name>/SKILL.md) carries a
   licence and source header and appears in ATTRIBUTION.md.
4. Counts claimed in the README badges match the real file counts.
5. VERSION matches the release badge in the README.

Usage: python3 scripts/dev/verify_repo.py [repo-root]
Exit code 0 = all checks passed, 1 = at least one failure.
"""
import pathlib
import re
import sys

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
            pages = len([f for f in d.rglob("*") if f.is_file()])
            if pages < 500:
                failures.append(f"agent {d.name} has {pages} files, expected at least 500")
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
    for svg in (root/'assets').glob('*.svg'):
        txt=svg.read_text(errors='ignore')
        nums=[int(x.replace(',','')) for x in re.findall(r'([0-9]{1,3}(?:,[0-9]{3})+)',txt)];
        if 'Files by release' in txt and not any(abs(n-total)<=10 for n in nums):
            bad.append(f'{svg.name}: growth chart missing current total {total:,}')
    return bad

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
    }
    failed = 0
    for name, failures in checks.items():
        status = "PASS" if not failures else f"FAIL ({len(failures)})"
        print(f"[{status}] {name}")
        for failure in failures:
            print(f"  - {failure}")
        failed += len(failures)
    counts = real_counts(root)
    print("counts:", ", ".join(f"{k}={v}" for k, v in counts.items()),
          f"| files={len(files)}")
    print("RESULT:", "PASS" if failed == 0 else f"FAIL ({failed} problems)")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
