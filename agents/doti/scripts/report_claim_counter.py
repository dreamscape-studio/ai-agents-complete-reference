#!/usr/bin/env python3
"""Count claims, links, and numbers in a Doti report to size your verification work."""
import argparse, re
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read()
    sentences = [s for s in re.split(r"[.!?]\s", text) if s.strip()]
    print(f"sentences: {len(sentences)}")
    print(f"links: {len(re.findall(r'https?://', text))}")
    print(f"numbers/prices: {len(re.findall(r'[$]?[0-9][0-9,]*', text))}")
    print("Verify every number and at least one source per load-bearing claim.")
if __name__ == "__main__":
    main()
