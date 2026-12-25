#!/usr/bin/env python3
# html_forms_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 html_forms_report.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""List forms and their fields in a saved HTML file (names/types only).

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
    lines, in_form = [], False
    for kind, tag, attrs in collect(text):
        if kind == "start" and tag == "form":
            in_form = True
            lines.append("form action=%r method=%s" % (attrs.get("action", ""),
                                                       attrs.get("method", "get")))
        elif kind == "end" and tag == "form":
            in_form = False
        elif kind == "start" and tag in ("input", "select", "textarea", "button"):
            lines.append("  %s name=%r type=%s%s" % (
                tag, attrs.get("name", ""), attrs.get("type", tag),
                "" if in_form else "  (outside form)"))
    return "\n".join(lines) or "no forms or fields"

def main():
    p = argparse.ArgumentParser(description='List forms and their fields in a saved HTML file (names/types only).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
