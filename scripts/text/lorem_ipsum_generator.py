#!/usr/bin/env python3
# lorem_ipsum_generator.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 lorem_ipsum_generator.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Generate placeholder lorem-ipsum paragraphs from a fixed word list.

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import random

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

WORDS = ("lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor "
         "incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud").split()
def run(a):
    rng = random.Random(a.seed)
    paras = []
    for _ in range(max(a.paragraphs, 0)):
        sents = []
        for _ in range(max(a.sentences, 0)):
            words = [rng.choice(WORDS) for _ in range(rng.randint(6, 14))]
            sents.append(" ".join(words).capitalize() + ".")
        paras.append(" ".join(sents))
    return "\n\n".join(paras)

def main():
    p = argparse.ArgumentParser(description='Generate placeholder lorem-ipsum paragraphs from a fixed word list.')
    p.add_argument("--paragraphs", type=int, default=3, help="Paragraph count (default 3)")
    p.add_argument("--sentences", type=int, default=4, help="Sentences per paragraph (default 4)")
    p.add_argument("--seed", type=int, default=42, help="Random seed (default 42)")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, run(a))

if __name__ == "__main__":
    main()
