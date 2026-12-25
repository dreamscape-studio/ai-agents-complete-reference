"""Check relative Markdown links under a directory resolve to real files."""
import argparse, os, re, sys
LINK=re.compile(r"\[[^\]]*\]\(([^)]+)\)")
def main():
    p=argparse.ArgumentParser(description="Report broken relative links in Markdown files.")
    p.add_argument("directory",help="directory to scan recursively")
    a=p.parse_args(); broken=0; checked=0
    for base,_,files in os.walk(a.directory):
        for fn in files:
            if not fn.endswith(".md"): continue
            path=os.path.join(base,fn); text=open(path,encoding="utf-8",errors="replace").read()
            for target in LINK.findall(text):
                target=target.split("#")[0].strip()
                if not target or "://" in target or target.startswith(("mailto:","#")): continue
                checked+=1
                if not os.path.exists(os.path.normpath(os.path.join(base,target))):
                    broken+=1; print(f"BROKEN {path}: {target}")
    print(f"{checked} relative links checked, {broken} broken.")
    return 1 if broken else 0
if __name__=="__main__": sys.exit(main())
