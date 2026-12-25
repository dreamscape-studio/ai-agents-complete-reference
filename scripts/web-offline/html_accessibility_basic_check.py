#!/usr/bin/env python3
# html_accessibility_basic_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_accessibility_basic_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Basic accessibility checks on a saved HTML file (lang, title, alt, headings).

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

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

from html.parser import HTMLParser
class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.events = []
    def handle_starttag(self, tag, attrs):
        self.events.append(("start", tag, dict(attrs)))
    def handle_endtag(self, tag):
        self.events.append(("end", tag, {}))
    def handle_data(self, data):
        self.events.append(("data", data, {}))
def collect(text):
    parser = Collector()
    parser.feed(text)
    return parser.events

def transform(text, a):
    events = collect(text)
    issues = []
    html_attrs = next((attrs for k, t, attrs in events if k == "start" and t == "html"), {})
    if not html_attrs.get("lang"):
        issues.append("missing lang attribute on <html>")
    if not re.search(r"<title[^>]*>\s*\S", text, re.I):
        issues.append("missing or empty <title>")
    for kind, tag, attrs in events:
        if kind == "start" and tag == "img" and not attrs.get("alt"):
            issues.append("image without alt text: %s" % attrs.get("src", "?"))
    levels = [int(m) for m in re.findall(r"<h([1-6])[\s>]", text, re.I)]
    if levels.count(1) != 1:
        issues.append("expected exactly one <h1>, found %d" % levels.count(1))
    for prev, cur in zip(levels, levels[1:]):
        if cur > prev + 1:
            issues.append("heading level jumps from h%d to h%d" % (prev, cur))
    return "\n".join(issues) or "no basic issues found"

def main():
    p = argparse.ArgumentParser(description='Basic accessibility checks on a saved HTML file (lang, title, alt, headings).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
