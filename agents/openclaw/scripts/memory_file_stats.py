#!/usr/bin/env python3
"""Report on Markdown memory files: words, headings, oldest and newest.

Flags files untouched for a long time, which are curation candidates.
Read-only.
"""
import argparse, os, sys, time

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory containing memory .md files")
    ap.add_argument("--stale-days", type=int, default=90, help="flag files older than this")
    args = ap.parse_args()
    now = time.time()
    rows = []
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            if not name.lower().endswith(".md"):
                continue
            full = os.path.join(dirpath, name)
            with open(full, encoding="utf-8", errors="replace") as f:
                text = f.read()
            words = len(text.split())
            headings = sum(1 for line in text.splitlines() if line.startswith("#"))
            age_days = (now - os.path.getmtime(full)) / 86400
            rows.append((os.path.relpath(full, args.directory), words, headings, age_days))
    for rel, words, headings, age in sorted(rows, key=lambda r: -r[3]):
        flag = " STALE?" if age > args.stale_days else ""
        print(f"{rel:50s} {words:7d} words {headings:3d} headings {age:7.1f} days old{flag}")
    print(f"{len(rows)} memory files, {sum(r[1] for r in rows)} words total.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
