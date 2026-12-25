#!/usr/bin/env python3
# html_link_text_audit.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_link_text_audit.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Flag empty or vague link text ('click here') in a saved HTML file.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import re, html

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

VAGUE = {"click here", "here", "link", "read more", "more", "this"}
def transform(text, a):
    out = []
    for href, body in re.findall(r'<a[^>]*href="([^"]*)"[^>]*>(.*?)</a>', text, re.I | re.S):
        label = html.unescape(re.sub(r"<[^>]+>", "", body)).strip()
        if not label:
            out.append("EMPTY link text -> %s" % href)
        elif label.lower() in VAGUE:
            out.append("VAGUE link text %r -> %s" % (label, href))
    return "\n".join(out) or "all link text looks descriptive"

def main():
    p = argparse.ArgumentParser(description="Flag empty or vague link text ('click here') in a saved HTML file.")
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
