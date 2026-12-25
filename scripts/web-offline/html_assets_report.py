#!/usr/bin/env python3
# html_assets_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_assets_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List script/style/image assets referenced by a saved HTML file.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path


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
    out = []
    for kind, tag, attrs in collect(text):
        if kind != "start":
            continue
        if tag == "script":
            out.append("script  %s" % (attrs.get("src") or "(inline)"))
        elif tag == "link" and attrs.get("href"):
            out.append("link    %s  rel=%s" % (attrs["href"], attrs.get("rel", "")))
        elif tag == "img" and attrs.get("src"):
            out.append("image   %s" % attrs["src"])
    return "\n".join(out) or "no assets referenced"

def main():
    p = argparse.ArgumentParser(description='List script/style/image assets referenced by a saved HTML file.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
