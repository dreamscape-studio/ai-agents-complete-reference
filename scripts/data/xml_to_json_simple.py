#!/usr/bin/env python3
# xml_to_json_simple.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 xml_to_json_simple.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         writes only to an explicit --output path, otherwise prints to stdout.
"""Convert simple XML to JSON (elements, text and attributes).

Safety: reads local input only, makes no network calls, runs no external
commands, asks for no secrets, and writes only when --output is given.
"""
import argparse, sys
from pathlib import Path
import json
import xml.etree.ElementTree as ET

def emit(args, out):
    if not out.endswith("\n"):
        out += "\n"
    if getattr(args, "output", None):
        Path(args.output).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out)

def read_input(args):
    if getattr(args, "input", None) and args.input != "-":
        return Path(args.input).read_text(encoding="utf-8-sig", errors="replace")
    return sys.stdin.read()

def convert(elem):
    node = {}
    if elem.attrib:
        node["@attributes"] = dict(elem.attrib)
    children = list(elem)
    if children:
        for child in children:
            value = convert(child)
            if child.tag in node:
                if not isinstance(node[child.tag], list):
                    node[child.tag] = [node[child.tag]]
                node[child.tag].append(value)
            else:
                node[child.tag] = value
    text = (elem.text or "").strip()
    if text:
        if node:
            node["#text"] = text
        else:
            return text
    return node
def transform(text, a):
    try:
        root = ET.fromstring(text)
    except ET.ParseError as e:
        raise SystemExit("error: cannot parse XML: %s" % e)
    return json.dumps({root.tag: convert(root)}, indent=2, ensure_ascii=False)

def main():
    p = argparse.ArgumentParser(description='Convert simple XML to JSON (elements, text and attributes).')
    p.add_argument("input", nargs="?", help="Input file, or omit / use - to read stdin")
    p.add_argument("-o", "--output", help="Write result to this path instead of stdout")
    a = p.parse_args()
    emit(a, transform(read_input(a), a))

if __name__ == "__main__":
    main()
