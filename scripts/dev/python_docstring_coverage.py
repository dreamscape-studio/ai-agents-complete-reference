#!/usr/bin/env python3
# python_docstring_coverage.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 python_docstring_coverage.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Report docstring coverage for modules, classes and functions (AST).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import ast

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
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        raise SystemExit("error: syntax error: %s" % e)
    items = [("module", tree)]
    for node in ast.walk(tree):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            items.append((node.name, node))
    documented = [name for name, node in items if ast.get_docstring(node)]
    missing = [name for name, node in items if not ast.get_docstring(node)]
    pct = 100.0 * len(documented) / len(items) if items else 100.0
    return ("documented: %d of %d (%.1f%%)\nmissing: %s"
            % (len(documented), len(items), pct, ", ".join(missing) or "none"))

def main():
    p = argparse.ArgumentParser(description='Report docstring coverage for modules, classes and functions (AST).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
