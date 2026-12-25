#!/usr/bin/env python3
"""Index household memory notes by heading and tag.

Reads Markdown files, extracts headings and #tags, and prints an index
so family knowledge lives in household-owned notes rather than a
vendor's memory, the lesson of Ollie's 2026-11-06 shutdown. Without
files, indexes an illustrative note. Read-only; stdlib only.
"""
import argparse, re
from collections import defaultdict

EXAMPLE = "# School\nPickup #routine at main gate.\n## Forms\nPermission forms #deadline signed Thursdays.\n# Meals\nPasta bake #favourite, no nuts #allergy-note.\n"

def index(text, source):
    headings = re.findall(r"^#{1,6}\s+(.*)$", text, re.M)
    tags = re.findall(r"#([\w-]+)", text)
    return headings, tags

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="*", help="Markdown notes (default: illustrative note)")
    a = p.parse_args(argv)
    sources = [(f, open(f, encoding="utf-8").read()) for f in a.files] or [("(example)", EXAMPLE)]
    by_tag = defaultdict(list)
    for name, text in sources:
        headings, tags = index(text, name)
        print(f"{name}: headings={headings}")
        for t in tags:
            by_tag[t].append(name)
    print("\nTags:")
    for tag in sorted(by_tag):
        print(f"  #{tag}: {', '.join(sorted(set(by_tag[tag])))}")
    print("\nReview indexed child/health notes each term; delete what has aged out.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
