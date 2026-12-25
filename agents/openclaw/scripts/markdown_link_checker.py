#!/usr/bin/env python3
"""Check relative Markdown links under a directory resolve to real files.

External URLs and in-page anchors are skipped. Read-only.
"""
import argparse, os, re, sys
from urllib.parse import unquote, urlparse

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="directory containing Markdown files")
    args = ap.parse_args()
    broken = 0
    checked = 0
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in filenames:
            if not name.lower().endswith(".md"):
                continue
            full = os.path.join(dirpath, name)
            with open(full, encoding="utf-8", errors="replace") as f:
                text = f.read()
            for target in LINK.findall(text):
                if urlparse(target).scheme or target.startswith("#"):
                    continue
                path_part = unquote(target.split("#")[0])
                if not path_part:
                    continue
                checked += 1
                resolved = os.path.normpath(os.path.join(dirpath, path_part))
                if not os.path.exists(resolved):
                    rel = os.path.relpath(full, args.directory)
                    print(f"{rel}: broken link to {target}")
                    broken += 1
    print(f"{checked} relative link(s) checked, {broken} broken.")
    return 0 if broken == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
