#!/usr/bin/env python3
"""Check a form-preparation sheet (field=value lines) for blanks before Doti fills anything."""
import argparse
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="lines of field=value; use value 'INTENTIONAL-BLANK' if deliberate")
    a = p.parse_args()
    blanks = []
    for i, line in enumerate(open(a.file, encoding="utf-8"), 1):
        line = line.strip()
        if not line or line.startswith("#"): continue
        if "=" not in line:
            blanks.append((i, line, "no = sign")); continue
        field, value = (x.strip() for x in line.split("=", 1))
        if not value:
            blanks.append((i, field, "blank value"))
    for i, field, why in blanks:
        print(f"line {i}: {field} ({why})")
    print("Ready." if not blanks else "Fill or mark blanks; Doti must not invent field values.")
if __name__ == "__main__":
    main()
