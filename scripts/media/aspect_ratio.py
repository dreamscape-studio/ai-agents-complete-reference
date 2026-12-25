#!/usr/bin/env python3
# aspect_ratio.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 aspect_ratio.py WIDTH HEIGHT
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, math
def main():
    p=argparse.ArgumentParser(description="Reduce a width/height pair to a simple aspect ratio.")
    p.add_argument("width",type=int); p.add_argument("height",type=int); a=p.parse_args()
    g=math.gcd(a.width,a.height)
    print(f"{a.width//g}:{a.height//g}  ({a.width/a.height:.4f})")
if __name__=="__main__": main()
