#!/usr/bin/env python3
"""Classify proposed terminal commands by risk verbs; never executes them.

Original utility for the rabbit OS3 reference (MIT). Safe, offline,
standard library only; read-only unless an output path is given.
"""

import argparse, re, sys
RULES=[("DELETE",r"\b(rm|del|erase|rmdir|shred)\b"),("DOWNLOAD",r"\b(curl|wget|invoke-webrequest)\b"),("PERMISSION",r"\b(chmod|chown|icacls|sudo|runas)\b"),("INSTALL",r"\b(pip|npm|apt|brew|winget|choco)\s+(install|add)\b"),("OVERWRITE",r"(>|mv\s|move\s|cp\s|copy\s)")]
def main():
    p=argparse.ArgumentParser(description="Scan proposed commands for risk (read-only)"); p.add_argument("file"); a=p.parse_args()
    risky=0
    for n,line in enumerate(open(a.file,encoding="utf-8"),1):
        tags=[name for name,pat in RULES if re.search(pat,line,re.I)]
        if tags: risky+=1; print(f"{n}: {'/'.join(tags)}: {line.strip()}")
    print(f"{risky} risky line(s); review before approving")
    return 1 if risky else 0
if __name__=="__main__": sys.exit(main())
