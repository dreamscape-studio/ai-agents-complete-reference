#!/usr/bin/env python3
# text_statistics.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 text_statistics.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report character, word, line, sentence and paragraph statistics.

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

def transform(text, a):
    words = re.findall(r"\S+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    paras = [p for p in text.split("\n\n") if p.strip()]
    avg = sum(len(w) for w in words) / len(words) if words else 0
    longest = max(words, key=len) if words else ""
    rows = [("characters", len(text)), ("characters_no_spaces", len(re.sub(r"\s", "", text))),
            ("words", len(words)), ("lines", len(text.splitlines())),
            ("sentences", len(sentences)), ("paragraphs", len(paras)),
            ("average_word_length", "%.2f" % avg), ("longest_word", longest)]
    return "\n".join("%s: %s" % r for r in rows)

def main():
    p = argparse.ArgumentParser(description='Report character, word, line, sentence and paragraph statistics.')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
