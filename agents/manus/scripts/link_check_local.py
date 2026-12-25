#!/usr/bin/env python3
# Check relative Markdown links under a directory (local files only).
import argparse,re
from pathlib import Path
def main():
    p=argparse.ArgumentParser(description="Check that relative Markdown links resolve to existing files.")
    p.add_argument("directory",nargs="?",default=str(Path(__file__).resolve().parent.parent),help="directory to scan recursively (default: the Manus reference section)")
    a=p.parse_args()
    root=Path(a.directory); broken=0; checked=0
    for md in sorted(root.rglob("*.md")):
        for target in re.findall(r"\]\(([^)]+)\)",md.read_text(encoding="utf-8",errors="ignore")):
            target=target.split("#")[0].strip()
            if not target or "://" in target or target.startswith(("mailto:","#")): continue
            checked+=1
            if not (md.parent/target).exists():
                broken+=1; print(f"BROKEN {md}: {target}")
    print(f"checked {checked} relative links, {broken} broken")
if __name__=="__main__": main()
