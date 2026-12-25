#!/usr/bin/env python3
"""Count ticked/unticked boxes in a Markdown checklist file. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,re
def main():
    p=argparse.ArgumentParser(description="Count - [x] and - [ ] items in a Markdown file.")
    p.add_argument("file"); a=p.parse_args(); text=open(a.file,encoding="utf-8").read()
    done=len(re.findall(r"- \[x\]",text,re.I)); open_=len(re.findall(r"- \[ \]",text))
    print(f"done={done} open={open_} total={done+open_}"); return 0
if __name__=="__main__": raise SystemExit(main())
