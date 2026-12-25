#!/usr/bin/env python3
# json_keys_report.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 json_keys_report.py FILE.json
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, collections, json
def walk(node,path,counts):
    if isinstance(node,dict):
        for k,v in node.items(): counts[f"{path}.{k}" if path else k]+=1; walk(v,f"{path}.{k}" if path else k,counts)
    elif isinstance(node,list):
        for item in node: walk(item,path+"[]",counts)
def main():
    p=argparse.ArgumentParser(description="Count every key path in a JSON document.")
    p.add_argument("file"); a=p.parse_args(); counts=collections.Counter()
    walk(json.load(open(a.file,encoding="utf-8")),"",counts)
    for key,count in sorted(counts.items()): print(f"{count}\t{key}")
if __name__=="__main__": main()
