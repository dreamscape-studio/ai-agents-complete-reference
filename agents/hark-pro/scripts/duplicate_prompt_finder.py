#!/usr/bin/env python3
"""Find near-duplicate prompts in a folder by word overlap.

Stdlib-only local helper for Hark Pro users. No network, no credentials,
no destructive actions. Original MIT-licensed content for this reference.
"""

import argparse,os,sys
def words(t): return set(w.strip(".,:;!?()[]").lower() for w in t.split() if len(w)>3)
def main():
    p=argparse.ArgumentParser(description="Flag prompt files with high word overlap (possible duplicates)")
    p.add_argument("root"); p.add_argument("--threshold",type=float,default=0.7); a=p.parse_args()
    docs={}
    for f in sorted(os.listdir(a.root)):
        if f.endswith(".md"): docs[f]=words(open(os.path.join(a.root,f),encoding="utf-8").read())
    names=list(docs); flagged=0
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            x,y=docs[names[i]],docs[names[j]]
            sim=len(x&y)/max(1,min(len(x),len(y)))
            if sim>=a.threshold: print(f"SIMILAR {sim:.2f}: {names[i]} vs {names[j]}"); flagged+=1
    print(f"files={len(names)} similar_pairs={flagged}"); return 0
if __name__=="__main__": sys.exit(main())
