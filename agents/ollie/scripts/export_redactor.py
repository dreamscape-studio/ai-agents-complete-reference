#!/usr/bin/env python3
"""Redact emails, phone-like numbers, and URLs from export text.

For sharing a migration question without sharing the whole family
record. Redaction is pattern-based and incomplete: read the result
before sending, and keep the original separately. Ollie shut down
2026-11-06; its exports may still contain family details. Stdlib only.
"""
import argparse, re, sys

PATTERNS = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "[email]"),
    (re.compile(r"https?://\S+"), "[url]"),
    (re.compile(r"\+?\d[\d\s().-]{7,}\d"), "[phone]"),
]
EXAMPLE = "Email parent@example.com or call +1 555 010 2030 about pickup. See https://example.com/form"

def redact(text, extra):
    counts = {}
    for pat, label in PATTERNS:
        text, n = pat.subn(label, text); counts[label] = n
    for word in extra:
        text, n = re.subn(re.escape(word), "[redacted]", text, flags=re.I)
        counts[word] = n
    return text, counts

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("text_file", nargs="?", help="export text (default: illustrative line)")
    p.add_argument("--word", action="append", default=[], help="extra word/name to redact (repeatable)")
    a = p.parse_args(argv)
    text = open(a.text_file, encoding="utf-8", errors="replace").read() if a.text_file else EXAMPLE
    out, counts = redact(text, a.word)
    print(out)
    print("\nRedactions:", ", ".join(f"{k}={v}" for k, v in counts.items()), file=sys.stderr)
    print("Read before sharing: names, schools, and health details need --word or manual removal.", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
