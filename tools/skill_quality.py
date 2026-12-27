#!/usr/bin/env python3
"""Automatic quality gate for every SKILL.md in this repository.

Checks structure, not taste: frontmatter name/description, a heading,
minimum depth, and for agent skills the five deepened sections
(worked example, failure modes, verification, safety, grounding).
Read-only, offline, standard library only.

Usage: python3 tools/skill_quality.py [--json data/skill-quality.json]
Exit 0 = pass, 1 = failures found.
"""
import argparse, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT_SECTIONS = ["worked example", "failure modes", "verification", "safety", "grounding"]

def check(path):
    text = path.read_text(errors="ignore")
    problems = []
    if not text.startswith("---"):
        problems.append("missing frontmatter")
    else:
        head = text.split("---", 2)[1] if text.count("---") >= 2 else ""
        if not re.search(r"^name:\s*\S+", head, re.M):
            problems.append("frontmatter missing name")
        if not re.search(r"^description:\s*\S+", head, re.M):
            problems.append("frontmatter missing description")
    if not re.search(r"^# ", text, re.M):
        problems.append("missing H1 heading")
    lines = len(text.splitlines())
    if lines < 15:
        problems.append(f"too shallow: {lines} lines")
    if "agents" in path.parts:
        low = text.lower()
        for section in AGENT_SECTIONS:
            if section not in low:
                # accept close synonyms used across references
                synonyms = {"verification": ["verif", "checklist"], "grounding": ["ground", "documented", "capabilit"]}
                if not any(s in low for s in synonyms.get(section, [])):
                    problems.append(f"agent skill missing section: {section}")
    return problems

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="write a JSON report to this path")
    args = ap.parse_args()
    skills = sorted(ROOT.glob("skills/**/SKILL.md")) + sorted(ROOT.glob("agents/**/skills/*/SKILL.md"))
    failures = {}
    for path in skills:
        problems = check(path)
        if problems:
            failures[str(path.relative_to(ROOT))] = problems
    report = {"checked": __import__("datetime").date.today().isoformat(), "skills_checked": len(skills),
              "passed": len(skills) - len(failures), "failed": len(failures),
              "failures": failures}
    if args.json:
        out = ROOT / args.json
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=1))
    print(f"skills checked: {len(skills)}  passed: {report['passed']}  failed: {len(failures)}")
    for path, problems in list(failures.items())[:20]:
        print("FAIL", path, "; ".join(problems))
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
