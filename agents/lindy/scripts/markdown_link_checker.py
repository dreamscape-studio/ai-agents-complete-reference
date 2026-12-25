#!/usr/bin/env python3
"""Check relative Markdown links under a directory resolve to real files."""
import argparse,os,re,urllib.parse
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("directory")
    a=p.parse_args(); broken=0; checked=0
    for root,dirs,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(root,fn); text=open(path,encoding="utf-8").read()
            for target in re.findall(r"\]\(([^)]+)\)",text):
                target=target.split("#")[0].strip()
                if not target or "://" in target or target.startswith("mailto:"): continue
                checked+=1
                dest=os.path.normpath(os.path.join(root,urllib.parse.unquote(target)))
                if not os.path.exists(dest):
                    broken+=1; print(f"{path}: broken link -> {target}")
    print(f"checked {checked} relative link(s), {broken} broken")
    return 1 if broken else 0
if __name__=="__main__": raise SystemExit(main())
