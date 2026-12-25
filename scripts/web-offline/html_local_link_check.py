#!/usr/bin/env python3
# html_local_link_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_local_link_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Check local links in a saved HTML file exist under a base directory (offline).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def add_args(p):
    p.add_argument("html", help="Saved HTML file")
    p.add_argument("--base", default=".", help="Base directory for relative links (default .)")
def run(a):
    text = Path(a.html).read_text(encoding="utf-8-sig", errors="replace")
    base = Path(a.base)
    out = []
    for href in re.findall(r'(?:href|src)="([^"]+)"', text):
        if re.match(r"([a-z][a-z0-9+.-]*:|#|//)", href, re.I):
            continue
        target = href.split("#")[0].split("?")[0]
        if not target:
            continue
        exists = (base / target).exists()
        out.append("%s  %s" % ("OK     " if exists else "MISSING", href))
    return "\n".join(out) or "no local links"

def main():
    p = argparse.ArgumentParser(description='Check local links in a saved HTML file exist under a base directory (offline).')
    if "add_args" in globals():
        add_args(p)
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
