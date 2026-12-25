#!/usr/bin/env python3
"""Turn Q:/A: lines from a study plan into plain flashcards for Doti concepts."""
import argparse
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="lines starting with Q: and A:")
    a = p.parse_args()
    q = None; cards = 0
    for line in open(a.file, encoding="utf-8"):
        line = line.strip()
        if line.startswith("Q:"): q = line[2:].strip()
        elif line.startswith("A:") and q:
            cards += 1
            print(f"[{cards}] {q}\n    -> {line[2:].strip()}\n")
            q = None
    print(f"{cards} cards.")
if __name__ == "__main__":
    main()
