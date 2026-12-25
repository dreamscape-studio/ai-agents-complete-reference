#!/usr/bin/env python3
"""Lint a draft text to Poke: length, question count, missing approval gate."""
import argparse, sys

def lint(text, max_words):
    issues = []
    words = len(text.split())
    if words > max_words: issues.append(f"too long: {words} words > {max_words}")
    if text.count("?") > 1: issues.append("more than one question; split the ask")
    low = text.lower()
    if any(w in low for w in ("pay", "book", "send", "buy")) and "approv" not in low:
        issues.append("spending/sending mentioned without an approval gate")
    if "timezone" not in low and any(c.isdigit() for c in text) and ":" in text:
        issues.append("clock time present; consider naming the timezone")
    return issues

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--max-words", type=int, default=90)
    p.add_argument("text", nargs="*", help="message text (default: stdin)")
    a = p.parse_args()
    text = " ".join(a.text) if a.text else sys.stdin.read()
    issues = lint(text, a.max_words)
    print("\n".join(issues) if issues else "OK")

if __name__ == "__main__": main()
