#!/usr/bin/env python3
"""Scan a skill directory for risky code patterns without executing it.

Reports file, line and pattern name for download-and-execute, shell calls,
dynamic evaluation, credential-shaped paths and raw network calls.
"""
import argparse, os, re, sys

PATTERNS = [
    ("download-and-execute", re.compile(r"curl[^|]*\|\s*(sh|bash)|wget[^|]*\|\s*(sh|bash)")),
    ("shell-execution", re.compile(r"os\.system|subprocess|child_process|execSync|popen")),
    ("dynamic-evaluation", re.compile(r"\beval\s*\(|\bexec\s*\(")),
    ("credential-shaped-path", re.compile(r"\.ssh|id_rsa|\.aws|credentials|\.env\b")),
    ("raw-network-call", re.compile(r"urllib|requests\.|fetch\s*\(|http\.client|socket\.")),
    ("obfuscation-hint", re.compile(r"base64|atob|fromhex|codecs\.decode")),
]
TEXT_EXT = {".py", ".js", ".ts", ".sh", ".md", ".json", ".yaml", ".yml", ".toml"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", help="skill directory to scan (read-only)")
    args = ap.parse_args()
    findings = 0
    for dirpath, _dirs, filenames in os.walk(args.directory):
        for name in sorted(filenames):
            if os.path.splitext(name)[1].lower() not in TEXT_EXT:
                continue
            full = os.path.join(dirpath, name)
            with open(full, encoding="utf-8", errors="replace") as f:
                for n, line in enumerate(f, 1):
                    for label, rx in PATTERNS:
                        if rx.search(line):
                            rel = os.path.relpath(full, args.directory)
                            print(f"{rel}:{n}: {label}")
                            findings += 1
    print(f"{findings} finding(s). Each needs an explanation matching the skill's purpose.")
    return 0 if findings == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
