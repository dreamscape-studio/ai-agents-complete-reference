#!/usr/bin/env python3
# user_agent_parse_basic.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 user_agent_parse_basic.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Guess browser/OS family from a User-Agent string (offline heuristics).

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

BROWSERS = [("Edg/", "Microsoft Edge"), ("OPR/", "Opera"), ("Firefox/", "Firefox"),
            ("Chrome/", "Chrome"), ("Safari/", "Safari"), ("curl/", "curl"),
            ("python-requests", "python-requests")]
SYSTEMS = [("Windows NT 10", "Windows 10/11"), ("Windows", "Windows"), ("Mac OS X", "macOS"),
           ("Android", "Android"), ("iPhone", "iOS (iPhone)"), ("iPad", "iOS (iPad)"),
           ("Linux", "Linux")]
def run(a):
    browser = next((name for token, name in BROWSERS if token in a.agent), "unknown")
    system = next((name for token, name in SYSTEMS if token in a.agent), "unknown")
    mobile = "yes" if re.search(r"Mobile|Android|iPhone", a.agent) else "no"
    return "browser: %s\nos: %s\nmobile: %s" % (browser, system, mobile)

def main():
    p = argparse.ArgumentParser(description='Guess browser/OS family from a User-Agent string (offline heuristics).')
    p.add_argument("agent", help="User-Agent string in quotes")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
