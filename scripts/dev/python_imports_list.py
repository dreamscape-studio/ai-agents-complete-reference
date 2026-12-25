#!/usr/bin/env python3
# python_imports_list.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 python_imports_list.py FILE.py [FILE.py ...]
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, ast, collections
def main():
    p=argparse.ArgumentParser(description="List top-level modules imported by Python files (AST, no execution).")
    p.add_argument("files",nargs="+"); a=p.parse_args(); counts=collections.Counter()
    for path in a.files:
        tree=ast.parse(open(path,encoding="utf-8").read(),filename=path)
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):
                for alias in node.names: counts[alias.name.split(".")[0]]+=1
            elif isinstance(node,ast.ImportFrom) and node.module:
                counts[node.module.split(".")[0]]+=1
    for name,count in counts.most_common(): print(f"{count}\t{name}")
if __name__=="__main__": main()
