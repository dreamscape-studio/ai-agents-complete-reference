#!/usr/bin/env python3
# ebook_words_pages_estimate.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 ebook_words_pages_estimate.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Estimate ebook pages and reading time from word count.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
All arguments have demo defaults, so running with no arguments works.
"""
import argparse, math, sys
from pathlib import Path


def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def run(a):
    pages=math.ceil(a.words/max(a.words_per_page,1)); mins=a.words/max(a.wpm,1e-9)
    return f"pages approx {pages}; reading time={mins:.0f} min ({mins/60:.2f} h)"

def main():
    p = argparse.ArgumentParser(description='Estimate ebook pages and reading time from word count.')
    p.add_argument("--words", type=int, default=80000, help='Word count')
    p.add_argument("--words-per-page", type=int, default=300, help='Words per page')
    p.add_argument("--wpm", type=float, default=200, help='Reading words per minute')
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
