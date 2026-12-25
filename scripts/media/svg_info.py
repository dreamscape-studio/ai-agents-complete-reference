#!/usr/bin/env python3
# svg_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 svg_info.py FILE.svg
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, xml.etree.ElementTree as ET
def main():
    p=argparse.ArgumentParser(description="Print an SVG root width, height, and viewBox.")
    p.add_argument("file"); a=p.parse_args(); root=ET.parse(a.file).getroot()
    print(f"width: {root.get('width')}"); print(f"height: {root.get('height')}")
    print(f"viewBox: {root.get('viewBox')}")
if __name__=="__main__": main()
