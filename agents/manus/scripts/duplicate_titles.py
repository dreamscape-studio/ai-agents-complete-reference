#!/usr/bin/env python3
# Find duplicate first-heading titles across Markdown files.
import argparse
from collections import defaultdict
from pathlib import Path
def main():
    p=argparse.ArgumentParser(description="Report duplicate Markdown H1 titles under a directory.")
    p.add_argument("directory",nargs="?",default=str(Path(__file__).resolve().parent.parent),help="directory to scan (default: the Manus reference section)")
    a=p.parse_args()
    titles=defaultdict(list)
    for md in sorted(Path(a.directory).rglob("*.md")):
        for line in md.read_text(encoding="utf-8",errors="ignore").splitlines():
            if line.startswith("# "):
                titles[line[2:].strip().lower()].append(str(md)); break
    dupes={t:f for t,f in titles.items() if len(f)>1}
    for t,files in sorted(dupes.items()): print(f"DUPLICATE '{t}': {', '.join(files)}")
    print(f"{len(titles)} distinct titles, {len(dupes)} duplicated")
if __name__=="__main__": main()
