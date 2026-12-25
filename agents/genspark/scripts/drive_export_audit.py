#!/usr/bin/env python3
"""Audit an exported AI Drive folder by type, age and duplicates."""
import argparse,sys

import collections,hashlib,os,time
def main():
    p=argparse.ArgumentParser(description="Summarise an exported folder: counts by extension, oldest files, duplicate content.")
    p.add_argument("directory"); a=p.parse_args(); ext=collections.Counter(); hashes=collections.defaultdict(list); files=[]
    for base,_,names in os.walk(a.directory):
        for fn in names:
            path=os.path.join(base,fn); ext[os.path.splitext(fn)[1].lower() or "(none)"]+=1
            hashes[hashlib.sha256(open(path,"rb").read()).hexdigest()].append(path); files.append((os.path.getmtime(path),path))
    for e,c in ext.most_common(): print(f"{e}: {c}")
    print("duplicate_groups:",sum(1 for v in hashes.values() if len(v)>1))
    for mtime,path in sorted(files)[:5]: print("oldest:",time.strftime("%Y-%m-%d",time.localtime(mtime)),path)
if __name__=="__main__": main()
