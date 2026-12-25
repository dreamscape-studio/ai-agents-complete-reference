#!/usr/bin/env python3
# todo_scanner.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 todo_scanner.py DIRECTORY
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, os, re
MARK=re.compile(r"\b(TODO|FIXME|XXX|HACK)\b[: ]?(.*)")
SKIP={".git","node_modules","__pycache__",".venv"}
def main():
    p=argparse.ArgumentParser(description="Find TODO/FIXME markers in text files (read-only).")
    p.add_argument("directory"); a=p.parse_args(); count=0
    for root,dirs,files in os.walk(a.directory):
        dirs[:]=sorted(d for d in dirs if d not in SKIP)
        for name in sorted(files):
            path=os.path.join(root,name)
            try: lines=open(path,encoding="utf-8",errors="strict").readlines()
            except (OSError,UnicodeDecodeError): continue
            for number,line in enumerate(lines,1):
                m=MARK.search(line)
                if m: print(f"{path}:{number}: {m.group(1)} {m.group(2).strip()}"); count+=1
    print(f"# {count} marker(s)")
if __name__=="__main__": main()
