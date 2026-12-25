#!/usr/bin/env python3
# bracket_balance_check.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 bracket_balance_check.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Check balanced brackets in an expression.

Usage: python3 bracket_balance_check.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    pairs={")":"(","]":"[","}":"{"}; stack=[]; ok=True
    for ch in a.text:
        if ch in "([{": stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop()!=pairs[ch]: ok=False; break
    return f"text: {a.text}\nbalanced: {ok and not stack}\nmax_depth_note: brackets checked in order"


def main():
    p = argparse.ArgumentParser(description='Check balanced brackets in an expression')
    p.add_argument("--text", type=str, default='a[b{c(d)e}f]g', help='Text to check')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()
