#!/usr/bin/env python3
"""Audit a config file for risky settings without printing secret values.

Reports pattern names and line numbers only: broad bind addresses, debug
flags, allow-all switches, and the mere presence of credential-shaped keys.
Read-only. Standard library only.
"""
import argparse, re, sys

PATTERNS = [
    ("broad-bind-address", re.compile(r"0\.0\.0\.0|::")),
    ("debug-enabled", re.compile(r"debug\s*[:=]\s*true", re.I)),
    ("allow-all", re.compile(r'allow[_-]?all|allowlist\s*[:=]\s*\[\s*\*|"\*"')),
    ("credential-key-present", re.compile(r"(api[_-]?key|token|password|secret)\s*[:=]", re.I)),
    ("plain-http-url", re.compile(r"http://(?!localhost|127\.0\.0\.1)")),
    ("tls-verification-off", re.compile(r"verify\s*[:=]\s*false|insecure\s*[:=]\s*true", re.I)),
]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("config", help="path to a config file to audit (values are never printed)")
    args = ap.parse_args()
    findings = []
    with open(args.config, encoding="utf-8", errors="replace") as f:
        for n, line in enumerate(f, 1):
            for name, rx in PATTERNS:
                if rx.search(line):
                    findings.append((n, name))
    if not findings:
        print("No risky patterns found.")
        return 0
    for n, name in findings:
        print(f"line {n}: {name}")
    print(f"{len(findings)} finding(s). Review each; presence is a prompt to check, not proof of a problem.")
    return 1

if __name__ == "__main__":
    sys.exit(main())
