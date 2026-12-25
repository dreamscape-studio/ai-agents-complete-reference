#!/usr/bin/env python3
"""List unfilled [bracketed placeholders] in a prompt file."""
import argparse, re, sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("text_file")
    a=p.parse_args(); text=open(a.text_file,encoding="utf-8").read()
    found=re.findall(r"\[[^\]\n]{1,80}\]",text)
    for item in found: print(item)
    print(f"placeholders: {len(found)}")
    return 1 if found else 0
if __name__=="__main__": sys.exit(main())
