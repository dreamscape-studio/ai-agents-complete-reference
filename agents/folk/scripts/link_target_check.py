#!/usr/bin/env python3
"""Check relative markdown links in one file resolve. Safe stdlib-only helper for Folk workflows; no network, credentials, or destructive actions."""
import argparse,os,re,sys
def broken(path):
    text=open(path,encoding='utf-8').read();base=os.path.dirname(path);out=[]
    for m in re.finditer(r'\]\(([^)#]+)(?:#[^)]*)?\)',text):
        t=m.group(1)
        if '://' in t or t.startswith('mailto:'):continue
        if not os.path.exists(os.path.normpath(os.path.join(base,t))):out.append(t)
    return out
def main():
    p=argparse.ArgumentParser(description='Link target check');p.add_argument('file')
    a=p.parse_args();b=broken(a.file);print('broken',b);sys.exit(1 if b else 0)
if __name__=='__main__':main()
